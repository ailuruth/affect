# EG3: TD futures, calibrated and guarded

**Count, stated first.** Three display lines and three assignments per setting: the map M (line 1), one second state Z (line 2, in one of three forms chosen per run by `second ∈ {cert, spread, vol}`), and the read (line 3). Lines (1) and (3) are shared by the three settings. Line (2) is displayed in its three forms, as EF1 displays (2S) and (2C).
- **Convention:** CCEB1's, as kept by CCEF1. One linear map followed by one named primitive is a projection. A recurrence, or a selection that changes state, is an equation. A line that assigns two stored variables by two rules counts twice, and one rule on a stacked state counts once. Underbraced sub-expressions that are not stored are accepted. Tokens are counted with whitespace splitting in EF6's own len.py convention (private check /tmp/claude-0/EG3/len.py; compare only within it).
- **Against EF6 (116 tokens in that convention):**
  - **EG3-C, the main arm (TD on EE1-C/slot's certainty lines): 128 tokens, +10 %** (and +20 % against EE1-C/slot's 107).
  - EG3-V, the averager (EF6's own lines): 117 tokens, +1 %. The only change in the lines is the read's (L ⊙ L) B(τ).
  - EG3-A, the changeability arm (join with EF5): 138 tokens, +19 %.
- **So EG3 is longer than EF6:** +1 % in the averager and +10 % in the main arm. No setting adds a line. The where-list grows by four items: the TD error's predicted variance, B(τ), the TD evidence clock (C only) and the percentile keep level. It loses none of EF6's.

## The three equations

Seats r ∈ {∘ her, • him}, processed step t, elapsed time Δt_t. Rows p = (o, h, c): person o in the reading seat's order, learned discount h (7), channel c (65), so P = 910. Slots j, K = 128. The write at step t is for the **previous moment** (key k^r_{t−1}), and its target is formed from the present frame and the present key.

$$
\textbf{(1) map}\qquad M_t=\underbrace{W_0+\tilde\rho_t\odot(M_{t-1}-W_0)}_{\bar M_t}\;+\;\sum_{r}H^r_t\odot\Big(\big[\underbrace{(1-\gamma_t)\odot f^r_t+\gamma_t\odot\bar M_t\,k^r_t}_{y^r_t\ \text{(TD target)}}\big]\mathbf 1_K^{\top}-\bar M_t\Big)
$$

$$
\textbf{(2C) certainty}\qquad \Lambda_t=\underbrace{\rho_t\odot\Lambda_{t-1}+(1-\rho_t)\odot\Lambda_0}_{\bar\Lambda_t}\;+\;\sum_r\operatorname{diag}(\pi^r_t)\,\check K^r_{t-1}
$$

$$
\textbf{(2V) spread}\qquad V_t=\underbrace{V_0+\rho_t\odot(V_{t-1}-V_0)}_{\bar V_t}+\sum_r H^{r}_t\odot\Big(\big[\delta^r_t\odot\delta^r_t+\gamma_t\odot\gamma_t\odot\bar V_tk^r_t\big]\mathbf 1_K^{\top}-\bar V_t\Big),\qquad \delta^r_t=y^r_t-\bar M_tk^r_{t-1}
$$

$$
\textbf{(2A) changeability}\qquad A_t=\operatorname{clip}_{\mathcal A}\Big(\underbrace{A_0+e^{-\Delta t_t r_A}\odot(A_{t-1}-A_0)}_{\bar A_t}+\sum_r\mu^r_{t-1}\odot\kappa^{r\,\odot2}_t\odot\big(m^r_t\,\hat e^{r\top}_{t-1}\big)\odot\big[(\varsigma^r_t\odot Z^r_t)^{\odot2}-1\big]\Big)
$$

$$
\textbf{(3) read}\qquad\big(\mu^r_t(\tau),\,\sigma^{2\,r}_t(\tau)\big)=\Big(L\,A(\tau)\,M_tk^r_t,\ (L\odot L)\,B(\tau)\,\hat S_t(k^r_t)\Big)\;\oplus\;D_\theta\Big(\mathrm{VIB}\big(\Pi[\,M_tk^r_t;\ \hat S_t(k^r_t);\ M_tq^r_t;\ c^r_t\,]\big),\ \kappa_t,\ \varphi(\tau)\Big)
$$

**Per setting** (where-list closed forms, nothing stored):

| | ρ̃ (retention of M) | H^r_t (entry gain of seat r) | Ŝ_t(k) (spread at a key) |
|---|---|---|---|
| **C (main arm)** | ρ ⊙ Λ_{t−1} ⊘ Λ̄_t | Λ_t^{⊙−1} ⊙ diag(π^r_t) Ǩ^r_{t−1} | Λ_t^{⊙−1}(k ⊙ k) |
| **V (averager)** | ρ | a^r_t ê^{r⊤}_{t−1}, seats renormalised | V_t k |
| **A (arm)** | e^{−Δt e^{A_{t−1}} ⊘ 2S₀} (OU), or ρ under `forget = free` | 𝒩_r[ê^r_{t−1} ⊙ ς^r κ(e^{Ā_t+u^r_{t−1}} Δt π^r_t)] | [S₀ ⊙ (1 − e^{−e^{A_t}τ_h ⊘ S₀}) + κ ⊘ π](k ⊙ k) |

---

Designer EG3, round EG, 2026-12-21. Slot (op-round-EG/00-brief.md, row EG3): **TD futures, calibrated and guarded**, deepening EF6. The slot asks for six things:
- surprise normalised by (1 − γ²)V (CCEF1 EF6-S1);
- the variance read through B(τ) (CCEF1 EF6-m2);
- gain heads taken from the previous context (CCEF3 S1, G1);
- a structural `seek.forecast` guard, so that "off" holds by construction (CCEF3 §7.5). It is a guard, not a decision of that switch;
- v5 keep codes in the right order (G3, G4);
- EF6-C (TD on EE1-C/slot) as the main arm beside the averager, the 60–120-s reported band, a carry-across-gaps metric (CCEF2), the join with EF5's changeability as an arm, and `nstep = ring` as an arm.

It also applies CCEF3's G1–G5. Every objection the three EF critics raised against EF6 is answered with a repair in §13.

**Read:** the EG brief (Rules, Designs, Critique); problem-core-operation.md (both decisions, the 2026-12-21 one in full); brief.md (Goal, Principles); report.md (the summary, the open list with its context notes through round EF, Report 131); critic-CCEF1, CCEF2 and CCEF3 in full; EF6 in full; EF1 in full (equations, where-list, modules, forward pass, tests, budget, configuration table, K4 table); EF5 in full; EF3 (harness v5) §2.2, §2.3, §3.2, §9 and §10, for the u layout, the keep code, the common statistic and the entry template. I did not open training/data/README.md or loader.py: EE1's frozen layout, as EF1 and EF6 restate it, gives every shape used here, and CCEF2 F8 gives the interaction lengths the band needs. **No data was opened. Nothing was trained or simulated.**

**Private checks** in /tmp/claude-0/EG3/ (algebra and counts only; not evidence):
- len.py: the token counts above.
- btau.py: the initial A(τ) as the least-squares fit of the late-half box window by the seven initial exponential kernels (a fixed computation on kernels, no data). From it, the ratio s(τ) = AᵀCA / Σ_h A_h²C_hh, where C is the covariance of the seven discounted averages under unit i.i.d. noise. This ratio is **0.06–0.19 for τ from 0.5 s to 120 s**, so the diagonal variance read overstates the window's variance by about 5–17× under that model, as CCEF1 m2 argued. The script also gives the adjacent-discount correlation (0.796 at ratio 4, CCEF1's 0.8) and the identity (1 − γ)²σ² = (1 − γ²)V* for every row, which is the basis of the calibration.

---

## In words

- Her state is a map from "the lived context now" to "what each of us will be doing, on average, over the next tenth of a second, …, several minutes", one average per learned discount, as in EF6.
- After every frame, the moment just past is corrected toward a target. The target is what happened in this frame plus what the map now expects from the present context on. The map does not wait for the future to arrive.
- **What changes from EF6** comes in three groups.
  - **In the main arm the map carries certainty, not spread.** Each association counts how often its outlook has been confirmed, and a well-confirmed outlook moves little. This is EE1-C/slot with a TD target: a per-association Kalman TD. The averager (EF6's spread line) and the changeability line (EF5's, joined) are the two other settings, on the same lines (1) and (3).
  - **Surprise is measured on the right scale.** The TD error of a slow row is small even when the slow future is very uncertain, because one frame moves a slow average very little. The statistic that decides "singular" is therefore normalised by the TD error's own predicted variance, which carries the factor (1 − γ²). EF6 normalised by the variance of the whole discounted future.
  - **How much a moment counts is decided before the moment is seen.** Every gain, seat share and noise head comes from the previous step's context.
- Nothing names a slot, a timescale that matters, a future that matters, a situation or a feeling. The timescales are learned.

---

## 1. Layout and code base: EG3 as settings of EF1's code base

| EF1 / EE1 item | EG3 | Reason |
|---|---|---|
| P = 2 × 7 × 65 = 910, order [o, h, c], channels, groups, 14 row groups, standardisation | kept | equal map size; K4 groups unchanged |
| Bins with G_τ | **`rows = discounts`**: h indexes 7 learned discounts; A(τ) replaces G_τ for the mean, B(τ) for the variance | EF6's deviation, kept |
| K = 128, sparsemax keys from logits, T learned, initial support about 2 | kept | |
| Ring, closing schedule, `lived` | **not used** in `target = td`. Used by `target = lived` (N1) and `nstep = ring` (§5.7), through EF1's modules unchanged | bootstrapping needs only the previous key |
| `lived`'s ϑ_N source argument | kept, as the source of f^∘ on her rows; it now returns (f clipped, f raw) for v5's joint keep rule | CCEF2 S4's unclipped path, applied here |
| Seat order, tied seats, one map or `partner_maps` | kept | |

