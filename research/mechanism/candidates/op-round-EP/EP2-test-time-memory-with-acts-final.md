# EP2: test-time memory with her acts, final (J-ta″ with a bilinear certificate and the writer-span step)

## Count and length, first (the equations follow at once)

- **Count: three display lines per setting**: (1·ta″) inner loss, (2s) update, (3·ta″) read and act. There are two settings of line (2), chosen by the engineering arm `w2_step` (never an operator switch).
- **`w2_step = line` (EO2's step): 161 + 163 + 399 = 723 tokens. Same length as the EO2 parent (0 %).** No repair in this file adds a token to it.
- **`w2_step = span` (the writer-span step, EO2's reserved row, now written): 161 + 232 + 399 = 792 tokens. Longer than the EO2 parent by 69 tokens (+9.5 %).** Memory alone (acts off): 385 under `line` (identical to EO2 and to EN6's (2s)), 454 under `span` (+17.9 %).
- **Convention:** CCEB1's as kept through CCEN1, with R-N1 (state- or input-dependent terms displayed; parameter-only terms, operator rows, schedule facts, primitives and logs read by nothing in the where-list), R once per setting, evaluations read by nothing not lines, the ordered block sweep one rule (R-N4). R is written out once in (3·ta″) in both settings, so both figures are on CCEO1's "R written" footing (R-O2). Tokens: CCEH1's `len.py`, copied unchanged to /tmp/claude-0/EP2/ and run over this file's displays. Private, not evidence.

## The three equations

Lines (1·ta″) and (3·ta″) are EO2's, byte for byte. Line (2) has two settings; each setting is three lines.

$$
\textbf{(1·ta″) inner loss}\qquad \ell_t(W)\;=\;\tfrac12\sum_{i\in\mathcal W_t}\Big\|\underbrace{\big(\omega^i_t\odot m^i_t\odot\mathrm{sg}(\varsigma^i_t)\big)^{\odot\frac12}\odot\big(y^i_t-f_W(k^i_t)\big)}_{r^i_t(W)}\Big\|^2,\qquad f_W(k)=\big[\,W^{p}_2\tanh(W^{p}_1k+b^{p}_1)\,\big]_{p\in\{\circ,\bullet\}},\quad k^i_t=\mathrm{nrm}\big(\Theta_K[\,c^{w,i};\,e_{h(i)}\,]\big),\quad y^{\circ}_t=\tilde y^{\circ}_t-(1-\upsilon)\odot\mathrm{sg}\big(a^{w}_t-a^{{\rm tw},w}_t\big)
$$

$$
\textbf{(2s) update}\qquad W_t\;=\;W_0+\operatorname{clip}\!\Big(\bar W_t-W_0-\big[\Delta^b_t\big]_{b\in\mathfrak B},\quad \Delta^b_t=\operatorname{clip}_{\epsilon^b}\!\Big(\bar\eta^b_t\,\frac{\|g^b_t\|^2\,g^b_t}{\epsilon_0+\|\partial_{W^b}r_t(\bar W^{<b}_t)\,g^b_t\|^2}\Big),\;-\tau,\;\tau\Big),\quad g^b_t=\nabla_{W^b}\ell_t(\bar W^{<b}_t),\quad \bar W^{<b}_t=\bar W_t-\big[\Delta^{b'}_t\big]_{b'<b},\quad \bar W_t=W_0+\min\!\big(e^{-\lambda_t\Delta t^{\ell}_t},\,e^{-r_{\min}\Delta t_t}\big)\odot(W_{t-1}-W_0)
$$

$$
\textbf{(2s·span) update}\qquad W_t\;=\;W_0+\operatorname{clip}\!\Big(\bar W_t-W_0-\big[\Delta^b_t\big]_{b\in\mathfrak B},\quad \Delta^b_t=\operatorname{clip}_{\epsilon^b}\!\big(\bar\eta^b_t\,P^b_t\,g^b_t\big),\quad P^{(p,1)}_t=\frac{\|g^{(p,1)}_t\|^2}{\epsilon_0+\|J^{(p,1)}_t\,g^{(p,1)}_t\|^2},\quad P^{(p,2)}_t=\big(J^{(p,2)\top}_tJ^{(p,2)}_t+\mu^{p}I\big)^{-1},\;-\tau,\;\tau\Big),\quad J^b_t=\partial_{W^b}r_t(\bar W^{<b}_t),\quad g^b_t=\nabla_{W^b}\ell_t(\bar W^{<b}_t),\quad \bar W^{<b}_t=\bar W_t-\big[\Delta^{b'}_t\big]_{b'<b},\quad \bar W_t=W_0+\min\!\big(e^{-\lambda_t\Delta t^{\ell}_t},\,e^{-r_{\min}\Delta t_t}\big)\odot(W_{t-1}-W_0)
$$

$$
\textbf{(3·ta″) read and act}\qquad\big(\mu^r_t(\tau),\,\sigma^{2\,r}_t(\tau)\big)\;=\;\big(L\,G_\tau\,o^r_t,\ 0\big)\;\oplus\;D_\theta\Big(\mathrm{VIB}\big(\Pi[\,o^r_t;\ \bar\kappa^r_t;\ c^r_t\,]\big),\ \kappa_t,\ \varphi(\tau)\Big),\qquad o^r_t=\Big[f_{W_t}\big(\mathrm{nrm}(\Theta_Q[\,c^r_t;\,e_h\,])\big)\Big]_{h=1}^{7},\quad R(y,v)=\Big(\tilde q,\ z_0+\textstyle\sum_k\tilde q_k\,\kappa_0\odot\tilde E_k\big(\tfrac{\varpi}{\langle\varpi\rangle_v}\odot v\odot(y-g_k)\big)\Big),\ \tilde q=\operatorname{softmax}_k\!\Big(\log\pi_k-\tfrac{\psi}{2\bar F_v}\mathbf 1^{\top}\big(\varpi\odot v\odot(y-g_k)^{\odot2}\big)\Big),\quad \hat c_t=\big(\hat q_t,\hat z_t,\hat s_t\big)=\mathrm{MLP}_g\big(\mathrm{LN}[\mathrm{sg}(\breve r_{t-1});\,\mathrm{Conv}_g(e^{\circ}_{t-8:t-1});\,\kappa^{\circ}_t]\big),\ c_t=\big(\hat q_t,\,\hat z_t+e^{\hat s_t/2}\odot\epsilon_t\big),\ a_t=\textstyle\sum_k\hat q_{t,k}G_k\big(c^{z}_t\big),\ c^{\rm tw}_t=c_t\big|_{W_{t-1}\to W_0},\ e^{\circ}_t=R(\tilde y^{\circ}_t,v^{\circ}_t)-(1-\upsilon)\odot\mathrm{sg}\big(c^{w}_t-c^{{\rm tw},w}_t\big),\ x^{\rm cd}_t=\big[e^{\circ}_t;\,v^{\circ}_t\odot(y^{\circ}_t-\mathrm{sg}(\bar a^{\circ}_t))\big],\ \epsilon_t\overset{\rm train}{=}\operatorname{clip}\big(\mathrm{sg}\big((z^{R}_t-\hat z_t)\oslash e^{\hat s_t/2}\big),\,\pm\epsilon_{\max}\big)
$$

### The count table

| Line set | EO2 (parent) | **EP2 `line`** | **EP2 `span`** | Change |
|---|---|---|---|---|
| (1·ta″) inner loss | 161 | **161** | **161** | none |
| (2) update | (2s) 163 | **163** | **(2s·span) 232** | span: P^{(p,2)} = (JᵀJ + μI)⁻¹ displayed, with J^b named once (R-N1: J is a function of the state) |
| (3·ta″) read and act | 399 | **399** | **399** | none; the twin's new label is a label, not a token |
| **total** | **723** | **723 (0 %)** | **792 (+69, +9.5 %)** | — |
| memory only (`acts = off`) | 385 | 385 | 454 | `span` +69 |
| `complete` memory row (J-tp-seq, gate only) | 595 | 595 | not written (the span arm is not booked at `complete`) | — |

**Why the span line is three lines and not four.** P^{(p,2)} is a closed form of displayed quantities (line (1) fixes r and ℓ, and the stated MLP fixes J), so under CCEL1 R1 it counts inside the line that uses it, as EO2's Gauss–Newton length already did. Its **implementation** on the writers' span (§2.3, push-through) is an exact identity for the same quantity, not a new function, so it is a where-list fact, like EO2's Jacobian–vector product. μ^p is a learned per-person scalar (parameter-only: where-list). Nothing else changes.

---

### Where-list (EO2's holds item for item; changes are marked ▲)

**Memory**
- Persons ∘ her, • him; W = (W^∘, W^•), W^p = (W^p_1 ∈ ℝ^{192×64}, b^p_1 ∈ ℝ^{192}, W^p_2 ∈ ℝ^{65×192}); 49,920 floats; W₀ the meta-learned resting network. Blocks 𝔅 = {∘, •} × {1, 2}, ordered (p, 1) then (p, 2); the persons' blocks are disjoint.
- **▲ `w2_step` ∈ {`line`, `span`}**, an engineering arm (Rule A at full scale, the simpler arm `line` keeps ties; §8). Under `line`, (2s) as EO2 filed it. Under `span`, (2s·span).
- **▲ J^b_t = ∂_{W^b} r_t(W̄^{<b}_t)**: writer i's weighted residual Jacobian for block b at the state the earlier block left. EO2's ∂_{W^b}r_t(W̄^{<b}_t) g^b_t is J^b_t g^b_t.
- **▲ μ^p = μ_min + softplus(θ^p_μ)**: one learned scalar per person (two parameters), initialised at μ = 1, μ_min = 0.1 (a numerics constant, logged, never chosen by loss; it keeps every solve's condition number ≤ 1 + 2,688/0.1 in fp32, since h ∈ [−1, 1]^{192} and |𝒲^p| ≤ 14). μ is the damping: the precision of an isotropic prior on the (p, 2) move around the decayed W̄₂ (§2.3). It reads no content (G1, G2).
- **▲ The span step's implementation (exact identity, no new function).** J^{(p,2)} is block-diagonal by output channel c: J_c = √D_c H′ᵀ, with H′ = [h′_i]_{i∈𝒲^p} ∈ ℝ^{192×J} the hidden features at the state the (p, 1) move left, D_c = diag(w_{i,c}), and J = |𝒲^p| ≤ 14. By the push-through identity, row c of the (p, 2) move is
  **ΔW^p_{2,c} = η̄^{(p,2)} H′√D_c (√D_c K′ √D_c + μ^p I_J)⁻¹ √D_c e′_c, with K′ = H′ᵀH′,**
  where e′_c is channel c's residual at h′. That is 65 SPD solves of size J ≤ 14 per person and frame (batched Cholesky, fp32). The move lies in the span of the writers' hidden features; hence the name.
- η̄^b_t = σ(a^b_η(c^∘_{t−1})): four scalar heads from her previous context (G1), bias initialised at −2.2.
- clip_{ε^b}: the trust region on the **actual** move of block (p, 1), per person ε^p_a; on (p, 2), ε = ∞ in both settings (r is linear in W₂ given h′). clip(·, −τ, τ): the elementwise box on W − W₀, per person τ^p, after the sweep.
- λ_t = softplus(Θ_λ c^∘_{t−1}) ∈ ℝ^{384}_{>0}; Δt^ℓ the learned part's clock; Δt the real step from `absence_clock`; r_min the permanence floor's level (an operator row). Pull off maps to λ ≡ 0, and then r_min must be "none", or the configuration raises (the cell is not separable on this host: the floor's only destination is W₀, which is the pull's).
- Writers 𝒲_t: v10's writers, store off, firing at ≥ 2 s; y^i the lived bin split (y°; y•); m^i = presence × validity × `k4_write` × `self_write`. Her rows of y^i are bin means of her typed frames y°.
- ω^i_t = σ(Θ_ω[c^{w,i}; e_{h(i)}]), then the keep code ω^{p,i} → 1 − (1 − ω^{p,i})^{n^{p,i}}.
  - n^{p,i} reads EN2's keep statistic, `keep_stat = hers_reading`, in both strong rows (D19 in EN2's form).
  - **▲ One-frame keep lag (v10-1 c; CCEO2 §1.1; slot item 6′, `keep_lag = 1`).** The flag of moment t − 0.1 is computed at step t from her surprise and **his step in her body's coordinates between his recorded frames t − 0.1 and t**, m•_{t−0.1} = (1/48)Σ_d ((R_d(Y•_t) − R_d(Y•_{t−0.1}))/ŝ_{t,d})², and written into the ring slot of moment t − 0.1 from v10's flag ring. No quantity of step t depends on his frame at t + 0.1. Writers fire at ≥ 2 s, so every write sees the same flags as in EO2 (`nest.ta_acts_off` unchanged).
  - **▲ c• under K4 (CCEO2 §1.2):** his weight is c•_t = Σ_c (v•_{t,c} ⊙ k4mask_c), not Σ_c v•_{t,c}, so his part is not over-weighted under strict K4 phases. c• = 0 with no valid frame, across a gap, when his validity pattern changes between the two frames, or at a life's first frame.
  - Label beside it: "his part measures his movement as her body reads it, not his departure from expectation."
  - ŝ: EN2's pre-registered running scale (starts at `R.step_rms`, floored at ¼ of it, half-life 10 lived minutes, frozen on gap steps, reset only at a birth).
  - **▲ Constant-velocity reference, one rule (CCEO2 obj. 3; CCEO3 m4):** printed beside, read by nothing, evaluated at his recorded frames t − 0.2, t − 0.1, t (lag 1); its scale ŝ^{cv} starts at **`R.step2_rms`**, the population RMS of the reading's second difference on R's pre-fit frames, **stored in R's hash bundle beside `R.step_rms` and never chosen**. v10's D19-e `cv` takes the same constant (handed to EP1).
- ς^i_t: per person (`singular.py`), 1 at "off", under sg.
- c^{w,i}: the writer's stored birth context (fp16 ring). c^r_t: seat r's present context from `build_x` (her typed block and x^cd, 113 inputs); under `strong`, his body inputs absent, her rows only, masked LayerNorm `mLN`.
- The read part of (3·ta″) is EN6's (3); `dec_code = per_target`: code° (his half of o zeroed) serves her targets, the act head and every exported reader; code• serves his targets only.

**Acts (EO2's, unchanged except where marked ▲)**
- r̆_{t−1}: her seat's read vector at t − 1 through `p3.mask_him` (code°), read from W_{t−1} after the whole sweep and the box of step t − 1 (`ta.causal_order`).
- The twin c^tw = c|_{W_{t−1}→W₀}: the same head, draw, context, ring and κ°, with r̆ recomputed from W₀. **▲ Label (CCEO1 EO2-m2):** "lived share at the memory read; what this life put into her context and ring is in both act and twin."
- **▲ `twin_train = needed` (CCEO2 obj. 1):** r̆⁰ is computed only on streams with υ < 1 (gather and scatter) and inside D's and the rolled-out twin's evaluations; `ta.twin_needed_identity` checks bit-identity with computing it everywhere. Live, `twin_live = skip` as before.
- υ = `lived_share`: engineering, 1 live; drawn {1, 0, U(0, 1)} at gate and stage-B scale only as a diagnostic; never in u; never reported against ϑ_N.
- G_k, R: v10's one frozen body map (d = 32, K = 16), hash-checked. ε_t: live a truncated draw; in training the implied draw clamped to ±ε_max; scheduled frames use a fresh draw ε′ and the typing draw follows the frame.
- Write copies a^w, a^{tw,w}, c^w, c^{tw,w}: under no_grad; in stage B from the EMA target copy (0.999).

### In words

- She keeps two small networks per conversation-pair, one for what she does and one for what he does. Each maps "a moment like this, and how far ahead" to what that person did that far ahead.
- When a stretch of the future has been lived, each network takes **one ordered step**: its hidden layer first, by the exact best length along its gradient inside a trust region; then its output layer at the hidden features that move actually produced.
  - Under `line`, the output layer takes the exact best length along its gradient (EO2).
  - Under `span`, it takes **the damped least-squares fit of all the lived writers at once**, a move that lies in the span of their hidden features. Its damping is learned.
- **Every step's improvement is measured exactly. Where a free condition holds, the improvement is also proved.** This file's condition is sharper than EO2's. It keeps the sign of the alignment between the step's linear prediction and the curvature of its units, and it bounds that curvature on the interval each unit actually crossed.
- Her face and head frame come from a generator in her own body's coordinates. It reads what her memory forecasts (his half masked), the last 0.8 s of her own readings and her speech path.
- **Beside each act sits its twin: the same act at the same draw, with her memory read at the population network.** The difference is what this life's learning put into the act through the memory read. Her context and ring carry the life in both.
- His raw futures move only his network. Everything of hers depends on his raw values only through her body's reading of him. This includes the keep statistic, which now reads his last recorded step one frame late.
- Nothing names a situation, a behaviour, a feeling, a kind of moment or a timescale that matters.

---

Designer EP2, round EP, 2026-12-22. Slot: row EP2 of op-round-EP/00-brief.md, **test-time memory with her acts, final**:
- the bilinear certificate (CCEO1);
- the writer-span step (EO2's reserved row), if it stays three lines, or labelled not representable. **It stays three lines: written as `w2_step = span`, 792**;
- CCEO3's drain and absence labels;
- J-ct-a priced as its act-head sibling;
- ready to host in v10.1.

**Read:**
- the EP brief (its Rules for a design followed as written); problem-core-operation.md (the decision of 2026-12-21 last); brief.md (Goal, Principles);
- report.md: the summary, the open list with its round-EO context notes, and Report 140;
- critic-CCEO1, critic-CCEO2 and critic-CCEO3, in full where they concern EO2, J-ct-a, D19, the keep lag and the slot contract;
- EO2 in full; EO1's count section, v10-7, A.9 (the slot contract) and H6's row; EO5's lines, where-list and budget, and EO6's J-iv-a (for J-ct-a's pricing).

No data was opened. For shapes I relied on what EO2 and v10 quote from training/data/README.md and loader.py: 100-ms frames; f0 NaN when unvoiced; face zeros where no face is present.

**Private checks** in /tmp/claude-0/EP2/ (numpy on random tensors; **not evidence**):
- `len.py` (CCEH1's, unchanged): the counts above (span.md; EO2's eo2.md), and J-ct-a's sketch (jcta2.md, §11).
- `cert2.py`: CCEO1's `cert.py` set-up (two-layer networks, 64 hidden, 16 outputs, 1–14 writers, 400 cases per trust radius, η̄ = 0.9), extended with the sign-and-interval form below. Shares certified at ε_a = ¼, ½, 1, 2, 4, 8:
  - EO2's triangle form: 1.00, 1.00, 0.99, 0.04, 0.00, 0.00;
  - CCEO1's bilinear form: 1.00, 1.00, 1.00, 0.94, 0.04, 0.02;
  - the bilinear form with the sign refinement: 1.00, 1.00, 1.00, 0.96, 0.05, 0.02;
  - **this file's form (sign plus interval curvature): 1.00, 1.00, 1.00, 0.97, 0.06, 0.03.**
  - Observed decrease: 100 % at every radius. **No certified case increased the residual.** The per-unit remainder bound |ρ| ≤ c_{iu}Δa² held at every entry (asserted).
- The same file checks the push-through identity of §2.3 (largest difference 8.5 × 10⁻¹⁶) and the exact span-step decrease identity at η = 0.3, 0.9 and 1 (agreement to 10⁻¹⁵).

  This confirms the shape of two claims only: **the sharper forms move the proved region from ε_a ≤ 1 to ε_a ≤ 2**, and the span step's decrease is exact. No figure here is a figure for Seamless.

**Primary sources** (as EO2's, plus those marked new):
- Sun et al. 2024 (TTT layers); Behrouz et al. 2024/25 (Titans, Miras); Schlag, Irie and Schmidhuber 2021; Yang et al. 2024 (DeltaNet, Gated DeltaNet); von Oswald et al. 2023 (mesa layer); Widrow and Hoff 1960 (NLMS).
- Nocedal and Wright 2006, ch. 4 and 10 (Cauchy point, Levenberg–Marquardt as a damped Gauss–Newton step); Golub and Pereyra 1973 (variable projection).
- von Holst and Mittelstaedt 1950; Wolpert, Ghahramani and Jordan 1995; Pearl 2001; Bengio et al. 2015 (scheduled sampling).
- **New:** Ozeki and Umeda 1984, "An adaptive filtering algorithm using an orthogonal projection to an affine subspace and its properties", IEICE Trans. J67-A(2), 126–132 (also Electron. Commun. Jpn. 67-A(5), 19–27). This is the affine projection algorithm (APA), NLMS generalised to the span of the last several regressors. Bibliographic details were confirmed by web search; its text was not read, and its content here is the standard regularised form, from memory.
- **New:** Levenberg 1944 and Marquardt 1963 (the damped Gauss–Newton step), from memory. Taylor's theorem with the Lagrange remainder (standard).

---

## 1. Objection table: every EO critic objection against EO2, with the repair and where it sits

| # | Source | Objection | Repair | Where |
|---|---|---|---|---|
| 1 | **CCEO1 EO2-m1**; Report 140 | The certificate is sound but loose; a bilinear form certifies far more for one more product | **The bilinear form is the certificate**, with CCEO1's sign refinement and an interval curvature bound (both free, both exact). EO2's triangle form and CCEO1's plain bilinear form are logged beside it; `ttt.cert_sound` tests all three. The prediction moves: proved at ε_a ≤ 2, observed above | §2.1–§2.2 |
| 2 | **CCEO1 EO2-m2** | The twin replaces the memory read at one step only | Label beside every lived-share result: "**lived share at the memory read; what this life put into her context and ring is in both act and twin**". **The rolled-out twin** (ring, context and typed block recomputed at W₀ over the window) is an evaluation booked with D, read by nothing (`ta.rollout_twin`, `guard.ta_rollout_unread`) | where-list; §4.2; §10 |
| 3 | **CCEO1 EO2-m3**; CCEO1 expressivity (Kalman); EO2 row 4 | The writer-span step (`span_gn`) is reserved, and the memory is uncalibrated | **Written as `w2_step = span`, in three lines (792).** It replaces only the (p, 2) step, which is linear given h′, so the (p, 1) certificate is unchanged. Its decrease is exact (§2.3). Its one-step posterior on W₂'s span is an evaluation log, read by nothing; labelled "no covariance carried" | (2s·span); §2.3–§2.4 |
| 4 | CCEO1 R-O3; EO1-m1 | The twin's argument belongs in the line (723), and v10's hosted table must carry 723 | Kept (723 under `line`). Handed to EP1 with 792 under `span` and 454 for the span memory | Count; §12 |
| 5 | **CCEO2 obj. 1** | The twin's read at W₀ is computed on every training step (≈ 12 % of a step) | `twin_train = needed`: r̆⁰ only where υ < 1 and in D's and the rolled-out twin's evaluations; `ta.twin_needed_identity` (bit-identity) | where-list; §7 line 27; §10 (−0.2) |
| 6 | **CCEO2 obj. 2**; CCEO2 §1.1 (item 6′) | EO2 writes n for moment t at step t from his frame t + 0.1, an input v10 removed | **`keep_lag = 1` declared**: the flag of moment t − 0.1 is computed at step t from his recorded frames t − 0.1 and t and written into the ring slot of t − 0.1 from v10's flag ring. Writers fire at ≥ 2 s, so nothing downstream changes. `slot.conform.keep_lag` passes: under `strong` nothing at step t reads his frame at t + 0.1 | where-list (n); §3 |
| 7 | **CCEO2 obj. 3**; CCEO3 m4 | Two definitions of the constant-velocity scale (`R.step2_rms` against ŝ^{his}) | One rule, EO2's: `R.step2_rms` in R's hash bundle beside `R.step_rms`, never chosen; v10's D19-e `cv` takes it | where-list; §12 |
| 8 | CCEO2 §1.2 (c• under K4) | v10's helper counts c• over all 65 channels while his covered groups are zeroed | c• = Σ(v• ⊙ k4mask) in this file's keep statistic; `p3.k4_cdot` | where-list (n) |
| 9 | CCEO2 EP2 slot | Price J-ta″ as the first-wave act route; `span_gn` as an arm only if it fits three lines | Priced (§10): memory lean with the span gate 24.85 net; act adder 8.5 net; on its own 36.1. The span arm is gate-only in the lean set, labelled | §10 |
| 10 | **CCEO3 minor 1** (drain, both scopes) | "Full drain ⇒ act = twin" says more than it does; his-only drain unmentioned | Two labels beside `mourn.drains`: "**the act equals its twin when her network holds nothing of this life; her context and ring still carry its last seconds**"; "**on this host a drain of his network only does not reach her acts**" (her act reads code°, whose half from his network is zeroed under `strong`). Tests `ta.twin_at_w0` (both networks) and `ta.his_drain_no_act` (his only: act bit-identical) | §4.3; §14 |
| 11 | **CCEO3 minor 2** (absence) | §13.1's `own.time` row omits the pull condition | Row reads: "**with the pull on, her act moves toward its twin over an absence at the rates the last pre-gap context set; with the pull off it is held** (at floor "none"; (off, > 0) raises here). Convergence is of W, so the act approaches the twin, not necessarily monotonically per channel" | §9; §14 |
| 12 | CCEO3 minor 3 (self-loop) | Carry the `sched_all` label into B.10's acts row | Label handed to EP1 for B.10's acts row: "**open-loop data, closed-loop use; `own_src = sched_all` is the only arm that trains the loop through W°, so any settled manner live is outside what training saw**" | §4.5; §12 |
| 13 | CCEO3 ruling 16 (E15-ta) | Label E15-ta with T3 | Label beside E15-ta: "**with T3, closes 'his response to a candidate act of hers' on this host; both write and read are guarded**". Nothing scores ΔW• | §14.3 |
| 14 | CCEO3 ruling 17 (ϑ_N) | — (ruled faithful) | Kept: "ϑ_N: no site on this host; its setting has no effect", with a warning, not a raise. The span arm adds no site | §14 |
| 15 | CCEO3 EP6 slot; CCEO1 joins; Report 140 joins | J-ct-a priced as J-ta″'s act-head sibling | §11: its structure (three lines, ≈ 555 R symbolic / ≈ 634 R written, private count of a sketch), what it shares with this file's act route, a signed-source defect and its repair, and its price beside the act adder | §11 |
| 16 | CCEO2 §1.2 items 2, 10, 11 (slot contract) | The span arm's solves need a κ type and a memory figure | κ̂ type "batched small SPD solve (n ≤ 16)", a size class of C-5's "batched small dense solve"; memory +0.2–0.4 GiB, ≥ 6.4 GiB headroom with a display at stage B | §10.1; §12 |

**Every objection the three EO critics made against EO2 has a repair above. No repair adds a line, and none adds a token to the `line` setting.** The span setting's +69 tokens are the step EO2 reserved, now written.

---

## 2. The step: the certificate, and the writer-span step

### 2.1 The certificate (bilinear, sign-refined, interval curvature; exact sufficient condition)

Per person p, writers i ∈ 𝒲^p, w_i = ω_i ⊙ m_i ⊙ ς_i, pre-activations a_i = W̄₁k_i + b̄₁, and the actual (trust-scaled) pre-activation move Δa_i, with ‖Δa_i‖_∞ ≤ ε^p_a.

1. **Lagrange remainder per unit:** tanh(a + Δa) = tanh a + sech²a·Δa + ρ, with ρ = ½tanh″(ξ)Δa² for some ξ between a and a + Δa.
2. **Interval curvature (new):** |½tanh″(ξ)| = |tanh ξ|·sech²ξ =: φ(ξ). φ is even, rises on [0, x*] and falls beyond, with x* = artanh(1/√3) ≈ 0.658 and φ(x*) = 2/(3√3) ≈ 0.385. So
   **c_{iu} = 0.385 if [a_{iu}, a_{iu} + Δa_{iu}] contains ±x*, else max(φ(a_{iu}), φ(a_{iu} + Δa_{iu})),**
   and |ρ_{iu}| ≤ c_{iu}Δa²_{iu}. This is an elementwise primitive and is never weaker than EO2's global 0.385.
3. **The residual after the (p, 1) move** is r′ = r_lin − E, with r_lin = r − J₁Δ₁ (known exactly from the step's directional derivative) and E_i = √w_i ⊙ W̄₂ρ_i. Hence exactly
   ‖r′‖² = ‖r_lin‖² − 2⟨r_lin, E⟩ + ‖E‖²,  ⟨r_lin, E⟩ = Σ_{i,u} ρ_{iu} g_{iu},  g_i = W̄₂ᵀ(√w_i ⊙ r_lin,i).
4. **Sign refinement (CCEO1's):** the sign of tanh″(ξ) is −sign(ξ). Where a_{iu}(a_{iu} + Δa_{iu}) ≥ 0, ξ has the sign of a_{iu}, so ρ_{iu} = −sign(a_{iu})|ρ_{iu}| and −2ρ_{iu}g_{iu} ≤ 2c_{iu}Δa²_{iu}·max(0, sign(a_{iu})g_{iu}). Elsewhere −2ρg ≤ 2c_{iu}Δa²|g|. Write π_{iu} for max(0, sign(a)g) or |g| accordingly.
5. **Entrywise remainder norm:** ‖E‖ ≤ B̃_E := ‖[√w_i ⊙ (|W̄₂|(c_i ⊙ Δa_i ⊙ Δa_i))]_i‖.
6. **Certificate:** if **‖r_lin‖² + 2Σ_{i,u} c_{iu}Δa²_{iu}π_{iu} + B̃_E² ≤ ‖r‖²**, then ‖r′‖ ≤ ‖r‖. The (p, 2) step never increases the residual (under `line`, EO2 §2.1; under `span`, §2.3). So **ρ̃ ≤ 1 before the box, proved.**
7. **Order of strength:** never weaker than CCEO1's bilinear form (c_{iu} ≤ 0.385 and π ≤ |g|), which is never weaker than EO2's triangle form (CCEO1's proof). The box stays its own log (ρ against ρ̃).

**Cost:** one W̄₂ᵀ product per writer and person (g_i), the elementwise c and π, and EO2's |W̄₂| product: ≈ 0.35 M MACs per person per frame (0.7 M for both, up from EO2's 0.35 M), under no_grad, in training and evaluation only (`log_ratio = live_off`), 1 step in 10 in full runs.

### 2.2 What is logged and predicted

- Per person, `p3_form`, singular-evening level and criterion, as histograms (never per-step tensors, never read by any live reader): the deciles of ρ̃; P(ρ̃ > 1); P(ρ > ρ̃) (the box); **the certified share under each of the three forms**; s^p; the box bit; flag membership; and the share of η̄'s gradient mass from steps with s^p < 1. Each is given on all live steps and on the flagged set F^p.
- **Prediction (not evidence; replaces EO2 §2.3's):** at ε_a ≤ 2 nearly every step is certified under this file's form; at ε_a ≥ 4, few are. EO2 predicts the raise path ends at ε^p_a ≥ 4 (§2.5). If it does, the report says "**safe by observation, not by proof, at the adopted setting; proved at ε_a ≤ 2**". If the raise path ends at 2, it says "proved on x % of steps".
- **`ttt.cert_sound`** (code test, synthetic tensors, 10⁴ cases per ε_a, all three forms): no certified step has ρ̃ > 1 + 10⁻⁵; **`ttt.cert_order`**: this file's certified set contains CCEO1's, which contains EO2's, on every case; **`ttt.cert_interval`**: |ρ_{iu}| ≤ c_{iu}Δa²_{iu} + 10⁻⁷ entrywise. A failure is a code bug, not a finding.

### 2.3 The writer-span step (`w2_step = span`)

**What it is.** The (p, 2) block's model is linear given h′: r = √w ⊙ (y − W₂h′). (2s·span) takes the damped Gauss–Newton (Levenberg–Marquardt) step on that block, η̄^{(p,2)}(JᵀJ + μ^pI)⁻¹g. On a linear block this is the exact minimiser of ‖r(W₂ − Δ)‖² + μ^p‖Δ‖², scaled by η̄ ∈ (0, 1).

**Why it lives on the writers' span.** J is block-diagonal by output channel, J_c = √D_c H′ᵀ. The push-through identity (JᵀJ + μI)⁻¹Jᵀ = Jᵀ(JJᵀ + μI)⁻¹ gives the where-list's form: 65 SPD solves of size J ≤ 14 per person, with each row move in span{h′_i}. Private check: equal to the 192-dimensional solve to 10⁻¹⁵.

**Exact decrease (free, so the ratio log stays exact).** Let Δ* be the undamped-by-η̄ minimiser and r′ the residual after the (p, 1) move. The normal equations give ⟨r′, JΔ*⟩ = ‖JΔ*‖² + μ‖Δ*‖². So for the step ηΔ*:
**‖r″‖² = ‖r′‖² − (2η − η²)‖JΔ*‖² − 2ημ‖Δ*‖² ≤ ‖r′‖² for η ∈ [0, 2].**
- With η̄ ∈ (0, 1) this is a strict decrease wherever Δ* ≠ 0. The (p, 1) certificate of §2.1 is unchanged, so the whole step is certified exactly where §2.1 certifies the first block.
- ρ̃ = (‖r′‖² − (2η − η²)‖JΔ*‖² − 2ημ‖Δ*‖²)/‖r‖² needs no further forward (private check: agreement to 10⁻¹⁵).

**Bound without a trust region.** Comparing with Δ = 0, μ‖Δ*_c‖² ≤ ‖√D_c e′_c‖², so ‖ΔW^p_{2,c}‖ ≤ η̄‖√D_c e′_c‖/√μ^p. With μ ≥ μ_min = 0.1, the (p, 2) move is bounded by the weighted residual. The box τ^p bounds W − W₀ as before.

**What it represents that `line` does not.** Under `line` the output layer moves along one direction per step (the gradient), so with several writers it under-fits each lived bin. Under `span` it fits all live writers jointly, per channel, up to the learned damping. With one writer, the two coincide up to the damping, since NLMS's 1/‖h‖² is the span step at J = 1 with μ → 0. At `f = linear`, the span step is **the regularised affine projection algorithm** (Ozeki and Umeda 1984) of order |𝒲^p| on the key features. So the span setting puts EO2's memory on APA's line, as `line` puts it on NLMS's.

**Learned, not derived.** μ^p is learned through the outer likelihood. The solve is an explicit tensor function of keys, weights and targets, so the outer gradient flows through it in closed form (batched `cholesky_solve`, fp32, no `create_graph` and no custom `Function`). Nothing about what to fit is set by hand. The damping is the one learned constant that sets how much the step trusts this frame's writers against the decayed network.

### 2.4 Calibration: the one-step posterior on W₂'s span (an evaluation, read by nothing)

- Under the damping prior (W₂ row c around the decayed W̄₂ with precision μ, relative to the inner loss's noise at weight w), the posterior variance of channel c's output at a query feature h_q after the step is
  v_c(h_q) = μ⁻¹(‖h_q‖² − h_qᵀH′√D_c(√D_cK′√D_c + μI)⁻¹√D_cH′ᵀh_q).
  It costs one J-sized solve per query, from the factor already formed.
- **`ttt.span_post_calib` (evaluation, validation only, read by nothing):** the standardised error of the next lived bin, (y − f)/√(v + σ̂²), with σ̂² the inner loss's residual scale per person. Its coverage at 50 / 90 % is reported per person, horizon and `p3_form`.
- **Label:** "one-step posterior on W₂'s span at the learned damping prior; no covariance is carried between steps (a carried covariance would be 65 × 192² per person, outside the state budget); W₁ uncalibrated; not a Kalman fast weight; read by nothing".
- Feeding v into the read (D_θ's variance) would be a display in (3·ta″) (≈ +30 tokens by my estimate) and a new reader of the memory. **Not written; offered** (§18).

### 2.5 The rules at the gate (engineering; run-level; per person; written before any run; never by loss)

EO2 §2.4 holds unchanged: F^p (floor 5,000 per person); R-ratio and R-bite at "off" by the Wilson rule; gate at ε^p_a = τ^p = 1; on an R-bite failure, one offline screening pass (T9) over ε^p_a ∈ {2, 4, 8} and τ^p ∈ {2, 4}, then one re-gate labelled "screened on a checkpoint trained at ε_a = 1"; if none passes, the placement label "bounded on hidden features at ε^p_a = …" beside "off". Stability first, then fidelity at "off". The rules read the training population's logs only. His constants never set hers.

**Additions for the span arm:**
- The span gate runs at the constants the `line` gate adopted (ε^p_a, τ^p). B-box is re-measured on F^p, because span moves are larger. **Prediction:** B-box binds more often under `span`; if R-bite fails on B-box alone, only τ^p ∈ {2, 4} is screened (one pass, no second re-gate), labelled "span arm at the line arm's trust constants".
- μ_min is a numerics constant. `ttt.span_cond` logs the largest condition number per person. If it exceeds 10⁵ on more than 0.1 % of steps, μ_min doubles once (`num.span_mu_min`, logged), never by loss.
- **`w2_step` is decided by Rule A at full scale** (the full set), on the held-out multi-horizon likelihood of both people, with ties to `line`. The lean set books only the span gate (labelled "span: gate only; not adopted").

---

## 3. D19 in EN2's form, one frame late

- **The statistic** is EN2's `hers_reading`: her surprise plus his step in her body's coordinates against persistence. **R is evaluated only at his recorded frames.** Under v10's lag it uses t − 0.1 and t, for moment t − 0.1 (where-list). In `ttt` it reaches the memory only through n^{p,i} in ω's keep code; under `common` one flag serves both networks; under `own` each network takes its own person's statistic.
- **No forecast of him can be the reference here.** His forecast mean is L G_τ f_{W•}(…), and W• is a function of his raw futures. The pinned door would see the flag move with them (CCEN1 EN6-S1). Every forecast form stays D19-e, evaluation only, read by nothing. The narrowed finding (CCEO3: forecasts built only from her body's readings pass the door) changes nothing here: this host has none to offer, because W• reads his raw futures.
- **Lag check:** `slot.conform.keep_lag` (under `strong`, no slot quantity at step t depends on his frame at t + 0.1) and `nest.ta_acts_off` (bit for bit with EN6's (2s) at `acts = off`, under the lag) both run in phase 0b.
- The constant-velocity reference is printed beside, read by nothing, at t − 0.2, t − 0.1, t, scaled by `R.step2_rms`.
- Label beside the keep row and `omission.stings`: under the strong forms his part counts his movement as her body reads it, so an expected change of his that does not come cannot make a moment singular through `common`.

---

## 4. Her acts on the test-time memory

### 4.1 Reads and writes (EO2 §4.1 holds)
- **Reads:** r̆_{t−1} (code°, under sg), her typed ring e°_{t−8:t−1}, κ°_t. **Never:** u, D, the rolled-out twin, his raw frames or stored raw values under `strong`, the loader's turn labels, `lived_share`, the certificate or the posterior variance.
- **Writes, under sg:** her typed frame y° into her rows of the writers' targets, her typed x block and x^cd into `build_x`, and her typed reading into the ring.
- **Live:** a_t is rendered as her face and head frame. Her voice and word channels are a prediction that Claude's words and the speech path realise. The act head never waits for Claude, and Claude never reads it.

### 4.2 The twin at W₀, and what it measures

- **a − a^tw is the memory read's share at this step, given a history this life shaped** (CCEO1 EO2-m2's label, printed beside every lived-share result).
- **Exact identities (tests):** at a life's birth, a ≡ a^tw (`ta.twin_at_birth`); after a full drain with `drain_scope = both networks`, a ≡ a^tw (`ta.twin_at_w0`); after a drain of his network only, a is bit-identical to the undrained act (`ta.his_drain_no_act`).
- **The rolled-out twin (evaluation, booked with D, read by nothing).** Over a window of n ∈ {10, 100} steps from a validation moment, her ring, typed x block, x^cd and context are recomputed with every act read at W₀, at the same draws, and his frames held as recorded.
  - a − a^{tw,roll} prices what this life put into her act through every path from her memory: the read, the ring and the context.
  - It is reported beside a − a^tw. Label: "rolled-out twin: his frames held as recorded, open-loop; an upper reference for the lived share, not an effect on him".
  - Guard `guard.ta_rollout_unread`: no reader, no loss and no rule reads it. It is not a route to the forecast handle (no forecast of him is computed from a candidate act; his frames are held, not forecast).
- **It is not need.** There are no body variables here. ϑ_N has no site on this host, under either `w2_step`.

### 4.3 Drains (labels; CCEO3 §2.2)
- **Full drain, `drain_scope = both networks`:** "the act equals its twin when her network holds nothing of this life; her context and ring still carry its last seconds."
- **`drain_scope = his network only`:** "on this host a drain of his network only does not reach her acts" (her act reads code°; his half is zeroed under `strong`). His forecast, and through code• only his targets, change.
- A drain returns each scoped network to the population's network, not to empty, whatever the pull. The drain's destination is W₀, a slow parameter, so it never depends on the pull row.

### 4.4 `lived_share` (υ), typing, `seek.forecast`
EO2 §4.3–§4.4 hold unchanged: the six typing routes closed at υ < 1; the coupling, clamped-frame and coverage labels; D on validation only, two `dir_form` rows, with parts ΔW°, Δc and ΔW•; D a vector, never a score; the "on" form not written.

### 4.5 Order, and the closed loop
- Order: a_t ← head(r̆_{t−1}); then decay, the ordered sweep (either `w2_step`), the box, the read, r̆_t (`ta.causal_order`).
- The fast self-loop is bounded by construction (‖a‖_∞ ≤ B_G; W − W₀ in the box), but settling into a fixed manner is not bounded. `ta.closed_loop` logs it, never as a condition.
- **Label (to B.10's acts row):** "open-loop data, closed-loop use; `own_src = sched_all` is the only arm that trains the loop through W°, so any settled manner live is outside what training saw."
- **Under `span` the loop is faster:** her rendered act is fitted more completely by each step. `ta.closed_loop` is run under both `w2_step` values in the full set, and the 60-s drift of ‖W° − W°₀‖ is printed per arm.

---

## 5. Principle 3: routes and the defining test

EO2 §5's table holds, with these rows added:

| Route from his raw values | Closed by |
|---|---|
| μ^p, the span solve, K′, the posterior variance | per person: her solve reads only her writers' features, weights and residuals; μ° is her own parameter; v is a log read by nothing |
| the keep flag under the one-frame lag | R at his recorded frames t − 0.1 and t only; c• under k4mask |
| the rolled-out twin | evaluation, his frames held as recorded, read by nothing |

**`p3.her_state`, extended** (phase 0b, synthetic tensors, EN2's pinned door with its power check, EN2's batched grid). The finite difference with respect to his body channels, memory not held fixed, must be exactly 0 except through R, under both `w2_step` values. It covers W° at every step, μ°'s solve, ω° and n, η̄, λ, every key, o°, code°, κ̄, every input of x, and a, a^tw, ĉ, x^cd, e°, y° and the ring. It runs at every cell of singular evening × keep × criterion × hold × floor × K4 reading × `gap_carry` × `p3_form`. Under `weak` it is reported, not required.

---

## 6. Shapes, parameters, state and cost

### 6.1 Inputs and outputs (per stream, per 100-ms step): as EO2 §6.1
Both people's cleaned frames and validity (2 × 65 each); contexts (2 × 512); writers' contexts, targets, masks and n (≤ 14 × 512 fp16; ≤ 14 × 130; ≤ 14 × 130; ≤ 14 × 2); r̆_{t−1} and, where needed, r̆⁰_{t−1} [B, 1,728]; typed ring [B, 8, 49] fp16; κ°, ε (32). **Outputs:** a_t (65; 55 rendered live); (μ, σ²) of both people × 7 windows; o^r [2, 910]; logs (histograms).

### 6.2 Parameters

| Parameter | Count |
|---|---|
| ttt's own (W₀ 49,920; Θ_K, Θ_Q 67,584; Θ_ω 68,770; e_h 112; four step heads 2,052; Θ_λ 196,992) **+ θ_μ (2)** | ≈ 0.385 M |
| v10's shared parts (context MLP, heads, Π, D_θ, VIB, L) | ≈ 0.83–0.95 M |
| act head: Conv_g, MLP_g (1,796 → 256 → 256 → 145), `build_x` widened by x^cd | ≈ 0.66 M |
| **trained in total** | **≈ 1.88–2.0 M** |
| EMA copy of the act head (stage B, no gradient) | 0.59 M stored |
| R, G_k (frozen, hash-checked) | 0.24 M |

ε^p_a, τ^p, ε₀, μ_min, ε_max, the Wilson constants, ŝ's constants, `R.step_rms` and `R.step2_rms` are not learned.

### 6.3 State (per stream)
W: 49,920 fp32 with its compensated-sum carry; the fp16 write ring (v10's, with the flag ring's lag-1 slot); the typed act ring [8, 49] fp16; r̆_{t−1} (and r̆⁰_{t−1} where needed); trackers and running scales (ŝ, ŝ^{cv}). No body. The span arm carries nothing between steps (the solve's factor is per step).

### 6.4 Cost per frame (both persons, B = 1, forward, multiply-adds; private arithmetic)

| Item | `line` | `span` |
|---|---|---|
| EN6's step under (2s), exact ratio log | ≈ 7.0 M | ≈ 7.3 M: the (p, 2) line step (≈ 0.35 M per person) replaced by K′ (≈ 0.04 M), 65 Cholesky factors and solves (≈ 0.09 M) and the row moves (≈ 0.17 M) per person; fewer MACs than they look in time (§10) |
| certificate (training and evaluation only) | ≈ 0.7 M | ≈ 0.7 M |
| act head, one pass live; two in training where υ < 1 | 0.55 M / 1.1 M | same |
| twin's read at W₀ (training, only where needed) | ≈ 1.2 M on those streams | same |
| G mixtures, R on her frame | 0.4–0.8 M | same |
| **live** | **≈ 8.0–8.4 M** | **≈ 8.3–8.7 M** (inside v7's 10-Hz range of 1.9–19 M) |
| **training** | **≈ 9.2–10.5 M** (lower with `twin_train = needed`) | ≈ 9.5–10.8 M |

---

## 7. Forward pass (30 lines; shapes)

B streams; persons p ∈ {0 her, 1 him}; J ≤ 14 writer–bin pairs; per person W1 [B,192,64], b1 [B,192], W2 [B,65,192]. `head_step` is EN3's §8 lines 271–293 with `twin = 'w0'`. `span_solve(h1, w, e1, mu)` returns [B,65,192] by the where-list's push-through form (batched Cholesky of [B,65,J,J], fp32). `line_w2` returns EO2's exact line move −(‖g2‖²/(ε₀ + ‖√w g2 h1‖²))·g2.

```python
def ta2_step(inp, sch, st, P, cfg, u, live):                              # J-ta″ final: second='ttt', acts='efference', step_order='seq'
    st = tree_where(inp.reset, P.init_state(), st)                           # a life's birth: W <- W0, rings cleared, scales at population
    W, cz, ring, ar, trk, nrm, lam, eta, rb, rb0, lg = st                    # rb, rb0: r̆_{t-1} at W_{t-1} and (where needed) at W0, sg
    f, v = inputs.clean(inp.raw, inp.face_present, P.pop)                   # invalid -> value 0, m = 0 (NaN pitch, absent face, no voice)
    act, ar = P.head_step(rb, rb0, ar, inp, f, v, cfg, live, ups=1. if live else cfg.lived_share)   # a, y_own, x_her, x_cd, L_self, needs_twin
    a = minimum(exp(-lam*cfg.step_time(inp)), exp(-cfg.r_min(u)*inp.dt_real)) if cfg.pull_on(u) else 1.  # v8-13's floor rule
    Wb, cz = decay_toward(W, P.W0, a, cz)                                    # per hidden unit and person
    hd = P.heads(P.mlp(mLN(P.build_x(f, v, act.x_her, act.x_cd, inp, cfg), cfg.live_mask)))   # masked LN; her rows only (strong)
    rec = ring.gather(sch.pos); kin = cat(rec.cw.float(), P.e[rec.h]); k = nrm(P.ThK(kin))     # k [B,J,64]
    om = keep_code(sigmoid(P.ThW(kin)), rec.n)                               # n: flag of the writer's moments, lag 1 (keep_lag=1)
    for p in (0, 1):                                                         # persons share nothing below
        Wp, yp, mp, et = Wb[p], rec.y[p], rec.m[p], eta[:, 2*p:2*p+2]
        h = tanh(ein(Wp.W1, k) + Wp.b1); e = yp - ein(Wp.W2, h); w = om[p]*mp*W_sing(e, nrm.scale[p], cfg, u)
        g1, gb = grad_W1(Wp, h, k, w, e); pre = ein(g1, k) + gb[:, None]     # live writers of p only
        a1 = (sq(g1) + sq(gb)) / (EPS0 + sq(sqrt(w)*ein(Wp.W2, pre*(1 - h*h))))
        s1 = minimum(1., cfg.eps_a[p] / (et[:, 0]*a1*pre.abs().amax((-1, -2)) + 1e-12))   # trust region on the ACTUAL move
        st1 = s1*et[:, 0]*a1; W1p = Wp.with_W1(Wp.W1 - st1*g1, Wp.b1 - st1*gb)            # block (p,1)
        h1 = tanh(ein(W1p.W1, k) + W1p.b1); e1 = yp - ein(Wp.W2, h1)       # at the moved W1: the order of (2s)
        Wb[p] = W1p.with_W2(Wp.W2 + et[:, 1, None, None]*(d2 := span_solve(h1, w, e1, P.mu[p]) if cfg.w2_step == 'span' else line_w2(h1, w, e1)))  # block (p,2)
        lg = lg.add(cert_log(w, e, e1, h, -st1*pre, Wp.W2, et[:, 1], d2, h1, P.mu[p], rec.flags), on=cfg.log_ratio)  # no_grad: ρ̃, 3 certs, s1
    W1 = P.W0 + clip_elem(Wb - P.W0, cfg.tau)                                # the box, per person τ^p, after the sweep
    q = nrm(P.ThQ(cat(hd.c[:, :, None].expand(-1, -1, 7, -1), P.e.expand(B, 2, -1, -1))))   # [B,2,7,64]
    o = cat([mlp_eval(W1[p], q) for p in (0, 1)], -1).flatten(-2); mu, var = P.read(o, hd, inp, cfg)   # (3·ta″) read, per_target
    rb = p3.mask_him(P.read_vec(W1, q, hd), cfg.p3_form, target=0).detach()                 # code° at W_t, for a_{t+1}
    rb0 = None if live else scatter_needed(lambda s: p3.mask_him(P.read_vec(P.W0, q[s], hd[s]), cfg.p3_form, target=0), act.needs_twin).detach()  # twin_train='needed'
    lam, eta = softplus(P.ThL(hd.c[:, 0])), sigmoid(P.a_eta(hd.c[:, 0]))    # used next step: read from c°_{t-1} there (G1)
    ring = ring.append(sch.head, ctx=(hd.c16, hd.cw16), y=(act.y_own, f[:, 1]), n=P.flag_ring.read(lag=1))  # D19: R at his recorded t-0.1, t
    trk, nrm = trk.update_by_person(hd, rec.m, cfg), nrm.update_by_person(hd.e_all, rec.m, inp.dt_real)
    return (mu, var, act.a, act.loss), (W1, cz, ring, ar, trk, nrm, lam, eta, rb, rb0, lg)
```

**Notes.**
- Every Python branch is on a run-level flag (`w2_step`, `live`, `log_ratio`). Per-stream choices go through `tree_where`, `where`, masks, or `scatter_needed`'s gather and scatter.
- `P.flag_ring.read(lag=1)` is v10's flag ring: the flag of moment t − 0.1, from cached fp32 readings of his recorded frames t − 0.1 and t (`guard.keep_his_recorded`).
- `cert_log` forms ‖r‖², ‖r_lin‖², the three certificate forms, ρ̃ (exact under either `w2_step`, §2.3), s1 and flag membership, as histograms. It is skipped live.
- `span_solve` computes K′ once per person and the 65 per-channel factors in one batched call. A person with no live writer gets a zero move (D = 0 ⇒ solve of μI against 0), with no NaN (`ttt.span_nan_free`).

---

## 8. Training data, objective, recipe and baselines

- **Data:** the Seamless Interaction train split through the harness's loader (training/data/loader.py), 100-ms windows of both people.
  - Per window: both people's 65 live channels (`face_bs` 52, `head_deg` 3, `voice` 9 with f0 NaN where unvoiced, log(1 + `stt_word_emits`)), `face_present`, Δt and gap flags, and the reset at a life's start.
  - Lives of 4–40 chained interactions under the harness's synthetic gap law (labelled). Validation and test use the harness's split with `eval_disjoint`. Whoever the loader puts in seat 0 is "her" for that stream. The loader's turn labels are never inputs.
  - Similar real dyadic data only through the same pipeline; none booked. **No data was opened.**
- **Objective (one likelihood of the recorded features), unchanged from EO2:**
  - **L_total:** v10's per-horizon masked Gaussian NLL of both people's future features over the seven windows from (3·ta″)'s (μ, σ²) (her targets from code°, his from code•), the VIB term, and the K4 terms at shares (0.4, 0.2, 0.4), the word clause at factor 1 and (iii)'s two labelled forms;
  - **plus L_self** on her recorded frame (EN3's).
  - The two share no gradient (`guard.el3_grad_split`). The inner loss (1·ta″) is not an objective term, and neither are the certificate, the ratio log, the posterior variance, the rolled-out twin or the gate rules.
  - Θ_K, Θ_Q, Θ_ω, the step heads, Θ_λ, **θ_μ**, e_h and W₀ learn only through what later reads of W forecast. The gradient runs first-order through every inner step of the 60-s chunk, and under `span` through the solve in closed form.
- **No term rewards his expressions.** His frames are forecast targets, scored symmetrically with hers, and never a target of L_self. D, the rolled-out twin and the posterior variance are never losses.
- **Why this objective makes her state carry what brief.md asks:**
  - *Principle 2:* the only path from a pair's earlier history (beyond the context) to her forecasts and acts is W. The likelihood pays W₀ for a good start, the step for moving toward this pair's regularities, the rates for keeping what keeps paying, ω for storing what later forecasts use, and **μ for trusting this frame's writers just as much as later forecasts reward**. Nothing is named.
  - *Principle 3:* under `strong`, what she stores, how strongly, how far a step fits and what her act reads are shaped by him only as her body reads him (§5).
  - *Principle 5:* each part has an ablation written before training (§16).
  - *Principle 6:* no act is chosen by any value; the head imitates her seat.
- **Input validity:** `inputs.clean` comes before every key, weight, target, reading, normaliser, flag, step, solve and the act head. Tests: `ttt.nan_free` (NaN pitch at every position of a 600-frame chunk, under both `w2_step` values), `ttt.span_nan_free`, `el3.nan_pitch`, `data.face_zero_is_invalid`, `ttt.ratio_log_finite`, `ttt.cert_finite`.
- **Recipe:**
  1. R pre-fitted and frozen (hash; `R.step_rms`, `R.step2_rms` in the bundle).
  2. Memory: v10's S-row structure, B = 64, L = 600, single-level checkpoints every 25 steps; AdamW on the harness's schedule; the §2.5 gate under `line`; **the span gate at the adopted constants**.
  3. **Stage A:** the act head on the frozen memory checkpoint (`el3_train = frozen_host`), υ = 1, x^cd off, the host untouched.
  4. **Stage B (full set only):** joint, with x^cd and her typed block, υ drawn per stream (`twin_train = needed`), the EMA copy, and `own_src`, `ring_src` as Rule A arms. The §2.5 logs are re-read on stage B's gate run.
  5. **`w2_step`** by Rule A at full scale (full set), ties to `line`. If `span` is adopted, stage A and B run on the span checkpoint, and the act adder's price is unchanged within its range.
- **Baselines:**
  - memory: v10's S at equal state; `f = linear` (NLMS under `line`, regularised APA under `span`; labelled not S); `inner = fixed`; `gap_carry = blind`; `ttt_split = shared` (weak reference); J-tp-seq at the gate; **`line` against `span` at equal state**;
  - acts: persistence of her last frame; the reflex forms (context-only head; ring-only head); the frame-space head; a matched GRU and a Mamba-style SSM (full set only); the memory-ablated twin as a head (act ≡ twin); J-ta″ against J-ae′ and **J-ct-a** if either is ever in a set.

---

## 9. Across gaps (labelled "synthetic gap law: shape in Δt set by construction; only the carry is scored")

- On a gap step nothing is written. (2s) and (2s·span) reduce to the decay alone, and no ratio, certificate or solve is computed.
- Per person and hidden unit, W − W₀ keeps min(e^{−λ_uΔt^ℓ}, e^{−r_min Δt}) of its departure, with λ read from the last pre-gap context.
- **Her act across a gap (CCEO3's label, carried):** "**with the pull on, her act moves toward its twin over an absence at the rates the last pre-gap context set; with the pull off it is held** (floor "none"; (off, > 0) raises here). Convergence is of W, so the act approaches the twin, not necessarily monotonically per channel." Only fades, by construction; "moves" is not representable.
- The typed ring is masked at a gap or a birth. The act head learns nothing from gaps.
- Meta-credit reaches the write side, the rates and μ for what survives a gap only within the 60-s chunk (≤ 120 s at L = 1,200). Rates slower than a day are "initialisation, plus the floor row, plus ≤ 120 s of pre-gap credit".
- His not returning between sessions is not representable in training. Across a partner change W is not reset; only a life's birth resets it.
- Floor columns: EN6 §9.2's ceilings hold (weight-space T½ 4.85 days, 16.6 h, 41.6 min at 1 per week, day, hour; the function-space interval a small-departure heuristic, "the ceiling is the guarantee").

---

## 10. Memory on the card and budgets (private arithmetic, not evidence)

### 10.1 Memory (24 GB home card; reserved ≈ allocated × 1.05–1.15 until `mem.reserved` measures it; rule ≥ 1.8 GiB with a display)

| Run (B = 64, L = 600) | Allocated (GiB) | Reserved, est. | Headroom display / headless |
|---|---|---|---|
| memory, `strong`, per_target, (2s) | 9.9–12.3 | 10.4–14.1 | ≥ 8.4 / ≥ 9.4 |
| **memory, (2s·span)** (+ saved factors [B,2,65,14,14] fp32 ≈ 6.5 MB per step × 25 steps per segment, and their recompute) | 10.1–12.7 | 10.6–14.6 | **≥ 7.9 / ≥ 8.9** |
| memory, J-tp-seq (`complete`, `all_fp32`) | 10.4–13.3 | 10.9–15.3 | ≥ 7.2 / ≥ 8.2 |
| stage A (memory frozen, no_grad) | 9.0–11.5 | 9.5–13.2 | ≥ 9.3 / ≥ 10.3 |
| stage B (joint; EMA copy; twin only where needed) | 10.4–13.7 | 10.9–15.7 | ≥ 6.8 / ≥ 7.8 |
| **stage B on a span checkpoint** | 10.6–14.1 | 11.1–16.2 | **≥ 6.4 / ≥ 7.4** |
| long run (L = 1,200, two-level 100/25) | 10.5–13.1 | 11.0–15.1 | ≥ 7.4 / ≥ 8.4 |

Every row fits with ≥ 6.4 GiB of headroom with a display. No fp64, no custom `Function`, no fused kernel. The span solve is batched `torch.linalg.cholesky` / `cholesky_solve` on 14 × 14 blocks.

### 10.2 GPU-hours

Data-centre = A100-80G-class GPU-hours, low–high (central). Home = one 24 GB card at κ = 1.3 / 1.6 / 2.0, replaced by phase 0's κ̂_ttt per block type. **The span arm's κ̂ type is "batched small SPD solve (n ≤ 16)"**: assumed +10–30 % step time (central +20 %) until measured. Days = home hours ÷ 24.

**Memory lean:**

| Item | Data-centre |
|---|---|
| EO2's memory lean as filed (EN6's lean, (2s), certificate log, Wilson floor, predicted raise path) | 15.8–34.0 (23.9); 23.4 net of phase 0 |
| bilinear certificate (one more product on gate and evaluation runs; 1 in 10 steps in full runs) | +0.1 |
| **span gate** (one gate run at +20 %: 1.1–1.3 (1.2); `ttt.span_*` tests 0.05; `ttt.span_post_calib` 0.1) | **+1.2–1.6 (1.35)** |
| **memory lean** | **17.1–35.7 (25.35); 24.85 net of phase 0** |
| full set adds: the span arm at full scale for Rule A (one full run at +20 %) | +5.3–6.2 (5.8) |

**Act adder:**

| Item | Data-centre |
|---|---|
| EO2's act adder | 6.65–11.05 (8.7); 8.25 net |
| `twin_train = needed` (CCEO2 obj. 1) | −0.2 |
| rolled-out twin (n = 10, 100; 1 % of validation frames; with D) | +0.3–0.6 (0.45) |
| **act adder** | **6.75–11.45 (8.95); 8.5 net of phase 0b** |

**On its own** (no chain, no map family; R once 1.0–2.0 (1.5); v10's tests and phase 0a 0.3):

| Set | Data-centre, low–high (central) | Home h at κ 1.3 / 1.6 / 2.0 | **Home days** |
|---|---|---|---|
| memory lean alone (+ R and tests) | 18.4–38.0 (27.15) | 35.3 / 43.4 / 54.3 | 1.5 / 1.8 / 2.3 |
| **J-ta″ final on its own: memory lean + act adder + R + tests** | **25.15–49.45 (36.1)** | **46.9 / 57.8 / 72.2** | **2.0 / 2.4 / 3.0** |
| without the span gate (`line` only, as EO2 priced it, with this file's other repairs) | 23.95–47.85 (34.75) | 45.2 / 55.6 / 69.5 | 1.9 / 2.3 / 2.9 |
| J-ta″ final, full set on its own (memory full 54.0 + 5.8 span; acts full 19.5 + 0.25) | ≈ 81.3 | 106 / 130 / 163 | 4.4 / 5.4 / 6.8 |

**As an adder** (on the EO critics' proposed sets; none chosen, none ranked; the final set is the operator's):

| Set | Data-centre central | Home h at κ 1.3 / 1.6 / 2.0 | **Home days** |
|---|---|---|---|
| CCEO1 A / CCEO2: map family + EH2; EN2 lean; EO2 whole, as filed (146.9 + 20.75 + 23.4 + 8.25) | 199.3 | 259 / 319 / 399 | 10.8 / 13.3 / 16.6 |
| **the same with EP2 (memory 24.85 net with the span gate; acts 8.5 net)** | **201.0** | 261 / 322 / 402 | **10.9 / 13.4 / 16.75** |
| the same with EP2, `line` only (memory 23.5 net) | 199.65 | 260 / 319 / 399 | 10.8 / 13.3 / 16.6 |
| CCEO2's memory-only S1 with EP2's memory in H6 | 192.5 | 250 / 308 / 385 | 10.4 / 12.8 / 16.0 |

- **The act route on any set that already trains this memory costs ≈ 8.5 data-centre GPU-h net, ≈ 0.57 home days at κ 1.6, and needs no new host checkpoint.**
- **The span arm costs ≈ 1.35 lean (a gate) and ≈ 5.8 more in the full set (Rule A at full scale).**

---

## 11. J-ct-a, priced as this file's act-head sibling

**What it is (CCEO3's join; written here only to price it; EP4 owns J-ct-inn, its base).**
- EO5's contingency state, with EN3's act head inside line (3) exactly as (3·ta″) carries it: the same MLP_g, Conv_g, κ°, G_k, ε and implied training draw.
- **Her source is the event-space difference between her act and its draw-free twin:** u°_t = x°_t ⊙ (σ(W_e[c^z_t; c^z_t − ẑ°_{t−1}]) − σ(W_e[ẑ_t; ẑ_t − ẑ°_{t−1}])). Live, her → him rows are keyed on the engine's own randomised draw.
- **The act head reads a masked lift** h^χ = MLP_c(χ∘ ⊙ [log(C + γ₀); Λᵀb]), with her-source quadrants zeroed, so no act reader sees an estimate of her acts' effect. This is EO5's route C4 closed, and EO6's χ∘ in contingency terms.
- **Three lines: 234 + 115 + 206 = 555 tokens with R symbolic (EO5's footing), ≈ 634 with R written** (private count of a sketch in /tmp/claude-0/EP2/jcta2.md; CCEO3 estimated ≈ 560). It is longer than this file's `line` setting on the R-written footing by about 89 tokens (−158 against `span`).

**What it shares with this file's act route, and where it differs.**

| | J-ta″ (this file) | J-ct-a |
|---|---|---|
| act head | EN3's, reading code° of the memory | the same head, reading code° of the masked contingency lift |
| twin | at W₀ (memory at the population network): **lived share** | at ε = 0 (no draw): **her draw's share**, the randomised input |
| what the twin keys | nothing: a label and an evaluation | her source rows of C: the her → him lift is keyed on a randomised input |
| identity | act ≡ twin at birth and after a full drain of both networks | act − twin ≡ 0 at ε = 0 (draw off); u° ≡ 0 where her frame is invalid |
| live estimand | none (the twin is an evaluation) | ITT of her draw on his following, through every path, Claude's words included. **"Instrument" only live, for her draw; on Seamless the implied draw is a proxy** (EO6's labels) |
| guards | T1–T9, E1–E16, E15-ta | EO5's C1–C4 plus EO6's O6-1…O6-16 on her-source quadrants; `guard.ctg_no_act` becomes the χ∘ mask; `key_reader = her_source_free` |
| ϑ_N | no site | no site |
| `seek.forecast` | no place; D read by nothing | no place; the her → him quadrant is her state, read by no act; "on" not representable |

**A defect found while pricing, with its repair (handed to EP4).** u° is **signed**, and so is J-ct-inn's innovation source e° − p̂°. A signed source trace makes the N block's counts signed, and line (2)'s log(C + γ₀) is then undefined.
- **Repair:** split her source rows into [u°]₊ and [u°]₋, each a nonnegative trace with the same exposure χ°. Every count stays nonnegative, and the lift at the corner reads their contrast.
- Cost: her source rows double, so C becomes 6K × 4K per lag (1,536 numbers at K = 8, against 1,024).
- Test `ctg.nonneg_counts`. No line is added: the split is the trace's input, displayed inside line (1). It is counted in the 555 above.

**Price (data-centre, low–high (central); the same items as this file's act adder):**

| Item | J-ta″ act adder (this file) | **J-ct-a adder** |
|---|---|---|
| phase 0b additions (`ta.*`; for J-ct-a also O6-guard conformance on her-source quadrants, χ∘, `ctg.nonneg_counts`) | 0.3–0.6 (0.45) | 0.4–0.7 (0.55) |
| stage A on the frozen host checkpoint (≈ 0.6 of a host run: ttt 4.8, ctg 3.0) | 2.4–3.8 (3.0) | 1.4–2.4 (1.9) |
| stage B: her source switched to the draw difference, joint for 0.3 run (× 1.3 for head and EMA copy); **needed for J-ct-a even in the lean set**, because its host reads the act | — (full set only) | 0.8–1.6 (1.2) |
| two reflex forms (the ring-only head reads no host: shared with J-ta″'s when both are booked) | 2.4–3.6 (3.0) | 2.0–3.6 (2.8); 1.4 if shared |
| closed loop through the host | 0.5–1.0 (0.75) | 0.3–0.6 (0.45) |
| D (two `dir_form` rows) | 0.8–1.5 (1.1) | 0.5–1.0 (0.75) |
| rolled-out twin / `twin_draw = independent` | 0.3–0.6 (0.45) / 0.1–0.3 (0.2) | — / 0.1–0.3 (0.2) |
| host forward in stage A | 0.15–0.25 (0.2) | in stage A |
| savings (`twin_train = needed`) | −0.2 | — |
| **adder** | **6.75–11.45 (8.95); 8.5 net** | **5.5–10.2 (7.85); 7.3 net; 5.9 net beside J-ta″** |

| Set | Data-centre central (low–high) | Home h at κ 1.3 / 1.6 / 2.0 | **Home days** |
|---|---|---|---|
| J-ct-a on its own (EO5 lean 16.0 with its readings cache; R 1.5; tests 0.3; adder 7.85) | 25.65 (17.5–33.8) | 33.3 / 41.0 / 51.3 | **1.4 / 1.7 / 2.1** |
| the same at CCEO2's repaired L_pair (EO5 lean ≈ 19) | ≈ 28.65 | 37.2 / 45.8 / 57.3 | 1.6 / 1.9 / 2.4 |
| J-ta″ final on its own (§10) | 36.1 | 46.9 / 57.8 / 72.2 | 2.0 / 2.4 / 3.0 |
| CCEO3's set (anchor; EN2 lean; EO5 lean as coupling gate; ≈ 187.35) + J-ct-a adder (7.3 net) | ≈ 194.65 | 253 / 311 / 389 | 10.5 / 13.0 / 16.2 |
| CCEO1 A with EP2 (201.0) + EO5 lean + J-ct-a adder (5.9 net, ring-only head shared) | ≈ 222.9 | 290 / 357 / 446 | 12.1 / 14.9 / 18.6 |

- **Memory:** EO5 stand-alone has ≥ 12 GiB of headroom at B = 64. The act head with its EMA copy adds ≈ 0.7 GiB, so **≥ 11 GiB**, and the split source adds kilobytes.
- **Reading:** J-ct-a is the cheaper act route on its own (no inner step), and J-ta″ the cheaper on a set that already trains the test-time memory (8.5 against EO5 + J-ct-a's ≈ 23).
  - They answer different questions. J-ta″: what living with this partner put into her act. J-ct-a: what in him follows her randomised act.
  - Neither is ranked here.

---

## 12. Hosting in code base v10.1 (`second = ttt`, `acts = efference`): items for EP1

The file runs unchanged on v10 with the items below. Each is in the slot contract's terms (A.9 and CCEO2's C-1 to C-5, 6′).

| Contract item | This slot's entry |
|---|---|
| 1 lines | 3 per setting: **723** (`line`), **792** (`span`); memory 385 / 454; J-tp-seq 595. **EO1's hosted EO2 figure reads 723** (CCEO1 EO1-m1) |
| 2 protocol (kind) | **`second = ttt`** (not a `family`): the map's line (1) runs as before. `write` takes `w2_step`; `mread` callable at W₀ only from `head_step` (`guard.ta_twin_caller`) and the rolled-out twin's evaluation; `stats` adds the three certificate shares, `ttt.span_cond`, `ttt.span_post_calib`, `ta.typed_range`, `ta.closed_loop`, `ta.rollout_twin` (logs only). Uses `SecondBase` defaults for `aux_step`, `whiten`, `update_fields` (C-4) |
| 3 read | (μ, σ²) per target person through D_θ(VIB(Π[·])), `dec_code = per_target`; **C-3 (hosted Π block) does not apply**: a `second`'s read is o inside Π already |
| 4 time | Δt only from `cfg.step_time`; stance column: **only fades**; the label of §9 |
| 5 validity, R | `inputs.clean`; R(f, v · k4mask); mLN; under strong his frames reach the slot only through R (`p3.her_state[ttt]`, both `w2_step`) |
| **6′ keep lag** | **`keep_lag = 1`; late writer (≥ 2 s)**; reads `P.flag_ring.read(lag=1)`; `slot.conform.keep_lag` |
| 7 "off" | B-trust and B-box in `sing.bounds`, per person, Wilson rule; under `span`, B-box re-measured |
| 8 rows | §14's `u_map`; no new u slot; (off, > 0) raises with its label |
| 9 routes | T1–T9, E1–E16, E15-ta (with its T3 label); `ta.rollout_twin` registered as unread (not a route: his frames held, not forecast) |
| 10 memory | ≥ 6.4 GiB with a display on every row (§10.1) |
| 11 price, κ type | existing types for `line`; **"batched small SPD solve (n ≤ 16)" for `span`**, a size class of C-5's "batched small dense solve" (EO6's 97 × 97 is another class; one κ̂ need not serve both) |
| 12 objective | L_pred + L_self; **no chunk-level `score` term (C-2 not needed; default identity)**; inner loss, certificate, posterior variance not objective terms |
| 13 births | `init_state` at a life's birth only (W ← W₀, rings cleared) |
| 14 comparison | EN6's (2s) at `acts = off` (bit for bit); `line` against `span` at equal state; J-ae′ and J-ct-a if in a set |
| 15 Claude | nothing reaches a prompt |

**Also for EP1:**
- `R.step2_rms` in R's hash bundle beside `R.step_rms`; v10's D19-e `cv` takes it;
- c• = Σ(v• ⊙ k4mask) in the keep helper;
- the B.10 acts-row label (§4.5);
- the two drain labels and the absence label (§4.3, §9) in B.10's `mourn.drains` and `own.time` rows;
- v10-7's "ladder as predicted, 25.0" superseded on H6 by 24.85 net (with the span gate) or 23.5 (`line` only);
- new tests `ttt.cert_order`, `ttt.cert_interval`, `ttt.span_pushthrough`, `ttt.span_decrease_exact`, `ttt.span_nan_free`, `ttt.span_grad_finite`, `ttt.span_cond`, `ta.twin_needed_identity`, `ta.his_drain_no_act`, `ta.rollout_twin`, `guard.ta_rollout_unread`, `p3.k4_cdot`;
- the flag `w2_step` ∈ {`line`, `span`} (engineering; Rule A at full scale; ties to `line`), which replaces EO2's reserved `w2_step ∈ {line, span_gn}` (`rows.reserved_flag` drops it);
- H6 text: "`second = ttt`, `step_order = seq`, `w2_step` ∈ {line, span}; with `acts = efference` it is J-ta″. **EP2: 723 (line) / 792 (span) with acts; 385 / 454 memory; J-tp-seq 595.**" B.8 as EO2's.

---

## 13. Comparison with existing operations

| Operation | What it keeps | Where J-ta″ agrees | Where it differs, or what it represents that the other cannot |
|---|---|---|---|
| **Attention** | every past token, read by similarity | content-addressed recall of what followed similar moments | constant state; recall generalises through hidden features learned during the conversation; her output re-enters the memory as hers, beside a twin that says what the memory put into it |
| **SSMs (S4, Mamba)** | a linear state with input-dependent decay | exact-in-Δt per-unit decay toward W₀ | the update is an ordered, curvature-normalised step through a nonlinear map, with a proved decrease where its certificate holds; the state is a function |
| **Linear attention, fast weights, DeltaNet, gated delta** | an associative matrix written by outer products | `f = linear`, `line`, one writer: **NLMS** exactly | the hidden layer moves online; **under `span`, the output layer takes the regularised affine-projection step over all live writers** (Ozeki and Umeda 1984), which the delta rule takes one writer at a time |
| **Mesa layer; Kalman / Bayesian fast weights (v9's C)** | a ridge solve over all past tokens; a posterior with carried precision | under `span`, a ridge solve over this step's writers around the decayed weights: **a one-step posterior mean on W₂'s span**, whose variance is logged | no carried covariance (the variance is per step, labelled); W₁ uncalibrated; the solve is J ≤ 14, not over all history, so the state stays constant |
| **LSTM / GRU** | a gated vector | per-unit rates act as forget gates; a matched GRU is a baseline | the state is two networks' weights fitted to lived futures; acts pass through a frozen body generator and return through the same body's reading |
| **NTM / DNC** | slots, content addressing, write heads | learned write strength (η̄, ω, keep code, μ) | no slots; the write is an optimisation step; the act head never writes the memory directly |
| **TTT, Titans, Miras** | weights updated by a gradient step on an inner loss | the field this starts from | model-exact block steps in variable-projection order; **a per-step a priori certificate of decrease (now with the sign and the interval each unit crossed)**; an exact ratio log; under `span` an exact damped solve on the linear block; split by person; non-interference checked |
| **Levenberg–Marquardt** | a damped Gauss–Newton step | (2s·span)'s (p, 2) step is LM on a linear block | one step per lived frame inside a recurrent learner, with a learned damping trained through later forecasts, not tuned per problem |
| **Behavioural cloning; world models** | a policy imitating a seat | the head imitates her seat | no value, return or imagination; the act re-enters her memory typed, beside a resting-network twin |
| **EO2 (parent)** | the same lines | (1·ta″), (2s), (3·ta″) | sharper certificate; the span setting; the keep lag; twin and drain labels; the rolled-out twin |
| **J-ct-a (sibling, §11)** | contingency tables with her draw's share as source | the same act head and draw | J-ta″'s twin is an evaluation of lived share; J-ct-a's twin keys a state on a randomised input |

**What it can learn that the others here cannot (stated, not shown):**
- a manner of acting with this partner, learned within a conversation as new features of the moment;
- under `span`, a fit of each lived stretch across all its writers at once, with the trust in this frame learned;
- beside every act, an exact account of how much of it the memory read put there.

**Originality, briefly.** As far as I can place them:
- the interval-curvature, sign-refined certificate is new in the TTT line;
- so is a learned-damping affine-projection step inside a two-layer test-time learner, taken in variable-projection order with an exact decrease identity.

The APA and LM steps themselves are old (cited).

---

## 14. Configuration: operator rows, switches, guards (none decided; no default; none chosen or labelled as chosen)

### 14.1 Rows this setting implements (drawn per stream where the harness draws them; settable live by the operator)

| Row | Levels (as recorded) | Code path here |
|---|---|---|
| **The singular evening: `innovation_bound`** | off; learned; dilute at 8, 4, 2; `discount` labelled | ς per person in (1·ta″), under both `w2_step` values. At "off", B-trust and B-box bites are printed on F^p per person (Wilson). If none passes after the raise path: "bounded on hidden features at ε^p_a = …" or "bounded in state at τ^p = …" beside "off": a placement, not a level |
| `keep_singular`, keep criterion | as v10 | keep (n) per person, **one frame late**. Under `strong` and `complete`, `common` reads her surprise plus his step through her body map between his recorded frames t − 0.1 and t. Label: "his part measures his movement as her body reads it, not his departure from expectation"; `hers` labelled broader, never live; results never pooled (G4) |
| **Permanence floor** | none; 1 per week; 1 per day; 1 per hour | r_min in (2s) on the real Δt; EN6's ceilings, heuristic labelled |
| **The prior pull on means** (joint (pull, floor) row) | as the harness draws its cells | off ↦ λ ≡ 0; at (off, none) the memory forgets only by overwriting (under `span`, overwriting within the writers' span). (off, > 0) raises, labelled: "in `ttt` the floor's only destination is W₀, which is the pull's, so the cell is not separable here" |
| **Erasing or overlaying** | erase; overlay | in place only: a write overwrites; overlay not representable at store off (labelled) |
| `cause_birth`; `write_depth`; `drain_depth` | as recorded | not representable, labelled |
| **K4 and its readings; K4b** | D172; (i); (ii-a); (ii-b); (iii)-kept; (iii)-excluded; `k4_write` at (0.4, 0.2, 0.4); word clause at factor 1 | m carries `k4_write`; her network never reads his channels; **c• = Σ(v• ⊙ k4mask)**; his covered groups zeroed before R; the act head's correction uses K4 write copies |
| **`own.time`** | `absence_clock` raw / warped / stopped; `.sensed`; `gap_replay`; absence flow {moves; only fades} | Δt in (2s); stopped ↦ no decay. Only fades, by construction; "moves" not representable. **"With the pull on, her act moves toward its twin over an absence at the rates the last pre-gap context set; with the pull off it is held"** (placement fact, §9) |
| **`mourn.drains`** | `partner_drain` none / rate / full; `partner_maps` one / per partner; `drain_scope` {both networks; his network only} | live only: a drain moves the scoped networks toward W₀, whatever the pull. **Labels: "the act equals its twin when her network holds nothing of this life; her context and ring still carry its last seconds"; "on this host a drain of his network only does not reach her acts."** Not drawn, no default |
| **ϑ_N** (`need_acts_stored`) | realised; need-free; mix | **No site on this host.** The display prints "ϑ_N: no site on this host; its setting has no effect"; a warning, not a raise. `lived_share` is engineering, never reported against ϑ_N |
| **`seek.forecast`** | off; on | no place; D and the rolled-out twin on validation only, read by nothing; every route guarded (§14.3) |

### 14.2 Switches with no place here
`hostile.binds`, `bond.any`, `detach`, `letgo.operator` (and `letgo.floor`), L25, L27, `protest.valued`, `ache.ages`, `omission.stings`, `attn.feeds`, `disclose.valued`, K9/Q36, `send_snippets`, the habit exponents (mapped onto neither υ, μ, `w2_step`, the gate rules nor any typing flag), guests' templates, and every row the harness marks no place. `rows.no_place` checks that none has a config entry, slot, flag or code path.
- **Placement sentences (wire nothing):** a predicted movement that does not come is an ordinary innovation of the lived bin, so "no place" for `omission.stings` means "not separable", not "not written". Under the strong forms his expected change that does not come cannot make a moment singular through `common`.
- **Placement facts, not places:** the per-unit slow rates sit near `ache.ages`; the drain toward W₀ sits near `mourn.drains`. **μ is not a place for any switch:** it is a learned damping of one step, read by no row.

### 14.3 Routes to the forecast handle, every one guarded
EO2 §13.5 holds: T1–T9 (T8 extended to the three certificate forms and the posterior variance, `guard.ttt_ratio_log_private`); D19 (R at his recorded frames t − 0.1 and t only, lag 1; t − 0.2 for the printed reference; `guard.keep_his_recorded`); D19-e; E1–E14; **E15-ta, labelled "with T3, closes 'his response to a candidate act of hers' on this host; both write and read are guarded"**; E16.

Added:
- **T10 (span solve at a substituted writer set or target):** offline screening only, on validation lives of the training population (`guard.ttt_screen_offline`, extended); no function maps a candidate act to a solve of W•.
- **The rolled-out twin:** registered as an evaluation, not a route (his frames are held as recorded; no forecast of him is formed from a candidate act); `guard.ta_rollout_unread`.

Every guard carries the label "encodes no act path; broader than off; not the record's direct-effect form" (except E1).

### 14.4 G1–G5 and H1–H3
- **G1:** ω reads the birth context and bin, and its keep code reads a flag of the moment's own closing statistic (one frame late); η̄ and λ read c°_{t−1}; μ reads nothing; the act reads r̆_{t−1}.
- **G2:** no content-selecting gate; ω's neutral value is 1.
- **G3, G4:** one keep code per person; never pooled over `p3_form`, criterion, υ draw or `w2_step`.
- **G5:** at "off" no learned quantity couples a moment's size to its persistence. μ damps every writer alike, whatever its content. B-trust and B-box have their bites measured on F^p and are labelled if they remain.
- **H1:** rate and step heads see c°_{t−1}, logged at every level. **H2, H3:** as S; hold not representable.

### 14.5 Nothing decided by code or default
The gate rules change numerics constants per person and nothing else, on named tests and logs, never by loss, on the training population only. `w2_step` is an engineering arm decided by Rule A (ties to `line`), not an operator row. `keep_stat = hers_reading` is the faithful form under the record's scope, not a choice among operator levels. `lived_share` = 1 live is "her memory stores what she did", not a setting of ϑ_N.

---

## 15. Ingredients (cited to the X-files), and what was left out

**Used:**
- X3 B1 (write by innovation); X3 A3 (matrix fast-weight state, the delta rule as its corner); X2 I15 (a step of descent on a learned energy, one per frame);
- X2 I5 and X3 D4 (population slow weights plus a per-pair fast state); X2 I4 and X3 B5 (learned timescales per hidden unit); X3 B7 (a gap is one step, exact in Δt);
- X3 B10 (gain normalised, here by each block's Gauss–Newton curvature, and under `span` by its damped solve); X3 B11 (bounded-influence weight ς);
- X3 D1 and X2 I32 (the multi-horizon likelihood of both people); X1 S8 (values filled in by what followed);
- X3 A9 (reading him through her own generator);
- X3 B3 (own acts as known inputs); X2 I24 and X1 K1 (stored state reads a counterfactual: the resting-network twin); X2 I11 (efference cancellation inside adaptation); X3 B4 (self/other attribution by prediction error); X3 C5 (output factorised through a body: G_k);
- v10's shared machinery (W3′, the flag ring with D19 in EN2's form, `singular.py`, R, R†).
- **New this round (from primaries, not the X-files):** the affine projection algorithm (Ozeki and Umeda 1984) and the Levenberg–Marquardt step, as the span setting; Taylor's remainder with an interval bound, as the certificate.

**Left out, and why:**
- **a carried covariance on W₂** (a true Kalman fast weight): 65 × 192² per person is outside the state budget; the one-step variance is logged instead;
- **feeding the posterior variance into the read:** a new reader and ≈ +30 tokens; offered (§18);
- a span step on W₁ (a nonlinear block: its damped solve would need its own certificate and a Jacobian of size J·65 × 12,480 per person);
- a per-step backtrack (a state-changing selection per moment: a fourth equation, and a G5 coupling);
- momentum, a diagonal preconditioner, several inner steps per frame, cross-person blocks;
- body variables (J-ae′ is that line); any value, return or homeostatic cost over acts (Principle 6);
- her live ε as an instrument inside this state (EO6's and J-ct-a's line, §11);
- the store and the need-query block in booked runs; acts at `complete`; `target = td`;
- any mapping of a no-place switch onto a row.

---

## 16. Ablation predictions and decision rules (written before any run; not evidence)

### 16.1 Predictions
1. **Certificate:** this file's form certifies nearly all steps at ε_a ≤ 2 and few at ≥ 4. EO2's form certifies few at 2. P(ρ̃ > 1) stays below 1 % on all steps and on F^p under either `w2_step`.
2. **Bites at "off":** at ε_a = 1, B-trust binds on most of F^p; the raise path ends at ε^p_a ≥ 4. Her constant and his may differ.
3. **`span` against `line` (equal state):**
   - better her- and his-target likelihood at 1–15 s, later in a life, where several writers of one bin disagree with the network along different directions;
   - equal at a life's start and with one live writer;
   - B-box binds more under `span`.
   - If `span` does not beat `line` by Rule A's tolerance, `line` keeps the tie and the report says "the writer-span step did not pay on Seamless".
4. **The posterior variance:** under-covers at short horizons (no carried covariance; W₁ uncalibrated); coverage improves with life length if the memory's errors are mostly in W₂'s span.
5. **Memory-ablated head (act ≡ twin) against J-ta″:** her self-likelihood better with the memory where her manner with this partner differs from the population's, growing with life length; equal at a life's start.
6. **Rolled-out twin against the one-step twin:** a − a^{tw,roll} exceeds a − a^tw, mostly through the context. The gap is what the one-step label warns of.
7. **Reflex forms (no r̆):** her self-likelihood falls most beyond the 0.8-s ring.
8. **J-ta″ against J-ct-a, if both are ever run:** J-ta″ better on her within-conversation self-likelihood; J-ct-a better on his targets at lags its traces cover. Neither is ranked.

### 16.2 Rules
- `f`, `inner`, **`w2_step`**: Rule A at full scale; the simpler arm keeps ties (`linear`, `fixed`, `line`).
- `own_src`, `ring_src`: Rule A arms on free-running self-likelihood (stage B, full set).
- `ttt_split`, `p3_form`, `rows_other`, `dec_code`, `keep_stat`, `keep_lag`: never by loss or Rule A (fidelity and contract).
- `step_order` (fixed), ε^p_a, τ^p, μ_min, `step_norm`, `log_ratio`, `twin_live`, `twin_train`: only on their named tests and §2.5's rules.
- `lived_share`, `twin_draw`, `keep_ref`, the rolled-out twin, the posterior variance: diagnostics; never adopted.

---

## 17. What could reach Claude

Nothing from this file. No weight, rate, step, damping, solve, variance, ratio, certificate, key, keep flag, act, command, twin, lived share, reading or label is written into a prompt, and the forecast handle has no public door. Her act changes only the frames she shows and what her memory stores of what she did. No fixed text for Claude is proposed.

---

## 18. Open items

- **For CCEP1:**
  - the counts on one footing: 723 / 792 (span), 385 / 454 (memory); J-ct-a's sketch at 555 / 634;
  - whether P^{(p,2)} displayed with J^b named once is the right R-N1 reading, and whether the push-through implementation is a where-list fact;
  - the certificate's three steps (interval curvature, sign, bilinear) and `ttt.cert_order`;
  - the span step's exact decrease identity;
  - whether the one-step posterior variance may be called a calibration at all without a carried covariance;
  - the signed-source defect in J-ct-a and J-ct-inn, and its split repair.
- **For CCEP2:**
  - κ̂ for "batched small SPD solve (n ≤ 16)", and whether +20 % step time is right;
  - μ_min = 0.1 for fp32 conditioning;
  - stage B on a span checkpoint at ≥ 6.4 GiB;
  - whether the span gate at the line arm's trust constants is a fair gate;
  - J-ct-a's stage B as a lean-set requirement.
- **For CCEP3:**
  - the drain and absence labels as worded;
  - whether μ or `w2_step` could be read as deciding anything of the operator's (they are written as engineering);
  - J-ct-a's live estimand and its labels;
  - the rolled-out twin's registration as an evaluation, not a route.
- **For EP1 (v10.1):** §12 in full.
- **For EP4:** the signed-source split (§11), which J-ct-inn needs as well.
- **Left open, labelled:**
  - the posterior variance as a read (offered, not written);
  - a carried covariance (not representable within the state budget);
  - acts at `complete`; hold, `keep.decay` exempt, `keep_vs_floor`, overlay, `cause_birth`, `gap_replay`, and "moves" on the absence flow;
  - how her manner with a partner should move over real hours (not identifiable from Seamless's synthetic gaps).

No experiments, training or simulations were run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
