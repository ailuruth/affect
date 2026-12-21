# EM4: body variables, trainable (EL4 deepened; hosted in v8's chain)

## Count and length, first

- **Count: three display lines in every form offered here.** The primary form is **J-b2 on v8**: v8's chain line (1·ch) unchanged, the body step (1·b), and v8's read with the body (3·b). The standalone form J-b1 is (1·b), (2·b), (3·b). No form has a fourth line. J-b3 (the body inside S or C) stays four lines and is not offered (CCEL1 ruling R2, accepted).
- **Tokens on CCEH1's footing.** CCEH1's len.py was copied unchanged to /tmp/claude-0/EM4/len.py and run over the display blocks below, EL4's and v7's. This is a private count, not evidence.

  | Line set | EL4 | **EM4** | Change |
  |---|---|---|---|
  | (1·b), strong row (his frames through R†∘R; R written out) | 104 (raw only) | **251** | R and R† are now written inside the line (CCEL1 EL4-m3: R costs ≈ 88, not ≈ 20) |
  | (1·b), weak row (his raw frames) | 104 | **131** | +26 %: log-space rates, the gap bit, ĝ defined |
  | (2·b) deficit | 54 | **54** | identical |
  | (3·b) standalone read | 128 | **146** | +14 %: bounded gate, floor after the gate |
  | (3·b) read in v8 (deficit inline) | 216 (as (3·b′)) / 259 (as (3·b″)) | **295** | +14 % on (3·b″): bounded gate, floor |
  | **J-b2 on v8, strong** (1·ch) + (1·b) + (3·b) | 455 as written; **543 with R counted (CCEL1)** | **638** | **longer: +17.5 % against CCEL1's 543; +40 % against EL4's 455** |
  | J-b2 on v8, weak | 455 | **518** | longer, +13.8 % |
  | **J-b1 standalone, strong** | 286 (weak only) | **451** | longer, +58 % (R written out) |
  | J-b1 standalone, weak | 286 | **331** | longer, +15.7 % |

- **In short: three equations, longer than EL4.** Like for like (J-b2 with R counted, as CCEL1 priced it), the hosted form grows from 543 to 638 tokens (+17.5 %). The growth is the log-space rates (+11), the gap bit and the input definition (+16), and the bounded gate with its floor (+36), plus the seat-symmetric reading R†∘R (+12 over a bare reading). Two labelled devices are **not** in the displays and are counted here so that CCEM1 can add them if it rules so. The first is the gradient leak (EL1's straight-through form; it changes no value, +28 tokens). The second is the `rates_read_state` arm (+8 tokens, an arm and not the primary).

---

## The three equations

**J-b2: the body inside v8's chain, strong row (primary).** (1·ch) is v8's line, unchanged from v7. It is repeated only so that the count can be checked.

$$
\textbf{(1·ch) chain}\qquad U_t=\mathcal Y_\tau\Big(\underbrace{e^{-\Delta t_t\lambda}\odot e^{\Delta t_t\,L_t}\,U_{t-1}}_{\bar U_t}+b_t\otimes\sum_i\operatorname{diag}\!\big(\varsigma^i_t\odot\beta^i_t\odot m^i_t\odot\big[y^i_t-(\bar M_t\odot A^i_t)\mathbf 1_K\big]\big)\hat A^i_t\Big),\qquad \bar M_t=W_0+\omega^{\top}\bar U_t
$$

$$
\textbf{(1·b) body}\qquad \zeta^p_t=\zeta^{*p}_t+\big(\zeta^p_{t-1}-\zeta^{*p}_t\big)\odot e^{-\Delta t^b_t\,(\iota^p_t+\ell^p_t)},\quad \zeta^{*p}_t=\iota^p_t\oslash(\iota^p_t+\ell^p_t),\quad (\iota^p_t,\ell^p_t)=r_{\rm lo}\,\big(r_b/r_{\rm lo}\big)^{\sigma(\mathrm{MLP}_b[\,\hat g^p_t;\ \hat g^{\bar p}_t;\ \mathbb 1^{\rm gap}_t\,])},\quad \hat g^0_t=\big(m^0_t\odot f^0_t,\ m^0_t\big),\ \hat g^1_t=\Big(m^1_t\odot\textstyle\sum_k\tilde q_kG_k(\hat z),\ m^1_t\Big),\ (\tilde q,\hat z)=R(f^1_t,m^1_t),\quad R(y,v)=\Big(\tilde q,\ z_0+\textstyle\sum_k\tilde q_k\,\kappa_0\odot\tilde E_k\big(\tfrac{\varpi}{\langle\varpi\rangle_v}\odot v\odot(y-g_k)\big)\Big),\ \tilde q=\operatorname{softmax}_k\!\Big(\log\pi_k-\tfrac{\psi}{2\bar F_v}\mathbf 1^{\top}\big(\varpi\odot v\odot(y-g_k)^{\odot2}\big)\Big)
$$

$$
\textbf{(3·b) read in v8}\qquad \big(\mu^r_t(\tau),\,\sigma^{2\,r}_t(\tau)\big)=\Big(\hat\mu^r_t,\ \max\!\big(\sigma^2_{\min},\ \hat\sigma^{2\,r}_t\oslash\big(\mathbf 1+\tfrac{g_{\max}}{n}\,\sigma(W^r_\pi)\,\delta^0_t(\tau)\big)\big)\Big),\quad \big(\hat\mu^r_t,\hat\sigma^{2\,r}_t\big)=\big(L\,G_\tau\,o^r_t,\ (L\,G_\tau)^{\odot2}\,v^r_t\big)\oplus D_\theta\Big(\mathrm{VIB}\big(\Pi[\,o^r_t;\ \varrho^r_t;\ M_t\check q^r_t;\ \bar\kappa^r_t;\ c^r_t;\ \delta^1_t(\mathcal T)\,]\big),\ \kappa_t,\ \varphi(\tau)\Big),\quad \check q^r_t=\operatorname{sparsemax}\big(s^{q,r}_t+W_Q\,\delta^0_t(\mathcal T)\big),\quad \delta^p_t(\tau)=\Big[\xi-\zeta^{*p}_t-\big(\zeta^p_t-\zeta^{*p}_t\big)\odot e^{-\tau(\iota^p_t+\ell^p_t)}\Big]_+\oslash\xi,\quad \underbrace{\big(o^r_t,\ v^r_t+o^{r\,\odot2}_t\big)=\textstyle\sum_{i\in\{0\}\cup\mathcal R^r_t}\operatorname{softmax}_i\big(s^r_{i,t}\big)\,\big(V^r_{i,t},\ V^{r\,\odot2}_{i,t}+\hat\Sigma^r_{i,t}\big)}_{\text{per block } b}
$$

**J-b1: standalone (beside v8, no map).** The same (1·b), then:

$$
\textbf{(2·b) deficit}\qquad \delta^p_t(\tau)=\Big[\,\xi-\zeta^{*p}_t-\big(\zeta^p_t-\zeta^{*p}_t\big)\odot e^{-\tau\,(\iota^p_t+\ell^p_t)}\Big]_+\oslash\,\xi
$$

$$
\textbf{(3·b) read}\qquad \big(\mu^r_t(\tau),\,\sigma^{2\,r}_t(\tau)\big)=\Big(\hat\mu^r_t,\ \max\!\big(\sigma^2_{\min},\ \hat\sigma^{2\,r}_t\oslash\big(\mathbf 1+\tfrac{g_{\max}}{n}\,\sigma(W^r_\pi)\,\delta^0_t(\tau)\big)\big)\Big),\quad \big(\hat\mu^r_t,\hat\sigma^{2\,r}_t\big)=D_\theta\Big(\mathrm{VIB}\big(\Pi\big[\,x_t;\ \textstyle\sum_{i\in\mathcal W_t}\operatorname{softmax}_i\big(\delta^0_t(\mathcal T)^{\top}W_Q^{\top}W_K\,\hat g_i/\sqrt{d_k}\big)\,W_V\hat g_i;\ \delta^1_t(\mathcal T)\,\big]\big),\ \kappa_t,\ \varphi(\tau)\Big)
$$

**Weak row of (1·b)** (his raw frames; the Principle-3 weak form, booked beside the strong one under the fidelity rule):

$$
\textbf{(1·b) body}\qquad \zeta^p_t=\zeta^{*p}_t+\big(\zeta^p_{t-1}-\zeta^{*p}_t\big)\odot e^{-\Delta t^b_t\,(\iota^p_t+\ell^p_t)},\quad \zeta^{*p}_t=\iota^p_t\oslash(\iota^p_t+\ell^p_t),\quad (\iota^p_t,\ell^p_t)=r_{\rm lo}\,\big(r_b/r_{\rm lo}\big)^{\sigma(\mathrm{MLP}_b[\,\hat g^p_t;\ \hat g^{\bar p}_t;\ \mathbb 1^{\rm gap}_t\,])},\quad \hat g^p_t=\big(m^p_t\odot f^p_t,\ m^p_t\big)
$$

**Labelled arms, which differ from the lines above only inside a line** (gate scale; never adopted by loss alone):
- `rates_read_state`: MLP_b's input gains ζ^p_{t−1} (CCEL1 EL4-m2; +8 tokens).
- `gate_sign = free`: the gate becomes exp((log g_max / n) tanh(W^r_π) δ⁰). It is signed, lies in [1/g_max, g_max], and is exactly 1 at δ⁰ = 0 (CCEL3 m2; ±0 tokens).

### Where-list (symbols, shapes, constraints)

- **Seats.** p ∈ {0 her, 1 him}; p̄ is the other seat. The same parameters run on both seats. His seat's pass never trains θ_b (`body_grad = self`, R's rule).
- **Inputs per 100-ms frame:**
  - f^p_t ∈ ℝ⁶⁵ is the cleaned features of person p (v8's `inputs.clean`: face_bs 52, head_deg 3, voice 9, log(1 + stt_word_emits)).
  - m^p_t ∈ [0, 1]⁶⁵ is v8's write mask (presence × validity × K4 at `k4_write` per group × `self_write`).
  - 𝟙^gap_t ∈ {0, 1} is v8's gap flag. It is **new as an input to MLP_b** (CCEL2 EL4-4). A gap step (m = 0, gap = 1) and a frame with nothing valid (m = 0, gap = 0) are then different inputs, and the rest rates are learned on gap steps only.
  - Δt^b_t is the body's step time. On a frame it is 0.1 s. On a gap step it depends on the **absence-flow** value drawn for the life (§9.1): the drawn Δt under "moves" (`rest`), 0 under "only fades" (`held`), and v8's family scalar Δt_blind in the gap-blind cell.
- **ĝ: one input function for every body reader.**
  - **Strong and complete rows:** ĝ⁰ is her own masked frame. ĝ¹ is **the frame her own body would show for his reading**: R's responsibilities and latent, sent back through her own generator G_k (the mean part of R† at one frame, EL2's W5 form), then masked by his validity.
  - **Weak row:** ĝ¹ is his masked raw frame.
  - ĝ feeds MLP_b on both seats **and** the standalone ring records ĝ_i = [ĝ⁰_i; ĝ¹_i] ∈ ℝ²⁶⁰.
  - So under the strong row his raw values reach neither the rates nor the ring values nor δ¹. This closes CCEL1 EL4-m3 (i) with one definition.
  - **The shapes are equal in every row** (65 + 65 per seat), so MLP_b, W_K and W_V do not change size between rows.