**EG3 is three settings of EF1's code base** (CCEF1 joins 3–5; CCEF2 §4; CCEF3 §9):
- `target = td`, `rows = discounts`, `write_form = slot`, and
- `second = cert` (EG3-C, the main arm: EF1's `slot_C` with the TD target and the key k_{t−1}), or `second = spread` (EG3-V: EF6's lines), or `second = vol` (EG3-A: EG4's `vol_write` with the TD error as its innovation).

**Modules.** EF1's layout.py, keys.py, context.py, singular.py, hold.py, second/cert.py (`slot_C`), recipe.py and config.py are imported. Two modules are added:
- **td.py**, with the target and error, `err_var` (§5.1), the evidence clock φ^TD, the discount parametrisation, A(τ) and B(τ);
- **second/spread.py**, with line (2V).

second/vol.py is EG4's. `schedule.py`, `ring.py` and `lived.py` are reached only by the N1 and `nstep` arms.

**Interfaces assumed of EG1 and EG4,** marked as in EF3's [B#] discipline so the critics can check them:
- [E1] EG1 exposes `target ∈ {lived, td}` and `rows ∈ {bins, discounts}` as flags with a `td.py` hook;
- [E2] EG1's `slot_C` takes any target tensor y and any simplex key, and returns (M, Λ) by (1C/slot)–(2C/slot);
- [E3] EG4's `vol_write` takes an innovation per entry and its predicted variance;
- [E4] EG1's `hold.py` takes a percentile level per row group.

If a name differs, the mapping is one table. No line depends on it.

---

## 2. Shapes, parameters, state, cost

### 2.1 Inputs (x^r_t, in seat order)

| Part | Size |
|---|---|
| e^r_t and e^{r̄}_t, the harness's per-person embeddings | 2 × 128 |
| the present part of the TD error on the shortest row, m ⊙ (f_t − M̄k_{t−1}) (feeds c only: keys, query, read and the **next** step's heads) | 2 × 65 |
| the prior read P_m(LN(M̄_t k_{t−1})) | 64 |
| 14 row-group summaries of log Ŝ(k_{t−1}) (V, Λ⁻¹ or V(A)) | 14 |
| 14 row-group RMS values of the last step's calibrated z (cached) | 14 |
| κ (with log(δt + 0.01 s)) | 6 |
| u (harness v5's 28 slots and 4 of EG3's, §8.1) | 32 |
| role bit | 1 |
| **Total** | **517** |

**Never input:** EE1's list (offline `speech`, `word_onsets`, released VAD, `who`, `floor`, `silence_kind`, `bc_a`, `bc_b`).

### 2.2 Parameters

| Parameter | Shape | Count |
|---|---|---|
| W₀ | 910 × 128 | 116,480 |
| second-state prior: log V₀ (V) or log Λ₀ (C), row ⊕ slot; b_ρ per row | 1,038; 910 | 1,948 |
| τ increments u_{o,h}; b_ν; b_β | 14 each | 42 |
| LN on x; MLP 517 → 576 → 512 (GELU) | | ≈ 594,800 |
| heads of c: ℓ 128, q̃ 128, a^slot 128, a^row 14, a_β 14, a_π 14, a_ω 14 (C, A) | 440 × 513 | ≈ 225,700 |
| b_ω per row (C, A) | 910 | 910 |
| P_m with LayerNorm | | 60,124 |
| Π (three reads, 130 → 16) | | 6,288 |
| L (65 → 69) | | 4,554 |
| A(τ) and B(τ): φ(τ) (16) → 7 per person, each | | 476 |
| T | | 1 |
| **Core total, C and V** | | **≈ 1.01 M** |
| A arm: A₀ and S₀ (row ⊕ slot), r_A (14), heads u (14 + 128) and μ (14) | | +≈ 81,000, **≈ 1.09 M** |

All three are inside EB6's 1.0 M ± 10 %.

### 2.3 State per stream (carried across steps, chunks, interactions and, live, days)

| Tensor | Shape | Numbers |
|---|---|---|
| M | [2, 7, 65, 128] fp32 | 116,480 |
| Z = Λ, V or A | [2, 7, 65, 128] fp32 | 116,480 |
| k_{t−1} (both seats; the write-context key replaces it under (ii)/(iii)) | [2, 128] | 256 |
| heads decided at t − 1 for the write at t (gains, seat shares, ω; and u, μ in A) | [2, 42] (+ [2, 156] in A) | 84 (+312) |
| retention rates for the next step | [14] + [128] | 142 |
| z summaries | [2, 14] | 28 |
| **Total** | | **≈ 0.233 M numbers ≈ 0.93 MB** |

**Equal state across the three settings.** Each holds (M, Z) as two P × K matrices. The state does not grow with the life lived, nor with the horizon.

### 2.4 Cost per step (both seats; PK = 116,480 multiply-adds)

| Setting | Forget M, Z | Recall at k_{t−1} | Bootstrap read at k_t | `err_var` | Slot writes | Reads after the write | Map total |
|---|---|---|---|---|---|---|---|
| V | 4 | 4 | 4 | 2 | 12 | 6 | ≈ 32 PK ≈ 3.7 M |
| C | 4 | 4 | 2 | 2 (Σ̄ at k_{t−1} − γk_t) | 12 | 6 | ≈ 30 PK ≈ 3.5 M |
| A | 6 (OU exponent) | 4 | 2 | 2 | 14 | 6 | ≈ 34 PK ≈ 4.0 M |

Add the encoder, heads and P_m (≈ 1.7 M). That is **≈ 5.2–5.7 M multiply-adds per frame**, under 0.1 GFLOP/s at 10 Hz on the Mac. Keys are sparse, so the dense count is an upper bound.

### 2.5 Training memory and time (estimates from shapes, not measured)

- **Peak** at B = 64, L = 600, checkpoints every 25 steps: V 8–9 GB (CCEF2 F6 for EF6); C 8.5–10 GB; A 9–11 GB; the `nstep` arm 10–12 GB (ring plus the lookahead recurrence). At L = 1,200, add ≈ 2 GB. All fit one 24-GB GPU.
- **Per epoch** (1.0·10⁸ processed steps): V 1.8–3.2 h (F7); C 1.9–3.4 h; A 2.0–3.6 h; `nstep` 2.3–4.2 h. The fifth horizon adds ≈ 3 % to the runs that train on it.

---

## 3. The forward pass (30 lines; every setting; shapes)

```python
# B streams; seats s=0 her, 1 him; rows (o,h,c) 2x7x65 with h a learned discount; K=128; cfg.second in {cert, spread, vol}
def eg3_step(inp, st, W, cfg):                                        # pure in (inputs, state): checkpoint-safe; live = training
    st = tree_where(inp.reset, W.init_state(), st)                    # birth: M=W0, Z=Z0, kp=0, gh = head biases
    M, Z, kp, gh, zs = st                                             # M,Z [B,2,7,65,K]; kp [B,2,K] write key; gh: heads decided at t-1 (G1)
    u = inp.u; Tg = cfg.absence_clock(inp.dt, inp.gap, u)             # [B] Δt the retention sees (own.time; gap steps only)
    H = W.hold(M, u)                                                  # held entries iff keep.decay = exempt: |M-W0| ≥ running pct, top n_k
    Mb, Zb = W.forget(M, Z, Tg, gh, inp.gap, H, cfg, u)               # ρ̃ per setting; held entries per keep_vs_floor; drain live only
    f, fr = (W.rowexp(seat_order(v, inp.need_src)) for v in (inp.feat, inp.feat_raw))   # clipped ±2ℓ / raw [B,2,2,7,65]
    m = W.rowexp(seat_order(inp.pres)) * cfg.write_factors(u) * W.nogap(inp.gap, inp.gap_prev)   # 0 on and after a gap
    rp = W.recall(Mb, kp)                                             # M̄ k_{t-1}  [B,2(seat),2,7,65]
    x = W.build_x(inp, rp, Zb, kp, (m * (f - rp))[..., 0, :], zs, u) # the present part feeds c only (keys, read, NEXT heads)
    hd = W.heads(W.mlp(LN(x)))                                        # c_t and its heads
    hw = W.write_ctx(inp, rp, Zb, kp, zs, u, hd)                      # c_w: per-stream where (F5); ≡ hd under D172, no second pass
    k = sparsemax(hd.l / W.T); q = sparsemax((hd.q + cfg.need(u) @ W.Gn.T) / W.T)
    kb = where(cfg.keys_from_cw(u), sparsemax(hw.l / W.T), k)        # bootstrap key = next write key: c_w under (ii)/(iii)
    g = exp(-inp.dt.view(-1, 1, 1, 1, 1) / W.tau().view(1, 1, 2, 7, 1))   # γ per row group over the step just lived
    rn = W.recall(Mb, kb)                                             # M̄ k_t, the bootstrap read
    y, yk = (1 - g) * f + g * rn, (1 - g) * fr + g * rn               # TD target; its unclipped twin for kept moments
    d = y - rp                                                        # TD error = present part + outlook shift
    z2 = d * d / W.err_var(Zb, kp, kb, g, gh, cfg, u)                 # calibrated (§5.1): E[z²] = 1 at the fixed point, every row
    kf = W.keep_flag(z2, d, g, f, rp, inp.zbar_flag, u)               # criterion ≥ the level's running percentile per row group
    Hg = W.gain(gh, kp, z2, kf, m, Zb, H, cfg, u)                     # H^r: ς replaces learned; keep n-fold; seats / max(1, Σ)
    M1, Z1 = W.write(Mb, Zb, Hg, where(kf, yk, y), d, g, kp, kb, z2, kf, gh, cfg, u)   # (1) and (2C | 2V | 2A)
    S = W.spread_at(Z1, k, cfg)                                       # Ŝ(k): Λ⁻¹(k⊙k) | V k | V(A)(k⊙k)
    rk, rq = W.recall(M1, k), W.recall(M1, q)
    r = cat(W.Pi[0](rk), W.Pi[1](S), W.Pi[2](rq), hd.c, -1)           # [B,2,848] -> harness W_z, VIB, D
    mu_lin, var_lin = W.L(W.A_tau(rk)), (W.L * W.L)(W.B_tau(S))       # (3): L A(τ) M k and (L⊙L) B(τ) Ŝ(k)
    gh1 = W.next_heads(hd, hw, cfg, u)                                # gains, shares, ω (u, μ): c_w under (i)-(iii); rates: c under (i)
    return (r, mu_lin, var_lin), (M1, Z1, kb, gh1, W.zsum(z2, m))
```

**Notes.**
- **`W.write`** dispatches on `second`:
  - **C:** `slot_C(Mb, Zb, k_{t−1}, H, y, π)` with π = m φ^TD ς / ω (§5.5), imported from EF1. Under keep, ς = n.
  - **V:** EF6's two slot einsums with entry gains a ê.
  - **A:** EG4's `vol_write`, with the per-entry innovation y − M̄_j and the predicted variance (1 − γ²)ω/(1 − κ).
  - Entry gains are formed lazily inside the einsums and never stored as [B, 2, 2, 7, 65, K].
- **`W.gain` reads only `gh`** (the heads decided at t − 1), the operator's rows, and z for ς and keep. ς is the singular-evening row, and its value replaces the learned one. So at "off" no weight reads the written moment (§5.3, T18).
- **The bootstrap term is not detached** (EF6 §5.3; `target_detach` stays an arm).
- **`tree_where`, `where` on per-stream rows:** no Python branch reads a per-stream value (CCEF2 EF1 minor 2), so one compiled graph serves every row draw (§6.1).

---

## 4. Training data and objective

### 4.1 Data and streams

- **Data:** Seamless Interaction `official_split = train`, both people of every interaction, per 100-ms window, through the harness's session cache and stream iterator (training/data/). Selection is on `eval_disjoint` dev. Tests are on `eval_disjoint` test and the person-disjoint `v3_split` test. "Similar" corpora count only through the same extraction pipeline.
- **Streams (harness v5, with CCEF2's F1–F5):**
  - one session per stream, its interactions in a fresh order each epoch;
  - gaps: 0 with p = 0.1, else log-uniform on [10 s, 1 day];
  - decimation k ∈ {1, 2, 3} (p = 0.6, 0.25, 0.15), jitter drop 2 %, `drop_mode = aggregate`, so f is the frame mean over Δt, as the continuous-time γ assumes;
  - B = 64, L = 600, state carried and detached across chunks;
  - **1 epoch** (1.0·10⁸ processed steps) for every run, with the pre-registered second-epoch trigger for the final pick only (F2).

### 4.2 Objective (the harness's)

$$
\mathcal L=\mathcal L_{\rm pred}(\circ)+\lambda_\bullet\mathcal L_{\rm pred}(\bullet)+\beta\sum_t\sum_{d}\max(\lambda_{\rm fb},\mathrm{KL}_d)-\alpha\sum_t\log\frac{e^{s(\mu_t,\psi^+_t)}}{\sum_{\psi\in\{\psi^+_t\}\cup\mathcal N_t}e^{s(\mu_t,\psi)}}
$$

- **L_pred** is the masked Gaussian likelihood of both people's 69 channels and the words group, at horizons τ log-uniform on **(0.1, 60] s** (τ_max = 60 s for every entrant, F1). The mean is μ_lin + μ_D and the variance σ²_lin + σ²_D, from line (3). **Scoring is on unclipped targets.**
- **The fifth horizon** (§6.4): τ ∈ U[60, 120] s on frames that have a 120-s future. It is trained only in EG3's nesting pairs (EG3-C with N1-C, EG3-V with N1-V) and scored for every entrant.
- **The TD write is not a loss.** Lines (1)–(2) regress the maps online by bootstrapping. The outer loss is Monte-Carlo: it scores forecasts against what really followed. Keys, T, discounts, W₀, the second-state prior, gains, ω, retention, ν, A(τ), B(τ), L and Π are all trained by backpropagation through time.

### 4.3 Why this objective makes her state carry what brief.md's Principles ask

- **Expectation as the state.** The forecast at every horizon is L A(τ) M k: the state is an outlook. The loss is lowest when slots group moments whose discounted futures, for both people, agree. Bootstrapping is right only when keys are Markov enough, and the Monte-Carlo outer loss pays for every aliasing error. So it pushes keys toward predictive sufficiency (X3 D3), which the VIB term also carries.
- **Persistence across turns and days.** Only M − W₀ and Z − Z₀ carry a pair's history. Forecasts on later interactions, the band and the carry metric (§6.4) are better if what was written survives the gap. That trains retention, discounts and (in C) certainty.
- **Uncertainty native to the state.** In C it is how confirmed an outlook is (epistemic). In V it is how variable the future is (aleatoric plus the map's own bias). In A it is how changeable an association has proved. Each is scored inside the same likelihood through Ŝ and B(τ), so calibrating the forecast calibrates the state.
- **Others through her own body (Principle 3).** Both seats write the one map in body coordinates, and his discounted futures write rows that she forecasts and acts from. Mirroring may emerge and is not prevented (D171).
- **Homeostasis (Principle 6).** **The TD here has no reward.** Its cumulants are both people's features. Nothing is maximised: there is no value, no policy improvement and no score of her acts, and the guard of §5.4 makes that structural.
- **One objective (Principle 10).** One likelihood of both people's futures, one bottleneck, one contrast on the real run. No term names a situation; there is no label.

### 4.4 Her own side live

As EE1 §4.7 and EF6 §4.4: her face and head come from the renderer's blendshapes and pose; her voice and live speech row from her TTS audio through his live path. The parity check, including her synthesized voice leaking into his microphone, comes before any live claim. Nothing is chosen here.

---

## 5. The repairs in detail

### 5.1 Surprise on the TD error's own scale (CCEF1 EF6-S1)

**The fact.** From e_{t−1} = δ_t + γe_t (the return error recursion), at the fixed point and stationarity with δ uncorrelated with e_t, **Var(δ) = (1 − γ²)V**, where V is the return's variance. EF6 normalised by V. Its z² was therefore too small by 1/(1 − γ²): about 1.2× at τ = 0.1 s, 32× at 6.4 s and 2,000× at 410 s. On the middle and slow rows, "dilute at ℓ" never bound, keep never fired, and "learned" sat at its maximum. btau.py's identity (1 − γ)²σ² = (1 − γ²)V* under i.i.d. noise, row by row, is the same fact.

**The repair, one `err_var` per setting** (the predicted variance of δ given what the state holds before the moment):

| Setting | Predicted Var(δ^r_t) | Reading |
|---|---|---|
| **V** | (1 − γ²) ⊙ (V̄_t k_{t−1} + ω_min) | CCEF1's form. The floor ω_min is on the return scale, so the dilute floor ℓ⁻² means the same on every row |
| **C** | Σ_j Σ̄_{t,j} (k_{t−1,j} − γ k_{t,j})² + (1 − γ²) ⊙ ω, with Σ̄ = (1 − ℍ) ⊘ Λ̄ and ω ≥ ω_min a head from t − 1 on the **return** scale | the epistemic part is the Kalman-TD innovation variance with a diagonal prior: δ = (1 − γ)f − (k_{t−1} − γk_t)ᵀm in m, so its prior variance is hᵀΣ̄h with h = k_{t−1} − γk_t (Geist and Pietquin's KTD regressor; Geerts et al. 2019 for the SR). The aleatoric part is (1 − γ²) times the return-scale noise. **This is also CCEF1 join 4's "the observation noise of a bootstrapped target should carry γ²V̄k_t"**, now exact for the diagonal prior: the γ²k_t² terms are that noise, and the cross terms are the overlap of the two keys |
| **A** | (1 − γ²) ⊙ ω ⊘ (1 − κ(k)), with κ(k) = Σ_j k_j κ_j | EF5's predicted innovation variance s = (1/π)/(1 − κ), with the TD pseudo-observation precision π = m ⊘ ((1 − γ²) ⊙ ω) |

- **Calibration.** In V, E[z²] = 1 at the fixed point and stationarity when M is unbiased (EF6's R6 cross term otherwise). In C, E[ε̃²] = 1 under the diagonal Gaussian model. The power-likelihood count (§5.5) makes Σ̄ too small, so the logged mean ε̃² − 1 per row group and level is the count's measured tempering. In A, E[Z²] = 1 at the right changeability (EF5's V3).
- **What the calibration buys.** The dilute levels ℓ ∈ {8, 4, 2} and the learned Student-t weight are in SD units. Calibrated, they mean the same thing on every row, so the singular evening is present on the rows that carry EG3's reach, and every level is a different operation there. The keep levels are percentiles (§8.3) and would be unit-free anyway. Calibration makes the statistic's distribution comparable across rows, so a level code picks comparable moments on every row group.
- **Test T17** (§6.6): on a one-hot constant key with i.i.d. features of variance σ² at the exact mean, `err_var` equals (1 − γ²)V* = (1 − γ)²σ² per row (V). In C, `err_var` equals the brute-force variance of δ under N(M̄, diag Σ̄) plus the aleatoric term, in fp64.

### 5.2 The variance read through B(τ) (CCEF1 EF6-m2)

- **The fact.** EF6 read the window's variance as (L A(τ))^{⊙2} V k, the diagonal sum. The discounted averages at adjacent discounts are strongly correlated (0.80 at ratio 4), and a box window needs signed coefficients in A. So the cross terms are mostly negative, and the true variance lies below the diagonal sum. btau.py gives s(τ) = 0.06–0.19 under unit i.i.d. noise. The decoder can add variance but not subtract it, so the overstatement cannot be corrected downstream, and EF6's proposed (Σ|A_h|√V_h)² arm is larger still.
- **The repair.** σ²_lin = (L ⊙ L) B(τ) Ŝ(k), with **B(τ) = softplus(head of φ(τ)) ∈ ℝ^{1×7}_{≥0} per person**. B is non-negative, so the read is a variance at every τ, and it can go below the diagonal sum.
- **Initialisation (a fixed computation that touches no data):** B_h(τ) = A_h(τ)² s(τ), fitted at the harness's τ grid, so that BŜ equals AᵀCA under the i.i.d. model at initialisation. Real features are autocorrelated, which raises s. B is learned from there, and its weight decay is the same as A's.
- **In every setting.** Ŝ is V k (V), Λ⁻¹(k ⊙ k) (C, epistemic only; the decoder carries the aleatoric part) or V(A)(k ⊙ k) (A, with the posterior-variance term κ ⊘ π that CCEF1 EF5-m1 asked for).
- **Arms:** `var_read = diag` (EF6's read; B ≡ A²) and A(τ) as a softmax mixture over discounts (CCEF2 minor 2), both at the gate, not by trigger.
- **Gate condition:** PIT and coverage per horizon, per row group.

### 5.3 Every per-moment weight decided before the moment is seen (CCEF3 S1, G1)

**The route in EF6.** The gain a^r_t for the moment t − 1 came from c_t, whose input includes i1 = m ⊙ (f_t − M̄k_{t−1}), the present part of that very moment's TD error. A learned gain could therefore discount large moments on every row at "off": that is a learned bound (CCEF3 S1).

**The repair (EF5's discipline, no line added):**
- At every level, **the per-moment weight heads for the write at t are heads of c_{t−1}**, carried in the state as `gh`: the gain rate a_β, the seat shares a_π, the noise head ω (C, A), and the phasic u and modulator μ (A).
- c_{t−1} was computed before f_t and k_t existed, so these weights are invariant to the written moment's target by construction.
- Retention was already decided at t − 1 in EF6, and stays so.
- c_t still reads i1 for keys, the query and the read, so nothing is lost for forecasting. It also sets the **next** write's weights, for a moment whose target (f_{t+1}, k_{t+1}) c_t has not seen.

**What "off" leaves, stated (and logged):**
- **A learned head may still weigh moments by their context.** If a large frame at t is followed by another at t + 1, the write for moment t takes c_t's gain, and c_t saw the frame at t. That is a weight decided from context before the moment's own target, which is EF5's accepted form (CCEF3 G1's first repair form). It is logged as the gain against the previous frame's |z| at every level.
- **The bootstrap key k_t is an index, not a weight.** It is how the target is formed (as the lived future is EE1's target), and K4 reading (i) admits it as an index. It is not on the singular-evening row.
  - A learned key could in principle route the frames after a large moment toward slots whose forecast is close to the previous one, shrinking the outlook shift.
  - So the log "outlook-shift share of δ against |i1|, per row group and level" is kept beside the switch.
  - Moving the bootstrap key to c_{t−1} would make it one step stale and change what the TD target means. It is not proposed.
- **G2 does not apply.** EG3 has no content-selecting gate (no eviction gate, no reserved columns). ℍ reads the state, not the moment.

**Test T18 (V6, CCEF3 G1):** at "off", autograd gives zero derivative of every per-moment weight (H's gains, seat shares, ω, μ, u, and ς ≡ 1) with respect to f_t and the bootstrap read at step t. At learned and dilute levels the only nonzero route is ς, the row's own value.

### 5.4 The `seek.forecast` guard: "off" by construction, not by promise (CCEF3 §7.5, m1)

**Why it is needed.** Successor features with one weight vector w are the value machinery of Barreto et al. (GPI). In EG3, w · M k evaluated at a counterfactual key of her own act would be one linear head: a forecast of his response used to score her act. As written, nothing scores, ranks or chooses an act, and the outer loss is the likelihood of real futures, so **nothing leans** (CCEF3 §7.5). The guard makes that a property of the code.

**The guard (structural; it decides nothing about the switch):**
1. **One door to the state.** M, Z and every linear functional of them are private to `TDCore`. The only public reads are `read()`, which returns the Π-projections, (μ_lin, σ²_lin) to the H1 hook, and the evaluation-only reads of §11. These are computed at k and q **produced by the core's own heads from recorded or live inputs**. No method accepts an external key, query or act code.
2. **Graph test (T23a).** A torch.fx trace of one step lists the consumers of M, Z, rk, rq, S, μ_lin and σ²_lin. The list must equal {lines (1)–(2), Π, the H1 hook to the decoder, logs}.
3. **Gradient test (T23b).** For any loss term other than the harness's L_pred, KL and contrast (a random probe head on M k, for instance), the gradient into the key heads, the discounts, W₀ and the state is exactly zero, because no such path exists in the trained graph.
4. **Import lint (T23c).** No module outside the decoder imports td.py's read functions. The draft scorer, the snippet chooser and the timing interface receive only the harness's outputs.
5. **Handle row** (§8.1): "R1-effect in EG3: w · M at her counterfactual key; sits at `seek.forecast` / L27; not proposed, not wired."
6. **Note beside the switch, not a decision.** If the operator ever sets `seek.forecast` on, the record's neutral "off" form (the separable or interventional direct effect, rounds CF–CH) must be computable in this operation before "on" is wired. A new module carrying act scores would fail T23 and would need its own review.

The outlook shift is a native read of the map (§11). Reading it values nothing.

### 5.5 EG3-C: TD on the certainty lines, and what its certainty counts (CCEF1 join 4; CCEF2 EG5 slot)

- **The lines.** (1) with H = Λ_t⁻¹ diag(π) Ǩ_{t−1}, and (2C). This is EF1's (1C/slot)–(2C/slot) with the lived Y replaced by the TD target y, and the pooled delayed keys replaced by k_{t−1}.
- **Bounds.** Per entry, M_t = (Λ̄M̄ + Σ_r π^r ǩ^r y^r)/Λ_t is an information-weighted mean of M̄ and the targets. M̄ is a convex mix of W₀ and M_{t−1} (EE1-C's forgetting). y is a convex mix of f and of M̄'s entries in the same row. So **the averager's hull holds in C too**: every entry stays in [min(W₀, f), max(W₀, f)] over any sequence, at any discount, keep level, gap or seat order. The one-step Jacobian ∂M_t/∂M̄_t is entrywise non-negative with row sums ≤ 1, so backpropagation through the map cannot blow up (T16, T20). Λ ≥ Λ̄ ≥ min(Λ₀, Λ_{t−1}).
- **Evidence clock for TD (`td_clock`).** π^r = m^r φ^TD ς^r ⊘ ω, with **φ^TD = 1 − γ** (`fresh`, the first arm).
  - A TD target carries a share 1 − γ ≈ Δt/τ_h of fresh data. The rest is the map's own forecast, which is not new evidence.
  - With φ^TD, Λ counts lived discount-lengths of evidence: about one observation per τ_h lived. That is EE1's φ_h logic (one observation per bin width lived) carried to discounts.
  - Without it (`td_clock = step`, the arm), a slow row would gain certainty about 1/(1 − γ) ≈ 4,000 times faster per lived second than its fresh data warrants. Its gain would collapse within seconds, and its outlook would freeze.
- **Label (CCEF1 EF1-m2, join 4).** Successive TD pseudo-observations share their bootstrap, so they are correlated. Λ is therefore **a power-likelihood (tempered) count of confirmations of an outlook, not a posterior precision**. φ^TD tempers it at the rate of fresh data. The remaining overcount is measured by the logged mean ε̃² − 1 (§5.1). "Certainty" in EG3-C means "how often this outlook has been confirmed per lived discount-length".
- **Ceiling.** With r_min > 0, Λ ≤ Λ₀ + 2n(1 − γ_min)/(ω_min(1 − e^{−r_min Δt})) (two seats, keep at n). At r_min = 0 there is no ceiling; that is the operator's permanence floor (§8.4).
- **What is deliberately not done: the full KTD write.** KTD writes along h = k_{t−1} − γk_t, so it also writes the present key's slot, with sign −γ. That is the exact Kalman TD and the source of the innovation variance in §5.1. But its signed address breaks the averager hull, and with it the bounded backpropagation. In the slot form it would reintroduce EF6's R3 instability (eigenvalue up to 1.39). EG3-C uses KTD's innovation variance for surprise only. `ktd = diff` is named and not offered.
- **Why C is the main arm.**
  - It is EF1's consensus setting with one flag, and its nesting arm N1-C is EF1-C/slot itself (`target = lived`), so the decisive comparison isolates bootstrapping at equal certainty.
  - Its gain falls as an outlook is confirmed, so a well-confirmed long-row outlook is not rewritten by one aliased successor. That addresses EF6's R1 where the averager cannot.
  - It is the per-association KTD-SR named by EF6, CCEF1 and CCEF3.

### 5.6 EG3-A: changeability as the TD gain and spread (CCEF1 join 5; slot row)

- **The lines.** Line (1) with H = 𝒩_r[ê ⊙ ς κ(e^{Ā+u}Δtπ)], and (2A). This is EF5's line (2) on the TD error, with the repairs EG4 carries:
  - **κ²-weighted** steps (CCEF1 EF5-S1: the HGF's level-3 step at the steady state is ∝ κ²(Z² − 1));
  - **signed μ** as the first arm, with μ ≥ 0 (`mod_sign = hgf`) as the second (CCEF3 EF5-S1);
  - u's per-slot bias initialised at log(K/support), the expected log inverse touch rate, so that each association's own observation interval enters the gain (CCEF1 EF5-S2);
  - `forget = free` decisive at the gate.
- **Inputs and spread.** Z^r = (y^r − M̄_j) √((1 − κ_j)π_j) per entry, with π = m ⊘ ((1 − γ²)ω), so E[Z²] = 1 at the right changeability (§5.1). The spread is EF5's OU drift over τ_h plus the posterior term κ/π.
- **Eligibility** is m ê_{t−1}: one step, since the TD write happens at the next frame. EF5 needed the ring as an exact trace up to 60 s; here none is needed.
- **What it adds.** Changeability sets how fast an outlook is revised, which EF6 §13 asked for. "How changeable is what follows this context, at each timescale" becomes state.
- **Status:** gate arm, with a full run by trigger (§6.3).
- **G5 entry (§8.2).** In A, size and persistence are coupled in a learned direction (signed μ). At a cap ℓ, (ςZ)² ≤ ℓ² limits that coupling, so a singular moment's content lasts differently at a dilute level than at "off". This is stated beside the switch.

### 5.7 `nstep = ring`: lived where the ring reaches, bootstrapped beyond (EF6 R1(b); CCEF1 EG5 slot)

- **The target.** For the moment n = 640 frames back (64 s), written at t:
  y^{(n)} = Σ_{i=0}^{n−1} (∏_{l<i} γ_{t−n+1+l})(1 − γ_{t−n+1+i}) f_{t−n+1+i} + (∏_{l<n} γ_{t−n+1+l}) M̄_t k_t.
  - That is the truncated λ-return at λ = 1 inside the ring, exact in elapsed time.
  - For τ_h ≪ 64 s it is lived (Monte-Carlo). For τ_h ≫ 64 s it bootstraps beyond the ring.
- **Its error and variance.** δ^{(n)} = y^{(n)} − M̄k_{t−n}, with predicted variance (1 − Γ_n²)V̄k_{t−n} in V, where Γ_n = ∏γ, and analogously in C and A.
- **Code.** EF1's ring stores the key logits. The discounted lived sums are a reverse linear recurrence over the chunk plus a 640-frame lookahead buffer (CPU-side features). It is computed **inside** autograd, so the discounts τ_h get gradient through it.
- **Cost of the arm:**
  - the far-key filing gradient of CCEF2 F3 returns (writes 64 s late cross chunk boundaries), so EF1's `key_regrad = head` comes with it;
  - writing at once is lost;
  - in exchange, the aliasing bias goes wherever the ring reaches.
- **Rule.** It replaces `td` only if it wins under rule 1 at every level (§6.5). On a tie, the ring-free form is kept and the tie reported.

---

## 6. Recipe, gate, budget, decision rules, band, carry, logs, tests

### 6.1 Recipe

- **Optimiser.** AdamW with lr ∈ {10⁻³, 3·10⁻⁴} from the gate, cosine to 10 %, 1,000 warm-up steps. Weight decay 0.01 on the MLP, heads, P_m, Π, L, A and B (not on W₀, the second-state prior, τ or static biases). Gradient clip 1.0.
- **Precision.** bf16 matrix products. M, Z, γ, rates, `err_var` and reciprocals in fp32.
- **Curriculum.** Single interactions for the first 15 % of steps, then chained sessions. τ_h are learned from the start. Keep codes are drawn only after the 15 % (v5).
- **Compile (CCEF2 EF6 minor 4).** `torch.compile` of `eg3_step` once, with static shapes and every per-stream row as a tensor (no Python branch on u). CUDA graphs per checkpoint segment of 25 steps, not per chunk, so gaps and resets inside a chunk do not recompile. Recompiles are counted and logged, with eager fallback beyond a stated count. Every arm runs the same sequential step. No hand-written backward is needed (no solve).
- **The K4 phase (F4, F5).** Strict readings are drawn only for streams born in the last 20 % of steps, at equal shares over D172, (i), (ii-a), (ii-b) and (iii), with (iii)'s two labelled forms at ½ each inside it. c_w is computed for every stream in the phase and selected per stream with `where`.

### 6.2 Gate (one-epoch subsample, 1 seed; ≈ 20 runs at 0.11–0.19 h, ×1.3 for A and `nstep`)

- **Runs:** EG3-C and EG3-V at 2 learning rates each (4); N1-C (EF1-C/slot, `target = lived`, `rows = bins`) and N1-V (GDN-γ slot); N2-C (`discounts = fixed`); N3-C (`cert_line = off`: Λ ≡ Λ₀) and N3-V (`spread = off`); N4 (`bootstrap = zero`, on C); `nstep = ring` (C); EG3-A; A(τ) as a softmax mixture; `var_read = diag`; `td_clock = step`; `write_form = delta` (V); `target_detach = on`; `write_after_gap = on`; `target_net = ema`; the K4 gate (EG3-C with the phase at strict shares).
- **Stable and competitive:** no NaN; the hull check (code); dev L_pred at 0.5–3 s within the GRU's seed spread.
- **Alive (CCEF1 EF6-m3 made gate conditions):**
  - more than 8 slots in use; median key support ≤ 3; key entropy not falling over the last 20 % of the gate;
  - discounts spread, with max τ/min τ > 100 and none of the 7 within 10 % of another;
  - coverage of the 68 % interval 55–80 % per row group and per horizon (B(τ));
  - the bootstrap-bias log on τ_h ≤ 6.4 s within the dev L_pred's 1-SD error;
  - calibration: mean z² per row group within [0.5, 2] at "off" for V and A, and logged for C;
  - in A: median |μ| > 10⁻³ and A − A₀ spread above 0, or A is reported as VOL-off.

### 6.3 Full runs and budget (one 24-GB GPU; 1 epoch; estimates, not measured)

| Phase | What | GPU-hours |
|---|---|---|
| 0 | unit tests T1–T30 (code, not experiments) | 0.2–0.3 |
| 1 | gate (§6.2) | 2.3–4.0 |
| 2 | full, 1 seed: **EG3-C** (band) 2.0–3.5; **EG3-V** (band) 1.9–3.3; N1-C (band) 2.1–3.6; N1-V (band) 1.5–2.5; N2-C 1.9–3.4; N3-C 1.6–2.9; N3-V 1.5–2.8; N4 1.3–2.3 | 13.8–24.3 |
| 3 | K4 phase inside the runs, (iii)'s two forms, c_w by `where` (CCEF2 EF6 minor 3) | 1.0–2.0 |
| 4 | seeds (2 more): EG3-C, EG3-V and the better N1 | 12.0–20.8 |
| 5 | paired long runs at L = 1,200 (half-epoch, as EF6): EG3-C and N1-C | 2.2–3.8 |
| 6 | evaluation: every singular-evening level and keep code; each K4 reading; the 60–120-s band; the carry metric (one reset re-pass per gap); EE1's bin windows through A(τ), B(τ) | 1.5–2.5 |
| **Total** | | **≈ 33–58, central ≈ 44 (about 2 days)** |
| Lean | seeds for EG3-C and N1-C only; N3-V at the gate only | **≈ 28–48, central ≈ 37** |
| Triggers (shared reserve) | `nstep = ring` full (2.3–4.2) if it beats EG3-C at the gate by more than the GRU's seed spread; EG3-A full (2.0–3.6) if alive and ahead of EG3-V at the gate | +0–7.8 |

- **Against EF6's 19–34 (central 25):** +≈ 19 central. The causes are the main arm and the averager both at full length with seeds, the band in both pairs (N1 must be trained on the fifth horizon too, so it cannot share EF1's C/slot run), and the K4 phase that EF6 did not book.
- **Shared with EG1:** phase 0's imported tests, and the GRU and general baselines (the harness's, not booked here).

### 6.4 The 60–120-s band and the carry-across-gaps metric (CCEF2 S1, F8)

- **The band.**
  - A fifth horizon τ ∈ U[60, 120] s is drawn on frames whose interaction has at least 120 s left. That is about 45 % of frames at the mean duration, and it oversamples openings and middles (F8).
  - The lookahead buffer grows to 1,200 frames, CPU-side.
  - **Trained only in EG3's pairs** (EG3-C with N1-C, EG3-V with N1-V), at ≈ +3 % per run.
  - **Scored for every entrant on the same frames, outside the primary metric and outside every cross-family rule.**
  - **Fairness, stated:** N1's state reaches only 60 s, so the band reaches N1 through its decoder and context alone, and EG3 through A(τ) too. That is exactly the question: whether bootstrapped reach beats a late-write map plus a decoder trained on the same targets.
- **The carry-across-gaps metric** (every entrant with a carried state, baselines included):
  - **Carry_g(τ) = L_pred(state reset to birth at the gap) − L_pred(state carried)**, on the first 120 s of each interaction k ≥ 2.
  - It is reported per gap decade ({10 s–1 min, 1–10 min, 10 min–1 h, 1 h–1 day}), at τ = 30 s (the primary band's longest) and in the 60–120-s band.
  - The reset arm re-runs the same stream from the gap with (M, Z) = (W₀, Z₀), keys 0, and the GRU's hidden state reset for the GRU. It costs one evaluation pass per gap.
  - Positive means the state carried something that predicts these two people after that gap.
- **Use.** Claims about EG3's long rows (beyond 60 s, or across gaps) are made only under rule 4 (§6.5). Otherwise they are reported as untested or not shown.

### 6.5 Decision rules (fixed before training; harness v5/v6)

1. **EG3-C counts only if it beats N1-C** on L_pred at 2–30 s on interactions k ≥ 2, by more than both twice the seed SD and the bootstrap half-width (interactions resampled). It is **scored at every singular-evening level side by side** (off, learned, 8, 4, 2) **and at each keep code**, on unclipped targets. A sign flip at any level makes the result "level-dependent", with the levels named. No winning setting is picked at one level. **EG3-V** likewise against N1-V.
2. **C against V at equal state:** C replaces V as the main form only if rule 1's margin holds at every level. Otherwise both stay, labelled.
3. **Within the main arm:**
   - learned discounts are kept only if they beat N2-C;
   - the second state is kept only if it beats N3 on L_pred, or on coverage per row group at equal L_pred;
   - bootstrapping must beat N4;
   - B(τ) replaces `var_read = diag` if its coverage per horizon is nearer nominal at equal L_pred;
   - `td_clock = fresh` against `step` under rule 1;
   - `nstep = ring` replaces `td` only under rule 1 at every level.
4. **Reach (the distinctive claim):** within each pair trained identically, EG3 beats N1 in the 60–120-s band, or in Carry at its longest horizon, by rule 1's margin at every level. Otherwise reach is reported as not shown.
5. **Across families and against baselines:** the representable slice (`k4_write` = 1, `self_write` = 1, keep unset, D172), with every level beside it. Strict K4 readings and keep codes are compared within family only.
6. **Logs decide nothing** (§6.7).

### 6.6 Unit tests (code tests, not experiments; nothing trains until all pass)

EF6's T1–T16 are kept, restated for the three settings where marked:
- T1 hull: V and C slot forms, and A after 𝒩;
- T2: V ≥ 0;
- T3: a constant key gives an EMA;
- T4: the SR fixed point;
- T5: the variance fixed point;
- T6: the continuous-time γ;
- T7: N1-V by import;
- T8: N4;
- T9: a gap is one step;
- T10: NaN guards at every level;
- T11: checkpointed equals plain;
- T12: seat swap;
- T13: K4 compliance, replaced by T26;
- T14: override and seat renormalisation after ς and keep (CCEF1 EF6-m1's stated reason);
- T15: discounts ordered and bounded;
- T16: Jacobian ≥ 0 with row sums ≤ 1, in V and C.

| # | Test | Pins |
|---|---|---|
| T17 | `err_var` per setting against the closed forms of §5.1 (fp64): (1 − γ²)V* on i.i.d. features at the exact mean (V); the brute-force Var(δ) under N(M̄, diag Σ̄) plus (1 − γ²)ω (C); s = (1/π)/(1 − κ) (A) | calibration (CCEF1 EF6-S1) |
| T18 | V6: at "off", every per-moment weight has zero derivative with respect to f_t and the bootstrap read; at other levels only ς | G1 (CCEF3 S1) |
| T19 | B(τ) ≥ 0; at initialisation BŜ = AᵀCA under the i.i.d. kernel model at the grid τ; `var_read = diag` reproduces EF6's (LA)²Vk | m2 (CCEF1) |
| T20 | C: hull with the TD target at every keep level and with hold; Λ ≥ Λ̄; the ceiling at r_min > 0 | §5.5 |
| T21 | N1-C (`target = lived`, `rows = bins`, `second = cert`, slot) equals EF1-C/slot step for step, by import | main nesting |
| T22 | A: `vol_line = off` gives A ≡ A₀; δ₂ = κ(Z² − 1) and w₂ = κ at the Riccati fixed point (EG4's test, imported) | join 5 |
| T23 | the `seek.forecast` guard: (a) the consumers of M, Z and their reads equal the stated list; (b) a probe loss outside the harness's terms gives exactly zero gradient into keys, discounts, W₀ and the state; (c) import lint; (d) `TDCore` exposes no method that takes an external key, query or act code | §5.4 (CCEF3 §7.5) |
| T24 | v5's keep: level codes map to the {99th, 99.9th, 99.99th} running percentiles per row group (high = rarer); a moment beyond the level writes its **unclipped** target at the keep gain whatever ℓ is, and the rest are capped at ℓ; `keep.decay = exempt` leaves held entries invariant to Δt over a gap; `keep_vs_floor` both values | G3, G4 |
| T25 | `keep_second`: V `once` writes V at the ordinary gain on kept entries and `n-fold` at the keep gain; A `unchanged` gives dA = 0 on kept entries and `lower` gives −log n | CCEF3 m2; EF5's ruling |
| T26 | K4 row compliance per reading, on streams born in the phase: (i) every per-moment weight invariant to his covered inputs, retention from c, the lasting state invariant to his covered targets; "(i), rates masked" also retention; (ii) both keys from c_w and the lasting state invariant to his covered inputs; (iii) both labelled forms; under D172, c_w ≡ c bitwise | CCEF3 m5; F4, F5 |
| T27 | band and carry hooks: the fifth horizon is drawn only on frames with a 120-s future; the reset re-pass equals a fresh stream from the gap on | §6.4 |
| T28 | `nstep`: the reverse recurrence equals the direct discounted sum (fp64); n = 1 gives TD(0); with Γ_n = 0 it gives the lived (Monte-Carlo) target | §5.7 |
| T29 | the compiled step equals the eager step bit for bit on a 25-step segment with a gap, a reset and every row draw | CCEF2 minor 4 |
| T30 | `td_clock`: π carries 1 − γ; with a one-hot constant key and `fresh`, Λ − Λ₀ grows by 1/ω per lived τ_h (to fp64 tolerance at small Δt/τ_h) | §5.5 |

### 6.7 Mechanism-alive logs (every 1,000 steps; per run and level)

- τ_h per row group against initialisation; the share of each discount in A(τ) and B(τ) per horizon.
- Mean z² per row group (calibration); in C, mean ε̃² − 1 (the count's tempering).
- The present part against the outlook shift in δ, per row group; the outlook-shift share against |i1| (§5.3).
- The gain against the previous frame's |z| (§5.3).
- V's 99.9th percentile per row group per level (CCEF2 EF6 minor 1). It is bounded by the hull of f, so nothing diverges, but one 50-SD unflagged frame at "off" puts ≈ 2,500 into one slot's V.
- Key entropy, support, dead slots; the hull check; ‖M − W₀‖ against stream length.
- The keep share and the dilute share per level and code; the held share and the share held without a keep trigger.
- The bootstrap-bias log on short discounts; in A, μ's sign distribution and A − A₀.
- In the delta arm, the largest step eigenvalue.

---

## 7. Comparison with existing operations

| Operation | What it shares | What EG3 adds or does differently |
|---|---|---|
| **Softmax attention** | a content-selected read; values can be futures | A fixed-size state that holds, per slot, an expectation of the discounted future at seven learned timescales, revised by its own later expectations. Attention keeps items and holds no expectation about an item's future, and nothing beyond its window |
| **S4, Mamba, LRU, diagonal SSMs** | exponential kernels e^{−Δt/τ}, exact in elapsed time; learned timescales | An SSM with timescale τ holds the discounted **past** of its input. EG3 holds the discounted **future**, conditioned on content-addressed context, learned by bootstrapping: the mirror image, which an SSM cannot compute causally without waiting. Mamba's selective Δ is the analogue of `discount_ctx` |
| **Linear attention, DeltaNet, Gated DeltaNet, fast weights, TTT, Longhorn** | a key–value fast weight written against its own recall | Their write target is an input value. **Here the target contains the memory's own read at the next key**, so the memory solves a fixed-point (Bellman) equation online. In C, the write is Longhorn's proximal step in a carried certainty metric with a bootstrapped target. With `bootstrap = zero` and the delta form, EG3-V is GDN with delayed per-row keys |
| **LSTM, GRU** | gates that read the state | O(C) numbers and no binding; here P × K bindings of context to discounted futures with a per-association second state, each written in one step |
| **NTM, DNC, memory networks** | content addressing over slots | DNC's temporal link matrix gives "what was written after slot j" one step at a time. EG3 gives the discounted sum over all later steps, without an N × N link matrix or walking links |
| **TD(λ), SR, successor features** (Sutton 1988; Dayan 1993; Barreto et al. 2017) | the Bellman equation of successor features; features as cumulants | There the map is a slow parametric function. **Here it is a fast weight per pair, written in the forward pass, whose TD learner (keys, discounts, gains, certainty, population prior) is trained end to end by an unbiased likelihood.** Two people, seat-ordered, in her body's coordinates. No reward and no value (§5.4) |
| **Kalman TD, KTD-SR** (Geist and Pietquin 2010; Geerts et al. 2019) | uncertainty over the SR; the innovation variance hᵀΣh with h = φ_t − γφ_{t+1} | EG3-C keeps KTD's innovation variance for surprise, but writes only the previous key's slots (an averager), so it is bounded with bounded backpropagation. Its certainty is a tempered count with a TD evidence clock, labelled (§5.5). The keys and discounts that KTD takes as given are learned |
| **HGF, volatile Kalman filter** (Mathys et al. 2011; Piray and Daw 2020) | volatility as a learned state that sets the learning rate | EG3-A applies the κ²-weighted, signed step to the TD error of a keyed, trained fast weight: how changeable each context's outlook is, per timescale |
| **Horde, nexting, TD networks** (Sutton et al. 2011; Modayil, White and Sutton 2014) | many online TD predictions of sensor channels at several timescales | The nearest prior operation. EG3 does it on learned sparse keys, with learned discounts, as a per-pair fast weight over a population prior, with a calibrated surprise, a second state, two seats, and an encoder trained to make bootstrapping valid |
| **γ-models** (Janner et al. 2020) | the bootstrapped mixture target; continuous horizons | Generative and slow, trained offline with a delayed target. Here the first two moments are fast weights (`spread = occupancy` remains EF6's arm) |
| **Multi-timescale discounting** (Fedus et al. 2019; Kurth-Nelson and Redish 2009; Tano et al. 2020) | a bank of exponential discounts whose weighted sum gives other horizons | A(τ) for the mean and the non-negative B(τ) for the variance are learned per horizon. The per-row-group TD error is a native multi-timescale surprise in c |

**Against EE1, EF1 and EF6:** the futures are 7 learned discounts initialised to about 7 min and bounded at a day, with no ring. A moment's far future is written at the next frame. A revision in context B reaches a context A that leads to B at the next A → B move, which EE1 and EF1 cannot do without replay. Its surprise is calibrated at every timescale, which EF6's is not.

**What EG3 cannot do:** exact box windows; Monte-Carlo unbiasedness under aliasing (`nstep` narrows it); exact recall of one moment; overlay of two versions of one association.

---

## 8. Configurations the operator chooses (nothing decided)

"Trained" means sampled per stream in training and given in u, so one set of weights serves every value. Equal shares apply wherever a row's levels are all trained settings with no default (v5).

### 8.1 Rows

| Row | What it sets in EG3 | Training |
|---|---|---|
| `self_write` s^∘ | the write factor on rows holding her features, in m (all settings) | {0, ½, 1}, p (0.25, 0.25, 0.5); the ½ value is an interpolation (v5) |
| `k4_write[group]` s^• | whether his features write his rows. At 0 his rows keep their retained content and **nothing bootstraps into them** (bootstrapping is row-local); they still condition c (K4b) | as `self_write`, per group |
| K4 readings, `k4_scope` | table §8.5 | the K4 phase, streams born in it |
| K4's word clause | **both readings on record (w-L, w-V) are met at `k4_write[words]` = 1**, because this operation credits no act (§5.4 makes that structural). `k4_write[words] = 0`, `k4_words_input = off` and `w_other_words = 0` are the **broader third reading, labelled broader** | the K4 phase |
| ϑ_N (`need_acts_stored`) | `lived`'s source for f^∘ on her rows. **No effect: there is no generator of her own acts**; on Seamless, realised = need-free | n/a |
| `need_query` | need enters q only: never a key, a write, a target, a discount or a weight | zero, frozen |
| `innovation_bound` (dilute side) | `off`: ς ≡ 1, every per-moment weight decided before the moment (§5.3). `learned`: the Student-t weight on calibrated z. Dilute at ℓ ∈ {8, 4, 2}: the Huber cap ℓ·rsqrt(max(z², ℓ²)) on calibrated z, the data clip ±2ℓ on f, ω_min = ℓ⁻² on the return scale. **The operator's value replaces the learned one** | off, learned, 8, 4, 2 at 0.2 each (v5) |
| `keep_singular` (keep side) | §8.3 | v5's keep code |
| `keep_statistic` (a coordinate of the criterion) | **common:** the harness's decoder statistic z̄², identical for every entrant. **own, whole:** the whole TD error (present part and outlook shift). **own, present:** its present part only. Each own form is calibrated by §5.1. **Label:** "whole" makes singularity partly a property of a change of context, an ordinary-looking frame after which the outlook changed (CCEF3 m4) | common ½; own ½ (whole and present ¼ each) |
| `keep_second` (a sub-row of the keep side) | **V:** `once` (V written at the ordinary gain on kept moments) or `n-fold` (at the keep gain, so the kept moment raises the spread it and later moments are judged against: CCEF3 m2). **A:** `lower` (A drops by log n on the kept entries) or `unchanged` (dA = 0 on them; CCEF3's wording for EF5). **C:** not applicable; the keep is the n-fold count itself | ½ / ½; none chosen |
| `keep.decay` | `exempt`: held entries (ℍ) neither fade nor take writes. `ages`: kept content fades at the learned retention | ½ / ½ (v5) |
| `keep_vs_drain` | whether `partner_drain` reaches held entries | live only |
| **`permanence_floor`** (one row under one name; CCEF3 m4) | how permanent anything can become. V and C: r_min on ρ (in C, the certainty ceiling). A: A_min (EF5's `volatility_bounds`). "none" is a value | {none, 1/h, 1/10 min}, equal shares; slice value none |
| **`keep_vs_floor`** | whether a held entry escapes the floor (ρ = 1) or still decays at r_min (A_min) | ½ / ½; **no default** |
| `absence_clock` (`own.time`) | which Δt the retention (and Ā's relaxation) sees on gap steps: raw, warped or stopped. γ is not reached, because no TD write crosses a gap. Nothing computes during a gap in any setting | the harness's; zero gaps train "stopped" |
| `partner_drain` (`mourn.drains`), `partner_maps` | an extra decay toward (W₀, Z₀) on gap steps of the object `partner_maps` names. **One map:** the lived part of the other-person rows, which also holds what his seat wrote there about her (said, not hidden). Bootstrapping is row-local, so a drain never travels into her rows through later targets. **Per partner:** one (M, Z) per partner over shared priors, **his alone**. Scope in C: whether Λ there is drained too ("yes" is the record's neutral scope, CCI3; "no" is narrower). In A: `drain_changeability` {no, yes}, labelled the same way | **not drawn** (drawing it while the same partner returns would teach the weights to undo it) |
| `map_rebuild` | whether (M, Z) is rewritten under new weights by replaying the stored live feature stream; a TD map needs only the feature stream and one key per step | n/a |
| `seek.forecast` / L27 | **handle row: "R1-effect in EG3: w · M at her counterfactual key; sits at `seek.forecast` / L27; not proposed, not wired."** The guard of §5.4 keeps "off" structural. It does not decide the switch | — |
| Switches with no place in EG3 | `hostile.binds`, `bond.any`, `detach`, `letgo.*`, `protest.valued`, L25, `ache.ages`, `omission.stings`, `attn.feeds`, `disclose.valued`, K4b beyond conditioning, K9/Q36, `send_snippets`, habit exponents, guests' templates, `cause_birth`, the prior pull on means | listed so that nobody assumes they are wired |

**The u layout.** v5's 28 slots (EG6 owns them), with the store codes at 0, plus 4 of EG3's: the own-statistic scope bit (whole or present), `keep_second`, `keep_vs_floor`, and the (iii) form bit. That gives u ∈ ℝ³². The budget code maps to (n, n_k) = (10, 1), (30, 4), (100, 16).

### 8.2 G5: what "off" leaves to the operation (size against persistence)

| Setting | What a larger moment does to its own persistence at "off" |
|---|---|
| **C** | Neutral at the write: it counts as one confirmation (π does not depend on size), and its surprise is stored nowhere (no ē feed). Its content is then revised like any other at that certainty |
| **V** | Neutral for M's lifetime (ρ does not depend on size). It widens V in its slot by about δ², so later moments there are judged against a wider spread and are less often singular |
| **A** | It changes its association's changeability by μκ²[Z² − 1] in a **learned direction** (signed μ), which through the OU step changes that content's lifetime. At a cap ℓ the change is limited by ℓ², so a singular moment's content can last differently at a dilute level than at "off" |
| **All** | Its effect **travels backward**: on later visits, contexts that lead into its slot bootstrap from the changed row. A late write cannot do this |

None of these decides the switch: each is the operation's own law, chosen by the comparison. The operator sees them beside the switch.

### 8.3 The keep side in v5's codes, in the right order (G3, G4)

- **One keep code per stream (v5):** unset with p = ½; else a level code {low, mid, high} × a budget code {small, mid, large}; plus the criterion (§8.1), `keep.decay`, `keep_second` and `keep_vs_floor`.
- **Level:** the stream's running {99th, 99.9th, 99.99th} percentile of the chosen statistic, **per row group**. **High is rarer** (EF6's inverted map, low → 6 SD and high → 3 SD, is withdrawn).
- **Budget:** n ∈ {10, 30, 100} (the moment's weight) and n_k ∈ {1, 4, 16} (held entries per row under `exempt`).
- **The joint rule (v5, replacing "never with a dilute level"):**
  - a moment whose statistic crosses the level writes its **unclipped** target at the keep gain: in V and A the entry gain becomes 1 − (1 − H)^n, with seats renormalised; in C, ς = n;
  - every other moment takes the drawn dilute level;
  - every combination of keep with off, learned or dilute is defined.
- **Hold's criterion (CCEF3 EF1-S1, stated, not hidden).** Under `keep.decay = exempt`, ℍ holds entries by **accumulated deviation** |M − W₀| beyond the same level's running percentile per row group, top n_k per row (EF1's hold.py, repaired).
  - So under `exempt`, non-singular content that drifted far can be held, and a singular moment's entries are held only if its keep write pushes them past the level.
  - Holding exactly the entries a flagged moment wrote would need a stored provenance mask, a fourth assignment. It is not proposed.
- **Keep codes start after the 15 % curriculum.** The common statistic's flag is computed by the harness without gradient and enters as `inp.zbar_flag`. Its timing is leak-safe: z̄²_{t−1} uses f_t only to decide the write at t.

### 8.4 Erasing or overlaying (the owed row)

- **Erase side only.** Every revision is in place: a slot's outlook moves toward the new target, and nothing keeps the superseded content beside it.
  - In C, a well-confirmed outlook is erased slowly. In A, a changeable one is erased fast.
  - Bootstrapping widens what an in-place revision reaches: a revised outlook in one context later revises the outlooks of the contexts that lead into it.
- **Under `keep.decay = exempt`,** held entries keep old content and the contradicting moment writes the key's other slots. That is protection, not two versions of one association.
- **Overlay is not representable here.** Its route is EF4's causes with a TD target ("causes of discounted futures", §12), named and not taken. No lever is added. `permanence_floor` and `keep_singular` are the existing rows that reach this row.

### 8.5 K4 readings in a TD map

c_w is computed with his covered groups masked, for every stream in the phase, and selected per stream.

| Reading | What must not read his covered groups | Cost over D172 |
|---|---|---|
| D172 | nothing | — |
| **(i)** (no target, score or weight) | his covered rows: m = 0. **Per-moment weights** (gains, seat shares, ω; u and μ in A; ς's learned ν is static) come from c_{w,t−1}. **Keys and retention come from c** (indices and forgetting rates; CCEF3 m5 repairs EF6, where retention came from c_w) | +10–15 % of the step in the phase (one MLP pass, `where`) |
| (i), rates masked | as (i), and retention from c_w | **labelled variant** |
| **(ii-a)/(ii-b)** (any write) | as (i), and **both keys of a write**, ê_{t−1} and the bootstrap key k_t, from c_w: in a TD write the bootstrap key selects the target. No births, so (ii-a) = (ii-b) apart from (ii-a)'s masked read of his rows | as (i) |
| **(iii)**, two labelled forms, neither chosen (CCEF3 EF1-m2) | **"(iii), her targets kept"**: every write quantity from c_w, retention included. Her rows' targets (recorded data that his face moved) still enter, so it is **narrower than (iii)**. **"(iii), her targets excluded"**: as before, and her rows take no writes, so they keep their retained content. It is faithful on recorded data, at a large cost | as (i); the second form also loses her rows' learning |

The word clause is met at 1 (§8.1). A reading whose T26 fails is reported as not implemented, never as a reading.

**There is no new fixed text for Claude, and no operator switch is decided.**

---

## 9. Ablation predictions (Principle 5, written before training)

| Removed or changed | Predicted change |
|---|---|
| N1-C (`target = lived`, bins; EF1-C/slot) | at 2–30 s on k ≥ 2, about equal or slightly better for N1-C where keys alias; EG3-C better in a session's first two minutes and after a context's successor changed; N1-C worse in the 60–120-s band and in Carry beyond a minute |
| N1-V against EG3-V | the same pattern, with a larger aliasing cost for EG3-V (its gain does not fall with confirmation) |
| C against V | C better on later interactions where outlooks are stable; V better calibrated in contexts whose futures scatter (it holds aleatoric spread) |
| N2 (fixed discounts) | small differences at 0.5–5 s; the learned τ drift toward the horizons the loss and the band use; band and Carry worse |
| N3-C (`cert_line = off`) | a TD-GDN-κ: on later interactions, confirmed outlooks are rewritten by single aliased successors; 2–30-s L_pred worse on k ≥ 4 |
| N3-V (`spread = off`) | coverage of the state read collapses to the population spread; NLL rises where futures scatter |
| N4 (`bootstrap = zero`) | 2–30-s L_pred near a next-frame map; Carry at long horizons lost |
| EF6's uncalibrated z (`err_var = return`) at test | the dilute levels 8 and 4 and keep never act on rows with τ_h ≥ 6 s; level columns there identical |
| `var_read = diag` | coverage above nominal at τ ≥ 2 s; NLL worse at equal mean |
| gain heads from c_t (EF6's route) | at "off", the gain falls with |i1| on every row (logged); level columns "off" and "learned" closer |
| `td_clock = step` | slow-row certainty saturates within seconds; long-row outlooks freeze; band and Carry worse |
| `nstep = ring` | lower bootstrap bias on τ_h ≤ 26 s; equal or better 2–30-s L_pred where keys alias; equal beyond 60 s |
| EG3-A against EG3-V | better after sustained shifts in a context's outlook on later interactions; worse in a session's first minutes |
| `keep_second = n-fold` against `once` (V) | with n-fold, fewer later moments in the same context cross the keep level |
| `keep_statistic` whole against present | with whole, kept moments include ordinary-looking frames after which the outlook changed |
| operator rows not given to c | with s^• = 0, ℓ = 2 or a keep level forced at test, L_pred rises more than when they are inputs |
| H1 path removed | EG3's advantage over the GRU shrinks; A(τ) and B(τ) drift from their kernel starts |

---

## 10. Ingredients (cited to the X-files) and what was left out

| Ingredient | X-file (reports) | Where |
|---|---|---|
| Multi-horizon prediction of both people, bootstrapped | X1 T1 (R22–R24) | lines (1), (3) |
| Occupancy forecast at several horizons (SR) | X1 R5 (R25) | M |
| A log-spaced bank of timescales | X1 S5 (R22–R26); X2 I4 (R41, R42, R46) | τ_h, learned and ordered |
| Values filled in by what followed | X1 S8 (R22–R31) | N1, `nstep` |
| Matrix fast-weight state | X3 A3 (R79, R80, R95); X1 U1 | M, Z |
| Write by innovation | X3 B1 (R123–R125) | δ; each slot's own error |
| **Evidence-counted conjugate write per association** | **X3 B2** (R77, R78, R85) | (2C) |
| Memory carrying its own uncertainty | X1 U10 (R23–R30) | Λ, V, A |
| Learned forgetting hazards per slot; drift volatility | X3 B5 (R77–R81) | ρ; A |
| Low-dimensional modulation of learning rates | X1 R4 (R22, R25, R27) | μ, u (A) |
| Elapsed-time step; a gap is one step | X3 B7 (R79, R80, R122–R124) | γ = e^{−Δt/τ}; ρ |
| Presence as missing data | X3 B8 (R77, R120, R121) | m; no write across gaps |
| Bounded-influence weight on the innovation | X3 B11 (R88, R89) | ς on calibrated z |
| Births at zero weight | X3 B13 (R119), kin | reset to priors |
| One law for both people | X3 A8 (R92, R94); X2 I2; X1 S2 | one map, seat order |
| Population prior plus per-pair fast part | X2 I5 (R53, R54); X3 D4 (R57) | W₀, Z₀; `partner_maps` |
| Stored records re-encoded under current weights | X3 A7 (R111, R112) | `map_rebuild` |
| Act residual as input | X2 I28 (R35, R36) | the present part in x |
| Need keys a read, never shifts a mean | X3 D6; X2 I23 | G_need in q only |
| Multi-horizon likelihood; contrast; predictive sufficiency | X3 D1–D3; X2 I31, I32 | the harness loss |
| Affect as reads of the operation | X3 C4 (R89, R112) | §11, evaluation only |

**From outside the X-files.** As EF6 read them in the original: Sutton 1988, Dayan 1993, Barreto et al. 2017, Janner et al. 2020, Fedus et al. 2019, Geerts et al. 2019 (abstract and set-up). Not re-read for this file, cited from memory: Geist and Pietquin 2010 (KTD's observation model with the regressor φ(s) − γφ(s′)); Sobel 1982 and Sherstan et al. 2018 (the variance Bellman equation); Gordon 1995 (averagers); Mathys et al. 2011 and Piray and Daw 2020 (the volatility step, as CCEF1 quotes it); Modayil, White and Sutton 2014 (nexting); Tano, Dayan and Pouget 2020; Kurth-Nelson and Redish 2009.

**Left out, deliberately:**
- a value, a reward, a weight vector over M, and any act scoring (Principle 6; §5.4);
- the full KTD write along k_{t−1} − γk_t (signed addresses break the hull; §5.5);
- V and Λ together (four assignments; refused by CCEF1);
- TD(λ) traces in the default (a fourth stored quantity; EF6's gate arm);
- a delayed target network in the default (the `ema` arm doubles the state);
- a store and replay (the SR-Dyna join, §12);
- state-dependent discounts in the default (`discount_ctx`, gate-only);
- a provenance mask for hold (a fourth assignment).

---

## 11. What of the state could reach Claude (named; nothing decided)

- **M_t q^∘_t:** her expected future of both people at seven learned timescales, in her body's coordinates.
- **Ŝ(k^∘_t):** in C, how confirmed that outlook is; in V, how variable; in A, how changeable.
- **The outlook shift** γ(M̄k_t − M̄k_{t−1}): how much the present moment changed her expectation of the next seconds and minutes, apart from the present surprise. Its calibrated size is now comparable across timescales.
- **k^∘_t:** which slots are active, and their entropy. **The living share** ‖(M_t − W₀)k^∘_t‖.

They drive nothing inside the operation, and §5.4's guard keeps it so. Whether any is offered to the coupling, and how, is the operator's (`send_snippets`, K9, Q36; K4 untouched). **No numbers or words are proposed for Claude's prompt.**

---

## 12. Joins and special cases (each at most three equations)

- **EG3 ⊂ EF1's code base** as `target = td`, `rows = discounts`, `second ∈ {cert, spread, vol}`. These are settings, not one operation.
- **Nestings:**
  - with `target = lived` and `rows = bins`, EG3-C is EF1-C/slot (T21) and EG3-V is EE1-S/slot at τ = 0 (T7);
  - with `vol_line = off`, EG3-A is a TD slot write with gain κ(e^{A₀+u}Δtπ) (T22);
  - with `bootstrap = zero`, every setting becomes a next-frame map (N4).
- **SR-Dyna with EF1's store (CCEF1 EG5 slot; named, not taken).** Replayed records j write the TD target y_j = (1 − γ)f_{j+1} + γM̄k_{j+1}, with k_{j+1} from record j + 1's stored logits. In C they enter as further writers in (2C/slot), whose additive form needs no J × J solve. Still three lines. Replay during an absence then propagates outlook revisions without re-living them, and it puts the store's `gap_replay` budget against how far revisions travel. It needs EG1's store and its T27 first: second wave.
- **EF4 with a TD target ("causes of discounted futures"; CCEF3 §9).** EF4's line (2) with y. This is the overlay route this file lacks. Named for the next deepening, not taken.
- **Refused (more than three assignments):** V with Λ; A with Λ; traces with any second state; a delayed target copy inside equal state; EF4 with A.

---

## 13. Every EF critic objection against EF6, and its repair

| # | Critic | Objection | Repair | Where |
|---|---|---|---|---|
| 1 | CCEF1 EF6-S1 | z normalised by the return variance V; the TD error's variance is (1 − γ²)V, so z² is up to ~2,000× too small on slow rows; dilute and keep never bind; "learned" sits at its maximum | `err_var` per setting with (1 − γ²) on the aleatoric part (V: CCEF1's form; C: the KTD innovation variance; A: EF5's s with π = m/((1 − γ²)ω)); dilute floor on the return scale | §5.1; where-list; T17; gate calibration condition |
| 2 | CCEF1 EF6-m1 | "Σ_r β^r ≤ 1, so Σ_r aê ≤ 1" has the wrong reason (ς reaches 1 + 1/ν) | the bound is stated as coming from renormalisation after ς and keep | §3 notes; T14 |
| 3 | CCEF1 EF6-m2 | the variance read errs high (negative cross terms); the decoder cannot subtract | σ²_lin = (L ⊙ L) B(τ) Ŝ(k), B ≥ 0 learned, initialised at A²s(τ) from the i.i.d. kernel model (s = 0.06–0.19); weight decay on A kept; `var_read = diag` arm; coverage and PIT per horizon at the gate | line (3); §5.2; T19 |
| 4 | CCEF1 EF6-m3 | representation collapse under bootstrapping (low key entropy on long rows) | key entropy, support and dead slots as gate conditions; the band and Carry give long rows real gradient | §6.2; §6.4 |
| 5 | CCEF1 join 4 | EF6-C's bootstrapped observation noise should carry γ²V̄k_t; its certainty counts correlated pseudo-observations | in C, `err_var` = Σ̄(k_{t−1} − γk_t)² + (1 − γ²)ω, exact for the diagonal prior; Λ labelled a power-likelihood count, tempered by φ^TD = 1 − γ; `td_clock = step` arm; ε̃² − 1 logged | §5.1; §5.5; T20, T30 |
| 6 | CCEF1 join 5; EG5 slot | the join with EF5's changeability | EG3-A, with κ² weighting, signed μ, the touch-rate bias in u and `forget = free` | lines (1), (2A); §5.6; T22 |
| 7 | CCEF1 EG5 slot; second wave | `nstep = ring`; SR-Dyna against EF1's store | the `nstep` arm with the in-autograd discounted recurrence and `key_regrad`; SR-Dyna written as a three-line join, not taken | §5.7; T28; §12 |
| 8 | CCEF2 S1 | the decisive test (2–30 s) cannot see EF6's distinctive gain; long discounts untrained at τ_max = 30 s | τ_max = 60 s; the 60–120-s band trained in EG3's pairs and scored for all; the Carry metric; rule 4 for reach claims; booked in the plan | §4.2; §6.4; §6.5; §6.3 |
| 9 | CCEF2 minor 1 | V unbounded under "off" (a 50-SD frame puts ≈ 2,500 into one slot's V) | V's 99.9th percentile logged per row group and level; bounded by the hull of f | §6.7 |
| 10 | CCEF2 minor 2 | A(τ) ill-conditioned | the softmax-mixture A(τ) as a gate arm (not by trigger); weight decay on A and B | §6.2 |
| 11 | CCEF2 minor 3 | K4 phase not booked; (ii) moves the bootstrap key into c_w | booked (1–2 h); streams born in the phase; c_w by per-stream `where`; (ii) keys from c_w stated | §6.1; §6.3; §8.5; T26 |
| 12 | CCEF2 minor 4 | `torch.compile` with CUDA graphs per chunk | one static-shape compile, CUDA graphs per 25-step segment, no Python branch on u, recompiles logged, eager fallback; T29 | §6.1; T29 |
| 13 | CCEF2 EG5 slot | EF6-C as the main arm beside the averager; V logged per level | EG3-C main, EG3-V beside it, both at full length with seeds; V logged | §5.5; §6.3; §6.7 |
| 14 | CCEF2 F1, F2 | one τ_max; 1 epoch | τ_max = 60 s; 1 epoch with the pre-registered trigger | §4.1, §4.2 |
| 15 | CCEF2 F4, F5 | K4 phase mid-life; sub-batching | strict readings only on streams born in the phase; `where` | §6.1 |
| 16 | CCEF3 S1 (G1) | the gain heads read the written moment's own present surprise, a learned bound at "off" on every row | every per-moment weight from c_{t−1} (carried as `gh`); what "off" still leaves (context and key routes) stated and logged; V6 invariance test | §5.3; §3; T18 |
| 17 | CCEF3 m1, §7.5 | `seek.forecast` one linear head away | structural guard (one door, graph, gradient and import tests); handle row; note beside the switch; nothing decided | §5.4; §8.1; T23 |
| 18 | CCEF3 m2 | keep writes nδ² into V, so a kept moment raises the scale later moments are judged against | sub-row `keep_second` {once, n-fold} in V, {lower, unchanged (dA = 0)} in A, n/a in C; no default | §8.1; T25 |
| 19 | CCEF3 m3 (G3, G4) | "never with dilute"; level order inverted | v5's joint rule (kept moments unclipped at the keep gain, others capped); levels as {99th, 99.9th, 99.99th} running percentiles per row group, high rarer; `keep.decay` as its own bit | §8.3; T24 |
| 20 | CCEF3 m4 | `keep_statistic` scope and comparability | three values: the harness's common z̄² and own (whole, present), all calibrated; "whole" labelled | §8.1 |
| 21 | CCEF3 m5 | retention heads from c_w under (i) are the broader "(i), rates masked" without the label | retention from c under (i); "(i), rates masked" a labelled variant | §8.5; T26 |
| 22 | CCEF3 m6 | the band is the harness's; keep's backward travel | the band as a harness rule; backward travel stated in G5 and erasing rows and measured (§9) | §6.4; §8.2; §8.4 |
| 23 | CCEF3 G5 | size and persistence coupled differently per operation | the G5 table for all three settings | §8.2 |
| 24 | CCEF3 G2 | content-selecting gate's neutral value | not applicable: EG3 has no such gate (stated) | §5.3 |
| 25 | CCEF3 EF3-m4; Report 131 | a permanence floor under three names (`retention_bounds` here) | one row `permanence_floor`, with `keep_vs_floor` and no default | §8.1; T24 |
| 26 | CCEF3 EF1-m2 (shared) | (iii) narrower in its target half | (iii)'s two labelled forms, neither chosen | §8.5; T26 |
| 27 | CCEF3 EF1-S1 (shared via hold) | hold keeps by accumulated deviation, in mismatched units | hold's criterion stated as accumulated deviation; level as a percentile per row group; provenance hold not proposed | §8.3 |
| 28 | CCEF2 F8 (fairness) | the band reaches N1 only through the decoder | stated, and kept outside the primary metric and the cross-family rules | §6.4 |
| 29 | EF6's own R1–R8, §14 | aliasing bias, slow propagation, the delta arm's instability, self-feedback, discount crowding, the variance cross term, box-window ringing, truncation at interaction ends | kept with their repairs: N1, `nstep`, the slot averager, `target_net`, the ordered discounts, N3, A(τ) and B(τ), `write_after_gap` | §5.5, §5.7, §6.2, §6.5 |

---

## 14. What remains open (own objections, each with a repair or stated limit)

1. **The C setting's certainty is a tempered count, not a precision.** φ^TD = 1 − γ is a principled clock, but the true information in correlated bootstrapped targets depends on how well the successor rows are known. *Repair:* the logged ε̃² − 1 per row group measures the remaining overcount, and `td_clock = step` is the opposite arm. If calibration fails at the gate, the count is reported as uncalibrated and C is judged on L_pred only.
2. **A learned key can route around a singular moment** (§5.3). *Repair:* the outlook-shift share against |i1| is logged at every level and stated beside the switch. Moving the key to c_{t−1} would change the operation and is not proposed.
3. **The band oversamples openings and middles** (F8). *Limit:* band numbers are comparable between entrants on the same frames only, never with the 2–30-s band.
4. **Pairs live each sequence once, so far rows may be mostly W₀'s bootstrap** (EF6 §14.1). *Repair:* that is a finding if it happens. `nstep` and SR-Dyna are the next steps, and a tie with N1 is reported as a tie.
5. **The budget grew** from EF6's 25 to 44 central. *Repair:* the lean plan (37) drops the averager's seeds and N3-V's full run. If the operator's first wave is full, EG3 takes the second wave with EG3-C and N1-C only (≈ 18–30).
6. **Interfaces with EG1 and EG4 are assumed** ([E1]–[E4]). *Repair:* a mapping table if names differ; no line depends on them.

---

## 15. Sources

**Read in the original by EF6 for the parent file, relied on here as EF6 reports them:** Sutton 1988 (Machine Learning 3:9–44); Dayan 1993 (Neural Computation 5:613–624); Barreto et al. 2017 (arXiv 1606.05312, eq. 4); Janner, Mordatch and Levine 2020 (arXiv 2010.14496, eq. 2, Proposition 1); Fedus et al. 2019 (arXiv 1902.06865, eq. 13); Geerts, Stachenfeld and Burgess 2019 (arXiv 1910.02532, abstract and set-up); Modayil, White and Sutton 2014 (arXiv 1112.1133, as abstracted); Kurth-Nelson and Redish 2009 (PLoS ONE 4:e7362, as abstracted).

**Read in the original by EF5, relied on for the A arm as EF5 and CCEF1 report them:** Mathys et al. 2011 and 2014; Behrens et al. 2007; Piray and Daw 2020, 2021; Gerstner et al. 2018; Miconi et al. 2019.

**Cited from memory, not re-read for this file:** Geist and Pietquin 2010 (KTD); Sobel 1982; Tamar, Di Castro and Mannor 2016; Sherstan et al. 2018; Gordon 1995; Tsitsiklis and Van Roy 1997; Doya 2000; White 2017; Russek et al. 2017; Momennejad et al. 2017; Tano, Dayan and Pouget 2020; Harvey 1989.

**Private checks:** /tmp/claude-0/EG3/len.py (token counts), /tmp/claude-0/EG3/btau.py (the B(τ) initial factor on kernels; the (1 − γ²) identity). They are algebra, not evidence.

No experiments, training or simulations were run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
