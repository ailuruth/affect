# EN4: body variables on the absence clock (EM4 deepened; one body map for both seats; standalone and inside the chain)

## Count and length, first

- **Count: three display lines in every form offered here.** The primary form is **J-b2 on v8/v9**: v8's chain line (1·ch) unchanged, the body step (1·b), and v8's read with the body (3·b). The standalone form J-b1 is (1·b), (2·b), (3·b). No form has a fourth line. J-b3 (the body inside S or C) stays four lines and is not offered.
- **Counting convention.** CCEB1's as kept through CCEM1: one rule on a stacked state counts once; a recurrence or a selection that changes state is an equation; a ring buffer, a running normaliser and a stated MLP are primitives; a closed form fixed entirely by a displayed line counts inside the line that uses it; **R is counted once per setting, inside a line that reads it** (CCEM1 ruling R2). Tokens are CCEH1's len.py as CCEM1 ran it, copied unchanged to /tmp/claude-0/EN4/len.py and run over EM4's displays and this file's. EM4's figures reproduce exactly (92 + 251 + 295 = 638). This is a private count, not evidence.

  | Line set | EM4 | **EN4** | Change |
  |---|---|---|---|
  | (1·ch) chain (v8, unchanged) | 92 | **92** | identical |
  | (1·b), strong row | 251 (her raw, his R†∘R) | **237** (R†∘R on both seats) | **−14 (−5.6 %)**: one map for both seats, written once (CCEM1 EM4-S1) |
  | (1·b), weak row (raw on both seats) | 131 | **131** | identical |
  | (2·b) deficit (standalone only) | 54 | **54** | identical |
  | (3·b) read in v8 | 295 | **295** | identical |
  | (3·b) standalone read | 146 | **146** | identical |
  | **J-b2 on v8, strong** (1·ch) + (1·b) + (3·b) | **638** | **624** | **shorter: −14 tokens, −2.2 %** (CCEM1 priced this repair at 624; reproduced) |
  | J-b2 on v8, weak | 518 | **518** | identical |
  | **J-b1 standalone, strong** | 451 | **437** | shorter, −3.1 % |
  | J-b1 standalone, weak | 331 | **331** | identical |
  | `rates_read_state` arm (own arm only, CCEM1 R6) | 646 | **632** | shorter, as the primary |
  | `body_map = reading` contrast (the 48-wide reading on both seats; gate scale) | — | **602** (CCEM1 wrote it at 590 in a terser form) | a contrast, not the filed form (§1.4) |