- **R** is v8's one frozen body map (d = 32, K_R = 16 modules, hash-checked). It is called detached, on v·k4mask as v7 calls it. Its symbols are as in v7's (3·i): G_k a stated MLP 32 → 128 → 65, Ẽ_k, ϖ, π, z₀, κ₀, ψ, g_k = G_k(z₀).
- **State:**
  - ζ^p_t ∈ (0, 1)ⁿ, n = 8 per seat, fp32. Its forgets use v8's `comp_add` (TwoSum with an fp32 carry, under v8's mask r·Δt < 2⁻¹⁶). This replaces EL4's bf16 carry (CCEL2).
  - **Initial value (new; CCEL2 EL4-2):** at a life's birth ζ⁰ = ζ¹ = the rest balance, ζ* at (ĝ = 0, 𝟙^gap = 1). This is a function of θ_b, not a constant.
  - **No reset at a new partner** (placement fact, §9.1).
  - **Standalone only:** the ring 𝒲_t holds the last W = 600 lived records ĝ_i (60 s, fp16). It is v8's ring primitive (A7).
  - **Training only:** the body window buffer, the last L_b = 3,000 records ĝ (300 s, fp16), and the gap flags and Δt^b for them (§3.3).
- **Rates, in log space (CCEL2 EL4-1):**
  - log ι and log ℓ ∈ (log r_lo, log r_b) per variable. They are affine in a sigmoid of MLP_b (261 → 128 GELU → 2n), fp32.
  - **r_b = 1 s⁻¹** (each rate's fastest value) and **r_lo = 1/172,800 s⁻¹** (each rate's slowest value, so k = ι + ℓ ≥ 1/day) are **engineering constants, labelled, with their bites logged.** r_lo is a bound on the body law's speed. It is **not** a permanence-floor level: the floor row does not reach ζ (§9.1).
  - **Identity:** ζ* = ι ⊘ (ι + ℓ) = σ(log ι − log ℓ). The balance point is a sigmoid of the difference of the two log rates. It stays well conditioned at every timescale.
  - **Initialisation:** MLP_b's last bias is set so that the time constants 1/k are log-uniform on 30 s – 1 h and ζ* = ½. The sigmoid's argument then lies in about 0.32–0.72 (§3.3).
