# EQ2: test-time memory with her acts, frozen for the first home run (J-ta″, v10.2 `second = ttt`)

## Count and length, first (the equations follow at once)

- **Count: three display lines per setting**: (1·ta″) inner loss, (2) update, (3·ta″) read and act. Line (2) has two settings, chosen by the engineering arm `w2_step` (never an operator switch). **The first home run is frozen at `w2_step = line`** (§0); `span` enters that run only as gate cells.
- **`w2_step = line`: 161 + 163 + 399 = 723 tokens (R written) / 644 (R symbolic). Same length as the EP2 parent to the token (0 %).** No repair in this file touches a `line` display.
- **`w2_step = span`: 161 + 245 + 399 = 805 (R written) / 726 (R symbolic). Longer than EP2's span setting by 13 tokens (+1.6 % / +1.8 %)**: the damping in P^{(p,2)} is displayed as μ^p max(1, ‖ς^p_t‖_∞), because the scale is a function of the frame (R-N1). Memory alone (acts off): 385 under `line` (unchanged), **467** under `span` (+13).
- **Convention:** CCEB1's as kept through CCEN1, with R-N1 (state- or input-dependent terms displayed; parameter-only terms, operator rows, schedule facts, primitives and logs read by nothing go in the where-list), R once per setting, both R footings printed (CCEO1 R-O2), evaluations read by nothing are not lines. Tokens: CCEH1's `len.py`, copied unchanged from /tmp/claude-0/CCEP1/ to /tmp/claude-0/EQ2/ and run over this file's displays. Private, not evidence.

## The three equations

Lines (1·ta″), (2s) and (3·ta″) are EP2's (and EO2's) byte for byte. Only (2s·span) changes, in its damping term (marked ▲ in the count table).

$$
\textbf{(1·ta″) inner loss}\qquad \ell_t(W)\;=\;\tfrac12\sum_{i\in\mathcal W_t}\Big\|\underbrace{\big(\omega^i_t\odot m^i_t\odot\mathrm{sg}(\varsigma^i_t)\big)^{\odot\frac12}\odot\big(y^i_t-f_W(k^i_t)\big)}_{r^i_t(W)}\Big\|^2,\qquad f_W(k)=\big[\,W^{p}_2\tanh(W^{p}_1k+b^{p}_1)\,\big]_{p\in\{\circ,\bullet\}},\quad k^i_t=\mathrm{nrm}\big(\Theta_K[\,c^{w,i};\,e_{h(i)}\,]\big),\quad y^{\circ}_t=\tilde y^{\circ}_t-(1-\upsilon)\odot\mathrm{sg}\big(a^{w}_t-a^{{\rm tw},w}_t\big)
$$