- **In short: three equations; shorter than EM4.** The hosted strong form goes from 638 to 624 tokens (−2.2 %); every other row is identical. The other repairs of this round (the reset at a life's birth, the body's step on the operator's clock, the staleness log, the alive conditions on real streams) are where-list items, tests or logs, and change no token.
- **Two items kept out of the display, with their inline price, so that CCEN1 can rule.**
  - **The body's step time.** Δt^b_t = Δt_t (1 − 𝟙^gap_t 𝟙^held_u), where Δt_t is v8's own step time (the chain's, from `absence_clock`). It is a schedule fact, exactly as v8's Δt_t is not displayed in (1·ch). Written inline in (1·b) it would cost **+33 tokens** as a separate definition, or about +20 if substituted for Δt^b_t (J-b2 ≈ 644–657).
  - **The reset at a life's birth.** ζ^p_{t−1} ← (1 − b_t) ζ^p_{t−1} + b_t ζ*_∅. It is an initial condition, the same standing as v8's `tree_where(inp.reset, W.init_state(), st)`, which no v8 line displays. Inline it would cost **+31 tokens**.
  - Neither changes the operation's count; both are pinned by tests (§2).
- **Not counted, as ruled:** the gradient leak (+28; CCEM1 R6: a training device that changes no value).

---

## The three equations

**J-b2: the body inside v8's chain, strong row (primary).** (1·ch) is v8's line, unchanged; it is repeated so the count can be checked. (3·b) is EM4's read, unchanged.

$$
\textbf{(1·ch) chain}\qquad U_t=\mathcal Y_\tau\Big(\underbrace{e^{-\Delta t_t\lambda}\odot e^{\Delta t_t\,L_t}\,U_{t-1}}_{\bar U_t}+b_t\otimes\sum_i\operatorname{diag}\!\big(\varsigma^i_t\odot\beta^i_t\odot m^i_t\odot\big[y^i_t-(\bar M_t\odot A^i_t)\mathbf 1_K\big]\big)\hat A^i_t\Big),\qquad \bar M_t=W_0+\omega^{\top}\bar U_t
$$

$$
\textbf{(1·b) body}\qquad \zeta^p_t=\zeta^{*p}_t+\big(\zeta^p_{t-1}-\zeta^{*p}_t\big)\odot e^{-\Delta t^b_t\,(\iota^p_t+\ell^p_t)},\quad \zeta^{*p}_t=\iota^p_t\oslash(\iota^p_t+\ell^p_t),\quad (\iota^p_t,\ell^p_t)=r_{\rm lo}\,\big(r_b/r_{\rm lo}\big)^{\sigma(\mathrm{MLP}_b[\,\hat g^p_t;\ \hat g^{\bar p}_t;\ \mathbb 1^{\rm gap}_t\,])},\quad \hat g^p_t=\Big(m^p_t\odot\textstyle\sum_k\tilde q^p_kG_k(\hat z^p),\ m^p_t\Big),\ (\tilde q^p,\hat z^p)=R(f^p_t,m^p_t),\quad R(y,v)=\Big(\tilde q,\ z_0+\textstyle\sum_k\tilde q_k\,\kappa_0\odot\tilde E_k\big(\tfrac{\varpi}{\langle\varpi\rangle_v}\odot v\odot(y-g_k)\big)\Big),\ \tilde q=\operatorname{softmax}_k\!\Big(\log\pi_k-\tfrac{\psi}{2\bar F_v}\mathbf 1^{\top}\big(\varpi\odot v\odot(y-g_k)^{\odot2}\big)\Big)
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

**Weak row of (1·b)** (raw frames on both seats; the Principle-3 weak form, booked beside the strong one under the fidelity rule; already seat-symmetric, unchanged from EM4):

$$
\textbf{(1·b) body}\qquad \zeta^p_t=\zeta^{*p}_t+\big(\zeta^p_{t-1}-\zeta^{*p}_t\big)\odot e^{-\Delta t^b_t\,(\iota^p_t+\ell^p_t)},\quad \zeta^{*p}_t=\iota^p_t\oslash(\iota^p_t+\ell^p_t),\quad (\iota^p_t,\ell^p_t)=r_{\rm lo}\,\big(r_b/r_{\rm lo}\big)^{\sigma(\mathrm{MLP}_b[\,\hat g^p_t;\ \hat g^{\bar p}_t;\ \mathbb 1^{\rm gap}_t\,])},\quad \hat g^p_t=\big(m^p_t\odot f^p_t,\ m^p_t\big)
$$

**Labelled arms, differing from the lines above only inside a line** (gate scale; never adopted by loss alone):
- `rates_read_state`: MLP_b's input gains ζ^p_{t−1} (+8 tokens; J-b2 632). Two exact facts of the primary do not hold at this arm (§2, CCEM1 EM4-m1).
- `gate_sign = free`: the gate becomes exp((log g_max / n) tanh(W^r_π) δ⁰); signed, in [1/g_max, g_max], exactly 1 at δ⁰ = 0 (±0 tokens).
- `body_map = reading`: ĝ^p = (R(f^p, m^p), m^p), the 48-wide reading on both seats (602 tokens as written here). A contrast at gate scale for CCEM1 R7; it changes MLP_b's input width between the weak and strong rows, which is why it is not the filed form (§1.4).

### Where-list (symbols, shapes, constraints; changes from EM4 in bold)

- **Seats.** p ∈ {0 her, 1 him}; p̄ is the other seat. The same parameters run on both seats. His seat's pass never trains θ_b (`body_grad = self`, R's rule; `both` exists as a test only).
- **ĝ: one input function, one map, both seats (CCEM1 EM4-S1).**
  - **Strong and complete rows:** ĝ^p_t = (m^p_t ⊙ R†∘R(f^p_t, m^p_t), m^p_t) **for p = 0 and p = 1 alike**: each person's frame is replaced by the frame her own body would show for her reading of it (R's responsibilities and latent sent back through her own generator G_k, EL2's W5 form, the mean part of R† at one frame).
  - **Weak row:** ĝ^p_t = (m^p_t ⊙ f^p_t, m^p_t) for both seats.
  - **So in every row both slots of MLP_b, on both seats, receive one input type.** On her seat the slots hold (her projected frame, his projected frame); on his seat (his projected frame, her projected frame). The law is the same function of the same kind of argument in both places. EM4's strong row gave her seat (raw, projected) and his seat (projected, raw), so ζ¹ and δ¹ were the learned law evaluated off its training distribution.
  - **What her own seat pays:** under the strong row her rates read her own frame through R, so R's reconstruction error on her own frames enters her rates. It does not enter any forecast target (targets stay her and his cleaned raw features) and does not enter v8's chain writes. Its price is measured (§10, prediction 8) and logged as `R.recon_own` beside the body's results.
  - ĝ feeds MLP_b on both seats **and** the standalone ring records ĝ_i = [ĝ⁰_i; ĝ¹_i] ∈ ℝ²⁶⁰, **and** the window buffer. Under the strong row his raw values reach neither the rates, the ring values, ζ¹ nor δ¹ (`guard.body_p3`, kept).
  - The shapes are equal in every row (65 + 65 per seat), so MLP_b, W_K and W_V keep their sizes between rows, and strong and weak are compared at equal parameters.
- **Inputs per 100-ms frame:** f^p_t ∈ ℝ⁶⁵ (v8's `inputs.clean`: face_bs 52, head_deg 3, voice 9, log(1 + stt_word_emits)); m^p_t ∈ [0, 1]⁶⁵ (presence × validity × K4 at `k4_write` per group × `self_write`); 𝟙^gap_t ∈ {0, 1}, v8's gap flag, an input to MLP_b (a gap step and a frame with nothing valid stay different inputs).
- **Δt^b_t, the body's step time: v8's own step time, with the absence flow (CCEM3 EM4-m1, ruling 8). New.**
  - **Δt^b_t = Δt_t · (1 − 𝟙^gap_t 𝟙^held_u).** Δt_t is the value v8's `cfg.step_time` gives the chain at the same step: 0.1 s on a frame; on a gap step, `own.time`'s `absence_clock` κ_u(Δ) (raw Δ; warped α·Δ with α the operator's; stopped 0); under `gap_carry = blind`, the body family's own Δt_blind (v8-9's one gap-blind definition; a baseline cell).
  - 𝟙^held_u is the life's absence-flow bit read from u's absence-flow entry (the chain's existing slot; its name is the one v9 gives it, not `gap_rates`, which is Rule A's arm inside "moves"; CCEM2 item 8). "Moves" ↦ 0; "only fades" ↦ 1.
  - **Consequences, each exact by construction and pinned by `body.clock_row`:**
    - under "moves" the body relaxes over exactly the clocked absence the chain sees: raw, warped or stopped;
    - **"stopped" with "moves" equals "only fades" for the body** (ζ unchanged across the gap; reproduced in /tmp/claude-0/EN4/chk.py to 0.0, not evidence), matching v12's printed sentence for `leak_only`;
    - one draw per life sets the chain and the body (`absflow.one_draw`, kept); no cell mixes "chain moves, body held".
  - On the path family's lived clock (EM5's J-p2, `chain_time = lived`) the host's step time on an absence sub-step is Δc; the body reads it unchanged and does not step on the boundary sub-step (Δt^b = 0 there). This is the body part of CCEM3's join 3 and needs no new line.
- **The reset at a life's birth (CCEM2 Defect 1). New.**
  - b_t ∈ {0, 1} marks the first step of a new life in a stream (v8's `inp.reset`). **Before the step at t, ζ^p_{t−1} ← (1 − b_t) ζ^p_{t−1} + b_t ζ*_∅, and the TwoSum carry ← (1 − b_t) carry**, where ζ*_∅ = σ(log ι − log ℓ) at MLP_b(ĝ = 0, 0, 𝟙^gap = 1): the rest balance, a function of θ_b (EM4's birth value, kept).
  - In the scan this is an affine mask: with a_t = e^{−Δt^b_t k_t}, ζ_t = A_t ζ_{t−1} + B_t, A_t = (1 − b_t) a_t, B_t = a_t b_t ζ*_∅ + (1 − a_t) ζ*_t. The scan stays associative (chk.py: the affine form equals the sequential one to 1.4·10⁻¹⁵; the post-birth trajectory equals a fresh life's bit for bit; not evidence).
  - **Gradient:** A_t = 0 at a birth, so no loss after the birth sends gradient through the previous life's ζ, and the rates of pre-birth records receive none of it. Pre-birth records stay in the window buffer and the ring only as masked entries (`buf.alive`, ring scores −∞); the ring always holds the current frame, so its read is never empty.
  - The reset applies at the window recompute and the live step alike: a birth placed mid-chunk, mid-window or at a window's first record behaves as a fresh life.
- **No reset at a new partner** (kept; a reset would decide `partner_maps` and `mourn.drains` by code; §9).
- **R** is v8's one frozen body map (d = 32, K_R = 16 modules, hash-checked), called detached on v · k4mask as v8 calls it, **now on both seats**. G_k is a stated MLP 32 → 128 → 65; Ẽ_k, ϖ, π, z₀, κ₀, ψ, g_k = G_k(z₀) as in v8's (3·i). G_k's last layer runs with fp32 output wherever EN2 puts that numerics fix (CCEM1 EM2-m1); the body reads only the mean, so the fix changes nothing here beyond rounding.
- **State:** ζ^p_t ∈ (0, 1)ⁿ, n = 8 per seat, fp32, with v8's `comp_add` (TwoSum, fp32 carry, mask r·Δt < 2⁻¹⁶). At a life's birth ζ⁰ = ζ¹ = ζ*_∅. Standalone only: the ring 𝒲_t of the last W = 600 lived records ĝ_i (60 s, fp16), births masked. Training only: the window buffer of the last L_b = 3,000 records ĝ (fp16), with their gap flags, Δt^b and birth bits.
- **Rates, in log space** (EM4, kept): log ι, log ℓ ∈ (log r_lo, log r_b), affine in a sigmoid of MLP_b (261 → 128 GELU → 2n), fp32. r_b = 1 s⁻¹ and r_lo = 1/172,800 s⁻¹ are engineering constants, labelled, bites logged; r_lo is a speed bound of the body law, **not** a permanence-floor level. ζ* = ι ⊘ (ι + ℓ) = σ(log ι − log ℓ). Initialisation: time constants 1/k log-uniform on 30 s – 1 h, ζ* = ½.
- **(2·b)** and its inline copy in (3·b): τ over v8's seven windows 𝒯 (bin centres 0.1–60 s); ξ = ξ_max σ(θ_ξ), ξ_max = 0.9 (engineering, labelled); [·]₊ is exactly the ramp in value; the backward pass sees the leak ε_g = 0.01 on x < 0 for the whole run (not counted, CCEM1 R6).
- **(3·b):** the precision gate in [1, 1 + g_max] = [1, 16] by its parametrisation; v8's variance floor σ²_min after the gate; the gate is exactly 1 at δ⁰ = 0 (X3 D6); W_Q ∈ ℝ^{K×7n} adds to v8's read-key score before the sparsemax; δ¹ (his deficit under her law) enters Π as a 56-wide context block, a function of his frames only through R under the strong row.
- **x_t, the chain's writes, Â, the exponential and the leaks never read ζ or δ** (X2 I23; `body.write_blind`).
- **Exact facts by construction** (each pinned by a test, §2): ζ ∈ (0, 1) for any Δt^b and any rates; one step of Δt^b equals two of Δt^b/2 at constant rates **(primary only; not at `rates_read_state`)**; a gap step is exact over any clocked length at the rest rates **(primary only)**; stopped with moves equals only fades for the body; the post-birth trajectory equals a fresh life's; at δ⁰ = 0 the forward read is bit for bit the need-free read; J-b2 at W_Q = 0, the gate's code path off and w_δ¹ = 0 is v8's chain primary bit for bit.

---

## In words

- She carries eight slow numbers, each held between empty and full by two learned rates, intake and load, read from what both people's faces and voices are doing now. Each number is exactly as she would compute it for anyone: **both people's frames reach her body law in one form**, the frame her own body would show for her reading of it. EM4 fed her own frame raw and his projected, so the same law ran on swapped kinds of input on his seat.
- **A new life starts at rest.** Wherever a life begins in a stream, even in the middle of a training chunk, the body restarts at its learned rest balance and the previous life sends it nothing, not even gradient.
- **During an absence her body follows the operator's clock.** It relaxes toward rest over exactly the clocked time the rest of her state sees, raw, warped or stopped. Under "only fades" it is held still. Stopped with "moves" is the same as "only fades" for the body.
- What fills or drains each number, at what speed, and when it is "enough", are learned by forecasting both people's next minute, and by nothing else. When nothing lacks, her reading is exactly the need-free one. Need changes only which lived moments she recalls and how sure she is per channel, by at most 16 times.
- Training lets credit reach five minutes back through the body only. Rates up to about 5–10 minutes are learned from data. Slower rates are printed as "set by initialisation and the slowest rate bound", with the number that says so beside each variable.
- Seamless has no physiology, no real absences and no dates. These variables are slow, bounded, satiable quantities inferred from how two people look and sound; how they move over real hours away is innate form under a synthetic gap law, labelled so.

---

Designer EN4, round EN, 2026-12-22. Slot: row EN4 of op-round-EN/00-brief.md, **body variables on the absence clock**. It deepens EM4.

**Read:** the EN brief (its Rules for a design followed as written); problem-core-operation.md (the decision of 2026-12-21 last); brief.md at the repository root (Principles 2, 3 and 6 especially); report.md: the summary, the open list with its context notes (`own.time`, `bond.any`, `attn.feeds`, `mourn.drains`, the floor and pull) and Report 138; critic-CCEM1, CCEM2 and CCEM3 in full where they concern EM4, J-ae and the EN slots; EM4 in full; EM1 (v8 + harness v12): its lines, where-list v8-1 to v8-16, forward pass, B.2, B.4, B.5 and B.10; EM5's absence step (κ_u) for the lived-clock interface; the X-files X1–X3 for the ingredients.

**Not opened:** no data. training/data/README.md was searched for headings only; nothing was trained, simulated or run.

**Private checks in /tmp/claude-0/EN4/** (not evidence): len.py and cnt.py (CCEM1's, unchanged) over EM4's displays and this file's; chk.py (the reset as an affine scan mask against the sequential form and a fresh life; stopped + moves against held; k·L_b at 30 s, 10 min, 1 h and 1 day).

**Sources cited from memory, labelled as such:** Orvieto et al. 2023 (LRU, exponential parametrisation of decay rates); Gu and Dao 2023 (Mamba's log-uniform Δ initialisation, and per-sequence state resets when sequences are packed); Kapturowski et al. 2019 (R2D2's burn-in for truncated recurrent training); Blelloch 1990 (prefix sums for associative scans).

---

## 0. What changed from EM4, in one list

| # | Change | From |
|---|---|---|
| 1 | **One body map for both seats:** ĝ^p = R†∘R of each person's frame under strong and complete; raw on both under weak. J-b2 638 → 624 | CCEM1 EM4-S1 (serious); R7 |
| 2 | **The reset at a life's birth** in the scan, the carry, the window buffer and the ring; `body.reset_birth` at a birth mid-chunk, mid-window and at a window's first record | CCEM2 Defect 1 |
| 3 | **The body's step follows `absence_clock`:** Δt^b = Δt (1 − 𝟙^gap 𝟙^held), Δt v8's own step time (κ_u under "moves"); `body.clock_row`; stopped + moves = held | CCEM3 EM4-m1, ruling 8 |
| 4 | **Staleness of the window's start value logged** (fp64 replay from birth on four probe streams) | CCEM2 Defect 2 |
| 5 | **k̂·L_b printed per variable**, with three labels (trained; weakly trained; set by initialisation and r_lo) | CCEM1 EM4-m2 |
| 6 | **Drift of ξ − ζ* on always-satiated variables** logged beside the leak share | CCEM1 EM4-m3 |
| 7 | **`rates_read_state`:** its two broken exact facts labelled "primary only"; `body.rrs_ode` against an fp64 ODE solve to one day | CCEM1 EM4-m1 |
| 8 | **Alive conditions per variable measured on held-out real streams** and made a gate rule; a fifth condition, seat agreement | CCEM3 slot EN4; CCEM2 |
| 9 | **The label "trained on recorded self-seats; live input is her rendered frame (open-loop data, closed-loop use)"** | CCEM3 EM4-m3 |
| 10 | **§9 in two headings:** the record's no-place list (kept) and rows that act on the host, not on ζ (placement) | CCEM3 EM4-m4 |
| 11 | `attn.feeds` placement sentence restated: under strong, both people's head channels reach the body only through R | CCEM3 EM4-m5 |
| 12 | `need_reach` and `his_body` stay Rule A arms, reported per K4 reading through the flip check | CCEM3 EM4-m2 |
| 13 | The absence-flow slot named as v9 names it, not `gap_rates`; `body_input` a read-only alias of the `p3_form` bundle | CCEM2 items 7, 8 |
| 14 | **J-b2 priced with and without the chain in the set** | CCEM2 slot EN4 |
| 15 | Seamless table restated with the clock values, the reset and her seat's R error | brief row EN4 |

---

## 1. Parameters, state, inputs, outputs, cost

### 1.1 Parameters (rough; private tally, not evidence)

| Block | Shape | Count |
|---|---|---|
| MLP_b | 261 → 128 → 16 (fp32) | 35.6 k |
| θ_ξ | n = 8 | 8 |
| W^r_π (two forecast persons) | 2 × 65 × 8, through (g_max/n)σ(·) | 1.0 k |
| W_Q in J-b2 | K × 56 (K = 128) | 7.2 k |
| W_Q, W_K, W_V in J-b1 | 32 × 56; 32 × 260; 32 × 260 | 18.4 k |
| δ¹ into Π (J-b2), or ring summary and δ¹ into Π (J-b1) | 56 × Π's width, or 88 × 512 | ≤ 45 k |
| R, G_k (R†) | v8's frozen object, pre-fit once, now called on both seats | 0 trained here |
| **Body total, trained** | | **≈ 0.05–0.10 M** (unchanged) |
| **J-b2 (chain m = 6)** | chain 1.26 M + body | **≈ 1.31–1.36 M** |
| **J-b1 (v8's reader without the map + body)** | | **≈ 0.85–1.0 M** |

### 1.2 State and outputs

- **State:** ζ [B, 2, 8] fp32 with its TwoSum carry; J-b1's ring [B, 600, 260] fp16 with cached keys and values [B, 600, 64] and a birth mask; training only, the window buffer [B, 3000, 2, 130] fp16 with gap flags, Δt^b and birth bits (≈ 0.1 GB at B = 64).
- **Outputs:** (μ, σ²) for both people's 65 channels at seven windows, as v8; δ⁰ and δ¹ [B, 2, 7, 8], read by the read line, by detached probes and (under J-ae, EN3) by the act head; the need-free read (3·b) at δ⁰ ≡ 0, for EN3's twin only.

### 1.3 Cost per frame (both seats, B = 1, multiply-adds; private arithmetic)

- **Live:** MLP_b 2 × 36 k = 72 k; **R and R†'s mean on both frames ≈ 2 × 0.35 M = 0.7 M** (EM4: one frame, 0.35 M; R on his frame may be shared with v8's key under `key = inverse`); deficit and key addend ≈ 8 k; J-b1's ring ≈ 55 k. **≈ 0.85 M** (EM4 ≈ 0.5 M). J-b2 is the chain's 16–19 M + 0.85 M. Both fit a live 10-Hz budget on the Mac.
- **Training:** ĝ is computed once per frame, detached, and buffered, so R never runs in the backward pass or the window recompute. The window recomputes MLP_b on 3,600 records per 600-frame chunk. The body costs ≈ 0.45 M forward + backward per chunk frame plus ≈ 0.7 M forward-only for R. That is **≈ +9 % on J-b2's step** (EM4 +7 %) and ≈ +25 % on J-b1's (EM4 +20 %).
- **Scan:** because the rates never read ζ (outside `rates_read_state`), (1·b) with its reset mask is an associative affine scan; the rates for all 3,600 records come from one batched MLP call.

### 1.4 Which one map: R†∘R, not the 48-wide reading (CCEM1 R7)

Both are admissible (R7): R†∘R is a deterministic function of the reading, so the reading is never less informative, and it is cheaper. R†∘R is filed because:
- **equal widths with the weak row** (65 + 65 per slot), so the fidelity rule compares strong and weak at identical parameters; under the reading, MLP_b's first layer would differ between rows (48 + 65 against 65 + 65);
- **J-ae′ (CCEM1) uses ĝ(o) = (m ⊙ Σ_k q_k G_k(z), m)**, the same form, so EN3's body line and this one are one line;
- what the body reads stays in feature coordinates, so a probe can say which of her own channels fills a variable.

The reading form runs as the contrast `body_map = reading` at gate scale (602 tokens), its price reported beside the filed form, never adopted by loss alone.

---

## 2. Forward pass (30 lines) and tests

```python
# B streams; L=600 chunk; Lb=3000 body window (train only); seats 0 her, 1 him; n=8; T=7 windows; v8/v9 primitives reused
def body_step(inp, sch, st, W, cfg, u):                                     # pure: (inputs, schedule, state) -> (deficits, reads, state)
    zeta0, cz, buf, ring = st                                               # zeta0 [B,2,n] fp32 at window start (detached); buf [B,Lb,2,130]
    f, v = inputs.clean(inp.raw, inp.face_present, W.pop)                   # [B,L,2,65]; NaN pitch, absent face: value 0, v = 0; first
    m = lived.mask(v, u, cfg)                                               # presence x validity x K4 (k4_write per group) x self_write
    vk = m * W.k4mask(u)[:, None, :, None] if cfg.p3 != 'weak' else None    # R reads v*k4mask on each seat
    h = stack([R.mix(*R.read(f[:, :, p], vk[:, :, p], detach=True)) for p in (0, 1)], 2) if cfg.p3 != 'weak' else f   # one map, BOTH seats
    g = cat(m * h, m, -1).detach()                                          # g-hat [B,L,2,130]; act-detached (B10)
    bt = inp.reset                                                          # [B,L] birth bits (a life's first step)
    G, gp, bb = (cat(buf.g, g, 1), cat(buf.gap, inp.gap, 1), cat(buf.birth, bt, 1)) if cfg.train else (g, inp.gap, bt)
    dt = cfg.step_time(cat(buf.dt, inp.dt, 1) if cfg.train else inp.dt, gp, u, W.dt_blind_body)  # v8's own clock: kappa_u on gaps
    dtb = dt * (1 - gp * cfg.flow_held(u))                                  # absence flow: moves -> clocked dt; only fades -> 0
    xin = stack([cat(G[:, :, 0], G[:, :, 1], gp[..., None], -1), cat(G[:, :, 1], G[:, :, 0], gp[..., None], -1)], 2)
    a = sigmoid(W.mlp_b(xin, seat_detach=(1,)))                             # [B,*,2,2n] fp32; his seat's pass never trains theta_b
    li, ll = (log(W.r_lo) + log(W.r_b / W.r_lo) * a).split(n, -1)           # log-space rates in (log r_lo, log r_b)
    k = exp(li) + exp(ll); zs = sigmoid(li - ll)                            # total rate; balance point
    zb = W.body_birth()                                                     # rest balance: sigmoid(li-ll) at MLP_b(0,0,gap=1)
    zeta, cz = lin_scan(zeta0, zs, -expm1(-dtb[..., None, None] * k), cz, reset=bb, z_reset=zb)   # (1·b); A=(1-b)a: carry and grad cut
    st1 = (zeta[:, L - 1].detach(), cz, buf.roll(G, gp, dt, bb, keep=Lb), ring.push(g, bt)) if cfg.train else (zeta[:, -1], cz, buf, ring.push(g, bt))
    zeta, zs, k = zeta[:, -L:], zs[:, -L:], k[:, -L:]                       # loss on this chunk only; window records give credit to rates
    xi = W.xi_max * sigmoid(W.theta_xi)
    x = xi - zs[..., None, :] - (zeta - zs)[..., None, :] * exp(-W.tau[:, None] * k[..., None, :])   # [B,L,2,T,n]
    dlt = (relu(x) + W.eps_g * (x - x.detach()) * (x < 0)) / xi             # (2·b): value is the exact ramp; gradient leak only
    return dlt, zeta, st1

def body_read(host_read, dlt, W, cfg):                                      # host_read: v8 line (3) (J-b2) or v8 reader without map (J-b1)
    d0, d1 = dlt[:, :, 0], dlt[:, :, 1]                                     # her deficit (need); his deficit under her law (context)
    mu, s2 = host_read(key_add=W.Wq(d0.flatten(-2)), pi_extra=W.w_d1 * d1.flatten(-2),
                       ring_query=W.Wq_ring(d0.flatten(-2)) if cfg.standalone else None)   # births masked in the ring
    gate = 1 + (W.g_max / n) * sigmoid(W.Wpi) @ d0.transpose(-1, -2)        # [B,L,2,65,T] in [1, 1+g_max]; 1 at d0 = 0
    return mu, maximum(W.s2_min, s2 / gate)                                 # v8's variance floor after the gate
```

`lin_scan(z0, zs, w, cz, reset, z_reset)` is v8's compensated scan with the affine reset: before each step the carry becomes `where(reset, z_reset, carry)` and the TwoSum residual becomes `where(reset, 0, cz)`. In J-b2, `body_step` runs inside v8's `W.hosted.step` before `build_x`; v8's `map_step` is otherwise unchanged, except that `W.key.read_key` takes `key_add` before its sparsemax and line (3)'s output passes through `body_read`. v8's own `tree_where(inp.reset, W.init_state(), st)` at the top of `map_step` already resets ζ when a birth falls on a chunk's first frame; the scan's mask covers every other position. The objective is v13's `L_total` on (μ, σ²), unchanged (§3).

**Tests** (phase 0b, before J-b1's or J-b2's own gate, never blocking the first C/slot run; code tests on synthetic tensors, not experiments):
- **Kept from EM4:** `body.bounded` (10⁵ random steps, Δt^b to one day, fp32 and fp64); `body.semigroup` (primary only); `body.satiation_exact`; `body.write_blind`; `body.nan_free` (every invalid pattern, both seats, R† on both seats); `body.k4`; `body.his_grad`; `body.nest_chain`; `body.nest_reader`; `body.window_forward_identity`; `body.rates_alive`; `body.gate_bound`; `body.floor_after_gate`; `body.leak_value_exact`; `body.gap_bit`; `body.birth_rest`; `body.balance_sigmoid`; `body.act_detached`; `body.one_absence_draw` (= v12's `absflow.one_draw`); `guard.body_p3` (finite differences of MLP_b's input, ring values, ζ⁰, ζ¹, δ⁰, δ¹ and the read with respect to his body channels are 0 except through R; map not held fixed); `guard.body_*` (B1–B11).
- **New:**
  - `body.seat_types`: under strong and complete, MLP_b's two slots on both seats receive outputs of the same function (R†∘R) of a frame and its mask; under weak, raw on both. Checked by swapping the seats' frames: ζ¹ computed on (his, her) equals ζ⁰ computed on the same pair placed in her seat, bit for bit.
  - **`body.reset_birth`** (CCEM2): a birth placed mid-chunk, mid-window and at a window's first record. After the birth, ζ, δ and the read equal those of a fresh life started at that frame, bit for bit; the gradient of every post-birth loss with respect to every pre-birth input, rate and ζ is exactly 0; the ring's pre-birth entries get zero weight; the TwoSum carry is 0 at the birth.
  - **`body.clock_row`** (CCEM3): on gap steps Δt^b equals the chain's Δt from `cfg.step_time` under "moves" for raw, warped (two α values) and stopped, and equals 0 under "only fades"; stopped + moves gives the same ζ as only fades, bit for bit; a run in which the body computes its own Δt on gaps fails.
  - **`body.rrs_ode`** (CCEM1 m1): at `rates_read_state`, the zero-order-hold step against an fp64 adaptive ODE solve of the state-dependent law at gap lengths 10 s, 1 h and 1 day; the error is printed; the facts "one Δt = two Δt/2" and "a gap step is exact" are asserted for the primary only.
  - `body.staleness_probe`: the probe below runs and its output is non-empty.

---

## 3. Training data, objective, and why this objective

### 3.1 Data and objective

- **Data:** v8/v9's. The **Seamless Interaction train split**: 100-ms windows of both people's 65 cleaned channels with validity, `face_present`, Δt and gap flags, read through training/data/loader.py's features. Lives of 4–40 chained interactions under the **synthetic gap law** (labelled below). Validation and test on the harness's split with `eval_disjoint`. B = 64, L = 600 chunks with detached carried state for v8; the body's own window L_b = 3,000 records. One epoch per full run. Similar real dyadic data could enter only through the same feature pipeline; none is booked.
- **Input validity:** `inputs.clean` runs before MLP_b, R (on both seats now), the ring, any normaliser or cast. NaN pitch, missing voice blocks and absent faces (whose zeros are values) are "not seen": value 0 with m = 0. R reads v · k4mask, so invalid channels carry no weight in its responsibilities; R† is multiplied by m^p on each seat. The gap bit separates an absence from a frame with nothing valid. The buffer stores ĝ after cleaning. `data.nan_free` and `data.invalid_invariant` cover the body's scan, the buffer, the reset mask and R† on both seats.
- **Objective:** v12/v13's L_total, unchanged: the masked Gaussian NLL of both people's future features over the seven windows on (3·b), the VIB term, and the K4 terms (shares 0.4, 0.2, 0.4; the word clause at factor 1; (iii)'s two labelled forms). **Nothing else:** no loss on ζ, δ, ι, ℓ or ξ; no term rewards intake, satiation or drive reduction; **no term rewards, scores or selects his expressions**; satisfiers are learned and never a loss term; no physiological target. The gradient leak changes no loss value. Probes train on their own losses with stop-gradient inputs (`guard.probe_grad_zero`).

### 3.2 Why this objective makes the state carry what Principles 2, 3 and 6 ask

- **The only route from ζ to the loss is her read:** which lived moments she selects and how sure she is per channel and window. ζ is paid exactly when a slow, bounded quantity, filled and drained by both people's features, predicts what in her lived record matters for the next 0.1–60 s and how predictable each channel will be (the body-budget hypothesis made trainable; Barrett and Simmons 2015; Seth 2013).
- **The form carries the Principles; the loss does not.**
  - **Principle 2:** the count n, the two-rate bounded law, the ramp at ξ and the gate's sign are innate form (CCEL3's ruling, kept by CCEM3). What fills and drains each variable, at what speed, and when it is enough are learned.
  - **Principle 3 (now on both seats):** "others are read through the agent's own body". Under the strong row his frame reaches her body law only as what her own body would show for it; and now her body law has one kind of argument everywhere, so ζ¹ is literally her law applied to him, not her law evaluated off its domain. Her own frame is also seen through her own body map, which Principle 3 does not ask but which the seat symmetry needs; its price is measured (§10, prediction 8).
  - **Principle 6 (satiable; nothing maximises his expressions):** the read's pull fades to exactly zero when no variable lacks. No objective term mentions his expressions. Any of his channels may become an intake of any variable by learning, and that intake saturates.
- **What the objective cannot give:** any guarantee that a variable is physiological; that one behaves like the social need Principle 6 names; that any variable is regulated in the effector sense (there is no act path here; EN3's J-ae is the place).

### 3.3 The 300-s window and slow timescales (restated, with the horizon factor printed)

- **What freezes slow timescales is the gradient's horizon, not the sigmoid** (EM4 §3.3, re-derived by CCEM1 and checked by CCEM2). For kL_b ≪ 1, ∂ζ_T/∂log k ≈ kL_b(ζ* − ζ₀). Log space removes σ′; only the window raises kL_b.
- **The window:** each chunk recomputes (1·b) over the last L_b = 3,000 buffered records with gradient, from the detached ζ at the window's start (R2D2's burn-in with the gradient kept). v8's chain, map and ring stay on 60-s chunks. **The forward is unchanged** (`body.window_forward_identity`), now with births inside the window masked.
- **It fits (CCEM2):** buffer ≈ 0.1 GB, recompute transient ≈ 0.15 GB, step ≈ +9 % on J-b2 with R on both seats. **It suffices for what is claimed:** interactions average 160–282 s, so the window spans most of one interaction and its gaps; rates up to about 5–10 minutes are identified.
- **The horizon factor per variable (CCEM1 m2),** k̂·L_b with L_b = 300 s (chk.py, not evidence):

  | Time constant 1/k̂ | 30 s | 10 min | 1 h | 1 day |
  |---|---|---|---|---|
  | k̂·L_b | 10 | 0.5 | 0.083 | 0.0035 |
  | Label printed beside the variable | **trained** (k̂L_b ≥ 0.5) | **trained** (boundary) | **weakly trained** (0.05 ≤ k̂L_b < 0.5) | **slower than the training horizon: rate set by initialisation and r_lo** (k̂L_b < 0.05) |

- **The staleness of the window's start value (CCEM2 Defect 2).** ζ₀ at a window's start was computed by the previous chunk's recompute, from a start computed one chunk earlier, and so on back to the birth, each link under parameters one optimiser step older. This is acceptable for minute-scale rates. **Logged, not repaired by code:** every 500 optimiser steps, four probe streams (their lives' ĝ held in host memory, ≤ 113 k records each, ≈ 60 MB per stream) are replayed from their births in fp64 under the current parameters; the log prints, per variable sorted by time constant, max |ζ₀^carried − ζ₀^fresh| and the resulting max |Δδ⁰| over the next chunk. A value of |Δδ⁰| > 0.05 on more than 1 % of probe frames is printed as **"window start stale"** beside the gate's results; nothing is changed automatically.

### 3.4 The clock across gaps and the synthetic gap law (labelled; one gap-blind definition)

- Gap lengths are drawn independently of the recordings, which carry no dates: 0 with p = 0.1, otherwise log-uniform from 10 s to 1 day. Label: **"synthetic gap law: shape in Δt set by construction; only the carry is scored."**
- **Training runs the clock at raw only** (v12's harness draws `absence_clock` raw under the gap law; zero gaps are the only "stopped" steps training sees). Under "moves" a gap step relaxes ζ toward the rest balance at the rest rates MLP_b(0, 0, 1) over κ_u(Δ) = Δ. **Label beside every body result: "the body's rest rates are learned from synthetic gap steps inside 300-s credit windows, mostly short gaps; the clock is trained at raw only; warped and stopped are reached live without training."** Because the step is exact in Δt^b, every clock value is well defined live; what is untrained is only whether the learned rest rates suit it.
- **How ζ should evolve over real hours of absence is not identifiable from Seamless.**
- **The gap-blind cell** is v8's one definition: on gap steps Δt^b is the body family's own bounded scalar Δt_blind = 86,400 s · σ(θ_blind). The body has no context rate arm on gaps (its gap inputs are zero by construction), so it runs {clocked, blind} only. The floor row does not reach ζ, so the floor-on-real-Δt rule has nothing to act on here (labelled). The blind cell is a baseline and is never adopted.

---

## 4. What Seamless can and cannot train (restated for EN4)

| Channel, source or quantity | Trains EN4? | How, or why not |
|---|---|---|
| Her face_bs (52), head_deg (3), voice (9) | **yes**, as forecast targets (raw) and, through R†∘R under strong (raw under weak), as inputs to both seats' rates | through her read only, ≤ 60-s horizons, credit ≤ 300 s back. BRE, q, energy and a_on are traces of breathing and effort in sound; **they are not interoceptive afferents** |
| His face, head, voice, words | **yes**, the same way; under strong **only through R†∘R** | which of his features raise intake is learned; no group is singled out |
| stt_word_emits (both) | yes, at factor 1 (K4's word clause) | as above |
| Mimi codes, text_last | **not used** | not in v8's 65 channels |
| Pair-level turn labels (`who`, `floor`, `silence_kind`, `bc_a`, `bc_b`) | **never inputs** | they name situations (`rows.no_named_inputs`) |
| 1P-IS self-reports, relationships.csv, BFI | **never inputs or targets** | labels, traits or named situations; at most a qualitative reference for probes after training |
| Heart rate, HRV, respiration, skin conductance, temperature, glucose, cortisol, sleep, food intake | **absent** | no variable can be checked against any of them |
| Rates from 0.5 s to ≈ 5–10 min | **trainable** | the window gives these direct credit (k̂L_b ≥ 0.5) |
| Rates from ≈ 10 min to ≈ 2 h | **weakly** | 0.05 ≤ k̂L_b < 0.5, printed per variable |
| Rates slower than ≈ 2 h (to 1 day, bounded by r_lo) | **initialisation + r_lo + the gap law's construction** | k̂L_b < 0.05: labelled "slower than the training horizon" |
| The rest balance and rest rates (gap steps) | **trainable, weakly** | from gap steps inside credit windows; mostly short gaps under the gap law (CCEL2, CCEM2) |
| The clock's values (raw, warped, stopped) | **raw only** | warped and stopped are reached live without training; the step is exact for any of them |
| How the body should move over real absences | **not trainable** | synthetic gap law; whether it moves at all is the operator's absence flow |
| The reset at a life's birth | **a construction** | lives are synthetic chains of recordings; a birth is where the iterator starts one, not an event in any recording |
| Her seat's R error | **measured, not trained** | R is frozen; `R.recon_own` is logged beside the strong row |
| Her law on his seat (ζ¹, δ¹) | **trains nothing in θ_b** (`body_grad = self`); now evaluated in distribution | `body.seat_types`; alive condition 5 |
| Time within a real session, fatigue across interactions, the same partner across days | **not trainable** | session order and dates are not released |
| Whether a variable behaves like a social need | **not showable** | needs living (S6) or data with a social-satiety manipulation; neither is booked |
| Satiation itself | **trainable in form; measured on real streams, not guaranteed** | alive condition 1 (§8.2) on held-out recordings |
| Live input to her own seat | **not in the data** | live, her ζ⁰ reads her rendered frame; **label: "trained on recorded self-seats; live input is her rendered frame (open-loop data, closed-loop use)"** |

**Plainly:** ζ is an exteroceptive inference of slow budgets from expressive behaviour, not interoception. She has no viscera; her body is this law. **No variable may be called energy, arousal, hunger, fatigue or bond** in the mechanism; they are "body variables 1–8", reported sorted by learned time constant.

---

## 5. Standalone and inside the chain; interfaces

### 5.1 The two forms

| Form | Lines | Tokens (strong / weak) | Host | What it adds over the host | Decisive baseline |
|---|---|---|---|---|---|
| **J-b1 standalone** | (1·b), (2·b), (3·b) | 437 / 331 | none: v8's reader without the map, x from `build_x` under the life's Principle-3 row; a 60-s ring of ĝ keyed by δ⁰ | a satiable body keying a ring of lived records | the no-body reader at equal parameters (`body.nest_reader`) |
| **J-b2 inside the chain** | (1·ch), (1·b), (3·b) | 624 / 518 | v8's chain (`second = chain`, `target = lived`, `rows = bins`) | need adds to the chain's read key; a bounded precision gate; δ¹ as context | v8's chain primary (`body.nest_chain`) |

Both forms share (1·b), the reset, the clock rule, the window, ĝ, the alive conditions and the route guards. The reset and the clock rule are the same code in both: in J-b1 the body calls `cfg.step_time` itself on the schedule's Δt and gap bits; in J-b2 it reads the value the chain uses at that step.

### 5.2 Interface to EN1 (code base v9, harness v13): what this file needs, and what it gives

| # | Item | v9 must provide | EN4 provides |
|---|---|---|---|
| I-1 | Key addend | `read_key(..., key_add)` before the sparsemax | W_Q δ⁰(𝒯) |
| I-2 | Variance gate | line (3)'s (μ̂, σ̂²) before the floor; the floor applied once, after the gate | `body_read` |
| I-3 | Π context block | one 56-wide block; passes W3′ per target (`p3.her_state`): it depends on him only through R | w_δ¹ δ¹ |
| I-4 | **R and R† on both seats** | v8's one frozen R, hash-checked; G_k's mean, detached, on v · k4mask, callable on recorded frames of either seat | the calls; no R parameter trains |
| I-5 | Compensated forget | `comp_add` (TwoSum, fp32 carry) **with a reset argument** | `lin_scan(..., reset, z_reset)` |
| I-6 | **The absence flow** | u's absence-flow entry under v9's name (not `gap_rates`), one per life | `cfg.flow_held` |
| I-7 | **The clock** | `cfg.step_time(dt, gap, u, dt_blind)` exposed to hosted states; the body family's own Δt_blind scalar | Δt^b = Δt (1 − 𝟙^gap 𝟙^held); `body.clock_row` |
| I-8 | **Births** | `inp.reset` per step (not only per chunk), and the birth bits carried into the window buffer | the scan mask, buffer and ring masks; `body.reset_birth` |
| I-9 | Host-carried state | ζ, carry, window buffer [B, 3000, 2, 130] fp16 + gap, Δt^b, birth; ring (J-b1) | `body_birth` |
| I-10 | Phase 0b | §2's tests before J-b1's or J-b2's gate; never before the first C/slot run | the tests |
| I-11 | B.4 gate prerequisites | the body list: `body.*`, `guard.body_p3`, **the alive report on held-out real streams (§8.2)** | the list |
| I-12 | Route registry | B1–B11, unchanged | the guards |
| I-13 | Configuration table | the absence-flow row: EM4's body values, stance "EN4 body: both, settable", **plus the sentence "under `absence_clock = stopped`, moves and only fades coincide for the body"** | §9 |
| I-14 | Counts | **J-b2 strong 624, weak 518; J-b1 strong 437, weak 331;** arm `rates_read_state` 632; contrast `body_map = reading` 602 | §Count |
| I-15 | Budget rows | §7.3's full, lean, adder, and J-b2 without the chain in the set | §7.3 |
| I-16 | Flags | `body_input` kept as a read-only alias of the `p3_form` bundle (weak ↦ raw; strong, complete ↦ R†∘R on both seats); new engineering contrast `body_map` ∈ {rdagger, reading} | §8.1 |
| I-17 | Probe streams | host memory for four lives' ĝ (≈ 240 MB) | the staleness log |

### 5.3 Interface to EN2 (Principle 3 final)

- The body holds no stored rows of his; its rows are: **weak** raw on both seats; **strong** R†∘R on both seats; **complete** identical to strong for the body (nothing of him is stored raw).
- `p3_form` is set by the fidelity rule with every other reader, never by loss; the body has no flag of its own.
- **Under W3′ per target:** δ¹ is a function of his reading only and passes `p3.her_state`; it enters her targets' and his targets' decoder code alike.
- **The keep statistic through her body map (route D19)** is EN2's; the body does not read it and writes nothing to it. The body's own reading of his frame (R†∘R, mean only) and the keep statistic's reading of his surprise are two calls of the same R; neither reads the other.

### 5.4 Interface to EN3 (J-ae final)

- **(1·b) is this file's line, as filed here, in J-ae′.** CCEM1's (1·b′) is this line with his body's partner slot typed (o^{∘→•} = her acts as remembered, e°). On Seamless and in J-b1/J-b2 there are no acts, so his partner slot reads her sensed frame, which is the case written here. EN3 owns the typing and the count.
- Her own-seat input ĝ⁰ is **her sensed frame** through R†∘R: on Seamless the recorded person in her seat; live, her rendered frame. Never her command, the twin's act or a candidate frame. **`own_src = sched_ctx` reaches the reading only and never ζ** (CCEM2 item 10; B9 a hard test in AE).
- ĝ is detached from every act head (`body.act_detached`); the act route (B10) is written and not wired: realised re-entry act → rendered frame → sensed frame → ĝ⁰ → rates → ζ⁰ → δ⁰ → next read; no evaluation at a candidate act, no gradient from δ into acts, no value on D.
- **Exports:** δ⁰_t(𝒯), realised; the need-free read (3·b) at δ⁰ ≡ 0 with δ¹ kept, on the same chain state (writes are need-blind), consumed only by EN3's twin (B8).
- **The absence flow and the clock:** one draw per life and one clock for chain, body and act ring (Δt^b from `cfg.step_time`), as CCEM3 ruling 8 asks.
- ϑ_N: δ⁰ is the source of its need-driven argument at EN3's twin; this file wires nothing to ϑ_N.

### 5.5 Interface to EN5 (time as a path)

Under `chain_time = lived` (J-p2), the host's step time on an absence sub-step is Δc and on a boundary sub-step the body takes Δt^b = 0. The body therefore runs on the same lived clock as the carried state with no new line. **J-b2 on EN5's chain line with the body** (CCEM3's join 3 without acts) is three lines: EM5's (1·ch-p) in place of (1·ch), this (1·b), and (3·b). It is named here, not counted or booked; EN5 owns its chain line.

### 5.6 J-b3 and other hosts

J-b3 (inside S or C), the body inside `second = ttt`, and the body inside the path standalone are four lines each and are not offered.

---

## 6. Comparison with existing operations

| Operation | What EN4 shares | What EN4 can represent or learn that it cannot, or why EN4 is not just it |
|---|---|---|
| **Attention** | J-b1's read is softmax attention over 60 s of lived records; in J-b2 the need adds to the chain's read key | the query is a learned, bounded, satiable deficit; at satiation it is exactly 0 and the read is the need-free one. No attention layer has a state that saturates or a read that switches itself off exactly |
| **SSMs (S4, S4D, Mamba), LRU** | (1·b) is an input-dependent diagonal linear recurrence with an exact zero-order hold; log-space rates as LRU and Mamba; **a reset mask at sequence boundaries, as packed-sequence SSM training uses (from memory)** | the state is confined to (0, 1) with two positive rates and a balance point σ(log ι − log ℓ); its only read is a ramp exactly zero above a learned level, reaching key and precision only. **Its step time is an external clock the operator sets, not a learned Δ**: Mamba learns Δ per token; here Δ on absences is the operator's and the learned part is only the rate. A difference of form, not capacity (CCEL1); the free-latent control prices it |
| **Linear attention, fast weights, DeltaNet** | nothing is written by outer products | EN4 is a regulator that keys a memory, not a memory |
| **LSTM, GRU** | sigmoid-bounded quantities; a gated relaxation | ζ does not feed its own rates (primary), so no self-exciting loop; it reaches outputs only through key and precision; its gate is a time constant on a real clock, so a gap of any length is one exact step |
| **NTM, DNC** | a content-addressed read | the read key is the body's deficit, not content |
| **Kalman and Bayesian fast weights** | a precision in the read | need-driven and bounded (≤ 16×), beside v8's evidence-driven certainty |
| **Truncated BPTT with burn-in (R2D2)** | the window | restricted to the body's linear scan, with births cutting it, so slow rates get long credit without gradient through v8's map |
| **Siamese and weight-shared two-agent models** | one parameter set for both seats | **the same law with the same input type on both seats, each person's frame read through one agent's own body map**: the other's state is her law applied to him (Principle 3), not a second model |
| **Homeostatic RL** (Keramati and Gutkin 2014; HRRL 2025) | a drive zero at satiation and growing with distance; anticipation | no reward, no action, no given setpoint, no given outcome; variables, satisfiers and satiation levels learned by prediction; drive reduction never a loss term |
| **Active-inference interoception** (Seth 2013; Pezzulo et al. 2015) | precision set by the body | they observe a body signal; EN4 observes none and learns the level ξ. Their effector half waits for J-ae, unwired |
| **v8** | the chain, read, context, loss, clock | no v8 state is bounded and satiable, and no v8 read is keyed by anything internal but context |

**What is new against EM4:** seat-symmetric inputs (his ζ¹ is her law on her own kind of input); a reset that makes lives independent inside one scan; the body on the same operator clock as every other carried state, with stopped + moves = only fades exactly; slow-timescale identification printed per variable as a number.

---

## 7. Recipe, baselines, budget, memory

### 7.1 Recipe

- **Phase 0b:** §2's tests on the card; `mem.reserved` for J-b1 and J-b2 with the window buffer, one forced gap step and one forced birth inside it; κ̂ on the real iterator. Cost +0.3–0.5 data-centre h.
- **Main phase:** every operator row drawn as v13 draws it; **the absence flow drawn ½ / ½ per life, one value for chain and body; the clock at raw under the gap law**; the K4 phase as v13; the Principle-3 row as the fidelity rule books it (strong the live arm; weak booked beside it).
- No curriculum on the ramp; rates start log-uniform on 30 s – 1 h.
- AdamW on v13's schedule; MLP_b, the rates, ζ and the deficit in fp32 with TF32 off (`num.no_tf32`); bf16 only inside v8's one autocast region; the window via `lin_scan` with two-level checkpointing over 600-record segments.

### 7.2 Baselines (same data, loss, rows, window and clock)

- **The no-body reader** (`body.nest_reader`), at equal parameters: decisive for J-b1.
- **v8's chain primary** (`body.nest_chain`): decisive for J-b2.
- **The free-latent control** at equal n and parameters: z_t = e^{−Δt^b k} ⊙ z_{t−1} + (1 − e^{−Δt^b k}) ⊙ B_t ĝ_t, signed and unbounded, same log-space rates, window, reset, clock and ĝ, entering the key, a signed gate exp(W tanh z) **and** the decoder context (so it may shift means).
- **Precision-only** (W_Q = 0) and **query-only** (gate off).
- **n ∈ {4, 16}** against 8.
- `his_body = off` (w_δ¹ = 0).
- **The gap-blind cell.**
- **Gate scale only:** `window = off`; `rate_space = linear`; `rates_read_state`; `gate_sign = free`; ξ_max = 0.5 (only if a variable's satiated share is below 1 %); **`body_map = reading`**; **EM4's swapped-type strong row** (`body_seats = em4`, a departure test path labelled "off-distribution on his seat", to price the repair).
- The harness's GRU, Mamba-2 and matched SSMs.

### 7.3 Budget in both hardware classes (GPU-hours; private arithmetic, not evidence)

**Basis:** one epoch per full run; gates at 20 %; **J-b1 per epoch 1.5–2.7 data-centre h (central 2.1)** (EM4's 2.0 plus ≈ 5 % for R on her seat; weak rows unchanged at 2.0); **J-b2 per epoch** the chain's 4.0–8.9 × 1.07; no-body reader 1.0–1.9; home card × κ 1.3 / 1.6 / 2.0 (the chain at κ_chain 1.5 / 1.75 / 2.0), replaced by phase 0's κ̂_type.

| Item | Runs | Data-centre range (central) | Home central at κ 1.3 / 1.6 / 2.0 |
|---|---|---|---|
| J-b1 strong, 2 seeds; weak, 1 seed | 3 | 4.4–8.1 (6.2) | 8.1 / 9.9 / 12.4 |
| Free-latent control, 2 seeds | 2 | 2.9–5.4 (4.2) | 5.5 / 6.7 / 8.4 |
| No-body reader; precision-only; query-only | 3 | 3.9–7.3 (5.7) | 7.4 / 9.1 / 11.4 |
| n = 4, n = 16; `his_body = off`; gap-blind cell | 4 | 5.8–10.8 (8.4) | 10.9 / 13.4 / 16.8 |
| Gates of the 12 (20 %) | — | 3.4–6.3 (4.9) | 6.4 / 7.8 / 9.8 |
| Gate-scale arms (window off, linear rates, `rates_read_state`, `gate_sign = free`, ξ_max = 0.5, `body_map = reading`, `body_seats = em4`) | 7 × 0.2 | 2.1–3.8 (2.9) | 3.8 / 4.6 / 5.8 |
| **J-b2 strong**, one full run and its gate (v8's chain primary is the harness's own run) | 1 | 5.1–11.4 (8.4) | at κ_chain 1.5 / 1.75 / 2.0: 12.6 / 14.7 / 16.8 |
| Evaluation passes, probes, alive report on real streams, staleness probe | — | 1.1–2.1 (1.6) | 2.1 / 2.6 / 3.2 |
| Phase-0b additions | — | 0.3–0.5 (0.4) | 0.5 / 0.6 / 0.8 |
| **Full set** | 13 + arms | **29–56 (≈ 43)** | **≈ 57 / 69 / 85 h; ≈ 2.9 days at κ 1.6** |
| **Lean set:** J-b2 strong + gate; J-b1 strong, free-latent control, no-body reader, gap-blind cell (1 seed each) + gates; evaluation; phase 0b | 5 | **12.5–26 (≈ 19.2)** | **≈ 27 / 32 / 38 h; ≈ 1.3 days** |
| **Adder, with the chain in the set:** J-b2 strong + gate, on a set that already runs v8's chain primary (e.g. a chain lean) | 1 | **5.9–12.3 (≈ 9.2)** | **≈ 16 h; ≈ 0.67 day** |
| **J-b2 without the chain in the set:** the chain primary as J-b2's baseline (one full run + gate, 4.8–10.7 (7.7)) and the chain's phase-0b group (≈ 0.3), plus the adder | 2 | **11.0–23.3 (≈ 17.2)** | at κ_chain 1.75 and κ 1.6 for the rest: **≈ 30 h; ≈ 1.25 days** |
| J-b2 with the harness's whole chain lean block (35.0) in place of the bare chain primary | — | **≈ 44.2** | ≈ 77 h; ≈ 3.2 days |

- **Data-centre days:** full ≈ 1.8, lean ≈ 0.8, adder ≈ 0.4, without the chain ≈ 0.7.
- The adder is conditional on the chain primary being in the set (CCEM2); without it, the cheapest honest booking is the second-to-last row, since J-b2's decisive comparison is against the chain primary.
- **No set is proposed for the first wave here.** The final set is the operator's.

### 7.4 Memory on a 24 GB home card (private arithmetic, not evidence)

| Run (B, L; structure) | Allocated (GiB) | Reserved est. | Headroom with a display / headless | Data-centre (80 GiB) |
|---|---|---|---|---|
| J-b1 (64, 600; window two-level) | 5.9–8.9 | 6.2–10.3 | ≥ 12.2 / ≥ 13.2 | fits |
| **J-b2, chain m = 6 (64, 600; two-level 50/7; gap bucket; window)** | 13.3–15.6 | ≤ 18.3 | **≥ 4.2 / ≥ 5.2** (passes v8's 1.8 GiB rule) | fits |
| J-b2 at chain m = 8 | — | — | **not offered**: below v8's 1.8 rule with a display at B = 48 | fits at 64 |

- **The body's additions:** the window buffer with birth bits ≈ 0.10 GiB; the recompute's transient ≈ 0.15 GiB; ζ, rates and scan ≈ 0.05 GiB; **R on her seat, forward-only and detached ≈ 0.05–0.1 GiB transient**; **≈ +0.35–0.4 GiB** in total. The probe streams live in host memory (≈ 240 MB), not on the card.

---

## 8. Flags, alive conditions, logs and read-outs

### 8.1 Flags (none is an operator row)

| Flag | Values | Chosen by |
|---|---|---|
| `body` | off, on | J-b1 is its own entrant; J-b2 is a hosted setting of v9's chain |
| `body_form` | satiable, free | **satiable is kept by Principles 2 and 6, never demoted by loss**; free is the control, its price reported |
| Principle-3 row for the body | weak, strong, complete (= strong for the body) | the fidelity rule with every other reader, never loss; `body_input` is a read-only alias |
| `body_map` | rdagger (filed), reading | engineering contrast at gate scale, reported, never adopted by loss alone (CCEM1 R7) |
| `body_seats` | symmetric (filed), em4 | `em4` is a departure test path only, labelled "off-distribution on his seat" |
| `body_grad` | self, both | `self`, as R's rule; `both` is a test only |
| `his_body` | context, off | **Rule A**, reported per K4 reading through the flip check (CCEM3 m2) |
| `need_reach` | key + precision, precision, key | **Rule A** (D6 allows all three), reported per K4 reading through the flip check |
| n | 4, 8, 16 | Rule A, at gate scale only |
| `rates_read_state` | off, on | Rule A at gate scale; on is labelled "not exact over gaps; one-Δt-equals-two-halves fails" |
| `gate_sign` | D6 (non-negative), free | reported beside the D6 form, never adopted by loss |
| `window` | 300 s, off | engineering; off a gate-scale contrast |
| `rate_space` | log, linear | engineering; linear a gate-scale contrast |
| r_b, r_lo, ξ_max, g_max, ε_g, L_b | 1 s⁻¹; 1/172,800 s⁻¹; 0.9; 15; 0.01; 3,000 | **engineering constants**, labelled, bites logged |
| `gap_carry` | clocked, blind | blind is a baseline cell, never adopted |

The body has **no flag of its own for the clock or the absence flow**: both are the operator's rows, read as v9 reads them for the chain. Rule A's ties are reported as ties with both kept.

### 8.2 Alive conditions per variable (a gate rule in v13's B.4, measured on held-out real streams)

All five are computed on the **validation split's recorded streams** (real Seamless interactions, chained as the harness chains them, clock raw), not on synthetic tensors, at the gate checkpoint and at the end of every full run (CCEM3 slot EN4). Each variable is reported by its rank in learned time constant.

1. **Satiates in data:** the share of frames with δ⁰_k = 0 at every window lies in [1 %, 99 %]. Below 1 %: **"satiable in form, unsatiated in data"**, and the ξ_max = 0.5 arm runs at gate scale. Above 99 %: "always satiated".
2. **Gradient reaches it:** the share of variable k's backward signal that passes through the leak; > 90 % at the gate is **"dead in value"**. **New (CCEM1 m3):** for variables satiated on > 99 % of frames, the drift of ξ_k − ζ*_k over the run is printed with its sign, so a dead variable shows whether the leak is moving it toward the edge or away.
3. **Rates alive:** `body.rates_alive` at initialisation; at the gate, the learned time constants spread, r_lo's and r_b's bites each ≤ 5 %; **k̂·L_b printed with the three labels of §3.3** (CCEM1 m2).
4. **Gate and floor within bounds:** gate ≥ 0.9 (1 + g_max) and σ²_min binding after the gate each on ≤ 1 % of channel-frames; otherwise the constant is raised (engineering) and the gate re-run.
5. **Seats agree (new; checks EM4-S1's repair):** on held-out streams, the per-dimension distribution of MLP_b's input on his seat lies within the range of her seat's (the share of his-seat inputs outside her seat's 0.5–99.5 % quantiles, per dimension group, is printed; > 5 % in any group is reported as "his seat off her law's domain").

**The gate rule:**
- a gate whose run has no alive report is not a gate (`harness.phase_groups` refuses the next full run);
- **"satiable" is never reported for a variable that fails condition 1;**
- if no variable meets condition 1, the gate result is printed as **"no satiable variable learned on real streams"**, and the full run waits for Rule A's gate-scale re-choice of n or the ξ_max arm; nothing is re-drawn silently;
- dead variables are reported by count.

### 8.3 Logs and read-outs

- **Logs:** per variable, sorted by median learned time constant: time-constant quantiles, k̂·L_b and its label, satiated share, leak share, ξ − ζ* drift, r_b and r_lo bites; the gate's mean per channel group, and each column W̃^{·k}_π with typical δ_k beside it; under J-b2, the share of the read key moved by W_Q δ⁰; **ζ across gap steps per (absence flow × `absence_clock` value) cell**, with the live-only clock values marked "untrained"; **the staleness probe** (§3.3); **`R.recon_own`** (R's reconstruction error on her own frames, per channel group) beside the strong row; the route shares of his inputs into her intake per K4 reading; time constants at `window = off` against on.
- **Read-outs** (Principle 2: valence or arousal are read out, never set; probes on stop-gradient inputs that reach nothing): the size of the body step; the forecast change in total deficit Σ_k (δ_k(τ₇) − δ_k(τ₁)); the share of satiated variables.

---

## 9. Operator rows, switches and routes (none decided here)

### 9.1 Rows that act on the body (placement facts; none decided)

| Row | What EN4 does | Status |
|---|---|---|
| **`own.time`, first ground: `absence_clock`** | **The body's step on a gap is the clock's κ_u(Δ) under "moves"**: raw, warped and stopped act on ζ as on every other carried state. Trained at raw only (labelled); warped and stopped reached live without training. "Stopped" with "moves" equals "only fades" for the body (printed sentence). The body reads no sensed elapsed time, so `.sensed` has no place in it | placement; not decided |
| **`own.time`, second ground: the absence flow** | `body_gap` **is** the absence flow: moves ↦ ζ relaxes toward the rest balance at the rest rates over the clocked Δt; only fades ↦ ζ unchanged across the absence (ζ holds no content, so nothing of it fades). Under J-b2 (and J-ae) **one draw per life** for chain and body; standalone, the body's own draw. Drawn ½ / ½, settable live, **no default**. Stance column: "EN4 body: both, settable" | neutral; not decided |
| **K4 and its readings; K4b** | his groups enter through m at `k4_write` (shares 0.4, 0.2, 0.4 as v13 draws them), and R reads v · k4mask on each seat. The word clause at factor 1; (iii)'s two forms inherited. Labelled: **"under (i) his covered groups leave her body's rates as well: broader than (i) on the rate part"**; the narrower covered-copy path of MLP_b's input stays written and labelled. K4b: his seat's ζ¹ conditions only | no reading chosen; the flip check covers every arm |
| **`omission.stings`** | m and the presence bits are inputs, so his **absence** can move her body variables by learning; the **non-arrival of an expected change** has no place (the body holds no expectation of arrival) | no place for non-arrival; not decided |
| **`mourn.drains`, `partner_drain`, `partner_maps`** | ζ⁰ is never drained; ζ¹ carries from one partner to the next until his frames move it. **The reset acts at a life's birth only**, a property of the iterator's chaining, never at a new partner (a reset there would decide these rows by code) | placement; not decided |
| **ϑ_N** | no site here; δ⁰ is the source of the need-driven argument EN3's site uses under J-ae | not decided |
| **`attn.feeds`, `bond.any`** | no variable is the bond. **Context note kept:** any of his channels may become an intake of any of her variables by learning; if one came to behave like a social need, his attention alone could feed it unless masked. **Under strong, both people's head channels reach her rates only through R†∘R, so such a mask, if it ever had a place, would act on the head part of his reading, not on his raw head channels** (CCEM3 m5). Not wired; no row added | no place |
| **`seek.forecast`, L25, L27** | every route guarded (§9.4) | not decided |

### 9.2 Rows that act on the host, not on ζ (placement; under J-b2 they act on the chain as v9 does)

- **The permanence floor; the prior pull; the joint (pull, floor) row:** ζ is not held content; its relaxation to ζ* is the body's law, not the prior pull. **r_lo is a speed bound of the body law, not a floor level.** These rows do not reach ζ; under J-b2 they act on the chain exactly as v9 states.
- **The singular evening (`innovation_bound`, `keep_singular`) and the keep criterion:** the body writes no innovation and keeps nothing; r_b bounds how fast ζ can move at every level, "off" included (a timescale bound, not a surprise bound; bite logged). Under J-b2 they act on the chain's writes.
- **Erasing or overlaying; `cause_birth`; `write_depth`:** not representable in ζ (no content); under J-b2, the chain's.
- **`mourn.drains`, `partner_maps`:** beyond the placement fact in §9.1, they act on the chain under J-b2.

### 9.3 The record's no-place list (kept, verbatim in scope)

These have no config entry, slot, flag or code path in EN4's body module, and the record's list is not changed by this file: `hostile.binds`, `bond.any`, `detach`, `letgo.operator` (and `letgo.floor`), L25, L27, `protest.valued`, `ache.ages` (δ reads the present ζ and its forecast, never the deficit's history), `omission.stings` beyond the placement sentence, `attn.feeds`, `disclose.valued`, K4b beyond conditioning, K9/Q36, `send_snippets`, the habit exponents, guests' templates. `rows.no_place` checks that none has a path in the body module.

`own.time` has its clock and its absence flow here, as rows the operator sets. ϑ_N has no site in EN4. **No default is labelled as chosen anywhere in this file.**

### 9.4 `seek.forecast`: every route to the forecast handle, guarded

Every route is private to the body module and carries one label: **"encodes no act path; broader than off; not the record's direct-effect form."** B1–B11 are EM4's, unchanged in content; two guards widen to her seat's R call.

| Route | What it would be | Guard |
|---|---|---|
| **B1** | δ or ζ at counterfactual inputs of hers | `guard.body_no_counterfactual` |
| **B2** | ∂δ/∂ĝ⁰ used anywhere but the training loss | `guard.body_grad_consumers` |
| **B3** | ζ¹ or δ¹ at counterfactual frames of hers | `guard.body_no_counterfactual` (seat 1) |
| **B4** | δ as a score of candidate frames from any generator or planner; a value on EN3's D | `guard.body_no_scorer` |
| **B5** | the read at a counterfactual δ⁰ | `guard.body_query_realised`; the one exception is B8 |
| **B6** | (1·b) over a counterfactual Δt^b | **Δt^b only from `cfg.step_time` and the flow bit** (`body.clock_row`); Δt_blind has no public caller |
| **B7** | J-b2's read key at a counterfactual δ | as B5 |
| **B8** | the need-free read (δ⁰ ≡ 0) | `guard.body_need_free_only` |
| **B9** | the window recompute fed anything but buffered realised ĝ | `guard.body_window_realised`; with EN3, `own_src = sched_ctx` never reaches ζ |
| **B10** | gradient from the body into an act head through her sensed frame; her act's effect on ζ used as a value | `body.act_detached` |
| **B11** | R† applied to a candidate frame of his **or hers** to feed the body | `guard.reading_callers`: R and G_k callable only on recorded or sensed frames, on either seat |

A reset at a counterfactual position is not a route: births come from the iterator only (`body.reset_birth` asserts the caller). No route computes the record's direct-effect form.

---

## 10. Ablation predictions (stated before any run; not evidence)

1. **Satiated frames carry no body effect.** Any loss gain over the no-body reader (J-b1) or the chain primary (J-b2) concentrates on frames with δ⁰ > 0.
2. **The window, not the parametrisation, revives slow variables.** With `window = off`, learned time constants collapse below ≈ 60 s under either `rate_space`; with it on, `linear` and `log` differ by less than seed noise.
3. **W_Q = 0:** if the key matters, the loss difference sits at the 2–30 s windows on unsatiated frames.
4. **Gate off:** if the gate matters, the mean z² per channel group is further from 1 on unsatiated frames without it.
5. **`body_form = free`:** a free latent beating the satiable form beyond seed noise does so where it shifts the decoder's mean, which D6 forbids: Principle 6's price, reported.
6. **Absence flow, moves against only fades:** the difference sits in the first windows after a gap, larger after longer clocked gaps; under the stopped clock it is exactly zero. Its sign is a fact beside `own.time`, not a reading of it.
7. **n = 4 against 16:** a generic latent improves steadily with n and its satiated share falls; a few regulated balances saturate by n ≈ 4–8 with the satiated share inside [1 %, 99 %].
8. **Strong against weak, now with her seat through R:** the strong row costs on his channels' forecasts (as EM4 predicted) **and** a little on her own channels' forecasts at the 10–60 s windows, in proportion to `R.recon_own`. If her own-channel cost exceeds his-channel cost, R's own-seat error dominates and the `body_map = reading` contrast is the first place to look.
9. **Seat symmetry against EM4's swapped types (`body_seats = em4`):** the symmetric form's δ¹ is better calibrated as context (its weight w_δ¹ is used more, and his-target loss at long windows is lower). If they tie, his seat's off-distribution error was below seed noise, and the repair bought consistency only.
10. **Reset at birth:** with the reset removed (a test path only), the first 1–5 minutes of each new life show a carry-over in δ that the forecasts pay for; with it, the first-minute loss equals that of a fresh stream.
11. **`rates_read_state`:** a gain beyond seed noise means a variable's filling or draining depends on its own level; `body.rrs_ode`'s error says how far its gap steps are from the state-dependent law.

---

## 11. Ingredients, and what was left out

**Used** (cited to the X-files, and through them to their reports):
- **X1 K1:** needs act only through a memoryless overlay; stored state sees a need-free copy.
- **X2 I23:** the deficit acts only at read time; the carried state never reads it.
- **X2 I25:** a bounded, satiable deficit with smooth ramps, its law learned.
- **X3 D6:** need may scale precision or key a read, never shift a mean.
- **X3 C4:** affect as reads (the probes). **X3 D1:** the multi-horizon likelihood of both people. **X3 A7:** the ring. **X3 B7:** a gap is one exact step.
- **v8 (EM1):** line (3), (1·ch), `inputs.clean`, m, TwoSum (v7-5), R (v7-2), `cfg.step_time` and `absence_clock`, the gap-blind definition, the absence-flow sub-row (B.5), `inp.reset`, the K4 machinery, the route registry.
- **EL2's W5 (R†∘R at one frame)** and EM2's W3′ for δ¹'s context row.
- **EL3's twin as one function at two arguments** (CCEH1's ruling), for the need-free read.
- **From the field (from memory, labelled):** LRU's exponential decay parametrisation; Mamba's log-uniform Δ initialisation and packed-sequence resets; R2D2's burn-in; Blelloch's associative scan.

**Left out, deliberately:**
- I25's hand-set law and K1's caveat that the need dynamics stay innate: learned here.
- I24, the efference copy of her need-free act: EN3's slot. I26, the stake: a route to the forecast handle (B1, B4).
- Drive-reduction reward; a symmetric set point; physiological, self-report and relationship targets; a body term in x or any write.
- A learned step time on absences (Mamba-style Δ): it would let training decide how much an absence counts, which is `own.time`'s first ground.
- A reset at a new partner: it would decide `partner_maps` and `mourn.drains` by code.
- Training θ_b on his seat (`body_grad = both`): her law would then be learned from him as well; a test only.
- J-b3 and the body in `ttt` or the path standalone (four lines each); any gradient from the body into acts.

---

## 12. What could reach Claude

Nothing from this file. No fixed text for Claude is proposed. No ζ, δ, rate, satiation share, probe value, clock value or label is written into a prompt. The forecast handle has no public door (§9.4). How the body's state might change how Claude processes, without numbers or words (Principle 4), is not opened here. `send_snippets`, K9 and Q36 stay undecided.

---

## 13. Every objection the EM critics made against EM4, with its repair and where it sits

| # | Critic | Objection | Repair | Where |
|---|---|---|---|---|
| 1 | **CCEM1 EM4-S1 (serious)** | the shared body law reads differently typed inputs per slot; his seat runs it on swapped types, off its training distribution | **one map for both seats:** ĝ^p = (m^p ⊙ R†∘R(f^p, m^p), m^p) for p = 0, 1 under strong and complete; raw on both under weak. J-b2 638 → 624 (CCEM1's figure reproduced). `body.seat_types`; alive condition 5; prediction 9; `body_seats = em4` kept only as a priced departure path | (1·b); where-list (ĝ); §1.4; §2; §8.2; §10 |
| 2 | CCEM1 R7 | R†∘R or the 48-wide reading: either admissible; whichever must apply to both seats | R†∘R filed (equal widths with weak; one line with J-ae′; feature coordinates); `body_map = reading` (602) a gate-scale contrast | §1.4; arms; §8.1 |
| 3 | CCEM1 EM4-m1 | `rates_read_state` breaks "one Δt = two Δt/2" and "a gap step is exact" | both facts labelled "primary only"; `body.rrs_ode` against an fp64 ODE solve at 10 s, 1 h and 1 day, error printed; prediction 11 | where-list (exact facts); §2; §8.1; §10 |
| 4 | CCEM1 EM4-m2 | the slow-variable alive condition should print the horizon factor | k̂·L_b printed per variable with three labels (trained; weakly trained; set by initialisation and r_lo below 0.05) | §3.3; §4; §8.2 (3); §8.3 |
| 5 | CCEM1 EM4-m3 | the leak is a biased surrogate that can drift satiated variables | the drift of ξ − ζ* on > 99 %-satiated variables logged with its sign beside the leak share | §8.2 (2); §8.3 |
| 6 | CCEM1 R6 | the gradient leak is not counted; `rates_read_state` counts in its own arm | accepted: the leak stays out of the displays; the arm is printed at 632 | §Count |
| 7 | **CCEM2 Defect 1** | the scan does not reset at a life's birth; one life carries into the next | an affine reset mask in the scan (A_t = (1 − b_t)a_t), the TwoSum carry zeroed, pre-birth records masked in the window buffer and the ring; `body.reset_birth` at a birth mid-chunk, mid-window and at a window's first record, with zero cross-life gradient | where-list (reset); §2; I-5, I-8 |
| 8 | CCEM2 Defect 2 | the carried ζ₀ is up to five chunks stale | logged: fp64 replay from birth on four probe streams every 500 steps; max \|Δζ₀\| and \|Δδ⁰\| per variable; "window start stale" printed above a stated level; nothing changed automatically | §3.3; §8.3; I-17 |
| 9 | CCEM2 (window) | does the 300-s window fit, and is it enough? | restated: fits (≥ 4.2 GiB headroom with R on both seats); enough for 5–10 minutes; day-scale labelled data-silent | §3.3; §4; §7.4 |
| 10 | CCEM2 (pricing; slot) | J-b2's adder is conditional on the chain primary; price J-b2 with and without the chain | both rows: adder 9.2 with the chain in the set; 17.2 without it (chain primary as baseline); 44.2 with the whole chain lean block | §7.3; I-15 |
| 11 | CCEM2 item 7 | `body_input` withdrawn by EM4 but kept in EM1's H4 | `body_input` a read-only alias of the `p3_form` bundle | §8.1; I-16 |
| 12 | CCEM2 item 8 | the absence-flow slot misnamed `gap_rates` | read under v9's name; `gap_rates` stays Rule A's arm inside "moves" | where-list (Δt^b); I-6 |
| 13 | CCEM2 items 9, 10 (with EM3) | the AE body must take EM4's ĝ and bounded gate; generated frames must not reach ζ | this (1·b) is J-ae′'s body line; `own_src = sched_ctx` reaches the reading only; B9 a hard test in AE | §5.4; §9.4 |
| 14 | **CCEM3 EM4-m1; ruling 8** | under "moves" the body's step must be `absence_clock`'s κ_u(Δ), not "the drawn Δt" | Δt^b = Δt (1 − 𝟙^gap 𝟙^held) with Δt v8's own step time; stopped + moves = only fades exactly; `body.clock_row`; label "rest rates learned from synthetic gap steps only, mostly short gaps; the clock trained at raw only" | where-list (Δt^b); §3.4; §9.1; I-7 |
| 15 | CCEM3 EM4-m2 | `need_reach` and `his_body` are Rule A arms (neutral) | kept as Rule A arms, reported per K4 reading through the flip check | §8.1 |
| 16 | CCEM3 EM4-m3 | live, her body reads her rendered frame, a plant the data never saw | label "trained on recorded self-seats; live input is her rendered frame (open-loop data, closed-loop use)" beside the body's results | §4 |
| 17 | CCEM3 EM4-m4 | §9.2 mixed the record's no-place list with "no place in the body module" | two headings: rows that act on the host, not on ζ (placement), and the record's no-place list (kept) | §9.2; §9.3 |
| 18 | CCEM3 EM4-m5 | `bond.any`, `attn.feeds`: under strong his head channels reach her intake only through R | placement sentence restated: a mask, if it ever had a place, would act on the head part of his reading | §9.1 |
| 19 | CCEM3 (slot EN4) | the satiation alive check on real streams as a gate rule | the five alive conditions measured on held-out recorded streams; a gate without the report is not a gate; "no satiable variable learned on real streams" printed and nothing re-drawn silently | §8.2 |
| 20 | CCEM3 (slot EN4) | J-ae on lived time (join 3) at three lines without momentum | the body reads the host's step time, so on EM5's lived clock it takes Δc with no new line; the body part of join 3 is named here, its count and booking left to EN3 and EN5 | §5.5 |
| 21 | CCEM3 ruling 13 | the act route: written and not wired | kept; B10 and B11 (widened to her seat's R call) | §5.4; §9.4 |

No objection from the three EM critics against EM4 is left without a repair. CCEM2 also found EM4 fits with ≥ 4.3 GiB; the repairs here take ≈ 0.1 GiB of it.

---

## 14. Open items (none is an operator question)

- **For CCEN1:** whether Δt^b's definition (+33, or about +20 substituted) and the reset (+31) belong in the display; this file keeps both in the where-list on the standing of v8's Δt_t and `inp.reset`. Whether R†∘R on her own seat should be counted as a Principle-3 cost or as the price of seat symmetry (it is logged as `R.recon_own` either way).
- **For CCEN2:** the +9 % step cost and +0.35–0.4 GiB with R on both seats; whether the staleness probe's 500-step period and its threshold are right; whether births mid-chunk are frequent enough under v9's iterator that the mask matters beyond correctness.
- **For CCEN3:** whether seeing her own frame through her body map is faithful to Principle 3 or broader than it asks (this file reads it as consistency of one law, not as a Principle-3 requirement); whether "stopped + moves = only fades for the body" should be printed in v13's `own.time` row beside the chain's sentence.
- **Decided by measurement, not by loss:** κ̂ per run type; the bites of r_b, r_lo, g_max, σ²_min and the leak; the alive conditions per variable on real streams; k̂·L_b per variable; `R.recon_own`; the staleness probe.
- **Joins named, not written here:** J-ae′ (EN3 owns it; its body line is (1·b) as filed here); J-b2 on EN5's lived clock (three lines; EN5's chain line).

No experiments, training or simulations were run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