- **(2·b), and its inline copy in (3·b) in v8:**
  - τ ranges over v8's seven windows 𝒯, with bin centres 0.1–60 s. δ^p_t(𝒯) ∈ [0, 1]^{7n}.
  - ξ = ξ_max σ(θ_ξ) ∈ (0, ξ_max)ⁿ, with ξ_max = 0.9 an engineering constant, labelled.
  - **[·]₊ is exactly the ramp in value.**
  - **Gradient leak, the whole run (CCEL1 EL4-m1; EL1's straight-through form):** the backward pass sees ⌊x⌉₊ = [x]₊ + ε_g(x − sg(x))𝟙[x < 0] with ε_g = 0.01. The forward value is unchanged. The read is therefore exactly need-free at satiation, and a satiated variable is never cut off from gradient. EL4's 15 % anneal to a hard zero is withdrawn.
- **(3·b):**
  - (μ̂, σ̂²) is the host read **with the body's key addend and δ¹ in Π**. In v8 that is line (3), whose read key is sparsemax(s^{q,r} + W_Q δ⁰(𝒯)) in place of v8's key: s^{q,r} is v8's score before the sparsemax, and W_Q ∈ ℝ^{K×7n} adds to scores only. Standalone, it is v8's reader without the map, with x_t from v8's `build_x` under the life's Principle-3 row.
  - **The precision gate is bounded by construction (CCEL2 EL4-3; CCEL1 EL4-m4).**
    - W̃^r_π = (g_max/n) σ(W^r_π) has entries in (0, g_max/n), and δ⁰ ∈ [0, 1]. So the gate lies in [1, 1 + g_max] = [1, 16] at g_max = 15 (engineering, labelled, bite logged).
    - Every variable's column is on the same bounded scale. A probe's reading of "which channels variable k sharpens" is then comparable across k.
  - **v8's variance floor σ²_min is applied after the gate** (CCEL2). If v8 floors only inside its heads, this file applies the same per-channel floor at this point; it is an engineering constant, and its bite is logged.
  - The gate is 1 at δ⁰ = 0. This is X3 D6: need may scale precision or key a read, never shift a mean directly.
  - δ¹ (his deficit, read through her law) enters Π as a 56-wide context block. Under the strong row it depends on his frames only through R.
  - **x_t, the chain's writes, Â, the exponential and the leaks never read ζ or δ** (X2 I23; `body.write_blind`).
- **Exact facts by construction** (each pinned by a test, §2):
  - ζ ∈ (0, 1) for any Δt and any rates;
  - one step of Δt equals two of Δt/2 at constant rates;
  - a gap step is exact over any length at the rest rates;
  - **at δ⁰ = 0 the key addend is 0, the gate is 1 and (standalone) the ring read is the uniform mean, so the forward read is bit for bit the need-free read;**
  - **J-b2 at W_Q = 0, the gate switched off (factor exactly 1, the `need_reach = key` code path) and w_δ¹ = 0 is v8's chain primary bit for bit.** (σ(W_π) never reaches 0 at a finite value, so the nesting uses the code path, not a parameter value.)

---

## In words

- She carries eight slow numbers. Each is held between empty and full by two learned rates, intake and load, read from what both people's faces and voices are doing now.
- The rates now live on a log scale, from one second to about a day. A slow variable and a fast one are then equally easy to learn.
- **What really kept slow variables from learning in EL4 was the length of what one gradient can see, not the sigmoid.** A variable with a one-hour time constant moves only about 1/60 of its way inside a 60-s chunk. So the body's own scan is now re-run over the last five minutes of lived inputs in training. The rest of v8 keeps its 60-s chunks.
- From the same two rates she knows where each number is heading over the next minute. Her deficit is how far below "enough" it is expected to be. It is exactly zero when nothing is lacking, and then her reading is exactly the need-free one.
- The deficit does two things only. It chooses which lived moments she reads (the chain's read key in v8; a ring over her last minute standalone), and it sharpens how sure she is about the channels it bears on, by at most a factor of 16 and never below v8's variance floor.
- **Under the strong row, his frames reach her body only as what her own body would show for her reading of him.** That holds for her own body, for her reading of his body, and for the moments she can recall.
- Everything is trained by forecasting both people, and by nothing else. **No term rewards a satisfier, her satiation or anything he does.** Which features come to fill or drain a variable is learned.
- Seamless has no physiology. These are slow, bounded, satiable quantities inferred from how two people look and sound. Beyond five minutes, their behaviour is innate form plus the synthetic gap law, labelled so.

---

Designer EM4, round EM, 2026-12-21. Slot: row EM4 of op-round-EM/00-brief.md, **body variables, trainable**. It deepens EL4.

**Read:**
- the EM brief (its Rules for a design followed as written);
- problem-core-operation.md (the decision of 2026-12-21 last);
- brief.md at the repository root (Principles 2 and 6 especially);
- report.md: the summary, the open list with its context notes (`bond.any`, `attn.feeds` and `own.time` especially) and Report 137;
- critic-CCEL1, CCEL2 and CCEL3 in full where they concern EL4, J-ae and the EM slots;
- EL4 in full;
- EL1 (v7 + harness v11), its lines, where-list, forward pass, memory, B.4–B.8 and B.10;
- EL2's W3–W5 and §4;
- EL3's twin, ϑ_N site and route list, for the J-ae interface;
- the X-files X1 K1, X2 I23 and I25, X3 A7, B7, C4, D1 and D6.

**Not opened:** training/data was not opened beyond what EL4 already recorded of the README's shapes (a line count and a heading search only). No data was opened. Nothing was trained, simulated or run.

**Private checks in /tmp/claude-0/EM4/** (not evidence):
- len.py (CCEH1's, unchanged) over the displays;
- chk.py, which checks the gradient of log k per unit of the rate head's argument under both parametrisations, the window sensitivity, the gate bound, the balance-point identity and boundedness at Δt up to one day.

**Sources cited from memory, labelled as such:** Orvieto et al. 2023 (LRU, exponential parametrisation of decay rates); Gu and Dao 2023 (Mamba's log-uniform Δ initialisation); Kapturowski et al. 2019 (R2D2's burn-in for truncated recurrent training).

---

## 0. What changed from EL4, in one list

| # | Change | From |
|---|---|---|
| 1 | Rates in log space: (ι, ℓ) = r_lo (r_b/r_lo)^{σ(·)}; ζ* = σ(log ι − log ℓ) | CCEL2 EL4-1 |
| 2 | **The body window:** the body's scan is recomputed over the last L_b = 3,000 lived frames (300 s) with gradient, across chunk edges, in training only. This is the repair that makes slow timescales alive (§3.3) | CCEL2 EL4-1, re-derived here |
| 3 | The gradient leak kept for the whole run; the value stays exact | CCEL1 EL4-m1 |
| 4 | Bounded gate entries (cap 1 + g_max = 16), v8's variance floor after the gate | CCEL2 EL4-3; CCEL1 EL4-m4 |
| 5 | The gap bit into MLP_b | CCEL2 EL4-4 |
| 6 | ζ's initial value: the rest balance | CCEL2 EL4-2 |
| 7 | ĝ: one input function. Under the strong row his half is R†∘R, for the rates, the ring and δ¹. The true count is printed | CCEL1 EL4-m3 |
| 8 | v8's TwoSum fp32 carry, not v6's bf16 carry | CCEL2 |
| 9 | Alive conditions per variable, as gate prerequisites in v12 (§8.2); dead variables reported by count, never re-drawn silently | CCEL2 EL4-2; CCEL3 m6 |
| 10 | `rates_read_state` and `gate_sign = free` as labelled gate-scale arms | CCEL1 EL4-m2; CCEL3 m2 |
| 11 | Variables reported sorted by learned time constant | CCEL1 EL4-m4 |
| 12 | `body_gap` is the absence-flow sub-row itself, with one draw per life for the chain and the body | CCEL3 m1 |
| 13 | Placement sentences: K4 on the rate part; `omission.stings` and his absence | CCEL3 m3, m4 |
| 14 | J-b2 written on v8; the interface to EM1 (v8), EM2 (Principle 3) and EM3 (J-ae) stated (§5) | brief row EM4 |
| 15 | The route by which an act of hers could move ζ: written, realised only, not wired (§5.3, route B10) | CCEL1 slot EM4 |

---

## 1. Parameters, state, inputs, outputs, cost

### 1.1 Parameters (rough; private tally, not evidence)

| Block | Shape | Count |
|---|---|---|
| MLP_b | 261 → 128 → 16 (fp32) | 35.6 k |
| θ_ξ | n = 8 | 8 |
| W^r_π (two forecast persons) | 2 × 65 × 8, through (g_max/n)σ(·) | 1.0 k |
| W_Q in J-b2 | K × 56 per read key (K = 128) | 7.2 k |
| W_Q, W_K, W_V in J-b1 | 32 × 56; 32 × 260; 32 × 260 | 18.4 k |
| δ¹ into Π (J-b2), or ring summary and δ¹ into Π (J-b1) | 56 × Π's width, or 88 × 512 | ≤ 45 k |
| R, G_k (R†) | v8's frozen object, pre-fit once | 0 trained here (0.25 M pre-fit) |
| **Body total, trained** | | **≈ 0.05–0.10 M** |
| **J-b2 (chain m = 6)** | chain 1.26 M + body | **≈ 1.31–1.36 M** |
| **J-b1 (v8's reader without the map + body)** | | **≈ 0.85–1.0 M** |

### 1.2 State and outputs

- **State:**
  - ζ [B, 2, 8] fp32 with its fp32 TwoSum carry under v8's mask;
  - J-b1's ring [B, 600, 260] fp16, with cached keys and values [B, 600, 64];
  - training only, the window buffer [B, 3000, 2, 130] fp16 with its gap flags and Δt^b (≈ 0.1 GB at B = 64).
- **Outputs:**
  - (μ, σ²) for both people's 65 channels at seven windows, as v8;
  - δ⁰ and δ¹ [B, 2, 7, 8], read by the read line, by detached probes, and (under J-ae) by EM3's act head (§5.3);
  - the need-free read (3·b) at δ⁰ ≡ 0, for EM3's twin only.

### 1.3 Cost per frame (both seats, B = 1, multiply-adds; private arithmetic)

- **Live (no window):**
  - MLP_b 2 × 36 k = 72 k;
  - R on his frame ≈ 0.15 M plus R† mean ≈ 0.2 M (strong row; R may be shared with v8's key under `key = inverse`);
  - deficit and key addend ≈ 8 k;
  - J-b1's ring ≈ 55 k.
  - **≈ 0.5 M.** J-b2 is the chain's 16–19 M + 0.5 M. Both fit a live 10-Hz budget on the Mac.
- **Training:** the window recomputes MLP_b on 3,600 frames per 600-frame chunk (×6). Its inputs are buffered as ĝ, so R is never recomputed. The body therefore costs ≈ 0.45 M forward + backward ≈ 1.3 M per chunk frame. That is +7 % on J-b2's step and +20 % on J-b1's.
- **Scan:** because the rates never read ζ (outside the `rates_read_state` arm), (1·b) over a window is an associative linear scan. ζ_t = a_t ζ_{t−1} + (1 − a_t) ζ*_t with a_t = e^{−Δt k}. The rates for all 3,600 frames come from one batched MLP call, and the scan is a short sequential or Blelloch pass over [B, 3600, 2, 8].

---

## 2. Forward pass (30 lines) and tests

```python
# B streams; L=600 chunk; Lb=3000 body window (train only); seats 0 her, 1 him; n=8; T=7 windows; v8 primitives reused
def body_step(inp, sch, st, W, cfg, u):                                     # pure: (inputs, schedule, state) -> (deficits, reads, state)
    st = tree_where(inp.reset, W.body_birth(), st)                          # life birth: zeta at rest balance (g=0, gap=1); buffer empty
    zeta0, cz, buf, ring = st                                               # zeta0 [B,2,n] fp32 at window start (detached); buf [B,Lb,2,130]
    f, v = inputs.clean(inp.raw, inp.face_present, W.pop)                   # [B,L,2,65]; NaN pitch, absent face: value 0, v = 0; first
    m = lived.mask(v, u, cfg)                                               # presence x validity x K4 (k4_write per group) x self_write
    h = R.mix(*R.read(f[:,:,1], m[:,:,1] * W.k4mask(u), detach=True)) if cfg.p3 != 'weak' else f[:,:,1]   # strong/complete: R-dagger of R
    g = stack([cat(m[:,:,0] * f[:,:,0], m[:,:,0], -1), cat(m[:,:,1] * h, m[:,:,1], -1)], 2).detach()      # g-hat [B,L,2,130]; act-detached
    G = cat(buf.g, g, 1) if cfg.train else g                                # [B,Lb+L,2,130]: realised inputs only (guard.body_window_realised)
    gp = cat(buf.gap, inp.gap, 1); dt = cfg.body_dt(cat(buf.dt, inp.dt, 1), gp, u, W.dt_blind)   # absence flow: moves->dt, only fades->0
    xin = stack([cat(G[:,:,0], G[:,:,1], gp[...,None], -1), cat(G[:,:,1], G[:,:,0], gp[...,None], -1)], 2)
    a = sigmoid(W.mlp_b(xin, seat_detach=(1,)))                             # [B,*,2,2n] fp32; his seat's pass never trains theta_b
    li, ll = (log(W.r_lo) + log(W.r_b / W.r_lo) * a).split(n, -1)           # log-space rates in (log r_lo, log r_b)
    k = exp(li) + exp(ll); zs = sigmoid(li - ll)                            # total rate; balance point
    zeta, cz = lin_scan(zeta0, zs, -expm1(-dt[..., None, None] * k), cz)    # (1·b) in increment form, exact over any dt; v8 TwoSum carry
    st1 = (zeta[:, L - 1].detach(), cz, buf.roll(G, gp, dt, keep=Lb), ring.push(g)) if cfg.train else (zeta[:, -1], cz, buf, ring.push(g))
    zeta, zs, k = zeta[:, -L:], zs[:, -L:], k[:, -L:]                       # loss on this chunk only; window frames give credit to rates
    xi = W.xi_max * sigmoid(W.theta_xi)
    x = xi - zs[..., None, :] - (zeta - zs)[..., None, :] * exp(-W.tau[:, None] * k[..., None, :])   # [B,L,2,T,n]
    dlt = (relu(x) + W.eps_g * (x - x.detach()) * (x < 0)) / xi             # (2·b): value is the exact ramp; gradient leak only
    return dlt, zeta, st1

def body_read(host_read, dlt, W, cfg):                                      # host_read: v8 line (3) (J-b2) or v8 reader without map (J-b1)
    d0, d1 = dlt[:, :, 0], dlt[:, :, 1]                                     # her deficit (need); his deficit through her law (context)
    mu, s2 = host_read(key_add=W.Wq(d0.flatten(-2)), pi_extra=W.w_d1 * d1.flatten(-2),
                       ring_query=W.Wq_ring(d0.flatten(-2)) if cfg.standalone else None)   # zero query: uniform ring mean
    gate = 1 + (W.g_max / n) * sigmoid(W.Wpi) @ d0.transpose(-1, -2)        # [B,L,2,65,T] in [1, 1+g_max]; 1 at d0 = 0
    return mu, maximum(W.s2_min, s2 / gate)                                 # v8's variance floor after the gate
```

In J-b2, `body_step` runs before v8's `build_x`. The rest of v8's `map_step` is unchanged, except that `W.key.read_key` takes `key_add` before its sparsemax and line (3)'s output passes through `body_read`. The objective is v12's `L_total` on (μ, σ²), unchanged (§3). Probes read `zeta.detach()` and `dlt.detach()` and reach nothing.

**Tests** (phase 0b: before J-b1's or J-b2's own gate, never blocking the first C/slot run; code tests on synthetic tensors, not experiments):
- **Kept from EL4, restated on v8:**
  - `body.bounded`: 10⁵ random steps, Δt from 0.1 s to 1 day, fp32 and fp64;
  - `body.semigroup`: to 10⁻⁶ at 1 day; 36,000 fp32 frames against fp64 under v8's TwoSum at the lowest rate 2 r_lo;
  - `body.satiation_exact`: at δ⁰ = 0 the forward read equals the need-free read bit for bit;
  - `body.write_blind`: ∂x/∂ζ = 0, and every chain write has zero gradient in ζ and δ;
  - `body.nan_free` (every invalid pattern, both seats, R† included);
  - `body.k4`;
  - `body.his_grad` (θ_b's gradient from his seat is 0);
  - `body.nest_chain` (J-b2 at the zeros = v8's chain primary bit for bit);
  - `body.nest_reader`.
- **New:**
  - `body.window_forward_identity`: at fixed parameters, the windowed recompute's ζ at the chunk's last frame equals the streamed ζ to 10⁻⁶ relative. The window changes credit, never the forward.
  - `body.rates_alive`: at initialisation on synthetic inputs, the median |∂L/∂ log k| of the slowest-decile variable is ≥ 0.1 × that of the fastest decile with the window on (the private check gives ≈ 0.4 at L_b = 300 s against ≈ 0.03 at 60 s; §3.3).
  - `body.gate_bound`: gate ∈ [1, 1 + g_max] for any W_π, δ.
  - `body.floor_after_gate`: σ² ≥ σ²_min on every channel and window.
  - `body.leak_value_exact`: the forward value equals the hard ramp bit for bit; the backward slope is ε_g on x < 0.
  - `body.gap_bit`: on gap steps the rates are MLP_b(0, 1); on all-invalid frames MLP_b(0, 0); they differ.
  - `body.birth_rest`: ζ at birth equals ζ* at (0, 1).
  - `body.balance_sigmoid`: ζ* = σ(log ι − log ℓ) to fp32 rounding.
  - `body.act_detached`: no act-head parameter receives gradient through ĝ⁰ (route B10).
  - `guard.body_p3`: under the strong row, finite differences of MLP_b's input, the ring values, ζ⁰, δ⁰, δ¹ and the read with respect to his body channels are 0 except through R. The map is not held fixed (W3's form of the test).
  - `body.one_absence_draw`: under J-b2 the chain and the body read the same absence-flow bit.
  - `guard.body_*` (B1–B11, §9.3).

---

## 3. Training data, objective, and why this objective

### 3.1 Data and objective

- **Data:** v8's (EM1; v7 §4 as amended).
  - The **Seamless Interaction train split**: 100-ms windows of both people's 65 cleaned channels with validity, `face_present`, Δt and gap flags, read through training/data/loader.py's features.
  - Lives of 4–40 chained interactions under the **synthetic gap law** (labelled below).
  - Validation and test on the harness's split with `eval_disjoint`.
  - B = 64, L = 600 chunks with detached carried state for v8; the body's own window L_b = 3,000 (§3.3); one epoch per full run.
  - Similar real dyadic data could enter only through the same feature pipeline; none is booked.
- **Input validity:**
  - `inputs.clean` runs before MLP_b, R, the ring, any normaliser or any cast. NaN pitch, missing voice blocks and absent faces (whose zeros are values) are "not seen": value 0 with m = 0, and m is itself an input.
  - R reads v · k4mask, so invalid channels carry no weight in its responsibilities. R† is multiplied by his m¹, so an unseen channel stays 0 with mask 0.
  - The gap bit separates an absence from a frame with nothing valid.
  - The window buffer stores ĝ after cleaning, so a recompute never sees a raw invalid value.
  - `data.nan_free` and `data.invalid_invariant` are extended to the body's scan, the buffer and R†.
- **Objective:** v12's L_total, unchanged.
  - Its terms are the masked Gaussian NLL of both people's future features over the seven windows on (3·b), the VIB term, and the K4 terms (shares 0.4, 0.2, 0.4; the word clause at factor 1; (iii)'s two labelled forms).
  - **Nothing else:**
    - no loss on ζ, δ, ι, ℓ or ξ;
    - no term rewards intake, satiation or drive reduction;
    - **no term rewards, scores or selects his expressions**;
    - satisfiers are learned and are never a loss term;
    - no physiological target.
  - The gradient leak changes no loss value; it changes only which parameters receive the existing NLL's gradient. Probes train on their own losses with stop-gradient inputs (`guard.probe_grad_zero`).

### 3.2 Why this objective makes the state carry what Principles 2 and 6 ask

- **The only route from ζ to the loss is her read:** which lived moments she selects, and how sure she is per channel and window. ζ is paid exactly when a slow, bounded quantity, filled and drained by both people's features, predicts what in her lived record matters for the next 0.1–60 s and how predictable each channel will be. That is the body-budget hypothesis made trainable (Barrett and Simmons 2015; Seth 2013; read in EL4).
- **The form carries the Principles; the loss does not:**
  - ζ is eight numbers in (0, 1), each moved only by a positive intake toward 1 and a positive load toward 0;
  - intake's effect shrinks as ζ fills (the balance point lies in (0, 1));
  - the read is exactly need-free when every expected deficit is zero;
  - the deficit reaches only a key and a bounded precision gate, never x, a write or a mean directly.
- **Principle 2 ("what is innate is a set of body variables to regulate"):** the count n, the two-rate bounded law, the ramp at ξ and the gate's sign are innate **form** (CCEL3's ruling on EL4's O3). What fills and drains each variable, at what speed, and when it is enough are learned.
- **Principle 6 (satiable; nothing maximises his expressions):** the read's pull fades to exactly zero when no variable lacks. No objective term mentions his expressions. Any of his channels may become an intake of any variable by learning, and that intake saturates.
- **What the objective cannot give:**
  - any guarantee that a variable is physiological;
  - that one behaves like the social need Principle 6 names;
  - that any variable is "regulated" in the effector sense. There is no act path in this file; EM3's J-ae is the place.

### 3.3 Slow timescales alive: what the sigmoid did, and what the window does

**Re-derivation (private check, not evidence).**
- **EL4's linear-space rate under a sigmoid:** with k = r_b σ(a), d log k / da = 1 − σ(a), which is 0.97–1.00 for time constants of 30 s – 1 h. **The sigmoid's slow tail is already exponential.** CCEL2's σ′ ≈ 3·10⁻⁴ at one hour is the gradient per unit of k, not of log k.
- **Log space:** d log k / da = ln(r_b/r_lo) σ′. That is 2.4–3.0 across the same range: about 2.5 times larger, and nearly uniform. It does not collapse at the fast end (where 1 − σ → 0 in linear space).
- **So log space is adopted** for its uniform conditioning, as CCEL2 asks and as LRU and Mamba do. **But log space alone does not revive slow variables.**

**The real cause is the chunk.** With carried state detached every 60 s, the sensitivity of ζ to log k inside one chunk is about k·t·e^{−kt}, averaged over the chunk:
- at a 60-s window: 0.30 at a 30-s time constant, 0.0083 at one hour (ratio 0.028);
- at a 300-s window: 0.10 against 0.039 (ratio 0.40).

The fifteen-fold gain comes from the window, under either parametrisation.

**Repair, the body window (training only; an engineering constant, labelled).**
- Each chunk recomputes (1·b) from ζ at the frame L_b before the chunk start (carried, detached) over the buffered ĝ, with gradient, at current parameters. This is R2D2's burn-in with the gradient kept, and it is affordable because the body is tiny and its scan is linear.
- v8's chain, map and ring stay on 60-s chunks.
- **The forward pass is unchanged** (`body.window_forward_identity`); only credit reaches further back.
- **Gaps inside the window are stepped exactly**, so the rest rates and the carry across a gap now get gradient from the forecasts after the gap, with up to 300 s of pre-gap frames. EL4 had ≤ 60 s.

**Alive at initialisation:** `body.rates_alive` (§2) on synthetic tensors. During training the learned time constants are logged per variable, sorted, with r_lo's and r_b's bites. If every learned time constant is under 10 s, the report says the operation learned fast variables. Slowness is not imposed.

### 3.4 Synthetic gap law (labelled; one gap-blind definition)

- Gap lengths are drawn independently of the recordings, which carry no dates: 0 with p = 0.1, otherwise log-uniform from 10 s to 1 day. Label: **"synthetic gap law: shape in Δt set by construction; only the carry is scored."**
- On a gap step under "moves", (1·b) relaxes ζ toward the rest balance at the rest rates, MLP_b(0, 1). **That exponential Δt-shape is set by construction.** Whether carrying ζ across a gap helps the forecasts after it is scored, now within 300 s on each side.
- **How ζ should evolve over real hours of absence is not identifiable from Seamless.**
- **The gap-blind cell is v8's one definition (v7-9):** on gap steps Δt^b is replaced by the family's bounded scalar Δt_blind = 86,400 s · σ(θ_blind). The body has no context rate arm on gaps (its gap inputs are zero by construction, so its gap rates are already "static"), so it runs {clocked, blind} only. The floor row does not reach ζ, so the floor-on-real-Δt rule has nothing to act on here (labelled). The blind cell is a baseline and is never adopted.

---

## 4. What Seamless can and cannot train (restated for EM4)

| Channel, source or quantity | Trains EM4? | How, or why not |
|---|---|---|
| Her face_bs (52), head_deg (3) | **yes**, as inputs to her rates (ĝ⁰) and as forecast targets | through her read only, ≤ 60-s horizons, credit ≤ 300 s back |
| Her voice (9): f0 (NaN-cleaned), voiced share, energy, VAD share, BU, r, q, BRE, a_on | **yes**, as above | BRE, q, energy and a_on are traces of breathing and effort in sound; **they are not interoceptive afferents** |
| His face, head, voice, words | **yes**, as her rates' "other" input and as his seat's own input. **Under strong, only through R†∘R** | which of his features raise intake is learned; no group is singled out |
| stt_word_emits (both) | yes, at factor 1 (K4's word clause) | as above |
| Mimi codes, text_last | **not used** | not in v8's 65 channels |
| Pair-level turn labels (`who`, `floor`, `silence_kind`, `bc_a`, `bc_b`) | **never inputs** | they name situations (`rows.no_named_inputs`); κ_t enters only the decoder, as v8 |
| 1P-IS self-reports, relationships.csv, BFI | **never inputs or targets** | labels (Principle 1), traits or named situations; at most a qualitative reference for probes after training |
| Heart rate, HRV, respiration, skin conductance, temperature, glucose, cortisol, sleep, food intake | **absent** | no variable can be checked against any of them |
| Rates from 0.5 s to ≈ 5 min | **trainable** | the window gives these direct credit |
| Rates from ≈ 5 min to 1 day (k ≥ 1/day by r_lo) | **initialisation + ≤ 300 s of credit + the gap law's construction** | labelled "innate form, data-silent beyond five minutes" |
| The rest balance and rest rates (gap steps) | **trainable, weakly** | from gap steps inside credit windows. Under the gap law most drawn gaps exceed the slow rates, so what is learned is mostly "short gaps" (CCEL2) |
| How the body should move over real absences | **not trainable** | synthetic gap law; `own.time`'s absence flow decides whether it moves live (§9.1) |
| Time within a real session, fatigue across interactions, the same partner across days | **not trainable** | session order and dates are not released |
| Whether a variable behaves like a social need | **not showable** | it needs living (S6) or data with a social-satiety manipulation; neither is booked |
| Satiation itself | **trainable in form; measured, not guaranteed** | the alive check (§8.2) reports per variable whether it satiates on held-out data |

**Plainly:**
- ζ is an exteroceptive inference of slow budgets from expressive behaviour, not interoception.
- Live, her ζ runs on her own rendered features (from EM3's generator once J-ae runs) and on his. She has no viscera; her body is this law.
- **No variable may be called energy, arousal, hunger, fatigue or bond** in the mechanism. They are "body variables 1–8", reported sorted by learned time constant.

---

## 5. How EM4 sits in v8, and its interfaces

### 5.1 Interface to EM1 (code base v8): what this file needs, and what it gives

| # | Item | v8 must provide | EM4 provides |
|---|---|---|---|
| I-1 | Key addend | `read_key(..., key_add)` adds to s^{q,r} before the sparsemax (v7's hook) | W_Q δ⁰(𝒯), [B, 2, K] |
| I-2 | Variance gate | line (3)'s (μ̂, σ̂²) exposed before v8's variance floor, with the floor applied once, after the gate | `body_read` |
| I-3 | Π context block | one extra 56-wide block; under W3 it must pass `p3.ctx_rows` (it depends on him only through R) | w_δ¹ δ¹ |
| I-4 | R and R† | v8's one frozen R (hash-checked), G_k for the mean of R†, detached, on v · k4mask | the call; no R parameter trains |
| I-5 | Compensated forget | `comp_add` (TwoSum, fp32 carry, mask r·Δt < 2⁻¹⁶); r_lo makes the mask live on slow variables | `lin_scan` uses it |
| I-6 | The absence flow | one per-life bit, the chain's existing `gap_rates` slot (no new u slot), read by the body as rest ↦ moves, held ↦ only fades | `cfg.body_dt` |
| I-7 | Gap flag, Δt, Δt_blind | as v7-9; the body family gets its own Δt_blind scalar | input bit to MLP_b |
| I-8 | Host-carried state | ζ, the TwoSum carry, the window buffer [B, 3000, 2, 130] fp16 (+ gap, Δt), the ring (J-b1); reset at a life's birth only | `body_birth` |
| I-9 | Phase 0b | §2's body tests before J-b1's or J-b2's gate; never before the first C/slot run | the tests |
| I-10 | v12 B.4 gate prerequisites | the body list: `body.*` tests, `guard.body_p3`, and the alive conditions of §8.2 at gate scale | the list |
| I-11 | Route registry (v12 B.7) | rows B1–B11 (§9.3), each with its test | the guards |
| I-12 | Configuration table (v12 B.10) | the absence-flow row gains the body's values; the stance column gains "EM4 body: both, settable" | §9.1 |
| I-13 | Counts for v12's table | J-b2 strong 638, weak 518; J-b1 strong 451, weak 331 | §Count |
| I-14 | Budget rows | §7.3's full, lean and adder rows, both columns | §7.3 |

### 5.2 Interface to EM2 (Principle 3 hosted)

- **The body has no stored rows of his.** It holds ζ¹ (her law on his frames) and, standalone, a ring of input records. So its rows are:
  - **weak:** his raw ĝ¹;
  - **strong:** ĝ¹ = m¹ ⊙ R†∘R(f¹, m¹) wherever his frames enter (her rates, his seat's rates, ring values, δ¹);
  - **complete:** identical to strong for the body (nothing of him is stored raw).
- `p3_form` is set by the fidelity rule with every other reader, never by loss. The body takes the life's row and has no flag of its own. EL4's `body_input` flag is withdrawn into this bundle.
- **Under W3:** Π's his blocks are zeroed by v8, and δ¹ is not one of them, because it is a function of his reading only. `guard.body_p3` checks it with the map not held fixed.

### 5.3 Interface to EM3 (J-ae: her acts on a body, inside the chain)

**J-ae is EM3's display and count.** This file's side:
- **(1·b) unchanged.** Her own-seat input ĝ⁰ is **her sensed frame**: on Seamless the recorded person in her seat; live, her rendered frame. It is never her command, never the twin's act, and never a candidate frame.
- **ĝ is detached from every act head** (`body.act_detached`). No gradient runs from the forecast loss through ζ, δ or the read into the act head's parameters by way of her own frames. Such a gradient would train acts by their effect on her body: a learned act-valuing route, the ground of L27 and `seek.forecast`.
- **Exports:**
  1. δ⁰_t(𝒯), realised, [B, 7, 8];
  2. **the need-free read:** (3·b) at δ⁰ ≡ 0 with δ¹ kept. By `body.satiation_exact` it is one function at two arguments (CCEH1's ruling). Because the chain's writes never see δ, it uses the same chain state, with no second state and no lived-state proxy. This is what EM3's `twin = need_free` reads. At w_δ¹ = 0 it is v8's chain primary read bit for bit.
- **The route by which an act of hers can move ζ** (CCEL1, slot EM4), written and not wired:
  - **realised:** act → her rendered frame → her sensed frame ĝ⁰ → MLP_b → ι⁰, ℓ⁰ → ζ⁰ → δ⁰ → her next read. This route exists by construction, because her own features are inputs. It is route B10 (§9.3).
  - **not wired:** any evaluation of (1·b) or (2·b) at a candidate act (B1, B4), any gradient from δ into acts (B10), and any value on EM3's direct effect D (B4). The loop "body → act → body" is therefore representable as lived dynamics, while nothing selects an act by it.
- **ϑ_N:** δ⁰ is the source of its need-driven argument (the act minus its need-free twin). The site, its levels and `theta_scope` are EM3's. This file wires nothing to ϑ_N.
- **The absence flow:** one draw per life for the chain and the body, which J-ae inherits.
- **Length contribution:** (1·b) 251 tokens (strong) or 131 (weak). The read additions are +139 tokens over v8's line (3) (156 → 295). EM3's act head and re-entry come on top of these.

### 5.4 J-b3 and other hosts

- J-b3 (inside S or C) is four lines and not offered (CCEL1 R2).
- The body inside EM6's `second = ttt` or EM5's path would also be four lines; neither is proposed.

---

## 6. Comparison with existing operations

| Operation | What EM4 shares | What EM4 can represent or learn that it cannot, or why EM4 is not just it |
|---|---|---|
| **Attention** | J-b1's read is softmax attention over 60 s of lived records; in J-b2 the need adds to the chain's read key | the query is a learned, bounded, satiable deficit. At satiation the query is exactly 0 and the read is the need-free one. No attention layer has a state that saturates, or a read that switches itself off exactly |
| **SSMs (S4, S4D, Mamba), LRU** | (1·b) is an input-dependent diagonal linear recurrence with an exact zero-order hold; rates in log space as LRU's exponential parametrisation and Mamba's log-uniform Δ initialisation | the state is confined to (0, 1) with two positive rates and a balance point σ(log ι − log ℓ) that moves with context; its only read is a ramp exactly zero above a learned level, reaching key and precision only. **A difference of form, not capacity** (CCEL1); the free-latent control prices it |
| **Linear attention, fast weights, DeltaNet** | nothing is written by outer products | EM4 is a regulator that keys a memory, not a memory |
| **LSTM, GRU** | sigmoid-bounded quantities | ζ does not feed itself (outside the `rates_read_state` arm), and it reaches outputs only through key and precision |
| **NTM, DNC** | a content-addressed read | the read key is the body's deficit, not content: need chooses what is recalled |
| **Kalman and Bayesian fast weights** | a precision in the read | EM4's precision change is need-driven and bounded (≤ 16×); it sits beside v8's evidence-driven certainty, not in its place |
| **Truncated BPTT with burn-in (R2D2)** | the window | the window is restricted to the body's linear scan, whose cost is negligible, so slow rates get long credit without carrying gradient through v8's map |
| **Homeostatic RL** (Keramati and Gutkin 2014; HRRL 2025) | a drive zero at satiation and growing with distance; anticipation | **no reward, no action, no given setpoint, no given outcome.** The variables, satisfiers and satiation levels are learned by prediction. Drive reduction is never a loss term |
| **Active-inference interoception** (Seth 2013; Pezzulo et al. 2015; Tschantz et al. 2022) | precision set by the body | they observe a body signal; EM4 observes none and learns the level ξ. Their effector half is absent here and waits for J-ae, unwired |
| **v8** | the chain, read, context and loss | no v8 state is bounded and satiable, and no v8 read is keyed by anything internal but context |

**What is new against EL4:** credit for slow timescales by a body-only window; one input function that keeps his raw values out of every body reader under the strong row; a gate bounded by its parametrisation; and the act route written but not wired.

---

## 7. Recipe, baselines, budget, memory

### 7.1 Recipe

- **Phase 0b:** §2's tests on the card. `mem.reserved` for J-b1 and J-b2 with the window buffer and one forced gap step inside it. κ̂ on the real iterator. Cost +0.2–0.4 data-centre h.
- **Main phase:**
  - every operator row drawn as v12 draws it;
  - **the absence flow drawn ½ / ½ per life, one value for chain and body**;
  - the K4 phase as v12;
  - the Principle-3 row as the fidelity rule books it (strong is the live arm; weak is booked beside it).
- **No curriculum on the ramp:** the leak runs the whole run. Rates start slow (log-uniform 30 s – 1 h).
- **Optimiser and precision:** AdamW on v12's schedule. MLP_b, the rates, ζ and the deficit in fp32 with TF32 off (`num.no_tf32`). bf16 only inside v8's one autocast region. The window via `lin_scan`, with two-level checkpointing over segments of 600 frames.

### 7.2 Baselines (all with the same data, loss, rows and window)

- **The no-body reader** (`body.nest_reader`), at equal parameters: the decisive comparison for J-b1.
- **v8's chain primary** (`body.nest_chain`): the decisive comparison for J-b2.
- **The free-latent control** at equal n and parameters: z_t = e^{−Δt k} ⊙ z_{t−1} + (1 − e^{−Δt k}) ⊙ B_t ĝ_t. It is signed and unbounded, uses the same log-space rates, the same window and the same ĝ, and enters the key, a signed gate exp(W tanh z) **and** the decoder context, so it may shift means. It is the "just another latent" form.
- **Precision-only** (W_Q = 0) and **query-only** (gate off).
- **n ∈ {4, 16}** against 8.
- `his_body = off` (w_δ¹ = 0).
- **The gap-blind cell.**
- **Gate scale only:**
  - `window = off` (L_b = L, EL4's credit);
  - `rate_space = linear` (EL4's sigmoid rates);
  - `rates_read_state`;
  - `gate_sign = free`;
  - ξ_max = 0.5 (run only if a variable's satiated share is below 1 %).
- The harness's GRU, Mamba-2 and matched SSMs.

### 7.3 Budget in both hardware classes (GPU-hours; private arithmetic, not evidence)

**Basis:**
- one epoch per full run; gates at 20 %;
- **J-b1 per epoch 1.4–2.6 data-centre h (central 2.0):** EL4's 1.2–2.2 × 1.2 for the window and R†;
- **J-b2 per epoch:** the chain's 4.0–8.9 × 1.05;
- **no-body reader** 1.0–1.9;
- **home card:** × κ 1.3 / 1.6 / 2.0 (the chain at κ_chain 1.5 / 1.75 / 2.0), replaced by phase 0's κ̂_type.

| Item | Runs | Data-centre range (central) | Home central at κ 1.3 / 1.6 / 2.0 |
|---|---|---|---|
| J-b1 strong, 2 seeds; weak, 1 seed | 3 | 4.2–7.8 (6.0) | 7.8 / 9.6 / 12.0 |
| Free-latent control, 2 seeds | 2 | 2.8–5.2 (4.0) | 5.2 / 6.4 / 8.0 |
| No-body reader; precision-only; query-only | 3 | 3.8–7.1 (5.5) | 7.1 / 8.7 / 10.9 |
| n = 4, n = 16; `his_body = off`; gap-blind cell | 4 | 5.6–10.4 (8.0) | 10.4 / 12.8 / 16.0 |
| Gates of the 12 (20 %) | — | 3.3–6.1 (4.7) | 6.1 / 7.5 / 9.4 |
| Gate-scale arms (window off, linear rates, `rates_read_state`, `gate_sign = free`, ξ_max = 0.5) | 5 × 0.2 | 1.4–2.6 (2.0) | 2.6 / 3.2 / 4.0 |
| **J-b2 strong**, one full run and its gate (v8's chain primary is the harness's own run) | 1 | 5.0–11.2 (8.2) | at κ_chain 1.5 / 1.75 / 2.0: 12.3 / 14.4 / 16.4 |
| Evaluation passes and probes | — | 1.0–2.0 (1.5) | 2.0 / 2.4 / 3.0 |
| Phase-0b additions | — | 0.2–0.4 (0.3) | 0.4 / 0.5 / 0.6 |
| **Full set** | 13 | **27–53 (≈ 40)** | **≈ 54 / 65 / 80 h; ≈ 2.7 days at κ 1.6** |
| **Lean set:** J-b2 strong + gate; J-b1 strong, free-latent control, no-body reader, gap-blind cell (1 seed each) + gates; evaluation; phase 0b | 5 | **12–25 (≈ 18.5)** | **≈ 26 / 31 / 37 h; ≈ 1.3 days** |
| **Adder only:** J-b2 strong + gate, on a set that already runs v8's chain primary | 1 | **5.7–12.0 (≈ 9.0)** | **≈ 16 h; ≈ 0.65 day** |

- **Data-centre days:** full ≈ 1.7, lean ≈ 0.8, adder ≈ 0.4.
- The lean set is larger than EL4's (≈ 9) because it now includes the hosted form the slot asks for. The adder alone matches EL4's lean.
- **No set is proposed for the first wave here.** The final set is the operator's.

### 7.4 Memory on a 24 GB home card (private arithmetic, not evidence)

| Run (B, L; structure) | Allocated (GiB) | Reserved est. | Headroom with a display / headless | Data-centre (80 GiB) |
|---|---|---|---|---|
| J-b1 (64, 600; single-level; window two-level) | 5.8–8.8 | 6.1–10.2 | ≥ 12.3 / ≥ 13.3 | fits |
| **J-b2, chain m = 6 (64, 600; two-level 50/7; gap bucket; window)** | 13.2–15.5 | ≤ 18.2 | **≥ 4.3 / ≥ 5.3** | fits |
| J-b2 at chain m = 8 | — | — | **not offered**: ≥ 1.5 with a display at B = 48, below v8's 1.8 rule | fits at 64 |

- **The body's additions:**
  - the window buffer, ≈ 0.10 GiB;
  - the recompute's transient per 600-frame segment, ≈ 0.15 GiB;
  - ζ, the rates and the scan over 3,600 frames, ≈ 0.05 GiB;
  - **≈ +0.3 GiB** in total.
- J-b1's ring scores: [B, L, L + W] fp32 ≈ 92–184 MB per chunk, recomputed. Per CCEL2, there is no chunking: one banded batched product.

---

## 8. Flags, alive conditions, logs and read-outs

### 8.1 Flags (none is an operator row; values listed without a starting value)

| Flag | Values | Chosen by |
|---|---|---|
| `body` | off, on | J-b1 is its own entrant; J-b2 is a hosted setting of v8's chain |
| `body_form` | satiable, free | **satiable is kept by Principles 2 and 6, never demoted by loss**; free is the control, its price reported |
| Principle-3 row for the body | weak, strong, complete (= strong for the body) | the fidelity rule with every other reader, never loss (§5.2) |
| `body_grad` | self, both | `self`, as R's rule; `both` is a test only |
| `his_body` | context, off | Rule A |
| `need_reach` | key + precision, precision, key | Rule A (D6 allows all three) |
| n | 4, 8, 16 | Rule A, at gate scale only |
| `rates_read_state` | off, on | Rule A at gate scale; on is labelled "not exact over gaps" (a zero-order hold at the last rates) |
| `gate_sign` | D6 (non-negative), free | **reported beside the D6 form, never adopted by loss** (CCEL3 m2) |
| `window` | 300 s, off | engineering; `off` is a gate-scale contrast |
| `rate_space` | log, linear | engineering; `linear` is a gate-scale contrast |
| r_b, r_lo, ξ_max, g_max, ε_g, L_b | 1 s⁻¹; 1/172,800 s⁻¹; 0.9; 15; 0.01; 3,000 | **engineering constants**, labelled, bites logged |
| `gap_carry` | clocked, blind | blind is a baseline cell, never adopted |

Rule A's ties on these arms are reported as ties with both kept. The K4 flip check covers every arm, as v12 runs it.

### 8.2 Alive conditions per variable (gate prerequisites in v12's B.4; CCEL3 m6, CCEL2 EL4-2)

1. **Satiates in data:** on held-out data, the share of frames with δ⁰_k = 0 at every window lies in [1 %, 99 %]. Below 1 %, the variable is labelled **"satiable in form, unsatiated in data"** and the ξ_max = 0.5 arm runs at gate scale. Above 99 %, it is labelled "always satiated".
2. **Gradient reaches it:** the share of variable k's backward signal that passes through the leak is logged. A variable whose signal is > 90 % leak at the gate is **dead in value** and is reported.
3. **Rates alive:** `body.rates_alive` at initialisation. At the gate, the learned time constants are spread, and r_lo's and r_b's bites (share of frames within 1 % of either bound in log k) are each ≤ 5 %.
4. **Gate and floor within bounds:** the share of channel-frames with gate ≥ 0.9 (1 + g_max), and the share where σ²_min binds after the gate, are each ≤ 1 %. Otherwise the constant is raised (engineering) and the gate re-run.

- **"Satiable" is never reported for a variable that fails condition 1.**
- **Dead variables are reported by count, never re-drawn silently.** n is re-chosen by Rule A only at gate scale.

### 8.3 Logs and read-outs

- **Logs:**
  - per variable, **sorted by median learned time constant**: the time-constant quantiles, the satiated share, the leak share, and the r_b and r_lo bites;
  - the gate's mean per channel group, and each column W̃^{·k}_π with the typical δ_k beside it;
  - under J-b2, the share of the read key moved by W_Q δ⁰;
  - ζ across gap steps under each absence-flow value;
  - the route shares of his inputs into her intake per K4 reading;
  - the time constants at `window = off` against on.
- **Read-outs** (Principle 2: valence or arousal are read out, never set). These are probes on stop-gradient inputs that reach nothing:
  - the size of the body step;
  - the forecast change in total deficit, Σ_k (δ_k(τ₇) − δ_k(τ₁));
  - the share of satiated variables.

---

## 9. Operator rows, switches and routes (none decided here)

### 9.1 Rows that touch EM4

| Row | What EM4 does | Status |
|---|---|---|
| **`own.time`: absence flow** (CCEL3 m1) | `body_gap` **is** the absence-flow sub-row: rest ↦ **moves** (ζ relaxes toward the rest balance at the rest rates over the clocked Δt), held ↦ **only fades** (ζ unchanged across an absence; nothing of ζ is held content, so nothing fades). Under J-b2, **one draw per life** for chain and body; standalone, the body's own draw. Drawn ½ / ½, settable live, **no default**. Stance column: "EM4 body: both, settable" | neutral; not decided |
| **K4 and its readings; K4b** | his groups enter through m at `k4_write` (shares 0.4, 0.2, 0.4 as v12 draws them), and R reads v · k4mask. The word clause at factor 1; (iii)'s two forms inherited. **Labelled: "under (i) his covered groups leave her body's rates as well: broader than (i) on the rate part"** (CCEL3 m3). The narrower form, a covered copy of MLP_b's input as v8's `build_xw` (+36 k multiply-adds), is a written code path, labelled. K4b: his seat's ζ¹ conditions only | no reading chosen; the flip check covers every arm |
| **`omission.stings`** (CCEL3 m4) | **Placement sentence:** m and the presence bits are inputs, so his **absence** can move her body variables by learning. The **non-arrival of an expected change** has no place: the body holds no expectation of arrival, and no row separates non-arrival | no place for non-arrival; not decided |
| **`mourn.drains`, `partner_drain`, `partner_maps`** | ζ⁰ is never drained. ζ¹ carries from one partner to the next until his frames move it (no reset at a new partner; a reset would decide these rows by code). Placement fact | no place; not decided |
| **The singular evening** (`innovation_bound`, `keep_singular`) | the body writes no innovation and keeps nothing. r_b bounds how fast ζ can move at every level, "off" included: a timescale bound, not a surprise bound. Bite logged | labelled; no place |
| **Permanence floor; prior pull; the joint row** | ζ is not held content. Its relaxation to ζ* is the body's law, not the prior pull. **r_lo is a speed bound of the body law, not a floor level.** The floor and pull do not reach ζ (labelled). Under J-b2 they act on the chain as v8 | labelled; nothing decided |
| **Erasing or overlaying; `cause_birth`; `write_depth`** | not representable (ζ holds no content) | labelled |
| **ϑ_N** | no site here. δ⁰ is the source of the need-driven argument EM3's site uses under J-ae (§5.3) | not decided |
| **`attn.feeds`, `bond.any`** | no variable is the bond. **Context note kept:** any of his channels (under strong, through R†∘R) may become an intake of any of her variables by learning. If a variable came to behave like a social need, his attention alone could feed it unless masked. An input mask on his head group into that variable's intake would be where `attn.feeds` acts. **Not wired; no row added** | no place |
| **`ache.ages`** | δ reads the present ζ and its forecast, never the deficit's history | no place |
| **`seek.forecast`, L25, L27** | every route guarded (§9.3) | not decided |

### 9.2 Switches with no place in EM4 (kept)

These have no config entry, slot, flag or code path in EM4:
- `hostile.binds`, `bond.any`, `detach`, `letgo.operator` (and `letgo.floor`), L25, L27, `protest.valued`, `ache.ages`, `mourn.drains`;
- `omission.stings` (beyond the placement sentence), `attn.feeds`, `disclose.valued`, K4b beyond conditioning, K9/Q36, `send_snippets`;
- the habit exponents, guests' templates, `cause_birth`, `partner_maps` (beyond the placement fact);
- erasing or overlaying, `keep_singular`, the prior pull on means, any permanence floor on ζ.

`own.time` has the absence flow only, as a drawn sub-row. ϑ_N has no site in EM4.

`rows.no_place` checks that no listed switch has a path in EM4's modules. **No default is labelled as chosen anywhere in this file.**

### 9.3 `seek.forecast`: every route to the forecast handle, guarded

Every route is private to the body module and carries one label: **"encodes no act path; broader than off; not the record's direct-effect form."**

| Route | What it would be | Guard |
|---|---|---|
| **B1** | δ or ζ at counterfactual inputs of hers | `guard.body_no_counterfactual`: (1·b) and (2·b) have no public caller; inputs come from the iterator only |
| **B2** | ∂δ/∂ĝ⁰ used anywhere but the training loss | `guard.body_grad_consumers` |
| **B3** | ζ¹ or δ¹ at counterfactual frames of hers | `guard.body_no_counterfactual` (seat 1) |
| **B4** | δ as a score of candidate frames from any generator (EM3) or planner; a value on EM3's D | `guard.body_no_scorer`: no function takes candidate frames and returns δ |
| **B5** | the read at a counterfactual δ⁰ | the query only from the realised δ⁰ (`guard.body_query_realised`); the one exception is B8 |
| **B6** | (1·b) over a counterfactual Δt | Δt only from the schedule; Δt_blind has no public caller |
| **B7** | J-b2's read key at a counterfactual δ | as B5 |
| **B8 (new)** | the need-free read (δ⁰ ≡ 0) | `guard.body_need_free_only`: the literal zero is the only non-realised argument; it is computed under no-grad and consumed only by EM3's twin and by `body.satiation_exact` |
| **B9 (new)** | the window recompute fed anything but buffered realised ĝ | `guard.body_window_realised` |
| **B10 (new)** | gradient from the body into an act head through her sensed frame; her act's effect on ζ used as a value | `body.act_detached`; no function returns ζ for a frame that was not sensed |
| **B11 (new)** | R† applied to a candidate frame of his or hers to feed the body | joins v12's R7-s and D10: R and G_k callable only on recorded frames (`guard.reading_callers`) |

No route computes the record's direct-effect form. EM3's D stays unwired and has no value here.

---

## 10. Ablation predictions (stated before any run; not evidence)

1. **Satiated frames carry no body effect.** Any loss gain over the no-body reader (J-b1) or the chain primary (J-b2) concentrates on frames with δ⁰ > 0. A gain spread evenly comes from width, not from the body.
2. **The window, not the parametrisation, revives slow variables.**
   - With `window = off`, learned time constants collapse below ≈ 60 s under either `rate_space`.
   - With the window on, `rate_space = linear` and `log` differ by less than seed noise in loss and in the spread of time constants.
   - If log space alone revives slow variables at `window = off`, CCEL2's mechanism is right and this file's re-derivation is wrong.
3. **W_Q = 0 (precision only):** if the key matters, the loss difference sits at the 2–30 s windows on unsatiated frames.
4. **Gate off (key only):** if the gate matters, the mean z² per channel group is further from 1 on unsatiated frames without it. Calibration carries the difference, not mean error.
5. **`body_form = free`:** if the free latent beats the satiable form beyond seed noise, its advantage sits where it shifts the decoder's mean, which D6 forbids. That is Principle 6's price, reported. If they tie, the form is free.
6. **Absence flow, moves against only fades:** the difference sits in the first windows after a gap. Its sign is a fact beside `own.time`, not a reading of it.
7. **n = 4 against 16:**
   - If the body is used as a generic latent, loss improves steadily with n and the satiated share falls.
   - If it is used as a few regulated balances, loss saturates by n ≈ 4–8 and the satiated share stays inside [1 %, 99 %].
8. **Strong against weak:** the strong row costs most on his own channels' forecasts (his frames reach her body only through her own generator); her own channels' forecasts change little.
9. **`rates_read_state`:** a gain beyond seed noise means a variable's filling or draining depends on its own level. The arm stays labelled "not exact over gaps".

---

## 11. Ingredients, and what was left out

**Used** (cited to the X-files, and through them to their reports):
- **X1 K1:** needs act only through a memoryless overlay; stored state sees a need-free copy.
- **X2 I23:** the deficit acts only at read time; the carried state never reads it.
- **X2 I25:** a bounded, satiable deficit with smooth ramps, with its law learned.
- **X3 D6:** need may scale precision or key a read, never shift a mean. The gate now has a bounded parametrisation.
- **X3 C4:** affect as reads (the probes).
- **X3 D1:** the multi-horizon likelihood of both people.
- **X3 A7:** the ring.
- **X3 B7:** a gap is one exact step.
- **v8 (EL1's v7 as EM1 amends it):** line (3), (1·ch), `inputs.clean`, m, TwoSum (v7-5), R (v7-2), the gap-blind definition (v7-9), the absence-flow sub-row (v11 B.5), the K4 machinery, the route registry.
- **EL2's W3 (Π mask, her rows only) and W5 (R†∘R at one frame).**
- **EL3's twin as one function at two arguments** (CCEH1's ruling), for the need-free read.
- **From the field (from memory, labelled):** LRU's exponential decay parametrisation; Mamba's log-uniform Δ initialisation; R2D2's burn-in.

**Left out, deliberately:**
- I25's hand-set law, and K1's caveat that the need dynamics stay innate: they are learned here.
- I24, the efference copy of her need-free act: EM3's slot.
- I26, the stake, a counterfactual evaluation of δ: a route to the forecast handle (B1, B4).
- Drive-reduction reward: it would be a loss term rewarding satisfiers.
- A symmetric set point: replaced by the balance point and a one-sided ξ.
- Physiological, self-report and relationship targets.
- A body term in x or in any write.
- EL4's sigmoid rates and its annealed ramp: they are now the gate-scale contrasts `rate_space = linear` and `window = off`; the anneal is withdrawn.
- J-b3 and the body inside the chain with momentum (four lines each).
- Any gradient from the body into acts.

---

## 12. What could reach Claude

Nothing from this file. No fixed text for Claude is proposed. No ζ, δ, rate, satiation share, probe value or label is written into a prompt. The forecast handle has no public door (§9.3). How the body's state might change how Claude processes, without numbers or words (Principle 4), is not opened here. `send_snippets`, K9 and Q36 stay undecided.

---

## 13. Every objection the EL critics made against EL4, with its repair and where it sits

| # | Critic | Objection | Repair | Where |
|---|---|---|---|---|
| 1 | CCEL1 R2 | (1·b) is an equation, not a primitive, so J-b3 is four lines | accepted. J-b3 is not offered; the hosted form is J-b2 in the chain (three lines); J-b1 stands alone | §Count; §5.4 |
| 2 | CCEL1 EL4-m1 | annealing the leaky ramp to exact zero makes satiation absorbing | the value stays exact and the gradient leaks (ε_g = 0.01) for the whole run; the leak share is logged; alive condition 2 | where-list (2·b); §2 `body.leak_value_exact`; §8.2 |
| 3 | CCEL1 EL4-m2 | ζ is monitored, not regulated, and cannot depend on its own level | `rates_read_state` as a labelled arm at gate scale, "not exact over gaps"; prediction 9. "To regulate" through acts is J-ae's, with the act route written and not wired | §The three equations (arms); §8.1; §5.3 |
| 4 | CCEL1 EL4-m3 (i) | under the strong form, the ring records carry his raw frames into Π | ĝ, one input function: his half is R†∘R for the rates, ring values, ζ¹ and δ¹; `guard.body_p3` | (1·b); where-list; §5.2 |
| 5 | CCEL1 EL4-m3 (ii) | R costs ≈ 88 tokens, so J-b2 with readings is ≈ 543 | R written inside (1·b). J-b2 strong is printed at 638 and compared with 543 | §Count |
| 6 | CCEL1 EL4-m4 | the n variables are exchangeable, and W_π trades scale with δ | variables reported sorted by learned time constant; W̃_π = (g_max/n)σ(W_π), so every column is on one bounded scale (δ ∈ [0, 1] already) | where-list (3·b); §8.3 |
| 7 | CCEL1 (field) | a settling-point model with no effector | labelled. The effector half is J-ae's (EM3), and the route by which an act moves ζ is written and not wired | §5.3; §6 |
| 8 | CCEL1 (slot) | write, without wiring, the route by which an act of hers could move ζ | route B10: realised re-entry through her sensed frame; detached from the act head; no counterfactual evaluation | §5.3; §9.3 |
| 9 | CCEL2 (coding) | EL4 cites v6's bf16 carry; take v7's TwoSum with an fp32 carry | v8's `comp_add`, fp32 carry, under v8's mask (live on slow variables because of r_lo) | where-list (state); I-5 |
| 10 | CCEL2 EL4-1 | sigmoid rates freeze slow timescales at initialisation | **log-space rates adopted**, with the re-derivation: the slow tail was already exponential (d log k/da ≈ 1); log space gives ≈ 2.5× and uniform conditioning. **The binding cause is the 60-s detached chunk; repaired by the body window (300 s)**, which lifts the slow-to-fast credit ratio from ≈ 0.03 to ≈ 0.4. `body.rates_alive`; contrasts at gate scale; prediction 2 | (1·b); §3.3; §2; §7.2; §10 |
| 11 | CCEL2 EL4-2 | dead variables and the satiation trap; ζ's initial value unstated | ζ at birth = the rest balance; alive conditions 1–3 as gate prerequisites; dead variables reported by count, never re-drawn silently; n by Rule A at gate scale only | where-list (state); §8.2 |
| 12 | CCEL2 EL4-3 | the precision gate is unbounded | entries in (0, g_max/n), so the gate is ≤ 1 + g_max = 16 by construction; v8's variance floor applied after the gate; bites logged | (3·b); §2 `body.gate_bound`, `body.floor_after_gate`; §8.2 |
| 13 | CCEL2 EL4-4 | gap steps and all-invalid frames share an input | the gap bit into MLP_b; `body.gap_bit` | (1·b); where-list (inputs) |
| 14 | CCEL2 EL4-5 | does the ring attention need chunking? | no: one banded batched product; the body's window is a linear scan | §1.3; §7.4 |
| 15 | CCEL2 (gaps) | what it learns across gaps is mostly "short gaps" | labelled in §4. The window now carries credit across gaps inside 300 s; the gap law stays labelled | §3.4; §4 |
| 16 | CCEL2 (slot) | state the EL3 join's count | J-ae is EM3's display: three lines by CCEL3's construction. This file's contribution is printed: (1·b) 251/131 and +139 on v8's line (3) | §5.3 |
| 17 | CCEL3 m1 | `body_gap` must be the same absence-flow sub-row as the chain's | `body_gap` **is** the absence flow (rest ↦ moves, held ↦ only fades); one draw per life under J-b2; stance column "both, settable"; no default | §9.1; I-6, I-12; `body.one_absence_draw` |
| 18 | CCEL3 m2 | the precision gate's sign is fixed | `gate_sign = free` arm (signed, bounded, 1 at δ⁰ = 0), reported beside the D6 form, never adopted by loss | §The three equations (arms); §8.1 |
| 19 | CCEL3 m3 | K4 on intake: a rate, not a per-moment weight | label "broader than (i) on the rate part"; the covered-copy path written, labelled; no reading chosen | §9.1 |
| 20 | CCEL3 m4 | `omission.stings`: his absence can move her body | placement sentence added: absence moves it by learning; non-arrival has no place | §9.1 |
| 21 | CCEL3 m5 | ζ¹ carries one partner's body into the next | kept as a labelled placement fact; no reset written | §9.1 |
| 22 | CCEL3 m6 | the alive check should be a gate prerequisite in v12 | alive conditions 1–4 sent to v12's B.4 (I-10) | §8.2; §5.1 |
| 23 | CCEL3 (ruling O3) | is satiation hand-coded? | ruled innate form, not derived; kept so. The engineering constants are labelled with their bites | §3.2; §8.1 |
| 24 | CCEL3 (rows owed) | new-field rows owed when booked: `body_gap` on the absence flow; routes B1–B7 | both sent to v12 (I-11, I-12); routes extended to B11 | §5.1; §9.3 |
| 25 | CCEL3 (context note) | `bond.any`, `attn.feeds`: any of his channels may feed a social-need-like variable | kept verbatim as a placement fact; no mask wired; no row added | §9.1 |
| 26 | CCEL1, CCEL3 (J-ae) | the need-free twin needs body variables, without a lived-state leak | the need-free read at δ⁰ ≡ 0 on the same chain state (writes are need-blind), one function at two arguments, B8 | §5.3; §9.3 |

---

## 14. Open items (none is an operator question)

- **Open for the critics:**
  - CCEM1: whether the gradient leak and the `rates_read_state` arm must be counted in the displays (+28 and +8 tokens; this file counts neither, and says so);
  - CCEM1: whether R†∘R inside (1·b) is the right strong form for his seat's own slot, against a 48-wide reading (≈ 12 tokens shorter, but his seat's input would differ in shape from hers);
  - CCEM2: whether L_b = 300 s is enough, at its +7 % step cost on J-b2;
  - CCEM3: whether `body_gap ≡ absence flow` with one draw per life is faithful under J-ae.
- **Decided by measurement, not by loss:** κ̂ per run type; the bites of r_b, r_lo, g_max, σ²_min and the leak; the satiated share and the alive conditions per variable; the spread of learned time constants.
- **Joins proposed, not written here:** J-ae (EM3's display, with this file's side in §5.3).

No experiments, training or simulations were run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