$$
\textbf{(2s) update}\qquad W_t\;=\;W_0+\operatorname{clip}\!\Big(\bar W_t-W_0-\big[\Delta^b_t\big]_{b\in\mathfrak B},\quad \Delta^b_t=\operatorname{clip}_{\epsilon^b}\!\Big(\bar\eta^b_t\,\frac{\|g^b_t\|^2\,g^b_t}{\epsilon_0+\|\partial_{W^b}r_t(\bar W^{<b}_t)\,g^b_t\|^2}\Big),\;-\tau,\;\tau\Big),\quad g^b_t=\nabla_{W^b}\ell_t(\bar W^{<b}_t),\quad \bar W^{<b}_t=\bar W_t-\big[\Delta^{b'}_t\big]_{b'<b},\quad \bar W_t=W_0+\min\!\big(e^{-\lambda_t\Delta t^{\ell}_t},\,e^{-r_{\min}\Delta t_t}\big)\odot(W_{t-1}-W_0)
$$

$$
\textbf{(2s·span) update}\qquad W_t\;=\;W_0+\operatorname{clip}\!\Big(\bar W_t-W_0-\big[\Delta^b_t\big]_{b\in\mathfrak B},\quad \Delta^b_t=\operatorname{clip}_{\epsilon^b}\!\big(\bar\eta^b_t\,P^b_t\,g^b_t\big),\quad P^{(p,1)}_t=\frac{\|g^{(p,1)}_t\|^2}{\epsilon_0+\|J^{(p,1)}_t\,g^{(p,1)}_t\|^2},\quad P^{(p,2)}_t=\big(J^{(p,2)\top}_tJ^{(p,2)}_t+\mu^{p}\max(1,\|\varsigma^{p}_t\|_\infty)\,I\big)^{-1},\;-\tau,\;\tau\Big),\quad J^b_t=\partial_{W^b}r_t(\bar W^{<b}_t),\quad g^b_t=\nabla_{W^b}\ell_t(\bar W^{<b}_t),\quad \bar W^{<b}_t=\bar W_t-\big[\Delta^{b'}_t\big]_{b'<b},\quad \bar W_t=W_0+\min\!\big(e^{-\lambda_t\Delta t^{\ell}_t},\,e^{-r_{\min}\Delta t_t}\big)\odot(W_{t-1}-W_0)
$$

$$
\textbf{(3·ta″) read and act}\qquad\big(\mu^r_t(\tau),\,\sigma^{2\,r}_t(\tau)\big)\;=\;\big(L\,G_\tau\,o^r_t,\ 0\big)\;\oplus\;D_\theta\Big(\mathrm{VIB}\big(\Pi[\,o^r_t;\ \bar\kappa^r_t;\ c^r_t\,]\big),\ \kappa_t,\ \varphi(\tau)\Big),\qquad o^r_t=\Big[f_{W_t}\big(\mathrm{nrm}(\Theta_Q[\,c^r_t;\,e_h\,])\big)\Big]_{h=1}^{7},\quad R(y,v)=\Big(\tilde q,\ z_0+\textstyle\sum_k\tilde q_k\,\kappa_0\odot\tilde E_k\big(\tfrac{\varpi}{\langle\varpi\rangle_v}\odot v\odot(y-g_k)\big)\Big),\ \tilde q=\operatorname{softmax}_k\!\Big(\log\pi_k-\tfrac{\psi}{2\bar F_v}\mathbf 1^{\top}\big(\varpi\odot v\odot(y-g_k)^{\odot2}\big)\Big),\quad \hat c_t=\big(\hat q_t,\hat z_t,\hat s_t\big)=\mathrm{MLP}_g\big(\mathrm{LN}[\mathrm{sg}(\breve r_{t-1});\,\mathrm{Conv}_g(e^{\circ}_{t-8:t-1});\,\kappa^{\circ}_t]\big),\ c_t=\big(\hat q_t,\,\hat z_t+e^{\hat s_t/2}\odot\epsilon_t\big),\ a_t=\textstyle\sum_k\hat q_{t,k}G_k\big(c^{z}_t\big),\ c^{\rm tw}_t=c_t\big|_{W_{t-1}\to W_0},\ e^{\circ}_t=R(\tilde y^{\circ}_t,v^{\circ}_t)-(1-\upsilon)\odot\mathrm{sg}\big(c^{w}_t-c^{{\rm tw},w}_t\big),\ x^{\rm cd}_t=\big[e^{\circ}_t;\,v^{\circ}_t\odot(y^{\circ}_t-\mathrm{sg}(\bar a^{\circ}_t))\big],\ \epsilon_t\overset{\rm train}{=}\operatorname{clip}\big(\mathrm{sg}\big((z^{R}_t-\hat z_t)\oslash e^{\hat s_t/2}\big),\,\pm\epsilon_{\max}\big)
$$

### The count table

| Line set | EO2 | EP2 (parent) | **EQ2 `line`** | **EQ2 `span`** | Change against EP2 |
|---|---|---|---|---|---|
| (1·ta″) inner loss | 161 | 161 | **161** | **161** | none |
| (2) update | (2s) 163 | (2s) 163 / (2s·span) 232 | **163** | **▲ 245** | span: +13, the displayed scale max(1, ‖ς^p_t‖_∞) on the damping |
| (3·ta″) read and act | 399 | 399 | **399** | **399** | none |
| **total, R written** | 723 | 723 / 792 | **723 (0 %)** | **805 (+13, +1.6 %)** | — |
| total, R symbolic | 644 | 644 / 713 | **644** | **726 (+1.8 %)** | — |
| memory only (`acts = off`) | 385 | 385 / 454 | 385 | **467** | span +13 |
| `complete` memory row (J-tp-seq, gate only) | 595 | 595 | 595 | not booked | — |

**Why the scale is displayed and not hidden.** It reads ς, which the singular-evening level sets per moment, so it is input-dependent and R-N1 puts it in the line. It is one primitive (max) of one displayed symbol. Nothing else in any line changes. The sign repair, the calibration formula, the Rule-A cell rule, the learning-rate cell and the protocol fit sit in the where-list, the tests and the harness. None is a function the lines compute.

---

### Where-list (EP2's holds item for item; changes are marked ▲)

**Memory**
- Persons ∘ her, • him; W = (W^∘, W^•), W^p = (W^p_1 ∈ ℝ^{192×64}, b^p_1 ∈ ℝ^{192}, W^p_2 ∈ ℝ^{65×192}); 49,920 floats; W₀ the meta-learned resting network. Blocks 𝔅 = {∘, •} × {1, 2}, ordered (p, 1) then (p, 2); the persons' blocks are disjoint.
- `w2_step` ∈ {`line`, `span`}: engineering. **▲ Frozen at `line` for the first home run** (§0). Decided later only by §8.2's cell-by-cell Rule A at full scale, with the K4 flip check; ties go to `line`.
- J^b_t = ∂_{W^b} r_t(W̄^{<b}_t): writer i's weighted residual Jacobian for block b, at the state the earlier block left.
- μ^p = μ_min + softplus(θ^p_μ): one learned scalar per person (two parameters), initialised at μ = 1. μ_min = 0.1 is a numerics constant, logged and never chosen by loss.
- **▲ The scale s^p_t = max(1, ‖ς^p_t‖_∞)** (CCEP2 EP2-T2), the largest singular-evening weight among person p's live writers at this frame (masked writers count 0).
  - It reads only ς, which is under sg in (1·ta″), so it carries no gradient and reads no learned write strength.
  - **At "off" (ς ≡ 1), and at every level whose ς ≤ 1, s ≡ 1, and (2s·span) is bit-identical to EP2's** (`ttt.span_mu_scale_inert`).
  - Because ω, m ∈ [0, 1] (asserted: `ttt.weight_le_sigma`), the largest weight w_max = max ω m ς satisfies w_max ≤ ‖ς‖_∞. So the scale is the largest weight's bound, and it equals the largest weight wherever ω m = 1 on the writer that carries it.
  - **Restated condition bound (§2.3):** cond(√D_c K′ √D_c + μ^p s^p I) ≤ 1 + 192 · 14 · w_max / (0.1 · max(1, w_max)) ≤ **26,881 at every level** (h ∈ [−1, 1]^{192}, |𝒲^p| ≤ 14).
- The span step's implementation (an exact identity, no new function): J^{(p,2)} is block-diagonal by output channel c, J_c = √D_c H′ᵀ, with H′ = [h′_i] ∈ ℝ^{192×J} and D_c = diag(w_{i,c}). Row c of the (p, 2) move is **ΔW^p_{2,c} = η̄^{(p,2)} H′√D_c (√D_c K′ √D_c + μ^p s^p I_J)⁻¹ √D_c e′_c, with K′ = H′ᵀH′**: 65 SPD solves of size J ≤ 14 per person and frame (batched Cholesky, fp32, TF32 off for K′ and the solve).
- η̄^b_t = σ(a^b_η(c^∘_{t−1})): four scalar heads from her previous context (G1), bias initialised at −2.2.
- clip_{ε^b}: the trust region on the actual move of block (p, 1), per person ε^p_a; on (p, 2), ε = ∞ in both settings. clip(·, −τ, τ): the elementwise box on W − W₀, per person τ^p, after the sweep.
- λ_t = softplus(Θ_λ c^∘_{t−1}) ∈ ℝ^{384}_{>0}; Δt^ℓ the learned part's clock; Δt the real step from `absence_clock`; r_min the permanence floor's level (an operator row). Pull off maps to λ ≡ 0. r_min must then be "none", or the configuration raises (the cell is not separable on this host).
- Writers 𝒲_t: v10's writers, store off, firing at ≥ 2 s. y^i is the lived bin split (y°; y•). m^i = presence × validity × `k4_write` × `self_write`.
- ω^i_t = σ(Θ_ω[c^{w,i}; e_{h(i)}]), then the keep code ω^{p,i} → 1 − (1 − ω^{p,i})^{n^{p,i}}. n reads EN2's keep statistic (`keep_stat = hers_reading`, D19 in EN2's form), one frame late, from v10's flag ring, with c• = Σ(v• ⊙ k4mask). Unchanged from EP2 §3.
- ς^i_t: per person (`singular.py`), 1 at "off", under sg.
- **▲ Certificate (log only):** the sign used by the refinement is the sign of the interval's midpoint, sign(2a + Δa), and only where a(a + Δa) ≥ 0 (§2.1; CCEP1 EP2-m1).
- c^{w,i}: the writer's stored birth context (fp16 ring). c^r_t: seat r's present context (her typed block and x^cd, 113 inputs); under `strong` his body inputs are absent, her rows only, masked LayerNorm `mLN`.
- `dec_code = per_target`: code° (his half of o zeroed) serves her targets, the act head and every exported reader; code• serves his targets only.

**Acts** (EP2's, unchanged): r̆_{t−1} read through `p3.mask_him` (code°) from W_{t−1} after the sweep and box of step t − 1; the twin c^tw = c|_{W_{t−1}→W₀}; `twin_train = needed`, `twin_live = skip`; υ = `lived_share` (engineering, 1 live); G_k and R are v10's one frozen body map (d = 32, K = 16), hash-checked; write copies under no_grad, from the EMA target (0.999) in stage B.

### In words

- She keeps two small networks per conversation pair: one for what she does, one for what he does. Each maps "a moment like this, and how far ahead" to what that person did that far ahead.
- When a stretch of the future has been lived, each network takes one ordered step. The hidden layer moves first, by the exact best length along its gradient inside a trust region. Then the output layer moves, at the hidden features that first move produced.
  - **Under `line`** (the frozen setting of the first home run), the output layer takes the exact best length along its gradient.
  - **Under `span`**, it takes the damped least-squares fit of all lived writers at once. The damping is learned, and it is now measured against the frame's largest weight. So, like the line step, the span step is unchanged by a common rescaling of the frame's weights once any weight exceeds 1, and its solve stays well-conditioned at every singular-evening level.
- Every step's improvement is computed exactly. Where a free condition holds, it is also proved. The condition now has no gap where a hidden unit starts exactly at zero.
- Her face and head frame come from a generator in her own body's coordinates. It reads what her memory forecasts (his half masked), her last 0.8 s of readings and her speech path. Beside each act sits its twin: the same act at the same draw, with her memory read at the population network.
- His raw futures move only his network. Everything of hers depends on his raw values only through her body's reading of him.
- Nothing names a situation, a behaviour, a feeling, a kind of moment or a timescale that matters.

---

Designer EQ2, round EQ, 2026-12-22. Slot: row EQ2 of op-round-EQ/00-brief.md, **test-time memory with her acts, frozen for the first home run**:
- the condition bound with μ scaled by the largest weight;
- the sign edge at a zero pre-activation closed;
- the span arm's own learning-rate cell;
- `w2_step` decided by Rule A cell by cell, with the K4 flip check;
- G5 per arm;
- the `ache.ages` wording;
- fitted to v10.2's protocol (CCEP2 E1–E6). EQ1 writes v10.2 in parallel, so §12 states the interface this slot needs.

**Read:**
- the EQ brief (its Rules for a design followed as written); problem-core-operation.md (the decision of 2026-12-21, last section); brief.md (Goal, Long-term goal, Principles);
- report.md: the summary, the open list with its context notes through round EP, and Report 141;
- critic-CCEP1, critic-CCEP2 and critic-CCEP3 in full where they concern EP2, EP1's protocol, the κ pricing, the tables and the registries;
- EP2 in full; EP1's count, v10.1-1 to v10.1-6, §2.4 (map_step, train_chunk, keep_flag), A.9, B.6 and B.10;
- EL1's B.6.2 (the K4 flip check and its carry rule) and CCEJ3's objection that introduced it; the harness's optimiser line (EI2: AdamW, lr ∈ {3·10⁻⁴, 10⁻³} at the gate, cosine to 10 %, clip 1.0).

training/data/README.md was opened only to confirm channel names. Shapes are as EP2 and v10 quote them: 100-ms frames, f0 NaN when unvoiced, face zeros where no face is present. **No data was opened.**

**Private checks** in /tmp/claude-0/EQ2/ (numpy on random tensors; **not evidence**):
- `len.py` (CCEH1's, unchanged) on eqs.md: (2s·span) 245, against EP2's 232.
- `chk.py`:
  - **Sign edge.** Over 10⁶ units with 30 % exact zeros in a, the per-unit inequality −2ρg ≤ 2cΔa²π is violated by EP2's rule (sign(a)) in about 15 % of units and by this file's rule (midpoint sign) in none.
  - **Condition.** The worst condition number over 3,000 random frames with ς up to 10³ is about 1.5 × 10³. The bound is 26,881.
  - **Invariance.** Multiplying every ς by 4 (with the largest above 1) leaves both the span step (with the scale) and the line step (at ε₀ = 0) unchanged, to 0.0. Without the scale, the span step changes.
  - **Exact decrease.** At the scaled damping, the identity ‖r″‖² = ‖r′‖² − (2η − η²)‖JΔ*‖² − 2ημs‖Δ*‖² agrees to 4 × 10⁻¹⁵. ‖JΔ*‖ ≤ ‖r′‖ and ‖Δ*‖ ≤ ‖r′‖/√(μs) hold.
- `price.py`: §10's arithmetic.

These confirm shapes and identities only. No figure here is a figure for Seamless.

**Primary sources** (EP2's list holds): Sun et al. 2024 (TTT layers); Behrouz et al. 2024/25 (Titans, Miras); Schlag, Irie and Schmidhuber 2021; Yang et al. 2024 (DeltaNet); von Oswald et al. 2023 (mesa layer); Widrow and Hoff 1960 (NLMS); Ozeki and Umeda 1984 (the affine projection algorithm); Levenberg 1944, Marquardt 1963; Nocedal and Wright 2006, ch. 4 and 10; Golub and Pereyra 1973; Taylor's theorem with the Lagrange remainder. Nothing new is cited. The facts used here, that the Cholesky factorisation is backward stable and that conditioning bounds forward error, are standard numerical linear algebra from memory (Higham 2002, ch. 10).

---

## 0. What "frozen for the first home run" means

The run is the lean set's test-time memory with her acts: memory lean, the act adder at stage A, R and the tests. Every item below is fixed **before any run**, or fixed by a pre-registered rule at a named freeze point. Nothing is chosen by loss except the learned parameters, and nothing reads an operator row to choose.

| Item | Fixed at | Value or rule |
|---|---|---|
| Lines | now | three per setting; **the run's update is (2s) (`w2_step = line`)** |
| `w2_step` | now, for the first run | **`line`**. `span` runs only as two gate cells (own learning rate, §2.5) labelled "span: gate only; not adopted". Rule A for `w2_step` exists only at full scale (§8.2), which the lean set does not run |
| Optimiser | now | AdamW, the harness's schedule (cosine to 10 %, clip 1.0); B = 64, L = 600, single-level checkpoints every 25 frames; bf16 only inside the MLPs and heads; fp32 state; TF32 off for the ttt step, K′ and the solve |
| Outer learning rate | freeze 2 (gate) | **each arm its own**, from {3·10⁻⁴, 10⁻³} on gate-scale held-out L_pred (harness rule); the line arm's cells are the harness's own; the span arm's two cells are new (§2.5) |
| μ_min, μ init, ε₀, ε_max, η̄ bias, ŝ constants, `R.step_rms`, `R.step2_rms` | now | EP2's values; μ_min = 0.1; μ = 1 at init |
| Numerics rule on the solve | now | `ttt.span_cond` asserts ≤ 26,881 on every logged step (a code test). Pre-registered: if cond > 10⁴ on more than 0.1 % of logged steps, μ_min doubles once (`num.span_mu_min`, logged); never by loss |
| ε^p_a, τ^p | freeze 2 | EP2 §2.5's gate: ε_a = τ = 1, Wilson rule on F^p, one screening pass over ε_a ∈ {2, 4, 8} and τ ∈ {2, 4} on an R-bite failure, then the placement label if none passes |
| Certificate | now | the midpoint-sign, interval-curvature, bilinear form (§2.1); a log at 1 step in 10 in full runs, every step at the gate; never a condition |
| κ̂ per block | freeze 1 (phase 0a) | `perf.card_timing` by time share per block type, 3090 and 4090 apart (§10.2) |
| Operator rows | never | drawn per stream where the harness draws them; no default; none labelled chosen |

**What the first run cannot change:** the arm (`line`), any operator row, the sign rule, the scale, and the labels. **What it reports:** the two span gate cells per learning rate, B-box on F^p per arm, the three certificate shares, and G5 per arm (§14.4).

---

## 1. Objection table: every EP-critic objection against EP2, and the protocol items, with the repair and where it sits

| # | Source | Objection | Repair | Where |
|---|---|---|---|---|
| 1 | **CCEP1 EP2-m1**; brief | The sign refinement fails at a = 0: π = 0 is assigned, but ξ has the sign of Δa | **The midpoint's sign:** where a(a + Δa) ≥ 0, ξ has the sign of 2a + Δa (the nonzero endpoint's), so π = max(0, sign(2a + Δa)·g); at a = Δa = 0 the term is 0. `ttt.cert_sound` now includes exact zeros (masked keys with zero bias); new `ttt.cert_zero_preact`. The order EQ2 ⊇ CCEO1 ⊇ EO2 still holds: π ≤ \|g\| | §2.1; where-list |
| 2 | **CCEP1 EP2-m2** | The μ_min doubling rule is vacuous: the bound is 26,881 < 10⁵ | The bound becomes a code test, `ttt.span_cond ≤ 26,881` (assert, every logged step, every level after #7). The numerics rule is pre-registered at **10⁴** (fp32 forward error ≲ cond · 6 × 10⁻⁸ ≈ 6 × 10⁻⁴ there) on more than 0.1 % of steps: μ_min doubles once | §0; §2.3 |
| 3 | **CCEP1 EP2-m3** | The calibration statistic mixes units | Standardised error (y − f)/√(σ̂²(1/w_q + v)), with w_q the weight the scored bin is written with; bins with w_q = 0 are excluded. Under the scale, v uses μs | §2.4 |
| 4 | **CCEP1 EP2-m4** | "With one writer the two coincide up to the damping" holds only for weights equal across channels | Reworded: "with one writer whose weight is equal across the 65 output channels, `span` at μ → 0 is NLMS's step; otherwise `line` takes one length for all channels and `span` one per channel" | §2.3 |
| 5 | **CCEP1 EP2-m5** | J-ct-a priced, not filed; notation clashes (a_t, ẑ_t); h^χ needs mLN | **J-ct-a is EQ4's slot this round** (the EQ brief's EQ4 row). This file withdraws its EP sketch as a source of lines and hands EQ4 the notation (a^C for the table's decay; ẑ^{act} for the head's mean; h^χ through `mLN`) and the split source. Only the act-head sibling comparison stays, pointing to EQ4's file | §11 |
| 6 | CCEP1 "Is it APA" | Print the four qualifications | Printed: per-channel weighted data (65 APAs); order = concurrent writers, not a window; leaky toward W₀; boxed after. Now also: **damping relative to the frame's largest ς** | §2.3 |
| 7 | **CCEP2 EP2-T2**; brief | The condition bound assumes weights ≤ 1; a learned ς may exceed 1 | **μ scaled by the largest weight's bound**, s = max(1, ‖ς^p_t‖_∞), displayed in (2s·span) (+13 tokens). cond ≤ 26,881 at every level. Inert at "off" and wherever ς ≤ 1 (bit-identical to EP2). Gives the span step the line step's invariance to a common rescaling of the weights. `num.chol_ok` logs factorisation failures (expected 0) | (2s·span); §2.3 |
| 8 | **CCEP2 EP2-T1**; K1 | The solves are launch-bound, so κ ≈ 1, not 2.5 | The span block is priced at κ type "batched small SPD solve (n ≤ 16)", **quoted 1.0 (4090) / 1.1 (3090)** until measured, with 1.0 as the sensitivity low end. Per-block κ̂ by time share, the two cards apart (§10.2). Fallback if the batched call loops: a 14-column unrolled Cholesky in plain tensors (`num.chol_unrolled`, tested equal to `cholesky_solve`) | §10.2 |
| 9 | **CCEP2 EP2-T3** | Memory with span and stage B | No change: the scale is one max per person and frame. Headroom ≥ 7.9 GiB (memory, span) and ≥ 6.4 GiB (stage B on a span checkpoint), as EP2 | §10.1 |
| 10 | **CCEP2 EP2-T4**; brief | The span gate at the line arm's constants favours `line` | **The span arm's own learning-rate cell:** two span gate cells at lr ∈ {3·10⁻⁴, 10⁻³} (the harness grid). Each arm is compared at its own gate-chosen rate. The trust constants (ε_a, τ) stay shared, because ε_a acts on block (p, 1), which is the same code in both arms; B-box is re-measured per arm. +0.6 GPU-h | §2.5; §10.3 |
| 11 | CCEP2 EP2-T5 | J-ct-a's signed source | With EQ4 (the split [u°]₊, [u°]₋ handed over as EP2 found it) | §11 |
| 12 | CCEP2 §1.4 | Per-frame loops save activations unless checkpointed | Single-level checkpoints every 25 frames (EP2's recipe), stated for both arms; the span factors are recomputed in the backward (not saved), +0.2–0.4 GiB as EP2 | §10.1 |
| 13 | **CCEP2 E1** (signatures; no `read`) | The protocol fits no family as filed | EQ2 is a `second` (`SecondBase`), never a `family`. Its method map is §7's class, which `map_step` calls unchanged. `read` = (3·ta″) through the host's D_θ(VIB(Π)). Under any unified tuple, the map path's adapter returns `((cd_her, mu, var, {}), st)` | §7; §12 |
| 14 | **CCEP2 E2** (`run_chunk`, `prepass`) | No chunk-level step | Not needed: the inner step is sequential per frame. This slot takes the default `run_chunk` (the per-frame loop) and `prepass = none`. `slot.conform.chunk_vs_step` passes trivially | §12 |
| 15 | **CCEP2 E3** (keep flag on the family path) | The family loop runs no keep flag | Not on this path: the slot runs inside `map_step`, which runs `keep_flag` before `sing.apply`. It declares `keep_lag = 'buffer'`, met by construction as a late writer (≥ 2 s), and `nest.keep_lag_late_writers` is bit-identical. It needs v10.2 to keep the map path's flag call and c• under k4mask | §3; §12 |
| 16 | **CCEP2 E4** (chunk-local score vs cache negatives) | — | No `score` term and no negatives (`aux_out` → {}). The rolled-out twin (10–100 steps), D and the posterior coverage run on validation, outside `train_chunk`, and are declared evaluations; `slot.conform.score_chunk_local` passes trivially | §7; §12 |
| 17 | **CCEP2 E5** (acts re-entry) | Families drop `reenter` | This slot uses the map path's `W.acts.reenter` and `W.acts.act`, which exist. It needs one optional hook, `SecondBase.mread_rest(q)` (the twin's read at W₀), callable only from `head_step` and the rolled-out twin (`guard.ta_twin_caller`), and the causal order `ta.causal_order` (act from r̆_{t−1} before this step's write) | §7; §12 |
| 18 | **CCEP2 E6** (held code in aux) | — | Not applicable: no read needs a held code beyond W_t. Certificate histograms go to `stats`, never to `aux` | §12 |
| 19 | **CCEP3 §3.2** (serious-in-kind, filed minor); brief | `w2_step` by Rule A on pooled likelihood can tilt the singular-evening, (pull, floor) and closed-loop rows | **Rule A cell by cell with the K4 flip check** (§8.2). `span` is adopted only if it wins in at least one cell and wins or ties within seed noise in every drawn cell, and the flip check finds no significant opposite sign under any powered reading. Otherwise `line`. Underpowered cells and readings are named in the printout and carried as labels. The per-cell table is printed beside the rows | §8.2; §14.4 |
| 20 | **CCEP3 §3.2**; CCEP3 EP1 item 5 ("H6: G5 per `w2_step`"); brief | G5 owed for `span` | **G5 per arm**, written and printed (§14.4); bites (B-trust, B-box) measured on F^p per arm | §14.4 |
| 21 | **CCEP3 minor 1**; brief | "Per-unit slow rates sit near `ache.ages`" maps a no-place switch | Withdrawn. The row reads "**`ache.ages`: no place (no deficit)**", in the no-place list, with no placement fact beside it | §14.2 |
| 22 | CCEP3 minor 2 | μ is a learned trust and should be labelled | Label beside the singular-evening row: "**μ is learned per person and damps every moment alike; it is not a level. Under `span` it is measured against the frame's largest ς, which changes nothing at 'off'.**" | §14.1 |
| 23 | CCEP3 minor 3 | (ruled correct) the rolled-out twin as an evaluation, not a route | Kept; `guard.ta_rollout_unread` | §4 |
| 24 | CCEP3 EP1 item 6 (registries) | μ_min, `w2_step`, T10 | For EQ1: μ_min and the 10⁴ threshold in "engineering, never Rule A"; `w2_step` in Rule-A arms **with §8.2's cell rule**; the lr cells as harness engineering; T10 registered (unchanged) | §12 |
| 25 | CCEP1 EP1-m1 (H6 figures) | The hosted figures | H6: **644 / 723 (`line`); 726 / 805 (`span`); memory 385 / 467; J-tp-seq 595**. Blocks: memory lean **25.45** net; act adder 8.5 net | §10; §12 |
| 26 | Report 141 context note | "The writer-span step lets one moment overwrite more at 'off'; its G5 line is printed per arm" | §14.4 writes that line; at "off" the scale is inert, so the note holds as filed | §14.4 |

**Every objection the three EP critics made against EP2 has a repair above, and each protocol item E1–E6 has this slot's answer. No repair adds a line. None adds a token to `line`.** The span setting gains 13 tokens, the displayed scale.

---

## 2. The step

### 2.1 The certificate, with the sign edge closed

Per person p: writers i ∈ 𝒲^p, w_i = ω_i ⊙ m_i ⊙ ς_i, pre-activations a_i = W̄₁k_i + b̄₁, and the actual (trust-scaled) move Δa_i, with ‖Δa_i‖_∞ ≤ ε^p_a. EP2 §2.1's steps 1–3 and 5–7 hold. Only step 4 changes.

1. tanh(a + Δa) = tanh a + sech²a·Δa + ρ, with ρ = ½tanh″(ξ)Δa² and ξ strictly between a and a + Δa (ρ = 0 if Δa = 0).
2. φ(ξ) = |tanh ξ| sech²ξ. c_{iu} = 0.385 if [a, a + Δa] contains ±x* (x* = artanh(1/√3) ≈ 0.658), else max(φ(a), φ(a + Δa)). Then |ρ| ≤ cΔa².
3. r′ = r_lin − E, so ‖r′‖² = ‖r_lin‖² − 2Σρ_{iu}g_{iu} + ‖E‖², with g_i = W̄₂ᵀ(√w_i ⊙ r_lin,i).
4. **▲ Sign refinement, closed at zero.** sign(tanh″(ξ)) = −sign(ξ). If a(a + Δa) ≥ 0, the two endpoints do not have opposite signs, so the open interval holds no zero and **ξ has the sign of the midpoint, σ = sign(2a + Δa)**. This is a's sign when a ≠ 0, Δa's when a = 0, and 0 only when a = Δa = 0 (then ρ = 0). So ρ = −σ|ρ| and −2ρg ≤ 2cΔa² max(0, σg). Elsewhere −2ρg ≤ 2cΔa²|g|. Write π for max(0, σg) or |g| accordingly.
5. ‖E‖ ≤ B̃_E := ‖[√w_i ⊙ (|W̄₂|(c_i ⊙ Δa_i ⊙ Δa_i))]_i‖.
6. **Certificate:** if ‖r_lin‖² + 2Σ c_{iu}Δa²_{iu}π_{iu} + B̃_E² ≤ ‖r‖², then ‖r′‖ ≤ ‖r‖. The (p, 2) step never increases the residual (§2.3). So ρ̃ ≤ 1 before the box, proved.
7. Order: never weaker than CCEO1's bilinear form (c ≤ 0.385, π ≤ |g|), which is never weaker than EO2's triangle form.

**Why EP2's rule was unsound, and why this one is not.** At a = 0 with Δa > 0, ξ > 0, so ρ < 0. If g > 0, then −2ρg > 0, but EP2 assigned π = max(0, 0·g) = 0. Exact zeros are reachable: a masked key with zero bias gives one. The private check finds per-unit violations under EP2's rule and none under the midpoint rule (not evidence). **Tests:**
- `ttt.cert_sound`: 10⁴ cases per ε_a, now with 30 % exact zeros in a;
- **`ttt.cert_zero_preact`**: the per-unit inequality holds at a = 0 for both signs of Δa and g;
- `ttt.cert_order` and `ttt.cert_interval`, as EP2.

A failure is a code bug, not a finding. Cost: unchanged (≈ 0.35 M MACs per person per frame, no_grad, training and evaluation only).

### 2.2 What is logged and predicted
As EP2 §2.2: per person, `p3_form`, singular-evening level and criterion, histograms only (deciles of ρ̃; P(ρ̃ > 1); P(ρ > ρ̃); the certified share under each of three forms; the box bit; flag membership), on all live steps and on F^p, now **also per `w2_step`** (never pooled, G3). Prediction (not evidence): this form certifies nearly every step at ε_a ≤ 2 and few at ε_a ≥ 4. The exact-zero fix changes the certified share by at most the share of steps with an exact zero pre-activation.

### 2.3 The writer-span step, with μ scaled by the largest weight

**What it is.** The (p, 2) block's residual is linear given h′: r = √w ⊙ (y − W₂h′). (2s·span) takes the damped Gauss–Newton step on that block, η̄^{(p,2)}(JᵀJ + μ^p s^p I)⁻¹g, with **s^p = max(1, ‖ς^p_t‖_∞)**. On a linear block this is η̄ times the exact minimiser Δ* of ‖r′ − JΔ‖² + μs‖Δ‖².

**Three facts about the scale** (each checked privately on random tensors; none is evidence):
1. **Conditioning at every level.** Per channel, λ_max(√D_c K′ √D_c) ≤ tr = Σ_i w_{i,c}‖h′_i‖² ≤ 14 · 192 · w_max. Since w_max ≤ ‖ς‖_∞ (ω, m ≤ 1), **cond ≤ 1 + 2,688 · w_max / (μ_min · max(1, w_max)) ≤ 1 + 26,880 = 26,881**. This holds whatever ς a level draws.
2. **Inert where weights are at most 1.** At "off" ς ≡ 1, so s = 1 and the step equals EP2's bit for bit (`ttt.span_mu_scale_inert`, on the "off" and every ς ≤ 1 cell).
3. **The line step's invariance, now shared.** Scaling every w by c leaves the line step unchanged (both ‖g‖²g and ‖Jg‖² scale as c³; exact at ε₀ = 0). Without the scale the span step is not invariant: a frame whose weights all double would be fitted more tightly against the same prior. With the scale, (JᵀJ + μsI)⁻¹Jᵀr equals the unscaled step at weights w/s. Once the largest ς exceeds 1, a common rescaling of ς changes s by the same factor and leaves the step unchanged. **So under both arms, a level's ς sets how writers weigh against each other within a frame, not how far the frame as a whole moves against its prior.**

**Why ς and not the realised weight.** Using max ω m ς would let the scale read ω, a learned write strength. That would give ω a gradient through a numerics device. ς is already under sg and is the level's own quantity. The cost is mild over-damping when the writer carrying the largest ς has ω m < 1. That is labelled, and logged as `ttt.span_scale_slack`, the ratio ‖ς‖_∞ / w_max per frame.

**Exact decrease, at the scaled damping.** The normal equations give ⟨r′, JΔ*⟩ = ‖JΔ*‖² + μs‖Δ*‖², so for the step ηΔ*:
**‖r″‖² = ‖r′‖² − (2η − η²)‖JΔ*‖² − 2ημs‖Δ*‖² ≤ ‖r′‖² for η ∈ [0, 2].**
ρ̃ stays exact at no extra forward pass (private check: agreement to 4 × 10⁻¹⁵).

**Bounds.** From ⟨r′, JΔ*⟩ ≥ ‖JΔ*‖²:
- in function space on the writers, ‖JΔ*‖ ≤ ‖r′‖;
- comparing with Δ = 0, per channel ‖ΔW^p_{2,c}‖ ≤ η̄‖√D_c e′_c‖/√(μ^p s^p).

The box τ^p bounds W − W₀ after the sweep.

**At f = linear (CCEP1's four qualifications, printed).** The span step is the regularised affine projection algorithm (Ozeki and Umeda 1984) with these qualifications:
- (i) per-channel weighted data, so 65 APAs on (√w_{i,c}h_i, √w_{i,c}e_{i,c});
- (ii) order = the number of writers firing at this frame (lived bins of different births and horizons), not the last |𝒲| inputs;
- (iii) leaky toward W₀ (the prior centre is the decayed W̄₂);
- (iv) boxed after the sweep;
- **(v) regularisation μ^p s^p, relative to the frame's largest ς.**

**With one writer** whose weight is equal across the 65 output channels, the span step at μ → 0 is NLMS's step. Otherwise `line` takes one length for all channels and `span` one per channel (CCEP1 EP2-m4).

**Learned, not derived.** μ^p is learned through the outer likelihood. The solve is an explicit tensor function, and the outer gradient flows through it in closed form (batched `cholesky_solve`, fp32, no custom `Function`). s^p carries no gradient.

### 2.4 Calibration (an evaluation, read by nothing; CCEP1 EP2-m3 repaired)
- The one-step posterior variance on W₂'s span, in units of the inner loss's noise at unit weight: v_c(h_q) = (μs)⁻¹(‖h_q‖² − h_qᵀH′√D_c(√D_cK′√D_c + μsI)⁻¹√D_cH′ᵀh_q).
- **`ttt.span_post_calib`** (validation only): z = (y − f)/√(σ̂²(1/w_q + v_c(h_q))), with w_q the weight the scored bin is written with (bins with w_q = 0 excluded) and σ̂² the inner loss's residual scale per person at unit weight. Coverage at 50 / 90 % per person, horizon, `p3_form` and singular-evening level.
- Label: "one-step posterior on W₂'s span at the learned damping prior; no covariance is carried between steps; W₁ uncalibrated; not a Kalman fast weight; read by nothing".

### 2.5 Gate rules (engineering; per person; written before any run; never by loss)
EP2 §2.5 holds (F^p with floor 5,000 per person; Wilson R-ratio and R-bite at "off"; gate at ε^p_a = τ^p = 1; one screening pass, then the placement label). Changes:
- **The span arm's own learning-rate cell (CCEP2 EP2-T4).** The span gate runs as two cells, lr ∈ {3·10⁻⁴, 10⁻³}, at the trust constants the line gate adopted. The line arm's lr is the harness's own gate choice from the same grid. Each arm's gate-scale held-out L_pred picks its own rate, and the arms are compared only at their own rates. The cells are labelled "span: gate only; not adopted" in the lean set.
- B-box is re-measured on F^p for each span cell. If R-bite fails on B-box alone under `span`, only τ^p ∈ {2, 4} is screened for the span arm (one pass, no re-gate), labelled "span arm at the line arm's ε_a".
- The numerics rule of §0 (cond threshold 10⁴; `ttt.span_cond` assert at 26,881); `num.chol_ok`.
- The rules read the training population's logs only. His constants never set hers.

---

## 3. D19 in EN2's form, one frame late (EP2 §3 holds)
The keep statistic is EN2's `hers_reading`: her surprise plus his step in her body's coordinates, evaluated only at his recorded frames t − 0.1 and t, for moment t − 0.1, from v10's flag ring, with c• = Σ(v• ⊙ k4mask). No forecast of him can be its reference here, because W• reads his raw futures. Every forecast form stays D19-e, read by nothing. `slot.conform.keep_lag` and `nest.ta_acts_off` run in phase 0b. Label beside the keep row and `omission.stings`: "under the strong forms his part counts his movement as her body reads it, so an expected change of his that does not come cannot make a moment singular through `common`."

## 4. Her acts (EP2 §4 holds)
Reads r̆_{t−1} (code°, sg), her typed ring, κ°. It never reads u, D, the rolled-out twin, his raw frames, the loader's turn labels, `lived_share`, the certificate, the scale or the posterior variance. Writes, under sg: her typed frame into her targets, her typed x block and x^cd, and her typed reading into the ring. The twin's identities hold under both arms, because the scale does not touch W₀:
- a ≡ a^tw at birth (`ta.twin_at_birth`);
- after a full drain of both networks (`ta.twin_at_w0`);
- a drain of his network only leaves her act bit-identical (`ta.his_drain_no_act`).

The rolled-out twin stays an evaluation, read by nothing (`guard.ta_rollout_unread`). Order: a_t ← head(r̆_{t−1}); then decay, the ordered sweep (either arm), the box, the read, r̆_t (`ta.causal_order`). `ta.closed_loop` logs the 60-s drift of ‖W° − W°₀‖ per arm, never as a condition.

## 5. Principle 3: routes and the defining test
EP2 §5 holds, with one row added:

| Route from his raw values | Closed by |
|---|---|
| s° = max(1, ‖ς°_t‖_∞) | per person: her scale reads only her writers' ς°, computed from her own residuals and her moments' flags (D19 through R); his ς• never enters her solve |

`p3.her_state` (phase 0b, EN2's pinned door) covers s° and runs under both `w2_step` values at every cell of singular evening × keep × criterion × hold × floor × K4 reading × `gap_carry` × `p3_form`. Under `weak` it is reported, not required.

---

## 6. Shapes, parameters, state and cost

- **Inputs and outputs** (per stream, per 100-ms step), as EP2 §6.1: both people's cleaned frames and validity (2 × 65), contexts (2 × 512), writers' contexts, targets, masks, n and ς (≤ 14 × 512 fp16; ≤ 14 × 130 each), r̆_{t−1} [B, 1,728], typed ring [B, 8, 49] fp16, κ°, ε (32). Outputs: a_t (65; 55 rendered live); (μ, σ²) of both people × 7 windows; o^r [2, 910]; logs as histograms.
- **Parameters:** unchanged from EP2. ttt's own ≈ 0.385 M (W₀ 49,920; Θ_K, Θ_Q 67,584; Θ_ω 68,770; e_h 112; step heads 2,052; Θ_λ 196,992; θ_μ 2); v10's shared parts ≈ 0.83–0.95 M; act head ≈ 0.66 M; **trained ≈ 1.88–2.0 M**; EMA copy 0.59 M (stage B); R and G_k frozen 0.24 M. **The scale adds no parameter.**
- **State** (per stream): W, 49,920 fp32 with its compensated-sum carry; the fp16 write ring with the flag ring's lag-1 slot; the typed act ring; r̆_{t−1} (and r̆⁰ where needed); trackers and running scales. The span arm carries nothing between steps.
- **Cost per frame** (both persons, B = 1, forward MACs): `line` ≈ 8.0–8.4 M live, ≈ 9.2–10.5 M training; `span` ≈ 8.3–8.7 M live, ≈ 9.5–10.8 M training. The scale adds one max per person (negligible).

---

## 7. Forward pass: the `second = ttt` slot as v10.2's `SecondBase` methods (30 lines; shapes)

`map_step` (v10.1 §2.4, unchanged) runs the context, keys, the keep flag, `sing.apply`, the hosted act path (`W.acts.reenter` before, `W.acts.act` after), Π, D_θ and the rows. This class is everything the test-time memory adds. Shapes: B streams; persons p ∈ {0 her, 1 him}; J ≤ 14 writer–bin pairs; per person W1 [B,192,64], b1 [B,192], W2 [B,65,192]. `wr` is v10's writer record (contexts cw, bins h, targets y, masks m, keep n, ς as `sing`, flags). `span_solve(h1, w, e1, mu)` is the where-list's push-through form (batched Cholesky of [B,65,J,J], fp32). `line_w2` is EO2's exact line move.

```python
class TTT(SecondBase):                                                    # second='ttt'; with acts='efference' it is J-ta'' (H6)
    keep_lag, needs_reading = 'buffer', False                             # late writer (>= 2 s): met by construction; R only via the flag ring
    def init_state(self, cfg, B): return TTTState.birth(self.W0, B)       # W <- W0, rings cleared; a life's birth only (item 13)
    def rates(self, hd, cfg, u): return Rates(lam=softplus(self.ThL(hd.c[:, 0])), eta=sigmoid(self.a_eta(hd.c[:, 0])))  # from c°_{t-1}, used next step (G1)
    def forget(self, Z, cz, dt, dt_real, rt, gi, H, E, aux, s_expm, cfg, u):   # (2·) last clause, per hidden unit and person
        a = minimum(exp(-rt.lam*dt), exp(-cfg.r_min(u)*dt_real)) if cfg.pull_on(u) else 1.   # (off, >0) raises at config time
        Wb, cz = decay_toward(Z.W, self.W0, a, cz); return Z.replace(W=Wb, eta=rt.eta), cz
    def write(self, Zb, wr, H, nrm, cfg, u, bucket):                      # the ordered sweep, then the box; both w2_step settings
        kin = cat(wr.cw.float(), self.e[wr.h]); k = nrm_(self.ThK(kin)); om = keep_code(sigmoid(self.ThW(kin)), wr.n)   # k [B,J,64]
        Wb = Zb.W
        for p in (0, 1):                                                  # persons share nothing below
            Wp, yp, et, sg_ = Wb[p], wr.y[p], Zb.eta[:, 2*p:2*p+2], wr.sing[p]   # sing: ς under sg, [B,J,65]
            h = tanh(ein(Wp.W1, k) + Wp.b1); e = yp - ein(Wp.W2, h); w = om[p]*wr.m[p]*sg_
            g1, gb = grad_W1(Wp, h, k, w, e); pre = ein(g1, k) + gb[:, None]
            a1 = (sq(g1) + sq(gb)) / (EPS0 + sq(sqrt(w)*ein(Wp.W2, pre*(1 - h*h))))
            s1 = minimum(1., cfg.eps_a[p] / (et[:, 0]*a1*pre.abs().amax((-1, -2)) + 1e-12))   # trust region on the ACTUAL move
            st1 = s1*et[:, 0]*a1; W1p = Wp.with_W1(Wp.W1 - st1*g1, Wp.b1 - st1*gb)            # block (p,1)
            h1 = tanh(ein(W1p.W1, k) + W1p.b1); e1 = yp - ein(Wp.W2, h1)                       # at the moved W1
            mu = self.mu[p]*maximum(1., (sg_*(wr.m[p] > 0)).amax((-1, -2)))                   # ▲ damping x largest live ς; = mu at 'off'
            d2 = span_solve(h1, w, e1, mu) if cfg.w2_step == 'span' else line_w2(h1, w, e1)    # block (p,2): (2s·span) or (2s)
            Wb[p] = W1p.with_W2(Wp.W2 + et[:, 1, None, None]*d2)
            self.log.add(cert_log(w, e, e1, h, -st1*pre, Wp.W2, et[:, 1], d2, h1, mu, wr.flags), on=cfg.log_ratio)   # no_grad; ▲ midpoint sign
        return Zb.replace(W=self.W0 + clip_elem(Wb - self.W0, cfg.tau)), None   # the box, per person τ^p, after the sweep
    def mread(self, Z, q): return cat([mlp_eval(Z.W[p], q) for p in (0, 1)], -1).flatten(-2)   # o of (3·ta''); q from W.key.read_key (Θ_Q)
    def mread_rest(self, q): return cat([mlp_eval(self.W0[p], q) for p in (0, 1)], -1).flatten(-2)   # the twin's read; guard.ta_twin_caller
    def stats(self, *a): return self.log.hist()                           # histograms only; read by no live reader (T8)
    def aux_out(self, st): return {}                                      # no score term (item 12); evaluations run outside train_chunk
```

**Notes.**
- Every Python branch is on a run-level flag (`w2_step`, `log_ratio`). Per-stream choices go through `where`, masks or `tree_where`.
- The read (3·ta″) is the host's line (3) with o from `mread`: `dec_code = per_target`. Her act head reads code° at W_{t−1} after the box (`ta.causal_order`), through the map path's hosted acts lines.
- `span_solve` forms K′ once per person and the 65 per-channel factors in one batched call. A person with no live writer gets a zero move with no NaN (`ttt.span_nan_free`); the scale is then 1.
- `cert_log` uses the midpoint sign (§2.1) and the scaled μ, so ρ̃ is exact under either arm. It is skipped live.

---

## 8. Training data, objective, recipe, baselines, and the rule for `w2_step`

### 8.1 Data, objective and recipe (EP2 §8, with the frozen settings)
- **Data:** the Seamless Interaction train split through the harness's loader (training/data/loader.py), as 100-ms windows of both people.
  - Per window: both people's 65 live channels (`face_bs` 52, `head_deg` 3, `voice` 9 with f0 NaN where unvoiced, log(1 + `stt_word_emits`)), `face_present`, Δt and gap flags, and the reset at a life's start.
  - Lives are 4–40 chained interactions under the harness's synthetic gap law (labelled). Validation and test use the harness's split with `eval_disjoint`.
  - Whoever the loader puts in seat 0 is "her" for that stream. The loader's turn labels are never inputs.
  - Similar real dyadic data enters only through the same pipeline; none is booked. **No data was opened.**
- **Objective, unchanged:**
  - **L_total** = v10's per-horizon masked Gaussian NLL of both people's future features over the seven windows from (3·ta″) (her targets from code°, his from code•), the VIB term, and the K4 terms at shares (0.4, 0.2, 0.4), with the word clause at factor 1 and (iii)'s two labelled forms;
  - **plus L_self** on her recorded frame. The two share no gradient (`guard.el3_grad_split`).
  - The inner loss, the certificate, the scale, the posterior variance, the rolled-out twin and the gate rules are not objective terms.
  - Θ_K, Θ_Q, Θ_ω, the step heads, Θ_λ, θ_μ, e_h and W₀ learn only through what later reads of W forecast. The gradient runs first-order through every inner step of the 60-s chunk, and under `span` through the solve in closed form.
- **No term rewards his expressions.** His frames are forecast targets, scored symmetrically with hers, never a target of L_self.
- **Why this objective makes her state carry what brief.md asks:**
  - *Principle 2:* the only path from a pair's earlier history (beyond the context) to her forecasts and acts is W. The likelihood pays W₀ for a good start, the step for moving toward this pair's regularities, the rates for keeping what keeps paying, ω for storing what later forecasts use, and μ for trusting this frame's writers just as much as later forecasts reward. Nothing is named.
  - *Principle 3:* under `strong`, what she stores, how strongly, how far a step fits and what her act reads are shaped by him only as her body reads him (§5).
  - *Principle 5:* each part has an ablation written before training (§16).
  - *Principle 6:* no act is chosen by any value; the head imitates her seat.
- **Recipe (the first home run, frozen):**
  1. R pre-fitted and frozen (hash; `R.step_rms`, `R.step2_rms` in the bundle).
  2. Phase 0a: κ̂ per block type on both card classes (§10.2). Phase 0b: the tests of §12 and EP2's.
  3. Memory: v10's S-row structure at `w2_step = line`; the §2.5 gate (line arm at its gate-chosen lr); **the span gate's two lr cells**.
  4. **Stage A:** the act head on the frozen memory checkpoint (`el3_train = frozen_host`), υ = 1, x^cd off, host untouched.
  5. **Stage B, `w2_step` at full scale:** full set only, not in the first run.
- **Input validity:** `inputs.clean` precedes every key, weight, target, reading, normaliser, flag, step, solve, scale and the act head. Tests: `ttt.nan_free` (NaN pitch at every position of a 600-frame chunk, both arms), `ttt.span_nan_free`, `el3.nan_pitch`, `data.face_zero_is_invalid`, `ttt.ratio_log_finite`, `ttt.cert_finite`.
- **Baselines:**
  - memory: v10's S at equal state; `f = linear` (NLMS under `line`; regularised, scaled APA under `span`; labelled not S); `inner = fixed`; `gap_carry = blind`; `ttt_split = shared`; J-tp-seq at the gate; `line` against `span` at equal state, each at its own lr;
  - acts: persistence of her last frame; the reflex forms (context-only head; ring-only head); the frame-space head; a matched GRU and a Mamba-style SSM (full set only); the memory-ablated twin as a head (act ≡ twin); J-ct-a if EQ4's file is ever in a set.

### 8.2 `w2_step` by Rule A, cell by cell, with the K4 flip check (CCEP3 §3.2; the brief)

**Where it runs.** Only at full scale (the full set), on the held-out multi-horizon NLL of both people, on `eval_disjoint` dev chains, `p3_form = strong` (weak reported apart, never pooled), each arm at its own gate-chosen learning rate. The lean set, and therefore the first home run, never runs it: there `w2_step = line` by §0.

**Cells.** The harness's Rule A grid (v15 B.6: keep-set cells crossed with the joint (pull, floor) cell, never pooled), restricted to the cells this slot draws. At minimum it is crossed by:
- **every drawn singular-evening level:** off; learned; dilute at 8, 4, 2; `discount` labelled where drawn;
- **every representable (pull, floor) cell:** pull on × floor {none, 1 per week, 1 per day, 1 per hour}; pull off × none. (Off, > 0) raises and is not drawn.

**Rule** (written before any run):
1. Per cell, d = NLL(`line`) − NLL(`span`), paired by seed, against Rule A's tolerance.
2. **`span` is adopted only if (a) in no powered cell is it worse beyond tolerance, and (b) in at least one powered cell it is better beyond tolerance.** Otherwise `line`: the simpler arm keeps ties.
3. **Underpowered cells** (seed noise above the tolerance) are named in the printout. If `span` is adopted, each such cell carries the label "**unchecked at this cell**". When the operator sets that level or cell live, the label is shown beside it. An underpowered cell never counts as a win.
4. **K4 flip check** (EL1 B.6.2, as the harness carries it): on the K4-phase streams, re-score `span` against `line` per strict K4 reading, pooled over the other cells. If any powered reading shows a significant difference in the direction opposite to the choice, the outcome is "**reading-dependent: both kept**". Downstream runs then use `line` (the tie arm), labelled "**reading-dependent upstream**". A reading under which the comparison was underpowered carries "**unchecked at this reading**" if the operator sets it. The check chooses no reading, weights no reading and feeds no loss.
5. **Printed beside the rows** (§14): the per-cell table of d with its interval, per K4 reading; G5 per arm (§14.4); B-trust and B-box bites on F^p per arm and cell; the closed-loop drift per arm. The drift is a log, never a condition.
6. Nothing in this rule reads an operator row's setting to choose, changes a level's definition, or is reported against a switch.

**Why this closes the tilt CCEP3 found.** `span` changes what three rows' levels do in fact:
- at "off", one moment fits more completely;
- at (pull off, floor none), overwriting goes further;
- in the closed loop, her manner settles faster.

Under the pooled rule, the levels drawn most often would decide. Under this rule, `span` must not lose at any drawn level or (pull, floor) cell, or under any powered K4 reading. So the arm cannot be adopted for one level at another level's expense.

**Cost:** evaluation passes only, on the full set's existing runs: +0.1–0.2 (0.15) data-centre GPU-h, plus the flip check's pass, ≤ 0.1; together +0.1–0.3 (0.25), booked in §10.3.

---

## 9. Across gaps (labelled "synthetic gap law: shape in Δt set by construction; only the carry is scored")
EP2 §9 holds under both arms:
- On a gap step nothing is written: (2s) and (2s·span) reduce to the decay, and no solve, scale, ratio or certificate is computed.
- W − W₀ keeps min(e^{−λ_uΔt^ℓ}, e^{−r_min Δt}) of its departure per hidden unit and person.
- Her act: "**with the pull on, her act moves toward its twin over an absence at the rates the last pre-gap context set; with the pull off it is held** (floor "none"; (off, > 0) raises). Convergence is of W, so the act approaches the twin, not necessarily monotonically per channel." Only fades, by construction; "moves" is not representable.
- Meta-credit reaches the rates and μ for what survives a gap only within the 60-s chunk. Rates slower than a day are "initialisation, plus the floor row, plus ≤ 120 s of pre-gap credit".
- His not returning between sessions is not representable in training. W resets only at a life's birth.

---

## 10. Memory on the card, κ per block, and budgets (private arithmetic, not evidence)

### 10.1 Memory (24 GB home card; reserved = allocated × 1.15 until `mem.reserved` measures it; rule ≥ 1.8 GiB with a display)
Unchanged from EP2 §10.1. The scale is one max per person and frame.

| Run (B = 64, L = 600) | Reserved, est. (GiB) | Headroom display / headless |
|---|---|---|
| memory, (2s) — **the first run's memory** | 10.4–14.1 | ≥ 8.4 / ≥ 9.4 |
| memory, (2s·span), factors recomputed in backward | 10.6–14.6 | ≥ 7.9 / ≥ 8.9 |
| stage A (memory frozen, no_grad) — **the first run's acts** | 9.5–13.2 | ≥ 9.3 / ≥ 10.3 |
| stage B (full set) | 10.9–15.7 | ≥ 6.8 / ≥ 7.8 |
| stage B on a span checkpoint (full set) | 11.1–16.2 | ≥ 6.4 / ≥ 7.4 |

### 10.2 κ per block, by time share, 3090 and 4090 apart (CCEP2 K1, EP2-T1)
κ̂_block = Σ_types (time share × κ̂_type), from `perf.card_timing` in phase 0a on both card classes. **Until measured, these planning quotes stand** (time shares are my estimate from the per-frame op counts; κ per type follows CCEP2 §1.3's classes; none is a measurement):

| Block type in this slot | Time share (line memory) | κ quote 4090 | κ quote 3090 | Why |
|---|---|---|---|---|
| fp32 recurrence, small batched matmuls (the ttt step, decay, box), launch-bound at B = 64 | 0.55 | 0.9 | 1.1 | per-frame Python loop of small kernels; clocks matter more than bandwidth |
| bf16 MLP (context, heads, read) | 0.25 | 1.6 | 2.5 | tensor-core bound; the 3090 is markedly slower |
| bandwidth (ring gathers, fp16 ring, checkpoint recompute) | 0.15 | 2.0 | 2.1 | memory bandwidth ratio |
| other | 0.05 | 1.0 | 1.2 | — |
| **κ̂ memory, `line`** | — | **≈ 1.25** | **≈ 1.6** | — |
| batched small SPD solve (n ≤ 16), the span share (+20 % time) | — | 1.0 | 1.1 | launch-bound (CCEP2 EP2-T1) |
| **κ̂ memory, `span`** | — | **≈ 1.19** | **≈ 1.52** | — |
| **κ̂ act head (stage A)** (bf16 share ≈ 0.40) | — | **≈ 1.30** | **≈ 1.77** | — |

Sensitivity: the solve's low end is 1.0 on both cards. B.1's central κ 1.6 stays the planning figure for sets until κ̂ exists.

### 10.3 GPU-hours (data-centre = A100-80G-class GPU-h, low–high (central); home = one 24-GB card)

| Item | Data-centre |
|---|---|
| EP2's memory lean (with the span gate at the line arm's lr) | 17.1–35.7 (25.35); 24.85 net of phase 0 |
| **span arm's own lr cell** (one more gate cell at +20 % step time) | **+0.5–0.7 (0.6)** |
| sign-edge test, scale tests (`ttt.cert_zero_preact`, `ttt.span_mu_scale_inert`, `ttt.weight_le_sigma`, `num.chol_unrolled`) | < 0.05 (inside phase 0b) |
| **memory lean** | **17.6–36.4 (25.95); 25.45 net of phase 0** |
| act adder (unchanged) | 6.75–11.45 (8.95); 8.5 net |
| full set adds: span at full scale for Rule A | +5.3–6.2 (5.8) |
| full set adds: **Rule A cell by cell and the K4 flip check** (evaluation passes) | +0.1–0.3 (0.25) |

| Set | Data-centre central | Home h at κ 1.3 / 1.6 / 2.0 | **Home days** | Per-card quote (κ̂ above) |
|---|---|---|---|---|
| **EQ2 on its own, the first home run** (memory lean + act adder + R 1.5 + tests 0.3) | **36.7** (25.65–50.15) | 47.7 / 58.7 / 73.4 | **1.99 / 2.45 / 3.06** | **4090 ≈ 46 h (1.9 days); 3090 ≈ 60 h (2.5 days)** |
| CCEP1 A / CCEP2 H1 with EQ2 (146.9 + 20.75 + 25.45 + 8.5) | **201.6** | 262 / 323 / 403 | 10.9 / 13.4 / 16.8 | — |
| CCEP2 H4 with EQ2 memory (anchor, EN2, memory 25.45, EP6 lean with cache 13.15) | 206.25 | 268 / 330 / 413 | 11.2 / 13.75 / 17.2 | — |
| CCEP3's set plus EQ2 (memory and acts) | 218.35 | 284 / 349 / 437 | 11.8 / 14.6 / 18.2 | — |
| EQ2 full set on its own (memory full 54.0 + span 5.8 + span lr cell 0.6 + cells 0.25; acts full 19.75; R and tests 1.8) | ≈ 82.2 | 107 / 132 / 164 | 4.45 / 5.5 / 6.85 | — |

None of these is ranked or chosen; the final set is the operator's. EQ1's v10.2 re-sums every set. These are this slot's blocks only. For the set rows the per-card column is left to EQ1, because the anchor's κ̂ is not this slot's.

---

## 11. J-ct-a (EQ4's slot this round; pointer only)
The EQ brief gives J-ct-a to EQ4 ("J-ct-a written with a non-negative source and EP5's full guard set"). This file therefore files no J-ct-a line. It withdraws EP2 §11's sketch as a source of counts (555 / 634 stays only as EP2's private estimate). It hands EQ4 three things:
- CCEP1 EP2-m5's notation repair: a^C for the table's decay, ẑ^{act} for the act head's mean, h^χ through `mLN`;
- EP2's split source [u°]₊, [u°]₋ (CCEP2 EP2-T5), which EQ4 may weigh against EP4's ι° pair;
- CCEP2's point that J-ct-a's stage B is needed even in the lean set.

The comparison stays as EP2 §11 wrote it: J-ta″ asks what living with this partner put into her act, and J-ct-a asks what in him follows her randomised act. Neither is ranked.

---

## 12. Hosting in v10.2: the interface this slot needs (EQ1 writes v10.2 in parallel)

This slot runs as **`second = ttt`** on the map path. It needs none of the family-path repairs (E2–E4, E6). It needs the map path to keep what it has, plus one hook and a few registry entries.

| v10.2 item | What this slot needs | Conformance test |
|---|---|---|
| **E1 protocol** | `SecondBase` with `forget`, `write`, `mread`, `rates`, `stats`, `aux_out`, `init_state` as §7 uses them; `read` defaulting to line (3) with o from `mread`; **if v10.2 unifies the return tuple, the map path's adapter returns `((cd_her, mu, var, {}), st)`**; `forget` may carry η from `rates` into the state passed to `write` | `slot.conform.protocol`, `slot.conform.signature` |
| **E1 `keep_lag` Literal** | `'buffer'` (exact), met by construction as a late writer; **if v10.2 adds a `late` alias, this slot uses it** | `slot.conform.keep_lag`, `nest.keep_lag_late_writers` |
| **E2** `run_chunk`, `prepass` | defaults (per-frame loop; none) | `slot.conform.chunk_vs_step` (trivial) |
| **E3** keep flag | the map path's `keep_flag` before `sing.apply`, with c• under k4mask; the flag ring readable at lag 1; **`wr` carries ς per writer (`wr.sing`)**, which the scale reads | `keep.k4_count`, `p3.k4_cdot` |
| **E4** chunk-local score | no `score`; the rolled-out twin, D and `ttt.span_post_calib` registered as validation evaluations outside `train_chunk` | `slot.conform.score_chunk_local` (trivial) |
| **E5** acts | map_step's `W.acts.reenter` and `W.acts.act` lines kept as they are; **one new optional hook `SecondBase.mread_rest(q)`** (default: refuses), callable only from `head_step` and the rolled-out twin | `guard.ta_twin_caller`, `ta.causal_order`, `ta.twin_needed_identity` |
| **E6** held code | none | — |
| **K1** κ | block types: fp32 recurrence (launch-bound class), bf16 MLP, bandwidth, and **"batched small SPD solve (n ≤ 16)"**, a size class distinct from EP5's 97 × 97; per-card columns | `perf.card_timing` |
| per-block TF32 | **`num.tf32_off(['ttt.step', 'ttt.K', 'ttt.solve'])`** rather than one global flag (CCEP2 EP2-T2) | `num.tf32_flags` |
| lr cells | the harness's gate lr grid applied **per arm** for `w2_step` (two span cells) | `gate.lr_per_arm` |
| Rule A | **`w2_step` in the Rule-A arms with §8.2's cell rule**; the K4 flip check on its outcome; the per-cell table printed beside the H6 rows | `ruleA.cellwise[w2_step]`, `ruleA.k4_flip` |
| Registries (B.6, B.7) | engineering, never Rule A: μ_min, the cond threshold 10⁴, `twin_train`, `keep_lag`; never in Rule A: `lived_share`, `twin_draw`, the rolled-out twin, the posterior variance; routes T1–T10, E1–E16, E15-ta (labelled), D19, D19-e | `slot.conform.routes`, `rows.no_place` |
| H6 row | "`second = ttt`, `step_order = seq`, `w2_step` ∈ {line, span}; with `acts = efference` it is J-ta″. **EQ2: 644 / 723 (`line`), 726 / 805 (`span`); memory 385 / 467; J-tp-seq 595. First home run frozen at `line`.**" | (CCEQ1 recounts) |
| B.1 blocks | memory lean **25.45** net (with both span gate cells); act adder 8.5 net; full set +5.8 span, +0.25 Rule A cells | — |
| B.10 cells | as §14 below: "G5 per `w2_step`"; `ache.ages` "no place (no deficit)"; the μ and scale label beside the singular-evening row | `slot.conform.rows` |

**New tests** (phase 0b, synthetic tensors): `ttt.cert_zero_preact`, `ttt.span_mu_scale_inert`, `ttt.weight_le_sigma`, `ttt.span_cond` (assert ≤ 26,881), `ttt.span_scale_slack` (log), `num.chol_ok`, `num.chol_unrolled`; EP2's list holds.

---

## 13. Comparison with existing operations

| Operation | What it keeps | Where J-ta″ agrees | Where it differs, or what it represents that the other cannot |
|---|---|---|---|
| **Attention** | every past token, read by similarity | content-addressed recall of what followed similar moments | constant state; recall generalises through hidden features learned during the conversation; her output re-enters the memory as hers, beside a twin that says what the memory put into it |
| **SSMs (S4, Mamba)** | a linear state with input-dependent decay | exact-in-Δt per-unit decay toward W₀ | the update is an ordered, curvature-normalised step through a nonlinear map, with a proved decrease where its certificate holds; the state is a function |
| **Linear attention, fast weights, DeltaNet, gated delta** | an associative matrix written by outer products | `f = linear`, `line`, one writer: NLMS | the hidden layer moves online; under `span`, the output layer takes a regularised affine-projection step over all live writers, **scale-invariant in the frame's weights like the line step** |
| **Mesa layer; Kalman / Bayesian fast weights** | a ridge solve over all past tokens; a carried posterior | under `span`, a ridge solve over this step's writers around the decayed weights (a one-step posterior mean on W₂'s span) | no carried covariance; W₁ uncalibrated; J ≤ 14, so the state stays constant |
| **RLS (EP5's solve at one slot)** | exponentially weighted ridge over all history | the same NLMS ⊂ APA ⊂ RLS line: `line` and `span` are its first two entrants | J-ta″ forgets by learned per-unit decay toward W₀, not by a common forgetting factor, and its features are learned within the conversation |
| **LSTM / GRU** | a gated vector | per-unit rates act as forget gates; a matched GRU is a baseline | the state is two networks' weights fitted to lived futures; acts pass through a frozen body generator and return through the same body's reading |
| **NTM / DNC** | slots, content addressing, write heads | learned write strength (η̄, ω, keep code, μ) | no slots; the write is an optimisation step; the act head never writes the memory directly |
| **TTT, Titans, Miras** | weights updated by a gradient step on an inner loss | the field this starts from | model-exact block steps in variable-projection order; a per-step a priori certificate of decrease (sign of the interval's midpoint, interval curvature, bilinear); an exact ratio log; under `span` an exact damped solve with a damping relative to the frame's largest weight; split by person |
| **Levenberg–Marquardt** | a damped Gauss–Newton step | the (p, 2) step under `span` | one step per lived frame inside a recurrent learner; damping learned through later forecasts and measured against the frame's weight scale |
| **Behavioural cloning; world models** | a policy imitating a seat | the head imitates her seat | no value, return or imagination; the act re-enters her memory typed, beside a resting-network twin |
| **EP2 (parent)** | the same lines | (1·ta″), (2s), (3·ta″) | the scale on the span damping (+13 tokens); the sign edge closed; the run frozen at `line`; cell-wise Rule A; G5 per arm; the v10.2 method map |

**What it can learn that the others here cannot (stated, not shown):**
- a manner of acting with this partner, learned within a conversation as new features of the moment;
- under `span`, a fit of each lived stretch across all its writers at once, whose trust in this frame is learned and does not depend on the frame's overall weight scale;
- beside every act, an exact account of how much of it the memory read put there.

**Originality, briefly.** The certificate's closed sign rule and the weight-scaled learned damping are small additions. As far as I can place them, they are new in the TTT line. APA and LM are old (cited).

---

## 14. Configuration: operator rows, switches, guards (none decided; no default; none chosen or labelled as chosen)

### 14.1 Rows this setting implements (drawn per stream where the harness draws them; settable live)

| Row | Levels (as recorded) | Code path here |
|---|---|---|
| **The singular evening: `innovation_bound`** | off; learned; dilute at 8, 4, 2; `discount` labelled | ς per person in (1·ta″) under both arms. At "off" B-trust and B-box bites are printed on F^p per person and **per arm** (Wilson). If none passes after the raise path, "bounded on hidden features at ε^p_a = …" or "bounded in state at τ^p = …" appears beside "off" as a placement, not a level. **Label: "μ is learned per person and damps every moment alike; it is not a level. Under `span` it is measured against the frame's largest ς: at 'off' and wherever ς ≤ 1 this changes nothing; above 1 the frame's ς set how its writers weigh against each other, not how far the frame moves against its prior (as under `line`)."** Results never pooled over `w2_step` |
| `keep_singular`, keep criterion | as v10 | keep (n) per person, one frame late; `common` under the strong forms reads her surprise plus his step through her body map. Label: "his part measures his movement as her body reads it, not his departure from expectation"; `hers` labelled broader, never live; never pooled (G4) |
| **Permanence floor** | none; 1 per week; 1 per day; 1 per hour | r_min in (2s) / (2s·span) on the real Δt; EN6's ceilings with the heuristic labelled |
| **The prior pull on means** (joint (pull, floor) row) | as the harness draws its cells | off ↦ λ ≡ 0. At (off, none) the memory forgets only by overwriting (**under `span`, overwriting within the writers' span, further per step than under `line`**). (Off, > 0) raises, labelled: "in `ttt` the floor's only destination is W₀, which is the pull's, so the cell is not separable here" |
| **Erasing or overlaying** | erase; overlay | in place only; overlay not representable (labelled) |
| `cause_birth`; `write_depth`; `drain_depth` | as recorded | not representable, labelled |
| **K4 and its readings; K4b** | D172; (i); (ii-a); (ii-b); (iii)-kept; (iii)-excluded; `k4_write` at (0.4, 0.2, 0.4); word clause at factor 1 | m carries `k4_write`; her network never reads his channels; c• = Σ(v• ⊙ k4mask); his covered groups zeroed before R. **`w2_step`'s Rule A is checked per strict reading (§8.2); a flip leaves both arms reported, `line` downstream** |
| **`own.time`** | `absence_clock` raw / warped / stopped; `.sensed`; `gap_replay`; absence flow {moves; only fades} | Δt in (2); stopped ↦ no decay; only fades by construction, "moves" not representable; "with the pull on, her act moves toward its twin over an absence at the rates the last pre-gap context set; with the pull off it is held" |
| **`mourn.drains`** | `partner_drain` none / rate / full; `partner_maps` one / per partner; `drain_scope` {both networks; his network only} | live only: a drain moves the scoped networks toward W₀, whatever the pull. Labels: "the act equals its twin when her network holds nothing of this life; her context and ring still carry its last seconds"; "on this host a drain of his network only does not reach her acts". Not drawn; no default |
| **ϑ_N** | realised; need-free; mix | **no site on this host**: "ϑ_N: no site on this host; its setting has no effect" (a warning, not a raise). `lived_share` is engineering |
| **`seek.forecast`** | off; on | no place; D and the rolled-out twin on validation only, read by nothing; every route guarded (§14.3) |

### 14.2 Switches with no place here
`hostile.binds`, `bond.any`, `detach`, `letgo.operator` (and `letgo.floor`), L25, L27, `protest.valued`, **`ache.ages` — no place (no deficit)**, `omission.stings`, `attn.feeds`, `disclose.valued`, K9/Q36, `send_snippets`, the habit exponents (mapped onto neither υ, μ, the scale, `w2_step`, the gate rules nor any typing flag), guests' templates, and every row the harness marks no place, v13 B.10's further no-place rows included. `rows.no_place` checks that none has a config entry, slot, flag or code path.
- **`ache.ages` has no placement fact beside it.** The rates, μ and the scale read no deficit and no deficit's history (CCEP3 minor 1). EP2's "sit near" sentence is withdrawn.
- Placement sentences (wire nothing): a predicted movement that does not come is an ordinary innovation of the lived bin, so "no place" for `omission.stings` means "not separable", not "not written". Under the strong forms, his expected change that does not come cannot make a moment singular through `common`. The drain toward W₀ sits at `mourn.drains`, which has a site here.
- **μ, the scale and `w2_step` are not places for any switch.**

### 14.3 Routes to the forecast handle, every one guarded
EP2 §14.3 holds: T1–T10 (T8 covers the three certificate forms, the posterior variance and now `ttt.span_scale_slack`; `guard.ttt_ratio_log_private`); D19 (R at his recorded frames t − 0.1 and t only; `guard.keep_his_recorded`); D19-e; E1–E14; E15-ta, labelled "with T3, closes 'his response to a candidate act of hers' on this host; both write and read are guarded"; E16. The rolled-out twin is an evaluation, not a route. **The scale adds no route:** it reads ς under sg and no function maps a candidate act to it. Every guard carries the label "encodes no act path; broader than off; not the record's direct-effect form" (except E1).

### 14.4 G1–G5 and H1–H3, with G5 per arm
- **G1:** ω reads the birth context and bin, and its keep code reads a flag of the moment's own closing statistic (one frame late). η̄ and λ read c°_{t−1}. μ reads nothing. The scale reads only ς at this frame. The act reads r̆_{t−1}.
- **G2:** no content-selecting gate; ω's neutral value is 1.
- **G3, G4:** one keep code per person; results never pooled over `p3_form`, criterion, υ draw or **`w2_step`**.
- **G5 per arm** (at "off", ς ≡ 1, so the scale is inert under both arms):

| | `line` (the first run) | `span` |
|---|---|---|
| Does a learned quantity couple a moment's size to its persistence? | no: ω reads birth context and the flag; λ reads c°_{t−1}; neither reads the moment's residual | no: the same, and μ damps every writer alike; the scale is 1 at "off" |
| How far one frame's (p, 2) write can go | along one direction (the gradient of all live writers); function-space change on the writers ≤ η̄‖r′‖ | the damped joint fit; function-space change ≤ η̄‖r′‖; **per channel ‖ΔW₂,c‖ ≤ η̄‖√D_c e′_c‖/√μ^p** (one moment can be fitted far more completely than under `line`) |
| (p, 1) write | trust region ε^p_a on the actual move; certificate (§2.1) | the same code |
| What bounds a moment at "off" beyond that | the box τ^p; B-trust and B-box bites measured on F^p (Wilson) | the same; **B-box re-measured per span cell**, predicted to bind more |
| Printed sentence | "G5 at off: one moment's (p, 2) write moves along one gradient direction of the frame's writers" | "**G5 at off: one moment's (p, 2) write is at most η̄‖√D e′‖/√μ per channel; it can overwrite the output layer within the writers' span more completely than under `line`**" |

- **H1:** rate and step heads see c°_{t−1}, logged at every level. **H2, H3:** as S; hold not representable.

### 14.5 Nothing decided by code or default
- The gate rules change numerics constants per person and nothing else, on named tests and logs, never by loss, on the training population only.
- `w2_step` is an engineering arm, frozen at `line` for the first home run. Later it is decided only by §8.2's cell rule with the K4 flip check, with ties to `line`; it is not an operator row.
- The scale is numerics with a stated invariance, not a level.
- `keep_stat = hers_reading` is the faithful form under the record's scope, not a choice among operator levels.
- `lived_share` = 1 live means "her memory stores what she did", not a setting of ϑ_N.

---

## 15. Ingredients (cited to the X-files), and what was left out

**Used:**
- X3 B1 (write by innovation); X3 A3 (matrix fast-weight state, the delta rule as its corner); X2 I15 (a step of descent on a learned energy, one per frame);
- X2 I5 and X3 D4 (population slow weights plus a per-pair fast state); X2 I4 and X3 B5 (learned timescales per hidden unit); X3 B7 (a gap is one step, exact in Δt);
- X3 B10 (gain normalised by each block's Gauss–Newton curvature, and under `span` by its damped solve, now with damping relative to the frame's weight scale); X3 B11 (bounded-influence weight ς);
- X3 D1 and X2 I32 (the multi-horizon likelihood of both people); X1 S8 (values filled in by what followed);
- X3 A9 (reading him through her own generator); X3 B3 (own acts as known inputs); X2 I24 and X1 K1 (the resting-network twin); X2 I11 (efference cancellation inside adaptation); X3 B4 (self/other attribution by prediction error); X3 C5 (output factorised through a body);
- v10's shared machinery (W3′, the flag ring with D19 in EN2's form, `singular.py`, R, R†).
- From primaries, as in EP2: APA (Ozeki and Umeda 1984), LM, Taylor's remainder with an interval bound.

**Left out, and why:**
- **scaling by the realised largest weight max ω m ς:** it would give ω a gradient through a numerics device (§2.3);
- **clamping weights at 1 inside the solve:** it changes the relative weights a level sets, which the scale preserves;
- a carried covariance on W₂ (outside the state budget); feeding the posterior variance into the read (a new reader, ≈ +30 tokens; still offered, §18);
- a span step on W₁; a per-step backtrack (a fourth equation and a G5 coupling); momentum; several inner steps per frame;
- body variables; any value, return or homeostatic cost over acts (Principle 6); her live ε as an instrument here (J-ct-a, EQ4);
- the store in booked runs; acts at `complete`; `target = td`;
- any mapping of a no-place switch onto a row.

---

## 16. Ablation predictions and decision rules (written before any run; not evidence)

### 16.1 Predictions
1. **Certificate:** this form certifies nearly all steps at ε_a ≤ 2 and few at ≥ 4. The exact-zero fix moves the certified share by less than the share of exact-zero pre-activations. P(ρ̃ > 1) < 1 % on all steps and on F^p under either arm.
2. **Scale:** at "off" `ttt.span_mu_scale_inert` holds bit for bit. At `learned`, `ttt.span_cond` stays far below 26,881. `ttt.span_scale_slack` has median near 1, because ω m ≈ 1 on the writers that carry high ς.
3. **`span` against `line`** (equal state, each at its own lr): better likelihood for both targets at 1–15 s, later in a life, where several writers of one bin disagree along different directions; equal at a life's start and with one live writer. B-box binds more under `span`. **Cell by cell:** the gain, if any, is largest at "off" and at (pull on, floor none). At (pull off, floor none) `span` may lose on long lives, from overwriting. If it loses in any powered cell, `line` stays, and the report says "the writer-span step did not pay in every cell on Seamless".
4. **Span lr cell:** the span arm's best gate lr is the lower one (3·10⁻⁴) more often than the line arm's, because the closed-form solve makes larger effective moves.
5. **Posterior variance:** under-covers at short horizons; coverage improves with life length if errors are mostly in W₂'s span.
6. **Memory-ablated head (act ≡ twin) against J-ta″:** her self-likelihood is better with the memory where her manner with this partner differs from the population's, and the gap grows with life length.
7. **Rolled-out twin against the one-step twin:** a − a^{tw,roll} exceeds a − a^tw, mostly through the context.
8. **Reflex forms (no r̆):** her self-likelihood falls most beyond the 0.8-s ring.

### 16.2 Rules
- `w2_step`: **§8.2** (cell by cell, the K4 flip check, ties to `line`); frozen at `line` for the first home run.
- `f`, `inner`: Rule A at full scale; the simpler arm keeps ties (`linear`, `fixed`).
- `own_src`, `ring_src`: Rule A arms on free-running self-likelihood (stage B, full set).
- `ttt_split`, `p3_form`, `rows_other`, `dec_code`, `keep_stat`, `keep_lag`: never by loss or Rule A (fidelity and contract).
- `step_order` (fixed), ε^p_a, τ^p, μ_min, the cond threshold, the lr per arm, `log_ratio`, `twin_live`, `twin_train`: only on their named tests and §2.5's rules.
- `lived_share`, `twin_draw`, `keep_ref`, the rolled-out twin, the posterior variance, `ttt.span_scale_slack`: diagnostics, never adopted.

---

## 17. What could reach Claude
Nothing from this file. No weight, rate, step, damping, scale, solve, variance, ratio, certificate, key, keep flag, act, twin, lived share, reading, per-cell table or label is written into a prompt, and the forecast handle has no public door. Her act changes only the frames she shows and what her memory stores of what she did. No fixed text for Claude is proposed.

---

## 18. Open items

- **For CCEQ1:**
  - the counts: 644 / 723 (`line`), 726 / 805 (`span`), memory 385 / 467;
  - whether the displayed scale is the right R-N1 reading;
  - the midpoint-sign rule (§2.1) and `ttt.cert_order` under it;
  - the restated condition bound and the invariance claim (§2.3);
  - whether ‖ς‖_∞ (not the realised max weight) meets the brief's "largest weight".
- **For CCEQ2:**
  - the per-block κ quotes and time shares of §10.2 (to be replaced by `perf.card_timing`);
  - the span lr cells' price (+0.6);
  - the cond threshold 10⁴ for fp32;
  - whether §12's interface items are what v10.2 actually exposes.
- **For CCEQ3:**
  - §8.2's cell rule and its labels ("unchecked at this cell", "reading-dependent upstream") as a faithful repair of the tilt;
  - the μ and scale label beside the singular-evening row;
  - `ache.ages` as "no place (no deficit)" with no placement fact;
  - G5 per arm as worded.
- **For EQ1 (v10.2):** §12 in full, chiefly `mread_rest`, per-block TF32 flags, per-arm lr cells, `ruleA.cellwise[w2_step]`, and `wr.sing`.
- **For EQ4:** J-ct-a's lines, notation and source (§11).
- **Left open, labelled:**
  - the posterior variance as a read (offered, not written);
  - a carried covariance (not representable within the state budget);
  - acts at `complete`; hold, `keep.decay` exempt, `keep_vs_floor`, overlay, `cause_birth`, `gap_replay`, and "moves" on the absence flow;
  - how her manner with a partner should move over real hours (not identifiable from Seamless's synthetic gaps);
  - whether `span` is ever adopted (only the full set can say, cell by cell).

No experiments, training or simulations were run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
