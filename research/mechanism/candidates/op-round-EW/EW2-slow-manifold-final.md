# EW2: the slow manifold final, codable on v10.8: `sm.Step` as a module of record, the exact tick, a fixed-order reverse kernel, J-sm·𝒮 on the record's signatures, and J-sm-b written with its placement fact and lesions

Designer EW2, round EW, 2026-12-22, under the operator decision of 2026-12-21. Slot: the EW2 row of op-round-EW/00-brief.md (deepens EV2, op-round-EV/EV2-slow-manifold-run-ready.md; the body law and the need port are the module of record, EV5's engine/body/law.py as EW1 settles it). Hosted as **[P-EW2]** on v10.8 (EW1, written in parallel; §14 lists what this file needs from it). `sm.Step` (§4) is filed here as the module that EW3's J-ps·sm imports. **Nothing was trained, simulated or opened; no data was read.**

## Count and length, first

- **Equations: three display lines per setting, each one assignment.** One operation in five settings:
  - **J-sm (main):** (1) population, (2) slow state, (3) read. One state rule (z).
  - **Arm `sm.act = hardtanh`:** (1·h) for (1). One state rule.
  - **J-sm·𝒮 (the join with the body):** (1·𝒮), (2), (3·n). Two state rules (z, b), the tuple under CCES1's R-S1.
  - **J-sm·𝒮·h (the join on the arm; counted, new to this file):** (1·𝒮h), (2), (3·n). Two state rules.
  - **J-sm-b (the body's level into the population; written and counted, new):** (1·𝒮b), (2), (3·n). Two state rules.
- **Counting convention:** CCEB1's as kept through CCEN1's R-N1 and CCEO1's R-O1 to R-O6; CCER1's state-rule column; CCES1's R-S1 for the tuple. Tokens by CCEH1's `len.py` (the copy CCEU1 and CCEV1 used, run unchanged in /tmp/claude-0/EW2/), labels included. R on EV2's footing: R sym. = displayed + 20 (x^r's definition under `strong`), R wr. = R sym. + 83; weak footing for a join replaces ĝ's strong form (44 tokens) by (m ⊙ f, m) (17), as EU2, EV2 and CCEV1 did. `art.py` finds no macro glued to a letter in any block. A private count, not evidence.

| Setting | Lines (my run) | Weak / R sym. / R wr. | Against the EV parent (EV2) | State rules |
|---|---|---|---|---|
| **J-sm (main)** | (1) 52, (2) 100, (3) 57 | **209 / 229 / 312** | **identical (0 tokens)** | 1 |
| arm `sm.act = hardtanh` | (1·h) 62, (2) 100, (3) 57 | 219 / 239 / 322 | **identical** (+10 on main, as in EV2) | 1 |
| **J-sm·𝒮** | (1·𝒮) 272, (2) 100, (3·n) 137 | **482 / 529 / 612** | **identical**: every repair to the join is code, not display | 2 |
| J-sm·𝒮·h | (1·𝒮h) 281, (2) 100, (3·n) 137 | 491 / 538 / 621 | new count: **+9 on J-sm·𝒮** (`clip(·, −1, 1)` for `tanh` +8, label +1); CCEV1 estimated ≈ 622 | 2 |
| **J-sm-b** | (1·𝒮b) 290, (2) 100, (3·n) 137 | **500 / 547 / 630** | new setting: **+18 on J-sm·𝒮** (+ W_b(b_{t−1} − b*\|_{x_∅,1}) 17, label 1); CCEV1 estimated ≈ +5 for an uncentred level term, which would make the absent flow read an empty body (§8.3) | 2 |

**So this file is exactly as long as its parent in every setting the parent had** (main 312, arm 322, join 612). It adds two counted settings, J-sm·𝒮·h (+9 on the join) and J-sm-b (+18 on the join). Every repair asked of EV2 is made in code, tests, labels or the interface, at 0 display tokens. The display of line (2) is unchanged; the code computes the same value in a different association (W-12, §5.3), which is a rounding choice and not a new line.

---

## The three equations

**J-sm, main setting** (EV2's lines, byte for byte).

$$
\textbf{(1) population}\qquad p_t=\tanh\big(\tilde U z_{t-1}+W\big[\xi^{\circ}_t;\ \xi^{\bullet}_t\big]+\eta\big),\quad \xi^r_t=E\big(x^r_{t-7\ldots t}\big)
$$

$$
\textbf{(2) slow state}\qquad z_t=\bar z_0+e^{-r_{\min}\Delta t_t}\Big(a_t\,z_{t-1}+(1-a_t)\,\tfrac1N\tilde V^{\top}p_t-\bar z_0\Big),\quad a_t=1-\Delta t^{f}_t/\tau_t,\quad \tau_t=\tau_{\rm lo}\big(\tau_{\rm hi}/\tau_{\rm lo}\big)^{\sigma(w_\tau^{\top}[\xi^{\circ}_t;\,\xi^{\bullet}_t]+b_\tau)}
$$

$$
\textbf{(3) read}\qquad \big(\mu^r_t(\tau),\sigma^{2\,r}_t(\tau)\big)=D_\theta\Big(\mathrm{VIB}\big(\Pi[\,z_t;\ \xi^{\circ}_t;\ \xi^{\bullet}_t;\ \mathbf 1_r\,]\big),\ \kappa_t,\ \varphi(\tau)\Big)
$$

**Arm `sm.act = hardtanh`** (line (1) only):

$$
\textbf{(1·h) population}\qquad p_t=\operatorname{clip}\big(\tilde U z_{t-1}+W\big[\xi^{\circ}_t;\ \xi^{\bullet}_t\big]+\eta,\,-1,\,1\big),\quad \xi^r_t=E\big(x^r_{t-7\ldots t}\big)
$$

**J-sm·𝒮, the join with the body** (EV2's three lines byte for byte; 𝒮, ĝ and d̂ are EU2's strings).

$$
\textbf{(1·𝒮) population and body}\qquad \big(p_t,\ b_t\big)=\Big(\tanh\big(\tilde U z_{t-1}+W\big[\xi^{\circ}_t;\ \xi^{\bullet}_t\big]+\eta\big),\ \mathcal S_{\Delta t^b_t}\big(b_{t-1};\,\hat g_t,\,\mathbb 1^{\rm gap}_t\big)\Big),\quad \xi^r_t=E\big(x^r_{t-7\ldots t}\big),\quad \mathcal S_\Delta(b;x,\gamma)=b^\ast+(b-b^\ast)\odot e^{-\Delta\odot(\iota(x)+\ell(x,\gamma))},\ b^\ast=\iota(x)\oslash\big(\iota(x)+\ell(x,\gamma)\big),\quad \big(\iota(x),\ \ell(x,\gamma)\big)=\big(\Lambda(\mathrm{MLP}_{\iota}\,x),\ \Lambda(\mathrm{MLP}_\ell[x;\gamma])\big),\quad \Lambda(u)=r_{\rm lo}\big(r_b/r_{\rm lo}\big)^{\sigma(u)},\quad \hat g_t=\big[\hat g^{\circ}_t;\ \hat g^{\bullet}_t\big],\quad \hat g^p_t=\Big(m^p_t\odot\textstyle\sum_k\tilde q^p_kG_k(\hat z^p),\ m^p_t\Big),\ (\tilde q^p,\hat z^p)=R(f^p_t,m^p_t)
$$

$$
\textbf{(2) slow state}\qquad z_t=\bar z_0+e^{-r_{\min}\Delta t_t}\Big(a_t\,z_{t-1}+(1-a_t)\,\tfrac1N\tilde V^{\top}p_t-\bar z_0\Big),\quad a_t=1-\Delta t^{f}_t/\tau_t,\quad \tau_t=\tau_{\rm lo}\big(\tau_{\rm hi}/\tau_{\rm lo}\big)^{\sigma(w_\tau^{\top}[\xi^{\circ}_t;\,\xi^{\bullet}_t]+b_\tau)}
$$

$$
\textbf{(3·n) need-keyed read}\qquad \big(\mu^r_t(\tau),\sigma^{2\,r}_t(\tau)\big)=D_\theta\Big(\mathrm{VIB}\big(\Pi[\,z_t;\ \xi^{\circ}_t;\ \xi^{\bullet}_t;\ \mathbf 1_r\,]+\Pi_d\big(z_t\odot(q_t-q_t\big|_{\hat d=0})\big)\big),\ \kappa_t,\ \varphi(\tau)\Big),\quad q_t=\mathrm{nrm}\big(W_k\big[\xi^{\circ}_t;\ \xi^{\bullet}_t\big]+W_d\,\hat d_t\big),\quad \hat d_t=\big[\theta-b_t\odot e^{-T_a\odot\ell(\hat g_t,0)}\big]_+
$$

**J-sm·𝒮·h** ((1·𝒮h) for (1·𝒮); (2) and (3·n) as above):

$$
\textbf{(1·𝒮h) population and body}\qquad \big(p_t,\ b_t\big)=\Big(\operatorname{clip}\big(\tilde U z_{t-1}+W\big[\xi^{\circ}_t;\ \xi^{\bullet}_t\big]+\eta,\,-1,\,1\big),\ \mathcal S_{\Delta t^b_t}\big(b_{t-1};\,\hat g_t,\,\mathbb 1^{\rm gap}_t\big)\Big),\quad \xi^r_t=E\big(x^r_{t-7\ldots t}\big),\quad \mathcal S_\Delta(b;x,\gamma)=b^\ast+(b-b^\ast)\odot e^{-\Delta\odot(\iota(x)+\ell(x,\gamma))},\ b^\ast=\iota(x)\oslash\big(\iota(x)+\ell(x,\gamma)\big),\quad \big(\iota(x),\ \ell(x,\gamma)\big)=\big(\Lambda(\mathrm{MLP}_{\iota}\,x),\ \Lambda(\mathrm{MLP}_\ell[x;\gamma])\big),\quad \Lambda(u)=r_{\rm lo}\big(r_b/r_{\rm lo}\big)^{\sigma(u)},\quad \hat g_t=\big[\hat g^{\circ}_t;\ \hat g^{\bullet}_t\big],\quad \hat g^p_t=\Big(m^p_t\odot\textstyle\sum_k\tilde q^p_kG_k(\hat z^p),\ m^p_t\Big),\ (\tilde q^p,\hat z^p)=R(f^p_t,m^p_t)
$$

**J-sm-b** ((1·𝒮b) for (1·𝒮); (2) and (3·n) as above):

$$
\textbf{(1·𝒮b) population and body}\qquad \big(p_t,\ b_t\big)=\Big(\tanh\big(\tilde U z_{t-1}+W\big[\xi^{\circ}_t;\ \xi^{\bullet}_t\big]+W_b\big(b_{t-1}-b^\ast\big|_{x_\varnothing,1}\big)+\eta\big),\ \mathcal S_{\Delta t^b_t}\big(b_{t-1};\,\hat g_t,\,\mathbb 1^{\rm gap}_t\big)\Big),\quad \xi^r_t=E\big(x^r_{t-7\ldots t}\big),\quad \mathcal S_\Delta(b;x,\gamma)=b^\ast+(b-b^\ast)\odot e^{-\Delta\odot(\iota(x)+\ell(x,\gamma))},\ b^\ast=\iota(x)\oslash\big(\iota(x)+\ell(x,\gamma)\big),\quad \big(\iota(x),\ \ell(x,\gamma)\big)=\big(\Lambda(\mathrm{MLP}_{\iota}\,x),\ \Lambda(\mathrm{MLP}_\ell[x;\gamma])\big),\quad \Lambda(u)=r_{\rm lo}\big(r_b/r_{\rm lo}\big)^{\sigma(u)},\quad \hat g_t=\big[\hat g^{\circ}_t;\ \hat g^{\bullet}_t\big],\quad \hat g^p_t=\Big(m^p_t\odot\textstyle\sum_k\tilde q^p_kG_k(\hat z^p),\ m^p_t\Big),\ (\tilde q^p,\hat z^p)=R(f^p_t,m^p_t)
$$

**Under `strong` and `complete`** (unchanged): x^r_t = [R(y^r_t, m^r_t); m^r_t], with R written out on the R-wr. footing (+83).

### Where-list (EV2's holds item for item, except where marked ▲)

- **Seats and inputs.** r ∈ {∘ her, • him}; x^r_t the 49-d reading under `strong`/`complete` (65 cleaned features with validity under `weak`), after the one offline input stage. E is EQ6's causal convolution over 8 frames (in → 128, GELU, 128 → 32 per seat; learned seat offset); ξ^r_t = 0 for an absent seat. E's window is `cleared_at_gap`.
- **(1), (2).** N = 1,024 units, R = 32; Ũ, Ṽ ∈ ℝ^{N×R}, W ∈ ℝ^{N×64}, η ∈ ℝᴺ. Normalisation `sm.lip = one`: Ũ = U·min(1, √N/σ_max(U)), Ṽ likewise. ▲ **σ_max(U) = ‖U v₁‖**, with v₁ the top eigenvector of the R × R Gram matrix UᵀU taken in fp64 on the CPU once per optimiser step (the snapshot, §5.2); the value is exact for the current U and its gradient is the exact top-singular gradient (W-14). a_t = 1 − Δt^f_t/τ_t ∈ [0.2, 1]; τ ∈ [0.125 s, 100 s]; τ reads the inputs only. τ_∅ = τ_lo(τ_hi/τ_lo)^{σ(b_τ)}.
- **Durations.** ▲ `W.own_time(Δ, cfg, part)` (W-9) gives Δ_raw, D_clock and D_flow per declared part: z's part [B, L, 1], the body's [B, L, 8]. ▲ **One `own.time` stance per stream** binds z and the body together (CCEV3 obj. 2): the stream's stance fills 𝟙^held for z and for all eight body variables alike; no mixed cell is drawn (`rows.one_stance_per_stream`).
- **The absence.** `gap_form` per component (W-27): **z: `own_line(n)` with `plan = per_stream_ticks`**; **b: `fold`** (the module's composed pair on the real frame). n = max(1, min(⌈D_flow/(0.8 τ̂_∅)⌉, n_cap)), D_eff = min(D_flow, H), H = 0.8·n_cap·τ̂_∅; each substep has Δt^f = D_eff/n and Δt = D_clock/n. ▲ τ̂_∅ is the snapshot's host float (`num.hard` kind `sched`, snapshot declared, §5.2). n_cap 512 in training and the main validation print, 4,096 live and in a print beside.
- **Floor and pull.** z₀ = z̃₀/max(1, ‖z̃₀‖); birth and full drain z ← z₀ whatever the pull; z̄₀ = z₀ at pull on, 0 at pull off; r_min the permanence-floor row. Both rows are the operator's.
- **(3).** D_θ, VIB, Π, κ_t, φ(τ) are the harness's; Π's input is 98 wide; Π's z-columns start at ×10. VIB's noise is keyed by the real frame; ticks never draw.
- **Joins.** b ∈ (0, 1)⁸, her seat's body, stepped by `engine.body.law.BodyLaw` (the module of record) through ▲ **`composed(x, gap, *, D_flow, dt=0.1)`**; the port is ▲ **`NeedPort.forward(base, dn, *, perm=None)`**, returning (key, twin), the twin computed as nrm(base + 0.0) on the same path (CCEV1 EV5-m3). Π_d ∈ ℝ^{256×32}, its product computed apart and added. W_k ∈ ℝ^{32×64}, W_d as the module initialises it. The body's rates read ĝ and γ only; nothing carried reads d̂, q, the twin or the read.
- **J-sm-b only.** ▲ W_b ∈ ℝ^{N×8}, **initialised at 0** (so J-sm-b's birth is J-sm·𝒮's birth bit for bit). b*|_{x_∅,1} is the body's absent balance, `BodyLaw.rest()`, a value of the displayed b* at the absent frame, not a new function. **The absent input sets every read of line (1) to its absent value:** ξ = 0 and the level at its absent balance, so the level term is exactly 0 on every substep and the absent flow is J-sm's T_∅. On real frames the level read is b_{t−1}; on the first real frame after a gap that is the level she left with (one frame; label).

**Order at each frame:** 0. if a gap ends here, z's substep ticks (own line at the absent input); 1. line (1) on the real frame (the body's composed pair over the gap and the frame together, in the join); 2. line (2); 3. line (3).

### In words

- She carries 32 numbers: where a population of 1,024 units sits in a learned 32-dimensional space of slow patterns. Both people's faces and voices, read through her own body map, push it; its own connections decide which pushes last. Nothing writes a memory.
- Under the main setting two different pasts can stay at most √(8.39 τ_hi/D) of the state's radius apart after D seconds of flow, whatever happens. Under the hard-tanh arm there is no such ceiling.
- An absence is the same line run with an empty input, now on a host-built plan of ticks per stream, from one parameter snapshot per optimiser step, with pad ticks that are exact identities.
- In the join her eight body numbers sit beside the slow state; where a number falls short of its learned level, the lack tilts how the slow state is read, and nothing else. In J-sm-b her body's level also pushes the population on real frames (never during an absence), so a level held for a while can leave a trace in the slow state, as far as the learned flow is slow to undo it.

---

## 1. Every objection from the EV critics against EV2, with its repair and where it sits

| # | Objection (critic) | Repair | Where |
|---|---|---|---|
| 1 | **S-1 call sites (CCEV1 serious, shared; CCEV2 W-2): the join called the retired `body.step(gh, gap, D_clock, D_flow)`**, silently wrong under EV1's text, raising under EV5's | the join calls **`F.body.composed(gh, bt.gap, D_flow=Df)`** only (keyword-only D_flow from `W.own_time(..., part='body')`; dt left at 0.1); no call of `step` anywhere, so either resolution of `step` in v10.8 (alias that raises, or the same object) is safe; `body.call_sites` passes on [P-EW2]'s code; fades on z read D_clock outside the law | §8.1; §9 code; §14 E-1 |
| 2 | W-6 (CCEV2): `port.key(base=…)` does not exist; base [B, L, 32] against the port's [B, H_d, d_q] | `F.port(base.flatten(0, 1)[:, None], dn.flatten(0, 1), perm=pBL)` and reshape; the derangement of streams lifted to B·L rows as pBL = perm·L + frame; no `key` alias | §8.1; §9 code |
| 3 | W-9 (CCEV2): D_flow's shape per part | `W.own_time(Δ, cfg, part)` with z's [B, L, 1] and the body's [B, L, 8]; `.clock` and `.flow` accessors | where-list; §14 E-3 |
| 4 | **W-10 (CCEV2): n reads a parameter snapshot that v10.7 rejects** | **`num.hard` kind `sched` with a declared snapshot**: `Snap` (τ̂_∅ and the two Gram eigenvectors) is built only in `slot.after_backward`, hashed into the step log, never inside a forward; forced flip n ± 1; `sm.n_schedule_only` | §5.2; §14 E-4 |
| 5 | **W-11 (CCEV2): the absence must be a per-stream tick plan** | `sm.plan` (host, per batch) is part of the module of record; `gap_form = own_line(n)` with `plan = per_stream_ticks`, the family owning `run_chunk`; `gap.own_line_equal` compares the plan with n calls of `Step.forward` per stream | §4; §5.1; §14 E-5 |
| 6 | **W-12 (CCEV2): the pad tick is not bit-exact at pull on** | (i) `where(pad, z, ·)` on the schedule-tagged pad bit; (ii) the floor term computed as c·y + (1 − c)·z̄₀, so at c = 1 the pull's z̄₀ enters only times +0: **(on, 0) and (off, 0) give equal z on every tick** (`rows.pull_floor0_equal`, compared with `==`, which identifies ±0) | §5.3; §4 code |
| 7 | **W-13 (CCEV2): the fused reverse kernel's parameter gradients** | the per-tick adjoint written out; the reverse kernel writes δ [M, K, N], p [M, K, N], g̃ [M, K, R] and g_τ [M, K]; ∂Ũ, ∂Ṽ are **two GEMMs in a fixed order** under deterministic cuBLAS; the gradient into the drive's source slots is a gather on frame ticks (one tick each) and a fixed-order masked sum on substep ticks; no atomics | §6.2 |
| 8 | W-14 (CCEV2): Gram σ_max deterministically | fp64 `eigh` of UᵀU and VᵀV on the CPU (single-threaded under `det_mode`) inside the snapshot; σ_max = ‖U v₁‖ on the device; V-SM-j (R = 1,728) booked at +0.3–0.6 beside, exact, no Lanczos | §5.2; §11 |
| 9 | W-15 (CCEV2): fixed tolerances over 1,600 ticks fail correct kernels | (i) one tick, teacher-forced, at 10⁻⁶ + 10⁻⁶\|z\|; (ii) trajectories against an independent fp64 reference at K·log₂N·u·(1 + \|z\|) (≈ 9.7·10⁻⁴(1 + \|z\|) at K = 1,624); backward at v10.8's length-scaled bound | §6.3 |
| 10 | **W-16 (CCEV2; CCEV1 EV3-m2; CCEV3 EV3 obj. 3): `sm.Step` as one object for J-sm and J-ps·sm** | **`engine/sm/step.py`, signature in §4**: `Step(N, R, *, act)`, `forward(z, C, tau, *, df, dr, pad, zb, r_min, UV)`, `scan(…, plan, …, frame_hook=None, fused=False)`, `snapshot`, `norm`, `plan`, `Plan.rows(n)`, `tau_of`; the drive C and τ passed in, so EV3 passes W[e; σ(e)⊙ε] + b; `sm.module_of_record` | §4 |
| 11 | W-22 (CCEV2): `requires_cells` | J-sm: V-SM-j, V-SM-b, V-SM-m, R = 1 and the arm as gate cells; J-sm·𝒮: V-N-sm, J-sm at R = 40; J-sm-b: L-b (= J-sm·𝒮 by flag), S-b | §8.4; §14 E-11 |
| 12 | W-24 (CCEV2): the block holds the arm's cell | said: the J-sm block (25.65) holds the hard-tanh gate cell, so Z17 and Z18 are one set | §11 |
| 13 | W-26 (CCEV2): the meaning of `max_delay = 0` | J-sm and J-sm·𝒮 declare 0 (her readings reach z, the body and the read on the same frame); **J-sm-b declares 1** (the level reaches z one frame later); window = max_delay + 20 | §14 E-12 |
| 14 | **W-27 (CCEV2): one family, two gap forms** | `gap_form = {z: own_line(n), b: fold}`; `gap.own_line_equal` on z, `slot.conform.gap_fold` on b | where-list; §14 E-6 |
| 15 | W-28 (CCEV2; CCEV3): never-list, routes, labels, column | never-list completed (§14 E-13); routes O12-1…O12-5 (O12-5 new, J-sm-b); labels and the [P-EW2] column (§15) | §14; §15 |
| 16 | EV2-T3 (CCEV2): the arm's dead units at birth | **`sm.clip_share`** (share of units on the flat parts of clip, per tick; validation and gate; per particle when EW3 imports the arm) printed beside A6, read by nothing | §10 |
| 17 | **EV2-T4 (CCEV2), EV5-T2: the join's ladder cannot see an inert body under Adam** | the join's ladder reads **`port.body_grad_share`** and **`body.theta_walk`**'s displacement-to-path ratio (EW5's rule, offered to every join holding a body; EW5's text governs if worded differently): share < 10⁻² at 5 % of the gate run, or ratio < 0.1 at 20 % → the join's body re-runs at ×10 (+2.83 beside); pre-registered, by measured quantities, never by loss; the same in J-sm-b | §8.1; §11 |
| 18 | CCEV2 price: tick-plan sensitivity; the join on a blended footing | printed: L .6 → κ̂ 1.02 / 1.38 beside; the join on 1.08 / 1.48 (21.1 / 28.9 h) | §11 |
| 19 | **EV2-m1 (CCEV1): H1's convergence is asymptotic** | cell and H1 read: "within one absence: never farther from any resting point (Fejér); convergence as the absent flow continues (beyond H, not advanced)" | §3.2; §3.3 |
| 20 | EV2-m2 (CCEV1): F stated at floor 0 | **Proposition F at any floor**: two pasts differ by at most min(e^{−r_min D_clock}·d₀, (d₀^{−2} + 2c_ψΘ)^{−1/2}) | §3.1 |
| 21 | EV2-m3 (CCEV1): the one-frame bound is nearly vacuous | printed as "≤ 2·0.1/τ_t (≤ 1.6 at τ_lo); learned: **`sm.step_size_q99`**" | §3.1; §15 |
| 22 | EV2-m4 (CCEV1): F's depth consequence | label beside `own.time` and A6: "under `sm.act = tanh`, any trace of an earlier stretch of life is at most √(8.39 τ_hi/D) of the radius after D seconds of flow; no difference above 0.05 survives about 3.9 days of flow"; a fact about expressivity, not a switch | §3.1; §15 |
| 23 | CCEV1 §7: J-sm·𝒮·h ≈ 622 | written and counted: 491 / 538 / **621** | displays; §8.2 |
| 24 | **CCEV3 obj. 1: the (moves, floor > 0) cell omits that its destination follows the pull** | the cell: converges toward the floored step's own fixed point z*_f, the unique solution of z = μT_∅(z) + (1 − μ)z̄₀ with μ = ch/(1 − c(1 − h)) (→ 1/(1 + r_min τ_∅) as n grows), so it depends on the pull through z̄₀; ‖z*_f‖ ≤ μ at pull off; distance to it ≤ e^{−r_min D_clock}·d₀; two pasts as F at any floor | §3.3 |
| 25 | **CCEV3 obj. 2: one stance per stream for z and b** | one stance binds both; no mixed cell; `rows.one_stance_per_stream` | where-list; §15 |
| 26 | CCEV3 obj. 3: O12-4's wording | "O12-4: his forecast decoded at the twin key, beside his forecast at the key, on validation only; what her need changes in what she expects of him; not an estimate of her effect on him; read by no act, row, loss or admission rule" | §15 |
| 27 | CCEV3 obj. 4: "moves" is lived only up to H | arm label beside the `own.time` row (§15) | §3.3; §15 |
| 28 | CCEV3 ruling 2: inherited-flow label on the join's z | carried on J-sm·𝒮, J-sm·𝒮·h and J-sm-b for z (identical absent flow in all three, §8.3) | §15 |
| 29 | **CCEV3, CCEV1, CCEV2: J-sm-b written with its placement fact and L-b, or left recorded** | **written and counted** (630), with the placement fact, the lesion L-b (exact by flag: J-sm·𝒮) and a sham level S-b, both gate cells beside, never Rule A, never by loss; the absent flow untouched (the level reads its balance on substeps), so F1, H1–H3 and the forgetting table hold verbatim | §8.3 |
| 30 | CCEV3 never-list items (V-N-sm, R = 40, n_cap, `sm.trunc_move`) | in the never-list with `sm.lip`, `sm.act`, L-b, S-b, the ladder rule and `rows.one_stance_per_stream`'s drawing | §14 E-13 |

---

## 2. What does not change

R1 (one resting point at every input under tanh), Lemma R2, Proposition F and Corollaries F1–F2, H1–H3 for the arm, P1 (bounded), P2 (non-expansive at every step), P4 (τ_n = −hτ/ln(1 − h(1 − λ)) → τ/(1 − λ)), P5 and P6, U1–U4 for the join, the forward-Euler share, the tick plan's arithmetic (mean 1,246 ticks per 600-frame chunk, p95 1,624, at τ_∅ = 3.2 s), the horizon rule (`sm.trunc_move` > 0.05 → the n_cap = 2,048 cell beside), the alive bars and the objective are EV2's, re-derived by CCEV1 and not repeated here. §3 states only the corrected and added statements.

---

## 3. What it forgets, corrected (EV2-m1 to m4, CCEV3 obj. 1 and 4)

Notation as EV2: T(z) = Ṽᵀφ(Ũz + c)/N; one step z ↦ z̄₀ + c_f((1 − h)z + hT(z) − z̄₀), h = Δt^f/τ, c_f = e^{−r_min Δt}; Θ = Σ h_k; ψ(u) = u − 2tanh(u/2) ≥ c_ψu³ on (0, 2], c_ψ = 0.0596.

### 3.1 Main setting (tanh)

**Proposition F (at any floor; EV2-m2).** For two trajectories under the same inputs, rows and schedule, from z₀, z₀′ with d₀ = ‖z₀ − z₀′‖:

‖z_Θ − z′_Θ‖ ≤ min( e^{−r_min D_clock}·d₀ , (d₀^{−2} + 2c_ψΘ)^{−1/2} ).

*Proof.* With u_k the distance, u_{k+1} ≤ c_f((1 − h)u_k + h·2tanh(u_k/2)) (Lemma R2). Since (1 − h)u + 2h tanh(u/2) ≤ u, u_{k+1} ≤ c_f u_k, which gives the first bound. Since c_f ≤ 1, u_{k+1} ≤ u_k − hψ(u_k), and EV2's telescoping gives the second. Both hold at once. ∎

**The depth label (EV2-m4; 0 tokens), beside `own.time` and A6:** "under `sm.act = tanh`, any trace of an earlier stretch of life is at most √(8.39 τ_hi/D) of the radius after D seconds of flow (in session, or across an absence under 'moves'); no difference above 0.05 of the radius survives 8.39·100/0.05² s ≈ 3.9 days of flow. Across weeks of living, what survives beyond that is decided by the read's gain and the inputs' noise; persistence of larger traces beyond days is carried, if at all, by the arm, by 'only fades', or by another family." A fact about expressivity, not a switch.

**The one-frame bound (EV2-m3).** At floor 0, z_t − z_{t−1} = (1 − a_t)(T(z_{t−1}) − z_{t−1}), so ‖z_t − z_{t−1}‖ ≤ 2·0.1/τ_t on a real frame (a floor adds at most (1 − c_f)·2) (≤ 1.6 at τ_lo = 0.125 s, ≤ 0.002 at τ_hi). Printed with the learned figure beside: **`sm.step_size_q99`**, the 99th percentile over validation real frames of ‖z_t − z_{t−1}‖, and the distribution of τ_t (quantiles 1, 50, 99 %). Validation only, read by nothing.

### 3.2 Arm (hard-tanh)

**H1 worded at finite horizon (EV2-m1).** Fix(T_∅) is non-empty, closed and convex; at floor 0 each absent substep is Fejér monotone with respect to it. **Within one absence: never farther from any resting point than at its start; convergence to a point of Fix(T_∅) holds as the absent flow continues (Reich 1979), and flow beyond H is not advanced.** H2 (the exact projection where one activation pattern holds) and H3 (continua representable, non-generic) unchanged.

### 3.3 The absence row at every stance and floor (ξ = 0; the same in J-sm·𝒮, J-sm·𝒮·h and J-sm-b for z)

| `own.time` stance, floor | **Main (tanh)** | **Arm (hard-tanh)** |
|---|---|---|
| "moves", r_min = 0 | toward the one resting point z*_∅ (R1); **remainder ≤ min(d₀, √(8.39 τ_∅/D_eff))**: ≤ 0.143 of the radius at the training horizon, 0.051 at the live one | **within one absence: never farther from any resting point (Fejér); convergence as the absent flow continues (beyond H, not advanced).** Where H2's region holds, the limit is the projection P_F z₀ |
| "moves", r_min > 0 | **toward the floored step's own fixed point z*_f: the unique solution of z = μT_∅(z) + (1 − μ)z̄₀, μ = c_f h/(1 − c_f(1 − h)) for the substep in use (μ → 1/(1 + r_min τ_∅) as n grows). It depends on the pull through z̄₀; at pull off ‖z*_f‖ ≤ μ. Distance to it ≤ e^{−r_min D_clock}·d₀; two pasts ≤ min(e^{−r_min D_clock}d₀, √(8.39 τ_∅/D_eff))** | the same fixed-point statement (μT_∅ is a strict contraction for μ < 1, so any resting set collapses to the one point z*_f); distance ≤ e^{−r_min D_clock}·d₀ |
| "only fades", r_min = 0 | **the identity: she returns exactly as she left** | the identity |
| "only fades", r_min > 0 | toward z̄₀ by exactly the share 1 − e^{−r_min D_clock} | the same |
| stopped clock | nothing | nothing |
| absence longer than H | flow beyond H not advanced; F1 reads D_eff = H; the floor's fade runs on D_clock in full | flow beyond H not advanced; **"under the arm, 'moves' over an absence longer than H advances H of flow (2.9 h at τ_∅ = 3.2 s live); `sm.horizon_hit` and `sm.trunc_move` printed per stance; the row's level is not changed by the horizon"** |

*Check of μ (private, /tmp/claude-0/EW2): the floored step's fixed point satisfies z(1 − c(1 − h)) = (1 − c)z̄₀ + chT(z); dividing gives μ; iterating the step on a random normalised network reproduces it to 10⁻¹⁷. Not evidence.*

---

## 4. `sm.Step`: the module of record (filed for J-sm, J-sm·𝒮, J-sm·𝒮·h, J-sm-b and EW3's J-ps·sm)

**File:** `engine/sm/step.py` (v10.7's registry row "sm/step.py, owner [P-EV2]" moved to [P-EW2]; one file, one owner; users import it, never copy it). Lines (1)–(2) live here and nowhere else. Each family holds its own instance (its own U, V), as with `BodyLaw`.

```python
# engine/sm/step.py -- sm.Step: THE code of record for the slow manifold's lines (1)-(2). Owner [P-EW2]. Imported, never copied.
TAU_LO, TAU_HI, HS = 0.125, 100., 0.8                     # engineering; tau range, substep bound h <= HS (never by loss)
@dataclass(frozen=True)
class Snap:                                               # num.hard kind 'sched', snapshot declared: built only in slot.after_backward
    tau0: float; vU: Tensor; vV: Tensor; gapU: float; gapV: float; step: int     # vU, vV [R]: fp64 top eigenvectors of U^T U, V^T V, cast fp32
@dataclass(frozen=True)
class Plan:                                               # per-stream tick plan; host-built before the chunk; every field schedule-tagged
    src: Tensor; df: Tensor; dr: Tensor; pad: Tensor; frame_tick: Tensor          # [M,K] long (src == L: the absent slot), [M,K], [M,K], [M,K] bool, [M,L] long
    def rows(s, n): return Plan(*(t.repeat_interleave(n, 0) for t in (s.src, s.df, s.dr, s.pad, s.frame_tick)))   # n rows per stream (particles)
def tau_of(u): return TAU_LO * (TAU_HI / TAU_LO) ** torch.sigmoid(u)               # the one tau map; u = w_tau . input + b_tau (owner's)
def plan(gaps, L, *, tau0: float, n_cap: int) -> Plan:                             # gaps: per stream {t: (D_clock, D_flow)} from W.own_time(part='z')
    ticks = [[] for _ in gaps]
    for s, g in enumerate(gaps):
        for t in range(L):
            if t in g:
                Dc, Df = g[t]; n = max(1, min(ceil(Df / (HS * tau0)), n_cap)); De = min(Df, n_cap * HS * tau0)
                ticks[s] += [(L, De / n, Dc / n)] * n                             # substeps at the absent input; h = De/(n tau0) <= 0.8
            ticks[s].append((t, 0.1, 0.1))                                        # the real frame
    return pad_identity(ticks, L)                                                 # pads (L, 0, 0) flagged pad=True; frame_tick per real frame
class Step(nn.Module):
    def __init__(s, N: int, R: int, *, act: str):                                 # act: sm.act in {'tanh','hardtanh'}, never by loss
        super().__init__(); s.N, s.R, s.act = N, R, act
        s.U, s.V = Parameter(torch.randn(N, R)), Parameter(torch.randn(N, R))   # overlaps ~ 0 at birth: no slow direction
    @torch.no_grad()
    def snapshot(s, tau0: float, step: int) -> Snap:                              # after each optimiser step only; fp64, CPU, single thread
        eU, QU = torch.linalg.eigh((s.U.T @ s.U).double().cpu()); eV, QV = torch.linalg.eigh((s.V.T @ s.V).double().cpu())
        return Snap(tau0, QU[:, -1].float().to(s.U.device), QV[:, -1].float().to(s.V.device), float(eU[-1] - eU[-2]), float(eV[-1] - eV[-2]), step)
    def norm(s, sn: Snap):                                                        # sigma_max = ||U v1|| (exact for this U; gradient u1 v1^T)
        f = lambda M, v: M * torch.clamp(math.sqrt(s.N) / torch.linalg.vector_norm(M @ v), max=1.)
        return f(s.U, sn.vU), f(s.V, sn.vV)
    def phi(s, v): return torch.tanh(v) if s.act == 'tanh' else v.clamp(-1., 1.)
    def forward(s, z, C, tau, *, df, dr, pad, zb, r_min, UV):                     # ONE TICK. z [M,R]; C [M,N]; tau, df, dr, r_min [M]; pad [M] bool; zb [M,R]
        Ut, Vt = UV; p = s.phi(z @ Ut.T + C)                                      # line (1)
        a, c = 1. - df / tau, torch.exp(-r_min * dr)                              # forward-Euler share; exact floor fade
        y = a[:, None] * z + (1. - a)[:, None] * ((p @ Vt) / s.N)                 # line (2) before the floor
        return torch.where(pad[:, None], z, c[:, None] * y + (1. - c)[:, None] * zb)   # pads exact; zb only times (1 - c)
    def scan(s, z, C, tau, *, plan: Plan, zb, r_min, UV, frame_hook=None, fused=False):   # C [M,S,N], tau [M,S] at source slots -> Z [M,K,R]
        if fused and frame_hook is None: return RunScan.apply(z, C, tau, plan, zb, r_min, *UV, s.act)   # §6: same ops, one block per row
        Z = []
        for k in range(plan.src.shape[1]):
            if frame_hook is not None: z = frame_hook(z, k)                       # e.g. EW3's ancestors, called on every tick; acts on real-frame ticks
            j = plan.src[:, k]; r = torch.arange(z.shape[0], device=z.device)
            z = s(z, C[r, j], tau[r, j], df=plan.df[:, k], dr=plan.dr[:, k], pad=plan.pad[:, k], zb=zb, r_min=r_min, UV=UV)
            Z.append(z)
        return torch.stack(Z, 1)
```

**The exact signatures EW3 imports** (rows M = B for J-sm, B·N_p for particles; every duration keyword-only):
- `engine.sm.step.Step(N: int, R: int, *, act: str)`; J-ps·sm instantiates `Step(1024, 64, act=cfg.sm_act)`.
- `Step.forward(z [M,R], C [M,N], tau [M], *, df [M], dr [M], pad [M] bool, zb [M,R], r_min [M], UV) -> z [M,R]`.
- `Step.scan(z [M,R], C [M,S,N], tau [M,S], *, plan: Plan, zb, r_min, UV, frame_hook=None, fused=False) -> Z [M,K,R]`; `frame_hook(z [M,R], k: int) -> z [M,R]` is called before every tick and must be the identity on non-frame ticks (it reads `plan.frame_tick`); the fused kernel runs only with `frame_hook=None`.
- `Step.snapshot(tau0: float, step: int) -> Snap`; `Step.norm(snap) -> (Ũ, Ṽ)`.
- `plan(gaps, L, *, tau0: float, n_cap: int) -> Plan`; `Plan.rows(n) -> Plan`; `tau_of(u) -> tau`; constants `TAU_LO`, `TAU_HI`, `HS`.
- **What the caller supplies:** the drive C at source slots (S = L + 1, slot L the absent drive) and τ there. J-sm passes C = Wξ + η, τ = tau_of(w_τᵀξ + b_τ), and τ̂_∅ = tau_of(b_τ). EW3 passes C = W[e; σ(e)⊙ε] + b on frames and W[e_∅; 0] + b on the absent slot (ε = 0 on substeps), τ = tau_of(w_τᵀe + b_τ), τ̂_∅ from its own absent e, and its resampling in `frame_hook`. Its noise draws are EW3's, keyed by real frame.
- **Tests that make it one object** (phase 0b): **`sm.module_of_record`**: `type(f.sm) is engine.sm.step.Step` for every family holding it ([P-EW2]'s four settings, J-ps·sm), with `is`, never `isinstance`; a source scan fails if any other file defines `Step`, `RunScan`, `plan` or `tau_of` under engine/sm, or contains the expression `1 - df / tau` or `1. - df / tau`; the file's hash in every run header. **`sm.ref_independent`**: tests/sm_ref.py imports only torch and computes the display's form in fp64 (z̄₀ + c(a z + (1 − a)T − z̄₀)). EV3's `sm.step_shared` is the same test.

---

## 5. The absence, codable

### 5.1 The tick plan (W-11)
`plan` is host code over schedule-tagged values only (the gaps' durations from `W.own_time`, L, the snapshot's τ̂_∅, n_cap): it runs on the CPU per batch before the chunk, needs no host sync, and is graph-capturable. Every tick is a real step of its own stream or a pad flagged exact; the sequential length is the longest stream's 600 + substeps. **A.11's `own_line(n)` with `plan = per_stream_ticks`**: the family owns `run_chunk`. `gap.own_line_equal` checks, per stream, that the plan's ticks equal n calls of `Step.forward` at the absent drive followed by the frame, bit for bit under `det_mode()`.

### 5.2 The snapshot (W-10, W-14)
- **What it holds:** τ̂_∅ (host float) and the fp64 top eigenvectors v₁(UᵀU), v₁(VᵀV) cast to fp32, with the eigen-gaps (`sm.sigma_gap`) and the step number.
- **When:** built only in `slot.after_backward`, after each optimiser step (one device-to-host read of an R × R matrix pair and one scalar per step). Parameters do not change within a forward pass, so **the snapshot equals the live parameters in value throughout the forward**, while gradients flow through the live tensors: a = 1 − Δt^f/τ_∅ is differentiable in b_τ, and σ = ‖U v₁‖ is differentiable in U with v₁ held (the exact top-singular gradient u₁v₁ᵀ for a simple top value; `sm.sigma_gap` logs how close to degenerate it is).
- **Registered as:** `num.hard` kind `sched` with a declared snapshot; hashed into the step log; never refreshed inside a forward; its forced flip is n ± 1 (`hard.force`). **`sm.n_schedule_only`**: n, D_eff and the plan are unchanged when every tensor in the graph is perturbed within a step. **`sm.sigma_host`**: σ from the snapshot equals an fp64 SVD's top value to 10⁻⁶ relative, and two runs give it bit for bit (LAPACK single-threaded under `det_mode`).
- **Why a snapshot and not a constant** (CCEV2 W-10): a constant τ_ref ≤ τ_lo would cap the training horizon at 0.8·512·0.125 ≈ 51 s; a larger constant breaks h ≤ 0.8.
- At V-SM-j (R = 1,728) the CPU `eigh` costs ≈ 0.5–1 s per step: booked +0.3–0.6 data-centre GPU-h beside (CCEV2's estimate), exact; no approximate form is filed.

### 5.3 The exact identity tick and the pull at floor 0 (W-12)
- **Pad ticks:** `where(pad, z, ·)` returns z bit for bit (`iter.pad_identity` per tick).
- **The association:** the code computes c·y + (1 − c)·z̄₀ with y = a z + (1 − a)Ṽᵀp/N, equal in value to the display's z̄₀ + c(y − z̄₀). At r_min = 0, c = e^{−0} = 1 exactly and 1 − c = +0, so z̄₀ enters as ±0 and **pull on and pull off give equal z on every tick** (equal under `==`; the two can differ only in the sign of an exactly zero coordinate, which no downstream product distinguishes in value). This makes CCEV3's "(on, 0) ≡ (off, 0), drawn once" exact in fp32, not only in exact arithmetic: **`rows.pull_floor0_equal`**.
- The display is unchanged; `body.display_ref`-style fp64 checks of the display (`sm.ref_independent`) hold at the length-scaled tolerance (§6.3).

---

## 6. The kernel, forward and reverse, and its tests

### 6.1 Forward (as EV2; one change)
One thread block per row loops over its own ticks; Ũ, Ṽ (256 KB fp32) read-only through L2; p, z and a fixed-order reduction scratch in ≤ 16 KB of shared memory; Ṽᵀp reduced in a fixed tree order, no atomics. **Change:** the drive row C[m, src[m, k]] is read by index inside the kernel, so no gathered [M, K, N] drive is ever formed (saves ≈ 406 MiB at K = 1,624 against CCEV2's accounting). z per tick saved ([64, K, 32] fp32 ≈ 13 MB); p recomputed in the reverse pass. Fallback: the 4-block cooperative split. V-SM-j runs unfused.

### 6.2 Reverse: the per-tick adjoint and the fixed-order parameter gradients (W-13)
Per tick k, from saved z_{k−1}, recompute pre_k = Ũz_{k−1} + C_k and p_k = φ(pre_k). With g_k = ∂L/∂z_k (the read's contribution at frame ticks plus what tick k + 1 passed back):
- **pad tick:** g_{k−1} = g_k; nothing else is written (δ_k = 0, g̃_k = 0, g_τ,k = 0).
- **otherwise:** g_y = c_k g_k; **g̃_k = (1 − a_k) g_y / N** [R]; δ_k = (Ṽ g̃_k) ⊙ φ′(pre_k) [N] (tanh′ = 1 − p²; clip′ = 1 on the closed band, 0 outside, matching `clamp`'s subgradient); **g_{k−1} = a_k g_y + Ũᵀδ_k**; g_a,k = g_yᵀ(z_{k−1} − Ṽᵀp_k/N) and **g_τ,k = g_a,k·df_k/τ_k²**; g_z̄₀ += (1 − c_k)g_k. (c_k has no learned parameter: r_min is an operator row.)
- Each per-tick product (Ũᵀδ_k over N, Ṽg̃_k over R) is a fixed-order reduction inside the block, as in the forward.
- **The kernel writes** δ [M, K, N], p [M, K, N], g̃ [M, K, R], g_τ [M, K] and the carried g_{z,0}.
- **Parameter gradients, outside the kernel, in a fixed order:** **∂L/∂Ũ = Σ_{m,k} δ_{m,k} z_{m,k−1}ᵀ** and **∂L/∂Ṽ = Σ_{m,k} p_{m,k} g̃_{m,k}ᵀ**, each one GEMM ([N, MK] × [MK, R]) under `torch.use_deterministic_algorithms(True)` with a fixed cuBLAS workspace. **Drive and τ at source slots:** frame slots by gather (each frame tick appears once, so no sum), the absent slot by a masked sum over K in a fixed order (`torch.sum` along K, not `index_add_`, which uses atomics). Then autograd carries ∂L/∂C to W, η, E and ∂L/∂τ to w_τ, b_τ, and ∂L/∂Ũ through the normalisation to U.
- **Memory:** δ and p ≈ 406 MiB each at B = 64, K = 1,624 (fp32), g̃ ≈ 13 MB. Headroom on a 24-GB card **≥ 11 GiB** for J-sm, the arm, J-sm·𝒮 and J-sm-b (CCEV2's figure after W-13; the drive no longer gathered gives back ≈ 0.4 GiB, not claimed).

### 6.3 Tests (phase 0b; tolerances that grow with length, W-15)
- **`sm.tick_teacher_forced`:** for random (z, C, τ, df, dr) at every tick kind, the fused tick against `Step.forward` at |Δz| ≤ 10⁻⁶ + 10⁻⁶|z|.
- **`sm.kernel_vs_loop`:** the fused scan and the reference loop each against the fp64 `tests/sm_ref.py` over a chunk of K ≥ 1,600 ticks with ≥ 2 gaps, pads, both pulls, floors 0 and > 0, both activations: |Δz| ≤ K·log₂N·u·(1 + |z|), u = 2⁻²⁴ (≈ 9.7·10⁻⁴(1 + |z|) at K = 1,624). Backward: ∂U, ∂V, ∂C, ∂τ against fp64 autograd of the reference at v10.8's length-scaled form 4·K·u·Σ|g|.
- **`det.control_equal`:** two fused runs, forward and backward, bit for bit.
- **`iter.pad_identity`** per tick; **`rows.pull_floor0_equal`**; **`gap.own_line_equal`**; **`sm.n_schedule_only`**; **`sm.sigma_host`**; **`sm.module_of_record`**; **`sm.ref_independent`**.
- Joins: **`body.call_sites`** (v10.8's AST lint) over [P-EW2]'s code; `body.module_of_record`; `nest.jsm_s_jsm` (W_d ≡ 0 ⇒ J-sm bit for bit on z and the read); **`nest.jsmb_jsms`** (L-b flag ⇒ J-sm·𝒮 bit for bit); **`nest.jsmsh_jsms`** (act = tanh ⇒ J-sm·𝒮); `slot.conform.gap_fold` on the body part; `sm.ctx_read_free` (no carried state reads the port's output); `rows.one_stance_per_stream`.

---

## 7. Training data and objective

- **Data:** the Seamless Interaction **train** split, both people's 65 cleaned features and validity per 100-ms window (training/data/README.md, loader.py `Windows`; shapes as the parents took them; no data opened), after the one offline input stage, read through her body map under `strong`; lives chained by the iterator; synthetic gaps by the harness's gap law (labelled), run by the family's own lines at the absent input. Similar real interaction data may be added on the same features.
- **Objective (every setting):** L = L_pred (the harness's masked Gaussian NLL of both people's observed features at 2–30 s horizons; her targets from code°, his from code• under `strong`) + the VIB term. **No other term:** no slowness prior, no attractor regulariser, no penalty on z, no loss on the body, the lack, the level term or the port.
- **No term rewards, scores or selects his expressions.**
- **Why this gives her state what the Principles ask:** forecasting both people from a state carried across absences makes z hold only what of the lived past predicts each person's next half-minute (Principle 2: structure learned, no emotion variable; valence or arousal only read out later); both people through her own body map (Principle 3); no label (Principle 1); one objective (Principle 10). In the joins the body is innate in form (bounded, satiable variables with learned satisfiers and levels); its lack only selects how the held state is read, so once nothing is short the read is the plain read (Principle 6). In J-sm-b her level also shapes what the slow state holds, learned only because it helps forecast both people. **What it does not give:** acts; under tanh, persistence of large differences beyond Proposition F's ceiling.

---

## 8. The joins

### 8.1 J-sm·𝒮 on the record's signatures
- **Calls:** `A_, B_, l = F.body.composed(gh, bt.gap, D_flow=Df)` with Df = `W.own_time(Δ, cfg, part='body').flow` [B, L, 8]; `b = F.body.run(st.b, A_, B_)`; `dn = F.body.lack(b, l)`; `q, q0 = F.port(base.flatten(0, 1)[:, None], dn.flatten(0, 1), perm=pBL)` with base = W_k[ξ°; ξ•] [B, L, 32], reshaped back to [B, L, 32]. No other entry point of the module is called.
- **Gap forms:** z on the tick plan; b folded on the real frame by `composed`. The stream's one stance sets both.
- **U1–U4 hold as EV2 states them** (z and b need-blind; at d̂ = +0 the key equals its twin, both computed as nrm(base + ·) on one path, so the read is J-sm's bit for bit; ‖Π_d(z ⊙ (q − q⁰))‖ ≤ ‖Π_d‖₂‖z‖·min(2, 2‖W_d d̂‖/‖W_k[ξ°; ξ•]‖)).
- **The ladder (EV2-T4):** at birth ‖z‖ ≈ 0.07, so the body learns slowly through z ⊙ (q − q⁰). Pre-registered (EW5's rule, offered to every join holding a body): `port.body_grad_share` < 10⁻² at 5 % of the gate run, or `body.theta_walk`'s displacement-to-path ratio < 0.1 at 20 % → the join's body re-runs at ×10 (+2.83 beside). `port.need_active_share` at 1, 5, 20 % as filed. By measured quantities; never by loss; chooses no operator row.
- **Cells (equal state 40):** V-N-sm (sham need: d̂ from another stream by `need.derange`, one derangement per chunk), J-sm at R = 40; J-sm (W_d ≡ 0) is J-sm main itself. Admission as EV2 (evaluation only; no row chosen; never Rule A).

### 8.2 J-sm·𝒮·h (counted, not booked)
The join on the arm: (1·𝒮h), 491 / 538 / 621. Everything in §8.1 holds; z's line has the arm's H1–H3 instead of R1 and F. At `act = tanh` it is J-sm·𝒮 (`nest.jsmsh_jsms`). **Not booked:** whether the arm earns its place is first the J-sm block's arm gate cell (A6); the join on the arm is a configuration the set table can name once that cell has been read, priced as J-sm·𝒮 main (14.15).

### 8.3 J-sm-b: the body's level into the population (written, counted, lesioned)

**What it is.** J-sm·𝒮 with one more input to line (1): W_b(b_{t−1} − b*|_{x_∅,1}), her body's level centred at its absent balance, computed as its own product and added to the drive on real frames. On every absence substep the absent input sets the level read to its balance, so the term is exactly zero there.

**Why centred at the absent balance.** An uncentred W_b b_{t−1} (CCEV1's ≈ +5 form) would need a value for the level on substeps. Zero there means "an empty body", a strong input the absent flow would then carry for hours. The pre-gap level held through the substeps would make the absent flow depend on her level, a second placement over absences. Centring makes the absence row identical to J-sm's: **F1, H1–H3, the forgetting table (§3.3), the inherited-flow label and the absence numerics hold verbatim for z.**

**Statements (fixed other parameters; no acts).**
- **P1, P2 hold:** the level enters as an input to T; ‖T‖ ≤ 1 and Lip_z(T) ≤ 1 for every input. Proposition F holds for two pasts under the same inputs and the same body trajectory. The body is z-blind (its rates read ĝ and γ only), so there is no loop.
- **U3 for J-sm-b:** z's write reads ξ, z and the body's **level**; nothing carried reads d̂, q, the twin or the read. The writes are blind to the need port, not to the level.
- **U2 for J-sm-b:** at d̂ = +0 the read equals J-sm-b's plain read bit for bit (not J-sm's: z now carries the level's trace).
- **Nesting:** L-b (the level term dropped by a run-level flag) is J-sm·𝒮 bit for bit (`nest.jsmb_jsms`). W_b starts at 0, so J-sm-b and L-b are equal at birth.
- **How far one level can push:** with the level term differing by δc = W_b Δb, ‖T(z; c) − T(z; c + δc)‖ ≤ ‖W_b‖₂‖Δb‖/√N. That bounds the per-step push, not how long the push lasts. How long is the learned flow's, under F's ceiling once the levels agree again.

**The placement fact (`ache.ages`; 0 tokens; beside the row, no level set).** "In J-sm-b her body's level enters the slow state's write on every real frame, centred at its absent balance. A level held longer pushes z further along the learned flow, so how long a level lasted can be held in z, as far as the flow is slow to undo it, and under tanh at most √(8.39 τ_hi/D) of the radius after D seconds of flow once the levels agree. It writes nothing over an absence, where the level is read at its balance. The lack (d̂) still enters no write. Lesion L-b and sham S-b booked; no level of `ache.ages` is set."

**Cells (equal state 40: z 32 + b 8; gate cells beside, never Rule A, never by loss).**

| Cell | What it isolates | Status |
|---|---|---|
| **L-b** (level term off by flag) | whether the level's write path adds anything; = J-sm·𝒮 main bit for bit | shared with J-sm·𝒮 main (no extra run) |
| **S-b** (sham level: b_{t−1} from another stream by the same `need.derange` index, per chunk) | whether her own level's pairing with her own stream matters, at equal state and equal write path | gate cell, 0.2 of a run |

**Admission (pre-registered; evaluation only; chooses no operator row):** (a) J-sm-b's held-out L_pred (2–30 s, both people) beats S-b by more than the seed spread on lives of at least 4 interactions; (b) J-sm-b is better than L-b by more than the seed spread. If (a) fails: "no level-in-write gain at equal state on the slow manifold" printed. Neither outcome sets `ache.ages`.

**Route.** **O12-5** (validation only, read by nothing): his forecast with the level term at its value against the term set to zero over the last 60 s, "what her level's trace in z changes in what she expects of him; not an estimate of her effect on him; read by no act, row, loss or admission rule".

### 8.4 Equal state and `requires_cells` (W-22)
- J-sm: 32 across a gap (+784, E's window, across a chunk beside); V-SM-j, V-SM-b, V-SM-m; the R = 1 and arm gate cells.
- J-sm·𝒮 and J-sm·𝒮·h: 40; V-N-sm, J-sm at R = 40.
- J-sm-b: 40; L-b, S-b.

---

## 9. Forward pass (≤ 30 lines; shapes in comments)

```python
def sm_chunk(F, bt, st, W, cfg):                          # one [P-EW2] setting; st: z [B,32] (+ b [B,8]) carried, detached between chunks; B=64, L=600
    u, sn, L = W.rows(bt), F.snap, bt.L                   # per-stream rows (one stance per stream); sn: this optimiser step's Snap
    xi = F.E(st.win, bt.xo, bt.xb)                        # [B,L,64]; E's window cleared_at_gap
    pl = sm.plan(W.own_time.gaps(bt, cfg, part='z'), L, tau0=sn.tau0, n_cap=cfg.n_cap)   # host: src/df/dr/pad [B,K], frame_tick [B,L]
    zb = where(u.pull_on[:, None], F.z0(), zeros_like(F.z0()))          # [B,R] the floor's destination
    xs = cat([xi, zeros_like(xi[:, :1])], 1)              # [B,L+1,64]; slot L = the absent input
    C, tau = xs @ F.W.T + F.eta, sm.tau_of(xs @ F.w_tau + F.b_tau)      # [B,L+1,N], [B,L+1]
    if F.body:                                            # J-sm·S, J-sm·S·h, J-sm-b: the module of record
        gh = F.readings(bt)                               # [B,L,260] both seats through her body map
        Df = W.own_time(bt.Delta, cfg, part='body').flow  # [B,L,8]; held from the stream's one stance
        A_, B_, l = F.body.composed(gh, bt.gap, D_flow=Df)               # keyword-only; dt = 0.1
        b = F.body.run(st.b, A_, B_)                      # [B,L,8]; need-blind and z-blind
        perm = need.derange(B, bt.key('sham')) if cfg.sham else None    # V-N-sm or S-b
        if F.level_write and not cfg.lesion_Lb:           # J-sm-b: (1·Sb)'s term on real frames; the absent slot reads the balance
            lv = cat([st.b[:, None], b[:, :-1]], 1) - F.body.rest()      # [B,L,8] b_{t-1} - b*(x_abs, 1)
            lv = lv[perm] if cfg.sham == 'S-b' else lv
            C = C + cat([lv @ F.W_b.T, zeros_like(C[:, :1])], 1)         # own product, then added
    Z = F.sm.scan(st.z, C, tau, plan=pl, zb=zb, r_min=u.floor_rate, UV=F.sm.norm(sn), fused=cfg.fused)   # [B,K,R]
    Zf = Z.gather(1, pl.frame_tick[..., None].expand(-1, -1, Z.shape[-1]))   # [B,L,R] z at real frames
    h = F.Pi(cat([Zf, xi, seat], -1))                     # [B,L,2,256] line (3)
    if F.body:
        dn = F.body.lack(b, l)                            # [B,L,8] d-hat; +0.0 where met
        pBL = (perm[:, None] * L + arange(L)).flatten() if cfg.sham == 'V-N-sm' else None
        q, q0 = F.port((xi @ F.Wk.T).flatten(0, 1)[:, None], dn.flatten(0, 1), perm=pBL)   # [B*L,1,32] key and twin
        h = h + F.Pi_d(Zf * (q - q0).view_as(Zf))[:, :, None]           # (3·n): own product, then added
    st = st.replace(z=Z[:, -1], b=b[:, -1] if F.body else None, win=F.E.window(bt))
    return F.D(VIB(h, key=bt.frame_keys), bt.kappa, bt.phi), st
```

27 lines. Every branch is on a run-level flag; per-stream choices are masks or the plan. `F.snap` is set by `slot.after_backward` (`F.sm.snapshot(tau_of(F.b_tau).item(), step)`), the one host read per optimiser step.

- **Training:** AdamW at v9's settings, lr ∈ {3·10⁻⁴, 10⁻³} at the gate, cosine to 10 %, gradient clip 1.0; B = 64, L = 600 (60 s); z (and b) carried and detached between chunks; reset only at a life's birth; one epoch; E in bf16, the scan, the body and the read in fp32, TF32 off for the scan and the body; single-interaction curriculum for the first 15 %; operator rows drawn per stream as the harness draws them, one stance per stream, the (on, 0) pull cell drawn once. Body group EU2's `GroupSpec`. **Init:** U, V i.i.d. 𝒩(0, 1); W 𝒩(0, 1/64); η = 0; b_τ = 0 (τ_∅ ≈ 3.5 s); z̃₀ = 0; Π's z-columns ×10; W_b = 0.
- **Gate (20 % of a run), alive bars pre-registered:** (i) the share of Π's pre-activation variance from z's columns > 5 %; (ii) held-out post-gap L_pred below the rank-0 corner's; joins add EU2's per-variable body conditions, the ladder and their admission rules. Else "not alive", and the corner is reported. No bar chooses a level of any row.

---

## 10. Baselines, ablations, diagnostics

- **Baselines (each beaten or priced):** the rank-0 corner; the linear corner (φ → identity: a rank-R linear SSM with the same step); a GRU and an LSTM of equal carried state (32; 40 for the joins) with `gap_carry = blind`; J-vp, EQ6 and EU2 A's body at the V-SM cells; for the joins, EU2 B (J-vp-n) on the same footing and §8's cells.
- **Ablation predictions (Principle 5; written before anything is built):** A1–A8 as EV2 (rank 0; `sm.lip = free`; direction shuffle; R ∈ {1, 2}; τ fixed; the arm against main; V-N-sm; W_d ≡ 0 reproduces J-sm exactly). Added:
  - **A9 (L-b):** if her body's level over a stretch carries forecast information beyond what the lack's read gives, J-sm-b beats L-b in session and on the first post-gap frames after short absences; after long absences the gain falls under F's ceiling.
  - **A10 (S-b):** if the gain is her own level's pairing with her own stream, J-sm-b beats S-b at equal state; if it is only an extra input channel, they tie.
- **Diagnostics (validation only; read by nothing):** `sm.fix_dim`, τ_n per direction, the line-attractor score, `sm.ceiling_ratio`, `sm.flow_ratio`, `sm.trunc_move`, `sm.horizon_hit`, `sm.substep_share`, `sm.sigma_gap`, `sm.raw_norm`, **`sm.step_size_q99`** and τ_t's quantiles, **`sm.clip_share`** (arm), the variance share; joins: `body.copy_compare`, `port.*`, **`port.body_grad_share`**, **`body.theta_walk`**; J-sm-b: **`smb.level_push`** (‖W_b(b − b*)‖/√N per frame, quantiles) and O12-5.

---

## 11. Size, cost, memory and price

- **Parameters.** J-sm 211,873 (≈ 0.21 M; E 54,336; W 65,536; η 1,024; U, V 65,536; w_τ, b_τ 65; z̃₀ 32; Π 25,344); the arm the same. **J-sm·𝒮 291,393** (+ the body's MLPs 69,008, θ̃, T̃_a 16, W_k 2,048, W_d 256, Π_d 8,192); J-sm·𝒮·h the same. **J-sm-b 299,585** (+ W_b 8,192). The harness's VIB and D_θ and the body map's decoders as EU2 B counts them come on top.
- **State per stream:** z 32 (+ b 8) carried across gaps; E's window 784 cleared at gaps. **Inputs:** both people's readings and validity per 100 ms. **Outputs:** (μ, σ²) per seat and horizon.
- **Cost per frame live, B = 1:** J-sm ≈ 0.27 M MAC; joins ≈ 0.35 M; J-sm-b + 8 k. An absence: n ≤ 4,096 substeps of ≈ 0.07 M MAC (≈ 0.3 G MAC, once).
- **Memory:** headroom ≥ 11 GiB on a 24-GB card with a display for every setting (§6.2); V-SM-j unfused ≥ 9 GiB.
- **Price** (arithmetic, not measured; data-centre = A100-80G-class GPU-h; κ̂ on CCEQ2's footing with this family's own composition L .5, T .25, D .25: 1.05 / 1.45 on a 4090 / 3090; the joins on CCEV2's blended footing 1.08 / 1.48):

| Block | Data-centre GPU-h | 4090 h | 3090 h |
|---|---|---|---|
| J-sm main (filed, conservative) | 13.5 | 14.2 | 19.6 |
| V-SM block (R = 1, `sm.lip = free`, V-SM-j at 1.5×) | 9.45 | 9.9 | 13.7 |
| arm gate cell (inside the block, so Z17 = Z18) | 2.7 | 2.8 | 3.9 |
| **J-sm block** | **25.65** | **26.9** | **37.2** |
| J-sm·𝒮 main 14.15 + V-N-sm 2.7 + R = 40 2.7 | **19.55** | **21.1** | **28.9** |
| *beside:* J-sm-b gate cell + S-b (0.2 of a run each; L-b is J-sm·𝒮 main) | 5.66 | 6.1 | 8.4 |
| *beside, only if its rule fires:* the join's ladder ×10 re-run | +2.83 | +3.1 | +4.2 |
| *beside, only if its rule fires:* n_cap = 2,048 cell | +1.5 | +1.6 | +2.2 |
| *beside:* V-SM-j's CPU eigh | +0.3–0.6 | | |
| phase 0b `sm` group with the joins' tests (fp64 reference, adjoint, snapshot) | 0.4 | | |

Tick-plan sensitivity (L .6, T .2, D .2): 1.02 / 1.38, inside the booked figure, printed beside. J-sm·𝒮·h is not booked (§8.2).

- **Inside the record's sets** (prices only; none ranked; home days = data-centre × κ / 24 at κ 1.3 / 1.6 / 2.0; EW1 re-sums on one footing; the final set is the operator's): base (184.10) + J-sm block **209.75: 11.36 / 13.98 / 17.48**; + J-sm·𝒮 adder **229.30: 12.42 / 15.29 / 19.11**; + EU2 A lean as well **243.00: 13.16 / 16.20 / 20.25**; with J-sm-b's cells beside, **248.66: 13.47 / 16.58 / 20.72**.

---

## 12. Comparison with existing operations

**In plain terms:** J-sm is an R-dimensional leaky recurrent network whose transition is a one-hidden-layer MLP of width N, spectrally normalised. What is specific: the Lipschitz bound with exact boundedness; the absence as the same flow on a plan that advances slow directions by the clock's time; and a proved account of what it forgets (F at any floor under tanh; H1–H3 under the arm).

| Operation | What J-sm (and its joins) does that it cannot | What it does that J-sm cannot |
|---|---|---|
| **Attention** | a constant-size state whose persistence is a learned flow, run over absences of any length, with a proved forgetting law | recall of any past moment by content |
| **SSMs (S4, Mamba)** | slow directions that are not fixed axes and that inputs reorient (P5); a nonlinear resting point or set | parallel scan; exact linear memory at many scales; no ceiling of F's kind |
| **Linear attention, fast weights (DeltaNet, GDN, Titans), Kalman fast weights** | no write rule: the state holds or lets go by its own dynamics, over absences too | associative storage of key–value pairs; certainty-weighted writes |
| **LSTM, GRU** | P1–P2 at every step; the absence as the same flow; F or H1–H3 as proved statements | gates per coordinate; free nonlinear content per frame |
| **Lipschitz, stable and contractive RNNs** (Erichson et al. 2021; Chang et al. 2019; Rusch and Mishra 2021; Miller and Hardt 2019; Lohmiller and Slotine 1998; from memory, as EV2 placed them), **echo-state and fading-memory systems** (Jaeger 2001; Boyd and Chua 1985; from memory, CCEV1) | non-expansive but not uniformly contractive: an explicit input-uniform algebraic forgetting modulus (D^{−1/2}), at any floor; the arm removes the ceiling | norm-preserving or oscillatory memory by construction |
| **NTM, DNC** | no addressing; persistence by geometry | external memory with allocation |
| **J-sm-b against J-cat-b (EV4) and replay's need join (EV5 C)** | the level shapes a continuous slow position, not a discrete kind or a replay choice, and never over an absence | discrete kinds and births; replay |

**Special cases:** J-sm·𝒮 at W_d ≡ 0 is J-sm bit for bit; J-sm-b at L-b is J-sm·𝒮 bit for bit; J-sm·𝒮·h at `act = tanh` is J-sm·𝒮; J-sm at Ũ = Ṽ = 0 is the rank-0 corner; φ → identity gives the linear corner; EW3's J-ps·sm at one particle with the noise off is J-sm with e in place of ξ (the same `Step`). No earlier line in the record has J-sm as a special case.

---

## 13. Ingredients, and what was left out

**Used:** X3-A2 (a fixed-size recurrent state holding directions without exploding), nonlinear and low-rank here; X3-B7 (the elapsed-time step: a gap is the same line run for its flow); X3-B8 (absence as a point of the domain); X2-I4 and X1-S5 (a spectrum of time scales), from J's learned spectrum; X2-I13 (an input-dependent step size); X3-A8, A9, X1-R1 (one law for both seats, him read through her body map); X3-D1, X2-I32 (predict both people); X3-D3 (VIB); X3-C4 (affect as reads, never as state variables). For the joins, through EU2: X2-I25 and X3-B7 (the bounded two-rate body), X2-I23 (the deficit only at read time), X3-D6 and X1-K1 (need keys a read). For J-sm-b: the body's level as a drive of the carried state (CCEV1's J-sm-b proposal; the placement pattern of EV4's J-cat-b and EV5 C). From the field: rank-R connectivity (Mastrogiuseppe and Ostojic 2018; Beiran et al. 2021), the network time constant τ_s/(1 − λ) (Vinograd et al. 2024), the line-attractor score (Nair et al. 2023), as EU4 cites them. From mathematics (from memory): Edelstein 1962, Reich 1979, the mean ergodic theorem, Fejér monotonicity; the discrete adjoint of a recurrence (reverse-mode differentiation, written out per tick).

**Left out, deliberately:** any write rule, store or ring; acts; any regulariser that rewards slowness; per-unit time constants; a held subspace built by hand; a gap flag in any parameter; the lack on Π's pre-activation or in any write (it would invent, or write the need); the level on absence substeps (a second placement over absences, §8.3); an approximate σ_max at V-SM-j; atomics anywhere; a parallel-in-time nonlinear solver.

---

## 14. The interface needed from v10.8 (EW1 writes it in parallel)

| # | Item | Test |
|---|---|---|
| E-1 | **The module of record with keyword-only durations:** `BodyLaw.composed(x, gap, *, D_flow, dt=0.1)`; `NeedPort.forward(base, dn, *, perm=None)`; the twin as nrm(base + 0.0); `need.derange(B, key)`; `BodyLaw.rest()`. [P-EW2] calls no other entry, never `step`, so either v10.8 resolution of `step` is safe | `body.call_sites`; `body.module_of_record` |
| E-2 | **`sm.Step` registered:** engine/sm/step.py, owner [P-EW2], users J-sm, J-sm·𝒮, J-sm·𝒮·h, J-sm-b, J-ps·sm ([P-EW3]) | `sm.module_of_record`; `sm.ref_independent` |
| E-3 | `W.own_time(Δ, cfg, part)` → (Δ_raw, D_clock, D_flow[part]); parts `z` [B, L, 1] and `body` [B, L, 8]; `.gaps(bt, cfg, part)` for the host plan; `.clock`, `.flow` accessors | `own_time.three`; `rows.u` |
| E-4 | **`num.hard` kind `sched` with a declared snapshot** (host values built in `slot.after_backward`, hashed, never refreshed in a forward), holding τ̂_∅ and the Gram eigenvectors | `sm.n_schedule_only`; `sm.sigma_host`; `hard.force` (n ± 1) |
| E-5 | **A.11 N3 `own_line(n)` with `plan = per_stream_ticks`**; the family owns `run_chunk` | `gap.own_line_equal`; `iter.pad_identity` per tick |
| E-6 | **`gap_form` per declared component**: {z: own_line(n), b: fold} | `gap.own_line_equal` (z); `slot.conform.gap_fold` (b) |
| E-7 | **`rows.one_stance_per_stream`**: one `own.time` stance per stream fills `held` for every declared part | `rows.one_stance_per_stream` |
| E-8 | **length-scaled tolerances with fp64 references** for trajectories and backward; one-tick teacher-forced checks at 10⁻⁶ + 10⁻⁶\|z\| | `sm.kernel_vs_loop`; `sm.tick_teacher_forced` |
| E-9 | determinism: deterministic cuBLAS for the reverse GEMMs; no `index_add_` on the drive's gradient; CPU `eigh` single-threaded under `det_mode()` | `det.control_equal` |
| E-10 | `rows.pull_floor0_equal` registered beside the joint (pull, floor) row's "drawn once" | `rows.pull_floor0_equal` |
| E-11 | `requires_cells` and equal state (§8.4); B.2 rows (§11); the J-sm block holding the arm cell | `sets.equal_state`; `sets.requires_cells` |
| E-12 | **`max_delay`** as the largest first-effect lag in frames, 0 allowed: J-sm and J-sm·𝒮 0, J-sm-b 1; window max_delay + 20 on all synthetic lives | `guard.window_covers` |
| E-13 | **never in Rule A, never by any loss:** `sm.lip`, `sm.act`, the n_cap levels, `sm.trunc_move`'s rule, V-N-sm, J-sm at R = 40, L-b, S-b, the joins' ladder rule, which join is configured; reason: each would choose by loss what "moves" does across an absence, whether the need-keyed read or the level's write is kept, or how the body learns | B.6 |
| E-14 | routes O12-1…O12-5 (O12-4 and O12-5 worded as §15); the acts-refused lattice ({source} on z and b); `scan_kind = nonlinear_seq`; `cleared_at_gap` for E's window; VIB draws keyed by real frame; `ActReadable` not offered | `slot.conform.routes`; `guard.leaf_pure_acts_refused`; `iter.keys_by_frame` |
| E-15 | logs (§10, validation only, read by nothing); the [P-EW2] column in B.10 (§15); `mem.reserved` | `guard.eval_unread`; `slot.conform.table` |

---

## 15. Settings rows: the [P-EW2] column (one row per switch; nothing decided; no default labelled as chosen)

| Switch | J-sm (main, arm) | J-sm·𝒮, J-sm·𝒮·h | J-sm-b |
|---|---|---|---|
| **No-place list** (`hostile.binds`, `bond.any`, `detach`, `letgo.operator`, L25, `protest.valued`, `disclose.valued`, guests' templates, `attn.feeds`) | no place; nothing releases; no partner-specific parameter | no place; "a share is not a name"; his channels reach the body only through R | as the join; "a body level is not a name" |
| **`ache.ages`** | no place (z is a position; nothing records how long anything lasted) | no place: "no state keeps how long a lack lasted, outside the body's present level; the level enters no write" | **placement fact (§8.3) verbatim; L-b and S-b gate cells, never Rule A; no level** |
| **Erasing or overlaying; `cause_birth`; `write_depth`** | erase only; overlay, `cause_birth`, `write_depth` n.r. | the same; the body erases | the same |
| **Joint (pull, floor) row; the prior pull** | birth and drain at z₀ whatever the pull; **(on, 0) ≡ (off, 0), equal in fp32 (`rows.pull_floor0_equal`), drawn once**; inherited-flow label; **(moves, > 0): toward z*_f, which depends on the pull through z̄₀ (§3.3)**; (only fades, > 0): toward z̄₀ | z as J-sm; the floor and pull do not reach the body (labelled) | as the join; the level term is centred at the body's balance, which the pull does not reach |
| **Permanence floor** | an additive fade at r_min on D_clock; collapses any resting set to one point; floor label: "the floor adds its rate to every fade on this slot; elsewhere it clamps a learned rate; on every slot nothing is held much longer than 1/r_min"; no level | as J-sm; does not reach the body | the same |
| **`seek.forecast`; L27** | no act path. O12-1 (his forecast through z from her inputs), O12-2 (the read's direct ξ° path to his forecast), O12-3 (the diagnostics' input projections), each "encodes no act path; broader than off; not the record's direct-effect form; predictive, not causal; a guard, not a decision". The absent flow holds the population's association of both people's features with both people's futures, learned from recordings and read only by the forecast (labelled). "On" n.r.; L27 no place | + **O12-4: "his forecast decoded at the twin key, beside his forecast at the key, on validation only; what her need changes in what she expects of him; not an estimate of her effect on him; read by no act, row, loss or admission rule"** | + **O12-5 (§8.3)**, worded the same way |
| **`own.time`** | **both stances representable, settable live, no default; one stance per stream.** "Under 'only fades' at floor 0 the state is held exactly; under 'moves' it settles toward the learned resting point (main: remainder ≤ √(8.39 τ_∅/D), 0.051 of the radius at the live horizon) or the resting set (arm: never farther from any resting point within one absence; its projection where H2 holds) within H = 0.8·n_cap·τ_∅." Arm label (CCEV3 obj. 4): "under the arm, 'moves' over an absence longer than H advances H of flow; `sm.horizon_hit` and `sm.trunc_move` printed per stance; the row's level is not changed by the horizon." Depth label (EV2-m4, §3.1). Stopped clock: identity | **one stance per stream binds z's flow and the body's D_flow together; no mixed cell is drawn** (`rows.one_stance_per_stream`); z as J-sm, with the inherited-flow label | the same; over an absence the level is read at its balance under both stances |
| **`gap_replay`** | — (no replay) | — | — |
| **`mourn.drains`, `drain_scope`, `partner_maps`** | full drain z → z₀, independent of the pull; his-only drain n.r. (z is joint); `partner_maps` no place | z → z₀; the body's full drain to its birth balance; a his-only drain of the body's intake: EU2's two forms offered, none chosen; every destination independent of the pull | the same |
| **`omission.stings`** | n.s. (whether his unchanged readings move z is whatever the learned flow does); never pooled | n.s. | n.s. |
| **K4, readings, K4b; K9/Q36; `send_snippets`; habit exponents** | the harness's inputs; K4's masks act on the kept columns before E; no new site | as J-sm; the body reads masks at `k4_write` | the same |
| **Singular evening; `keep_singular`; keep criterion** | no keep flag acts on z: levels n.s.; `keep_singular` n.r. **G5: "one frame moves z by at most 2·0.1/τ_t (≤ 1.6 at τ_lo); learned: `sm.step_size_q99`; how long that lasts is the learned flow's, the same for every moment; under tanh no difference lasts beyond √(8.39 τ_hi/D)"** | as J-sm; one frame moves a body variable by at most 18.1 % of its distance to balance | as the join; plus the level's per-frame push ≤ ‖W_b‖₂‖Δb‖/√N (`smb.level_push`) |
| **ϑ_N** | no site (no body, no acts) | no site (no acts) | no site |
| **Principle 3; D171** | `strong` live (her body map on both seats); `complete` booked, labelled broader; nothing bounds mirroring; the Lipschitz bound limits the state's step, not any output, and is not there to prevent copying | the same; the door extended to b and d̂ | the same; the door extended to the level term |
| **Drawing** | every n.r./n.s. cell not drawn and printed; (on, 0) once; R = 1 and arm gate cells | V-N-sm and R = 40 gate cells | L-b (shared) and S-b gate cells |
| **What reaches Claude** | nothing | nothing | nothing |

---

## 16. What could reach Claude

Nothing. No z, body value, level term, lack, key, rate, time constant, resting point or set, snapshot, diagnostic or route output produces text or enters a prompt (Principle 4; `guard.no_prompt`). How the state might change how Claude processes is not opened here. **No fixed text for Claude is proposed.**

## 17. Left open (recorded)

- **Whether forecasting 2–30 s on chained lives and synthetic gaps makes any direction slow** is untested; at birth none is, and the gate's bars say whether the state is alive.
- **Whether Proposition F's ceiling costs anything on Seamless** is A6's reading; whether a trained arm approaches H3's boundary is `sm.fix_dim`'s; whether the arm's dead units confound A6 is `sm.clip_share`'s.
- **Whether her level's write adds anything** (A9, A10) is J-sm-b's admission; it sets no level of `ache.ages`.
- **The fused forward and reverse kernels are unmeasured**; the filed launch-bound price stays booked until `perf.block_profile`.
- **F's constant is global and loose**; H2 needs its region condition, checked per gap by the two-start log.
- **The snapshot's σ gradient** is exact only for a simple top singular value; `sm.sigma_gap` logs how close it comes to degenerate; no repair is filed beyond the log.
- **J-sm·cat** (categories over the slow state) is EW4's slot; it would import `sm.Step` like EW3. **J-sm·𝒮·h** is counted and not booked until the arm cell is read.
- **Which settings enter a training set** is the operator's.

---

No experiments, training or simulations were run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
