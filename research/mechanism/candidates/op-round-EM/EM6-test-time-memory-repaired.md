# EM6: test-time memory, repaired (a memory whose weights learn during the conversation, split by person, with a step that can learn)

## Count and length, first

- **Count: three display lines, the same three as EL6.** (1) the inner loss, (2) the update, (3) the read. Under CCEL1's ruling R1, line (1) is a definition, not a recurrence, so the operation is honestly **two assignments and a read**. The closed-form inner gradient g^b and the closed-form directional derivative J^b g^b both count **inside line (2)**. Both are fixed entirely by line (1) and the stated MLP, and neither adds a parameter or a state. That is R1's standing, and the same ruling is asked of CCEM1 for J^b g^b (§3.2 writes it out).
- **No line is added by any repair.** The split by person is a change to the stated MLP inside (1). The blockwise step, the trust-region clip and the floor rule under `blind` are inside (2). The read (3) is EL6's token for token. The W3 mask and the her-rows-only summaries are where-list items.
- **Tokens on CCEH1's footing.** I copied CCEH1's len.py unchanged to /tmp/claude-0/EM6/len.py and ran it over EL6's displays (/tmp/claude-0/EL6/el6.md), this file's displays and CCEL1's joins.md. The only comparable quantity is a ratio on one script:

  | Line set | EL6 | EM6 | Change |
  |---|---|---|---|
  | (1) inner loss | 105 | 121 | +16 (the per-person MLP; sg(ς)) |
  | (2) update | 106 | 125 | +19 (the blockwise line-search step; the floor on the real Δt) |
  | (3) read | 95 | 95 | identical |
  | **main row (`p3_form` weak or strong, `rows_other = raw`)** | **306** | **341** | **+11.4 %, longer** |
  | against CCEL1's J-ts (split only, EL6's old step) | 343 | 341 | −0.6 %, shorter |
  | **`complete` row** ((1c) + (2) + (3c), with R and R† written in full once) | CCEL1's J-tp 541 | **551** | **+1.8 %, longer** (the step; R†'s centred variance) |
  | store-on read (3st), shown, not booked | — | 435 (with (1), (2)) | — |

- **In short: three equations. The operation is longer than EL6 by 35 tokens (+11.4 %).** The write side grows by 17 % (211 → 246) and the read is unchanged. It is 2 tokens shorter than CCEL1's split-only join, and it also carries the step repair and the floor rule.

---

## The three equations (the main row; `p3_form` ∈ {weak, strong} with `rows_other = raw`)

$$
\textbf{(1) inner loss}\qquad \ell_t(W)\;=\;\tfrac12\sum_{i\in\mathcal W_t}\Big\|\big(\omega^i_t\odot m^i_t\odot\mathrm{sg}(\varsigma^i_t)\big)^{\odot\frac12}\odot\big(y^i_t-f_W(k^i_t)\big)\Big\|^2,\qquad f_W(k)=\big[\,W^{p}_2\tanh(W^{p}_1k+b^{p}_1)\,\big]_{p\in\{\circ,\bullet\}},\quad k^i_t=\mathrm{nrm}\big(\Theta_K[\,c^{w,i};\,e_{h(i)}\,]\big)
$$

$$
\textbf{(2) update}\qquad W_t\;=\;W_0+\operatorname{clip}\!\Big(\bar W_t-W_0-\Big[\bar\eta^b_t\,\operatorname{clip}_{\epsilon^b}\!\Big(\frac{\|g^b_t\|^2\,g^b_t}{\epsilon_0+\|J^b_t\,g^b_t\|^2}\Big)\Big]_{b\in\mathfrak B},\;-\tau,\;\tau\Big),\quad g^b_t=\nabla_{W^b}\ell_t(\bar W_t),\quad \bar W_t=W_0+\min\!\big(e^{-\lambda_t\Delta t^{\ell}_t},\,e^{-r_{\min}\Delta t_t}\big)\odot(W_{t-1}-W_0)
$$

$$
\textbf{(3) read}\qquad\big(\mu^r_t(\tau),\,\sigma^{2\,r}_t(\tau)\big)\;=\;\big(L\,G_\tau\,o^r_t,\ 0\big)\;\oplus\;D_\theta\Big(\mathrm{VIB}\big(\Pi[\,o^r_t;\ \bar\kappa^r_t;\ c^r_t\,]\big),\ \kappa_t,\ \varphi(\tau)\Big),\qquad o^r_t=\Big[f_{W_t}\big(\mathrm{nrm}(\Theta_Q[\,c^r_t;\,e_h\,])\big)\Big]_{h=1}^{7}
$$

### The `complete` row (EL6 × EL2's `complete`; line (2) unchanged; R and R† displayed in full once and counted)

$$
\textbf{(1c) inner loss, his targets read}\qquad \ell_t(W)\;=\;\tfrac12\sum_{i\in\mathcal W_t}\Big\|\big(\omega^i_t\odot m^i_t\odot\mathrm{sg}(\varsigma^i_t)\big)^{\odot\frac12}\odot\big(\hat y^i_t-f_W(k^i_t)\big)\Big\|^2,\quad \hat y^i_t=\big(y^{\circ i}_t;\ \langle R(y^{\bullet},m^{\bullet})\rangle^i_{\mathcal L}\big),\quad f_W(k)=\big[\,W^{p}_2\tanh(W^{p}_1k+b^{p}_1)\,\big]_{p\in\{\circ,\bullet\}},\quad k^i_t=\mathrm{nrm}\big(\Theta_K[\,c^{w,i};\,e_{h(i)}\,]\big)
$$

$$
\textbf{(3c) read}\qquad\big(\mu^r_t(\tau),\,\sigma^{2\,r}_t(\tau)\big)\;=\;\big(L\,G_\tau\,\hat o^r_t,\ (L\,G_\tau)^{\odot2}\hat v^r_t\big)\;\oplus\;D_\theta\Big(\mathrm{VIB}\big(\Pi[\,o^r_t;\ \bar\kappa^r_t;\ c^r_t\,]\big),\ \kappa_t,\ \varphi(\tau)\Big),\quad o^r_t=\Big[f_{W_t}\big(\mathrm{nrm}(\Theta_Q[\,c^r_t;\,e_h\,])\big)\Big]_{h=1}^{7},\quad (\hat o,\hat v)=\big(o^{\circ},0;\ R^{\dagger}(o^{\bullet})\big),\quad R^{\dagger}(o)=\Big(\textstyle\sum_k\hat q_k\hat g_k,\ \textstyle\sum_k\hat q_k\big(\hat g_k-\textstyle\sum_j\hat q_j\hat g_j\big)^{\odot2}\Big),\ \hat q=\tfrac{[o^{q}]_+}{\mathbf 1^{\top}[o^{q}]_+},\ \hat g_k=G_k(o^{z}),\quad R(y,v)=\Big(\tilde q,\ z_0+\textstyle\sum_k\tilde q_k\,\kappa_0\odot\tilde E_k\big(\tfrac{\varpi}{\langle\varpi\rangle_v}\odot v\odot(y-g_k)\big)\Big),\ \tilde q=\operatorname{softmax}_k\!\Big(\log\pi_k-\tfrac{\psi}{2\bar F_v}\mathbf 1^{\top}\big(\varpi\odot v\odot(y-g_k)^{\odot2}\big)\Big)
$$

### Where-list (definitions only: nothing here is a recurrence or a state-changing selection)

- **Persons.** ∘ is her and • is him, by person in every seat (EL2 §3.4). **W = (W^∘, W^•)** with W^p = (W^p_1, b^p_1, W^p_2): W^p_1 ∈ ℝ^{192×64}, b^p_1 ∈ ℝ^{192}, W^∘_2 ∈ ℝ^{65×192}, and W^•_2 ∈ ℝ^{65×192} at `rows_other = raw` or ℝ^{48×192} at `inverse`. **The state is 49,920 floats at `raw`, exactly EL6's** (shared, 256 hidden: 16,384 + 256 + 33,280; split, 2 × (12,288 + 192 + 12,480)). At `complete` it is 46,656. W₀ is the same tuple as slow parameters (the meta-learned start and resting network). nrm(x) = x / max(‖x‖₂, 10⁻⁶).
- **Blocks 𝔅 = {∘, •} × {1, 2}.** Block (p, 2) is W^p_2. Block (p, 1) is (W^p_1, b^p_1). [·]_{b∈𝔅} assembles the four block steps into one tensor of W's shape. Because the persons' parameters and output coordinates are disjoint, g^{(p,·)} depends only on person p's innovations.
- **J^b_t g^b_t** is the directional derivative, along g^b, of (1)'s weighted residual (ω ⊙ m ⊙ ς)^{½} ⊙ f_{W̄}(k^i), stacked over writers i ∈ 𝒲_t. It is a closed form of (1) and the MLP (§3.2), the same standing as ∇ under R1. The scalar ‖g^b‖² / (ε₀ + ‖J^b g^b‖²) is the exact minimiser of the Gauss–Newton model of (1) along −g^b: the Cauchy step length ‖g‖² / gᵀBg with B = JᵀJ (Nocedal and Wright 2006, ch. 4). ε₀ = 10⁻⁸ is a numerics constant.
- **η̄^b_t = σ(a^b_η(c^∘_{t−1})) ∈ (0, 1)**: four scalar heads, one per block, read from **her previous context** (CCEL3 m1: no learned step reads the bin being written). They are computed with the rates at the end of step t−1, as v7's `W.rates` is. The bias is initialised at −2.2 (η̄ ≈ 0.1); this is an initialisation, not a value chosen by loss.
- **clip_{ε^b}**, a trust region on the normalised step (CCEL2 repair (b), sharpened):
  - on the (p, 1) blocks it rescales the block step so that max_i ‖ΔW^p_1 k^i + Δb^p_1‖_∞ ≤ ε_a = 1, i.e. no writer's preactivation moves by more than one unit of tanh's linear range;
  - on the (p, 2) blocks ε = ∞, because f is linear in W₂ and the Gauss–Newton model is exact there; only the box acts.
  - ε_a is a numerics constant, never chosen by loss. Its bind share is logged.
- **clip(·, −τ, τ)** is the elementwise box on W − W₀, τ = 1: a state bound at every level, B-box.
- **λ_t = softplus(Θ_λ c^∘_{t−1}) ∈ ℝ^{384}_{>0}**: one rate per hidden unit of each person, applied to row u of W^p_1, entry u of b^p_1 and column u of W^p_2.
  - **Δt^ℓ_t** is the clock of the learned part: Δt_t on frames and on clocked gaps, and Δt_blind = 86,400 s · σ(θ_blind) on gap steps under `gap_carry = blind` (v7-6, v7-9).
  - **Δt_t** is the real step time, set by `absence_clock` as the operator row sets it.
  - **r_min** is the permanence floor's level (an operator row, never chosen here). The min(·, ·) form is v7-9's one floor rule: the floor acts on the real Δt and the blind constant replaces only the learned part (CCEL3 m3). Under `clocked`, Δt^ℓ = Δt and the factor is e^{−Δt max(r_min, λ)}, EL6's.
  - Pull off ↦ λ ≡ 0 and r_min must be "none" (else the configuration raises), as in v6.
- **Writers 𝒲_t**: v7's writers, store off: both seats' pooled closing moments per bin, up to 14 writer–bin pairs per step. y^i_t ∈ ℝ^{130} is the lived bin (v7's `lived` Y_clip, read-only, no gradient), split (y^∘; y^•). m^i_t ∈ [0, 1]^{130} is presence × validity × `k4_write` per group × `self_write`, applied once. **𝒲^p_t** (used inside J^b and in every per-block count) is the set of writers with any live channel of person p (CCEL1 m2 and CCEL2 #2: one rule, live writers only, in display and code).
- **ω^i_t = σ(Θ_ω[c^{w,i}; e_{h(i)}]) ∈ (0, 1)^{130}** (113 at `complete`) reads only the birth write context and the bin, never y^i or the innovation (G1).
- **ς^i_t**, the singular-evening factor from v8's `singular.py`, is computed **per person** from that person's innovation channels and that person's running scale. It is 1 at "off", Huber per channel at "dilute at ℓ", and v8's bounded-influence weight at "learned". It enters with no gradient, written sg(ς) (CCEL1 m3). Keep (n) replaces writer i's ω^i by 1 − (1 − ω^i)^n, S's keep code on the step's weight.
- **c^{w,i}** is the writer's stored birth write context (fp16 in v8's ring; c_w under strict K4 readings). **c^r_t** is seat r's present context from v8's `build_x` and context MLP. Under `p3_form = strong` both are the strong-form contexts (`ctx_other = inverse`, κ mask, e^him with his body inputs absent, **her rows only in every summary**).
- **Line (3)** is EL6's (v8's line (3) at store off with item 0 read from f_W and the need-query block M q left out). L is the per-person H1 path, so his rows never enter her channels through L G_τ. **W3 (EL2): under `strong`, Π's input block for his half of o is zeroed**; the labelled cost is that his own decoder correction also loses it. Under `weak` and `complete` nothing is masked.
- **`complete` only:** ŷ^• is the validity-weighted bin mean of per-frame readings R(y^•_f, m^•_f) (48 per bin; EL2 §3.2); R is v8's one frozen body map (d = 32, K = 16, `pair_only`, hash-checked) and is called detached. R†'s variance is written in centred form (one pass, fp32). It equals EL2's Σ q̂ ĝ² − ô² in exact arithmetic but does not cancel in bf16 (CCEL2 on EL2). If EM2 writes another stable form, v8's single R† is used. The stored memory carries no variance, so R†'s v^z term is 0.

---

## In words

- She keeps two small networks per conversation-pair, **one for what she does and one for what he does**. Each maps "a moment like this, and how far ahead" to what that person did that far ahead.
- When a stretch of the future has been lived, each network takes **one gradient step**. The step length is the exact best length along the gradient on the network's own linearised fit, so the step moves the memory by an amount that is set by the data and not by the network's size. That makes it large enough to learn from the first moment on. A trust region on the hidden features and a box on the whole state bound it.
- What she counts as worth fitting is learned, as in EL6: the address view (Θ_K), the per-channel weight of each kind of moment's future (ω), four step sizes (η̄), how fast each hidden unit drifts back to the population network (λ), and that population network (W₀).
- **Read:** both networks, queried with the present moment at seven horizons, give one input to the forecast of both people. Under the record's strong form, his network feeds only his own forecast's mean.
- **His raw futures move only his network.** Her network, its step, its rates and everything that reaches her context or her decoder do not depend on his raw values except through her reading of him. In the `complete` row, his network stores and returns readings in her body's coordinates, and his forecast is produced by her own generator.
- The learning-to-learn is trained by the forecast alone. The inner loss is never a term of the objective.
- **Nothing names** a situation, a behaviour, a feeling, a kind of moment or a timescale that matters.

---

Designer EM6, round EM, 2026-12-21. Slot: row EM6 of op-round-EM/00-brief.md, **test-time memory, repaired**. It deepens op-round-EL/EL6-test-time-memory.md on every objection the three EL critics made against it. The row's items:
1. split by person, so that no mask is needed for his raw futures to stay out of her recall;
2. blockwise normalisation and a clipped normalised step, alive at initialisation;
3. the `complete` row (EL6 × EL2) written;
4. the linear-corner and fixed-inner-loss comparisons booked;
5. hosted as `second = ttt` in v8.

EM1 writes v8 in parallel; §10 is the interface v8 must host.

**Read:** the EM brief (its Rules for a design followed as written); problem-core-operation.md (the decision of 2026-12-21 last); brief.md (Principles, 3 especially); report.md (the summary, the open list with its context notes through round EL, Report 137); critic-CCEL1 (EL6 in full, R1, J-ts and J-tp, the expressivity table), critic-CCEL2 (§2 EL6, §4 joins, §5 budgets), critic-CCEL3 (§1b checklist, §2.6, rulings, §5 joins, §8 context notes); EL6 in full; EL2 (the three equations, W1–W8, §2–§4, §3.6 nestings); EL1 (v7's lines, where-list v7-1 to v7-12, forward pass §2.4); ED1 for L and G_τ. **No data was opened.** For shapes I relied on what EL6 and v7 quote from training/data/README.md and loader.py: 100-ms frames; f0 is NaN when unvoiced; face zeros where no face is present. **Nothing was trained, simulated or run on data.**

**Private checks** in /tmp/claude-0/EM6/ (numpy on random tensors; **not evidence**; the text derives what each confirms):
- len.py (CCEH1's, unchanged) over em6.md, em6c.md, em6st.md, EL6's el6.md and CCEL1's joins.md (the counts above);
- chk.py:
  - (a) EL6's step at a Xavier initialisation with 14 writers: denominator ≈ 4,887; raw per-tensor gradient norms 22–27, so clip_ε = 1 binds; each step ≈ 1·10⁻⁴ (CCEL2's finding reproduced);
  - (b) the line-search step at Xavier initialisation, η̄ = 0.5, J ∈ {1, 4, 14}: the weighted inner loss falls to 12–36 % in one step; the largest preactivation move is 0.32–0.50 (the trust region ε_a = 1 does not bind); at η̄ ≈ 0.1 everything scales by 0.2;
  - (c) 500 random networks, scales and writer counts, with η̄^b drawn in (0, 1): the linearised weighted residual never grows (worst ratio 0.980);
  - (d) the linear memory with one writer: the line-search step equals NLMS exactly (a·‖k‖² = 1 to 10⁻¹²);
  - (e) person isolation: her W^∘_2 after a step is unchanged (0 to machine precision) when his targets change under per-person blocks, and moves by 2.6·10⁻³ under one normaliser pooled over both persons (the route of §2.2);
  - (f) parameter and state counts.

**Primary sources** (as in EL6 unless marked; content from memory where not checked):
- Sun et al. 2024 (TTT layers);
- Behrouz, Zhong and Mirrokni 2024/25 (Titans);
- Behrouz, Razaviyayn, Zhong and Mirrokni 2025 (Miras);
- Schlag, Irie and Schmidhuber 2021; Yang et al. 2024 (DeltaNet, Gated DeltaNet); von Oswald et al. 2023 (mesa layer);
- Finn, Abbeel and Levine 2017 (MAML); Widrow and Hoff 1960 (normalised LMS);
- **new here:** Nocedal and Wright, *Numerical Optimization*, 2nd ed. (2006), ch. 4. The Cauchy point: the minimiser of a quadratic model along −g has step length ‖g‖²/gᵀBg; checked by web search against course notes that reproduce the chapter, equation number not verified.

---

## 1. Objection table: every EL critic's objection against EL6, with the repair and where it sits

| # | Source | Objection | Repair | Where |
|---|---|---|---|---|
| 1 | **CCEL1 EL6-S1 (serious)** | One hidden layer is shared by her and his outputs, so his raw innovations move W₁ and b₁ and change her recall o^∘. No mask reaches the strong form | **Split by person:** f_W = [W^p_2 tanh(W^p_1 k + b^p_1)]_p, 192 hidden units each, at exactly EL6's state size (49,920). His raw innovations move only W^•. **And the route the split alone leaves open is closed:** the step's normaliser, clip, J_live count and ς are per person (§2.2). Test `p3.ttt_split_isolated` | (1); (2)'s blocks; where-list; §2 |
| 2 | CCEL1 EL6-S1 (second half) | EL6's objection 9 missed EL2's route: o's his half enters Π → D_θ, whose code serves her targets | W3: Π's his block zeroed under `strong`; nothing masked under `complete` (readings) | where-list; §2.3 |
| 3 | CCEL1 EL6-S1 (third half) | Under `complete`, store his targets as readings and decode by R† (J-tp, 541) | Written: (1c), (3c); 551 tokens, with the new step and the centred R† variance | §4 |
| 4 | CCEL1 EL6-S1 (labelling) | `ttt_split ∈ {shared, person}` is a fidelity item, never chosen by loss; `shared` reported as "weak form (shared hidden layer)" | Adopted. `shared` exists only under `p3_form = weak`; the configuration raises on `shared` under `strong` or `complete` | §2.4; §10 |
| 5 | **CCEL2 #1 (central)** | The normaliser (Frobenius bound ≈ 50× loose) and clip_ε = 1 make each step ≤ 2·10⁻⁴; the alive check fails at initialisation, and "reduces to GDN-λ" would be a numerical verdict | **Blockwise normalisation by the exact Gauss–Newton step length along each block's gradient** (four blocks: person × layer). It is scale-free, so it is alive at initialisation (the loss falls to 12–36 % per step at η̄ = 0.5 in chk.py (b)). It needs no carried power iteration and no safety factor, and the summed step provably does not expand the linearised innovation for any η̄^b ∈ (0, 1) (§3.1). CCEL2's power-iteration bound is kept as the arm `step_norm = block_bound` | (2); §3 |
| 6 | CCEL2 #1 (b) | Clip the normalised step, not the raw gradient | Done, sharpened: on the W₁/b₁ blocks a trust region in preactivation (ε_a = 1), where the Gauss–Newton model can fail; on W₂ none is needed (the model is exact there) beyond the box | (2); where-list |
| 7 | CCEL2 #1 (c) | Log the effective step and the innovation reduction per step; alive "clip binds on < 1 %" | Logged per block at the gate; alive conditions: clip bind < 1 % of steps; median effective step ‖ΔW^b‖/‖W^b_0‖ ≥ 10⁻³; median innovation reduction ≥ 1 % per live step (`ttt.step_alive`) | §3.3; §9.4 |
| 8 | CCEL2 #2; CCEL1 EL6-m2 | Display and code disagree on the normaliser's writer set | One rule: live writers of person p only (𝒲^p_t), in display, code and test (`ttt.live_writers_rule`) | where-list; §6 |
| 9 | CCEL2 #3 | The outer gradient through 600 inner steps: the residual-curvature term at "off" is covered only by the clip | `ttt.jac_norm` is an alive condition: spectral norm of ∂W_t/∂W_{t−1} ≤ 1.05 on the logged 10-step power iteration. If it fails, the engineering arm `alpha_grad = stop` (stop-gradient on the line-search scalar) is run and adopted only if it then passes, **never by loss** | §3.4 |
| 10 | CCEL2 #4; EL6 obj. 4 | Meta-credit ≤ 60–120 s | Kept as labelled; the L = 1,200 run booked | §8 |
| 11 | CCEL1 R1 (ruling) | The closed-form inner gradient counts inside line (2); ς enters with no gradient | Accepted; sg(ς) written in (1) (+2 tokens). The same ruling is asked for J^b g^b, the closed-form directional derivative (§3.2) | (1), (2) |
| 12 | CCEL1 EL6-m1 | The floor's half-life is a weight-space figure; function-space retention lies between e^{−rΔt} and e^{−2rΔt} | Function-space columns [T½/2, T½] beside each floor level for the harness's table, with the guaranteed upper envelope ρ̄·C(Δ) stated; test `ttt.floor_function_space` | §8.2 |
| 13 | CCEL1 EL6-m4 | With the store off, item 0 is the only memory read | Label "store off only" in v8's support table. The store join is shown at three lines (435 tokens) and **not booked** | §4.3; §10 |
| 14 | CCEL1 expressivity | First-order and uncalibrated against Kalman fast weights; no per-entry precision | A stated limit, not repaired inside three lines (precision is a fourth assignment). Calibration (mean z² per channel group) logged against C at the gate. The line-search step is second-order information along one direction only, labelled | §11 |
| 15 | CCEL1 EM6 row | Write the `f = linear` decision and the retention probe as gate rules | Written before any run (§14.2). The retention probe is a report label only and selects nothing | §14.2 |
| 16 | **CCEL3 m1** (G1) | η̄ reads c⁰_t, whose window contains the last frame of the written bin | η̄^b reads c^∘_{t−1}, computed with the rates at the end of the previous step | where-list; §6 line 24 |
| 17 | CCEL3 m2 (singular evening) | The ε-clip scales with the innovation, so at "off" a singular moment is capped (a dilute level by another name) | The raw-gradient clip is gone. At "off" a large moment moves W₂ in proportion to its innovation (line search, then the box) and moves the hidden features by at most ε_a per step in preactivation. **Bite printed beside the singular-evening row at "off"**; if the trust region or the box binds on > 0.1 % of steps at "off", ε_a (engineering) is raised and the gate re-run (EK4's rule). B-box labelled a state bound at every level | where-list; §12.2 |
| 18 | CCEL3 m3 | The floor rule under `blind` is broken (floor applied over Δt_blind) | min(e^{−λΔt^ℓ}, e^{−r_min Δt}): v7-9's one rule, displayed in (2). Test `gap.blind_floor_real_dt` extended to `ttt` | (2) |
| 19 | CCEL3 m4 | `mourn.drains` on one W is a mixed object | Relabelled for the split (§12.1): his network is his alone; her network holds what she did with him. A drain on W reaches both, so the object is still mixed. The narrower reading (his network only) becomes codable at no cost; whether it is a scope reading of the row is for the critics, and it is not drawn or chosen | §12.1 |
| 20 | CCEL3 m5 | "`ache.ages` (beyond the rates)" reads as a partial place | No-place list reads "`ache.ages`" with no qualifier; the placement sentence is separate | §12.3 |
| 21 | CCEL3 m6 (P3) | Under `strong`, his raw values shape her read through W₁ | Closed by item 1 with item 2; the row is no longer "weak on the memory's features" under `person` | §2 |
| 22 | CCEL3 §1b (G5) | "ε-clip line owed" | G5 line: at "off" no learned quantity couples a moment's size to its persistence. The rates read the context only. The line-search scalar is invariant to the innovation's overall scale. The trust region and box are numerics with bite printed | §12.4 |
| 23 | CCEL3 §1b (H1) | η̄ and λ heads logged | Logged at every level; both read c^∘_{t−1} | §12.4 |
| 24 | CCEL3 EM6 slot | The store join shown at three lines or refused | Shown at three lines ((3st), 435 tokens); not booked, because the store tier is gated after C in v8 | §4.3 |
| 25 | CCEL3 EM6 slot | The join with `rows_other = inverse` | = the `complete` row, (1c) and (3c) | §4 |
| 26 | CCEL2 joins 2 | EL6 × EL2 `complete`: his rows 48, so ω's channel weights are comparable across persons | Adopted: Θ_ω outputs 113 at `complete`; his half of the inner loss is in R's units | §4 |
| 27 | Report 137 / CCEL3 §8 (own.time) | EL6 only fades toward its population network | Kept; stance column "only fades" by construction; "moves" not representable (placement fact) | §12.1 |
| 28 | Own (new) | With the step now large, a pooled normaliser over both persons would let his network's curvature scale her step: a P3 route the split alone does not close | Per-person blocks in (2); shown in chk.py (e) | §2.2 |
| 29 | Own (new) | A Gauss–Newton step can be huge in weight space when the block's Jacobian is ill-conditioned | The (W₁, b₁) trust region bounds every writer's preactivation move; the box bounds the state; ε₀ guards zero curvature | §3.1 |

---

## 2. The split by person: what reaches her, under each row

### 2.1 Why the split closes the write route

With f_W = [f_{W^∘}; f_{W^•}], line (1) separates: ℓ = ℓ^∘(W^∘) + ℓ^•(W^•), where ℓ^p uses only person p's targets, masks, weights and ς. So g^{(∘,·)} = ∇_{W^∘}ℓ^∘ and g^{(•,·)} = ∇_{W^•}ℓ^•. One step on writer i moves W^∘ only by her innovation and W^• only by his. In EL6 the shared δ₁ = (W₂ᵀδ₂) ⊙ (1 − h²) summed both persons' δ₂ into one hidden layer. Here W₂ has no cross block, so δ₁^∘ sums her δ₂ only.

**At `f = linear` the split is vacuous.** A linear memory has no hidden layer, its output rows are written independently, and S's rows are per person already. So the GDN-λ corner (`nest.gdn_lambda`) is the same at `shared` and `person`. Only a hidden layer couples persons.

### 2.2 The routes the split alone does not close, and how each is closed

| Route from his raw values to her network or her decoder | Closed by |
|---|---|
| **N: the normaliser.** One step length pooled over both persons' blocks would make his network's curvature and gradient scale her step (chk.py (e): her W₂ moves by 2.6·10⁻³ when only his targets change) | Per-person blocks b ∈ {∘, •} × {1, 2}: her step length reads only her gradient and her Jacobian |
| **Clip.** A joint clip norm over all tensors | Per-block trust region; the box is elementwise |
| **Live count.** J_live counted over both persons' channels | 𝒲^p_t: presence and validity bits only (allowed: validity) |
| **ς at "learned" or "dilute".** One learned weight reading all 130 innovation channels, or one running scale | ς per person, from that person's channels and scale. Her ς never reads his innovation |
| **Trackers into c.** Innovation trackers (κ̄, novelty) fed to her context | Under `strong`, every tracker and summary entering x, κ̄, Π or D_θ is computed **from her rows only** (v7-10; the her-rows-only rule CCEL1 asked of EL2, applied at every singular-evening level). His innovation statistics exist only for his own ς^• scale |
| **Summaries of W.** ‖W − W₀‖, clip shares and similar quantities entering c | None enters c, x or any head at any row. They are logs only (`p3.ttt_no_state_summary`) |
| **Keys, ω, η̄, λ** | Read c_w or c^∘_{t−1}: strong-form contexts under `strong` |
| **His half of o into Π** | W3 (strong); readings (complete) |
| **L G_τ** | Per person by construction (ED1: L is the H1 path per person) |

**Test `p3.ttt_split_isolated`** (synthetic tensors; phase 0b, before `ttt`'s gate). Over a 600-frame chunk, finite differences with respect to his body channels, **with the memory not held fixed**, at every singular-evening level, every K4 reading and both `gap_carry` cells, must be exactly 0 for:
- W^∘_t at every step;
- o^∘_t;
- every input of x, κ̄, Π and D_θ;
- η̄, λ, every key and every ω.

The only exception is the path through R in c under `strong`. Under `weak` the test is reported, not required.

### 2.3 The three rows (EL2's rule; `p3_form` is decided by the record, not an operator row)

| `p3_form` | `ttt_split` | His network's targets | Π's his block | What of his raw frames reaches her network, context, address and decoder, live |
|---|---|---|---|---|
| weak | `shared` (EL6) or `person` | raw | read | raw: through the shared hidden layer (`shared`) and Π |
| **strong** (the record's accepted scope) | `person` (required) | raw | **zeroed (W3)** | R, presence, words; his stored raw futures **only as his own forecast's mean** (L G_τ o^•) |
| complete (broader than the record's scope on the value route) | `person` (required) | **readings** ⟨R(y^•)⟩ | read (readings) | **R, presence, words only** |

- **Live arm under the record's scope: `strong`**, with the split and W3 (CCEL3 ruling 1). `complete` is booked beside it and labelled "broader than the record's scope on the value route". Making `complete` the live arm would widen a decided Principle's scope, which is the operator's.
- No row is chosen by loss or by Rule A. A row that fails its implementation checks is reported "not implemented", never "worse".
- **Price of each row** against weak: ΔL_pred at 2–30 s, paired by stream, per target person, per seat, at every operator cell, never pooled over floor levels or keep criteria (EL2 §4.3 item 5). Logged as training measures, never selections:
  - the share of her NLL gain that `shared` gets from his futures;
  - the his-forecast price of W3;
  - the generator share of R† at `complete`.

### 2.4 What the split costs, stated

Her network can no longer form hidden features from what he did. Under `shared`, his futures could shape the address space in which her futures are stored. That cross-person feature learning is exactly the route the strong form forbids, so its price is measured (`shared` against `person` at weak, equal state), not bought back. Her context c still sees him through R (strong) or raw (weak), so her network's **keys** still separate moments by what he is doing. What is lost is only feature learning from his stored futures.

---

## 3. The step: alive at initialisation, bounded, non-expansive

### 3.1 The step and its property

Per block b, with weighted residual r (stacked over writers) and Jacobian J^b of √w ⊙ f with respect to W^b (w = ω ⊙ m ⊙ ς):
- g^b = −J^{bᵀ} r, so ⟨r, J^b g^b⟩ = −‖g^b‖²;
- the step −α^b g^b with α^b = ‖g^b‖²/‖J^b g^b‖² changes the linearised residual by u^b = α^b J^b g^b, which is the projection of r onto the line spanned by J^b g^b: ⟨r, u^b⟩ = ‖u^b‖² = ‖g^b‖⁴/‖J^b g^b‖².

Summing the blocks with weights η̄^b gives r′ = r − Σ_b η̄^b u^b (up to sign convention), and

‖r′‖² = ‖r‖² − 2Σ_b η̄^b‖u^b‖² + ‖Σ_b η̄^b u^b‖² ≤ ‖r‖² − (2 − Σ_b η̄^b) Σ_b η̄^b ‖u^b‖²,

by Cauchy–Schwarz. Per person there are two blocks, so Σ_b η̄^b < 2 for η̄^b ∈ (0, 1). **The linearised weighted innovation never grows, and falls strictly whenever g ≠ 0** (chk.py (c): worst ratio 0.980 over 500 random cases). This replaces EL6's bound η̄λ_GN < 1, which held only because the step was made tiny.

- **On W₂ the model is exact:** f is linear in W₂ given h, so the W₂-block step is an exact line minimisation of (1) at fixed W₁.
- **On W₁ and b₁ the model can fail** (the residual curvature Σ e·∇²f). This is where the trust region acts: no writer's preactivation moves by more than ε_a = 1 per step. Within that radius tanh′ changes by at most a bounded factor.
- **Scale:** α is invariant to the overall scale of the innovations (α(c·e) = α(e)), so the step is proportional to the innovation, as LMS is. It does not depend on the network's width or on ‖W₀‖. That is why it is alive at initialisation, where EL6's was not (chk.py (a) against (b)).
- **The linear corner:** with one writer, α = 1/‖k‖² exactly: **NLMS** (chk.py (d)). With several writers it is the steepest-descent Cauchy step on their joint fit. The GDN-λ nesting of S uses `step_norm = khat` (denominator 1, per-writer β), so it is unchanged (`nest.gdn_lambda`).
- **Zero gradient** (no live writer of a person): ‖g‖² = 0 and the numerator vanishes, so that person's step is 0 and line (2) is the decay alone.

### 3.2 The closed forms (counted inside (2) under R1)

Per person p, writers i ∈ 𝒲^p, h_i = tanh(W̄^p_1 k_i + b̄^p_1), w_i = ω_i ⊙ m_i ⊙ ς_i on p's channels:
- δ₂_i = −w_i ⊙ e_i; δ₁_i = (W̄^{pᵀ}_2 δ₂_i) ⊙ (1 − h_i²);
- g^{(p,2)} = Σ_i δ₂_i h_iᵀ; g^{(p,1)} = (Σ_i δ₁_i k_iᵀ, Σ_i δ₁_i);
- J^{(p,2)} g^{(p,2)} = [√w_i ⊙ (g^{(p,2)} h_i)]_i;
- J^{(p,1)} g^{(p,1)} = [√w_i ⊙ W̄^p_2((g_{W1} k_i + g_b) ⊙ (1 − h_i²))]_i;
- the trust-region scale for (p, 1): s = min(1, ε_a / max_i ‖α η̄ (g_{W1} k_i + g_b)‖_∞).

Each is a batched contraction. The outer backward is ordinary first-order autograd over them: no `create_graph`, no double backward. Test `ttt.jvp_closed_form` checks against autograd's `jvp` at relative error ≤ 10⁻⁵.

### 3.3 Alive at initialisation (stated from chk.py; not evidence)

At a Xavier start, unit keys and standardised targets, the cases J ∈ {1, 4, 14} give:
- at η̄ = 0.5: the weighted loss falls to 12–36 % per step; ‖ΔW₂‖/‖W₂⁰‖ is 0.34–0.95 and ‖ΔW₁‖/‖W₁⁰‖ ≈ 0.12–0.13; the largest preactivation move is 0.32–0.50 (no trust-region bind);
- at the initialised η̄ ≈ 0.1 all of this scales by about 0.2.

EL6 at the same start moved each tensor by 1·10⁻⁴ (10⁻⁵ relative). **The repaired step is three to four orders of magnitude larger and is still provably non-expansive on its model.** Whether the outer loss wants it smaller is left to η̄^b, which is learned.

### 3.4 The outer gradient across 600 steps

∂W_t/∂W_{t−1} = ρ ⊙ (I − η̄ α J^ᵀJ − (∂α/∂W) terms − η̄ α Σ e ∇²f) on the unclipped entries. The first part is a contraction on the Gauss–Newton subspace by §3.1. The ∂α term and the residual curvature are not covered by a proof. Hence:
- `ttt.jac_norm` is an alive condition (spectral norm ≤ 1.05 on a 10-step power iteration at the gate; CCEL2 #3);
- the arm `alpha_grad = stop` is the engineering fallback (§1 item 9).

v8's gradient clipping holds.

---

## 4. The `complete` row, and the store join

### 4.1 The row

- **His network stores readings:** W^•_2 ∈ ℝ^{48×192} (16 responsibility means, 32 latent means per bin). His inner targets are the validity-weighted bin means of per-frame readings R(y^•_f, m^•_f), computed once per frame and shared with the key (EL2 §3.2).
- **K4 under `complete`:** his covered groups are zeroed in v before R (EL2 W8): for the write reading under (i), and for every use under (ii) and (iii).
- **Read:** her half as in (3). His half o^• is decoded by **her own generator R†** to a 65-channel mean and mixture spread, then mapped by L G_τ. The memory carries no variance, so R†'s latent-variance term is 0. Π reads o (her raw half and his reading half) unmasked, because nothing of his there is raw.
- **Labels carried from EL2:**
  - R† of a bin-mean reading is not the mean of R† over frames (R is nonlinear), so D_θ may learn a correction from her coordinates of him to his features. That is prediction from a state held in her coordinates, not a second reading.
  - R†∘R equals the pairing reconstruction at one frame only (CCEL1 on EL2).
  - The generator share is reported.
- **ω** is 113 wide; his half of the inner loss is in R's units, decode-floor-limited (CCEL2 join 2).
- **What it represents that neither parent has** (CCEL1 J-tp): a test-time-trained memory of him that lies in her body's code, whose features of him are learned during the conversation.

### 4.2 Nestings

- `rows_other = raw` gives (1c) = (1) and (3c) = (3), bit for bit (`rows.raw_is_em6`).
- `complete` and `strong` are not nested in each other (EL2 N5): paired comparison under the fidelity rule only.

### 4.3 The store join (CCEL3's slot item): shown at three lines, not booked

With `store = on`, replayed records join 𝒲_t as extra writers. This changes no line, because 𝒲_t is a where-list set. Line (3) becomes v8's store read with item 0's value V^r_{0,t} := f_{W_t}(nrm(Θ_Q[c^r_t; e_h])) (display (3st) in /tmp/claude-0/EM6/em6st.md; 189 tokens, 435 with (1) and (2)). Under `strong`, W3 and the her-rows-only summaries apply to the store items as in v8.
- It would give hold, overlay through `cause_birth`, and `gap_replay` a site (placement facts only; nothing is wired).
- **Not booked:** v8 gates the store tier after C passes, and nothing here prices it. It is labelled "shown, store off only in every booked run" (CCEL1 m4).

---

## 5. Shapes, parameters, state and cost

### 5.1 Inputs and outputs (per stream, per 100-ms step)

| Object | Shape | Source |
|---|---|---|
| present contexts c^r_t; previous context c^∘_{t−1} | 2 × 512; 512 | v8's `build_x` + context MLP |
| writers' birth write contexts c^{w,i} | ≤ 14 × 512, fp16 | v8's ring |
| lived bins y^i, masks m^i | ≤ 14 × 130 each (≤ 14 × 113 at `complete`) | v8's `lived`; at `complete` his part from R |
| Δt_t, Δt^ℓ_t, gap flag, reset, u | scalars; operator rows | v8's schedule and `OperatorRows` |
| **output** o^r_t | 2 × 910 (2 × 791 at `complete`) | item 0 of v8's read |
| **output** (μ, σ²) | both seats' 65 channels × 7 windows × horizons | v8's read |

### 5.2 Parameters (slow, learned)

| Parameter | Shape | Count |
|---|---|---|
| W₀ (both persons) | 2 × (192 × 64 + 192) + 65 × 192 + 65 × 192 | 49,920 (46,656 at `complete`) |
| Θ_K, Θ_Q | 64 × 528 each | 67,584 |
| Θ_ω + bias | 130 × 528 + 130 (113 at `complete`) | 68,770 (59,777) |
| e_h | 7 × 16 | 112 |
| a^b_η (four step heads) | 4 × (512 + 1) | 2,052 |
| Θ_λ + bias (one rate per hidden unit of each person) | 384 × 512 + 384 | 196,992 |
| **this operation's own** | | **≈ 0.385 M** (EL6: 0.32 M; the growth is the rate head over 384 units) |
| v8's shared parts (context MLP, heads, Π, D_θ, VIB, L) | as EL6 | ≈ 0.83–0.95 M |
| R (frozen, `complete` only, not trained here) | v8's one body map | 0.24 M, frozen |
| **total trained** | | **≈ 1.21–1.34 M** |

### 5.3 State (per stream)

W: 49,920 fp32 (0.20 MB) plus the fp32 no-gradient compensated-sum carry of the same shape, used where v7-5's mask says (r·Δt < 2⁻¹⁶). At B = 64: 12.8 MB plus ≤ 12.8 MB. This is the whole carried state of the operation beyond v8's ring, trackers and normalisers; no power-iteration vector is carried.

### 5.4 Cost per frame (both persons, B = 1, forward; multiply-adds)

| Item | Count | MACs |
|---|---|---|
| writer keys | 14 × 33.8 k | 0.47 M |
| ω | 14 × 68.6 k | 0.96 M |
| per writer, both persons: forward 49.5 k, closed-form gradient ≈ 83 k, directional derivatives ≈ 37 k × 2 | 14 × ≈ 206 k | 2.9 M |
| decay, trust region, box, `comp_add` | elementwise | ≈ 0.5 M |
| reads | 2 seats × 7 bins × (33.8 k + 49.5 k) | 1.17 M |
| rates and step heads | | 0.20 M |
| **total** | | **≈ 6.2 M** |

At `complete`, add R† on the read (≈ 2.8 M) and R on his frames where `key ≠ inverse` (≈ 0.1 M): **≈ 9.1 M**. Both sit inside v7's 1.9–19 M range and inside a live 10-Hz budget.

---

## 6. Forward pass (30 lines; shapes)

```python
# B streams; persons p in {0 her, 1 him}; J<=14 writer-bin pairs; per person W1[B,192,64], b1[B,192], W2[B,Rp,192] (Rp=65; his 48 at complete); cz fp32 carry
def ttt_step(inp, sch, st, P, cfg):                                      # pure; hosted as Second='ttt' inside v8's map_step
    st = tree_where(inp.reset, P.init_state(), st)                      # a life's birth only: W <- W0, cz <- 0
    W, cz, ring, trk, nrm, lam, eta = st                                # lam [B,384], eta [B,4]: read from c0_{t-1} last step
    f, v = inputs.clean(inp.raw, inp.face_present, P.pop)               # NaN pitch, missing voice, absent face -> invalid, value 0, m = 0
    dtl, dtr = cfg.step_time(inp.dt, inp.gap, inp.u, P.theta_blind), inp.dt_real   # learned-part clock; real clock (floor)
    a = minimum(exp(-lam * dtl), exp(-cfg.r_min(inp.u) * dtr)) if cfg.pull_on(inp.u) else ones_like(lam)  # v7-9 floor rule
    Wb, cz = decay_toward(W, P.W0, a, cz)                               # per hidden unit and person; comp_add under v7-5's mask
    hd = P.heads(P.mlp(LN(P.build_x(f, v, inp, cfg))))                  # strong: kappa mask, her rows only in summaries, e_him
    rec = ring.gather(sch.pos)                                          # c_w16 [B,J,512], bin h, y [B,J,130] (his part read at complete), m
    k = nrm(P.ThK(cat(rec.cw.float(), P.e[rec.h]))); steps = []         # [B,J,64]
    om = sigmoid(P.ThW(cat(rec.cw.float(), P.e[rec.h])))                # [B,J,130|113]; birth context only (G1)
    for p in (0, 1):                                                    # unrolled; persons share nothing below
        Wp, yp, mp, wp = Wb[p], rec.y[p], rec.m[p], om[p]               # person p's channels only
        h = tanh(einsum('buk,bjk->bju', Wp.W1, k) + Wp.b1[:, None]); e = yp - einsum('bru,bju->bjr', Wp.W2, h)
        w = wp * mp * W_sing(e, nrm.scale[p], cfg, inp.u)               # sg; per-person scale; 1 at off
        g2, g1, gb, d1 = closed_grad(Wp, h, k, w, e)                    # δ2=-w e; δ1=(W2ᵀδ2)(1-h²); sums over live writers of p
        a2 = (g2**2).sum((-1,-2)) / (EPS0 + (w * einsum('bru,bju->bjr', g2, h)**2).sum((-1,-2)))
        pre = einsum('buk,bjk->bju', g1, k) + gb[:, None]               # preactivation direction per writer
        a1 = ((g1**2).sum((-1,-2)) + (gb**2).sum(-1)) / (EPS0 + (w * einsum('bru,bju->bjr', Wp.W2, pre * (1 - h*h))**2).sum((-1,-2)))
        s1 = minimum(1., cfg.eps_a / (eta[:, 2*p] * a1 * pre.abs().amax((-1,-2)) + 1e-12))   # trust region on W1,b1
        steps.append((eta[:, 2*p+1] * a2, g2, eta[:, 2*p] * a1 * s1, g1, gb))
    W1 = P.W0 + clip_elem(Wb - P.W0 - assemble(steps), cfg.tau)        # line (2): four blocks, then the box
    q = nrm(P.ThQ(cat(hd.c[:, :, None].expand(-1, -1, 7, -1), P.e.expand(B, 2, -1, -1))))  # [B,2,7,64]
    o = cat([mlp_eval(W1[p], q) for p in (0, 1)], -1).flatten(-2)       # [B,2,910] (791 at complete)
    mu, var = P.read(o, hd, inp, cfg)                                   # line (3): W3 zeroes Pi's his block under strong; (3c) decodes by R†
    lam1, eta1 = softplus(P.ThL(hd.c[:, 0])), sigmoid(P.a_eta(hd.c[:, 0]))   # used next step: read from c0_{t-1} there (CCEL3 m1)
    ring = ring.append(sch.head, ctx=(hd.c16, hd.cw16))                 # birth contexts (v8's ring, unchanged)
    trk, nrm = trk.update_by_person(e_all, rec.m, cfg), nrm.update_by_person(e_all, rec.m, dtr)   # no grad; strong: only hers reach x
    return (mu, var), (W1, cz, ring, trk, nrm, lam1, eta1)
```

**Notes.**
- Every Python branch is on a run-level flag; per-stream choices go through `tree_where`, `where` or masks.
- `e_all` is the two persons' innovations kept for the trackers. Under `strong` only her part feeds anything that enters x, κ̄, Π or D_θ.
- The "for p" loop is two unrolled calls (one fused batched call in code).
- `inner_batch = 10` (one step per second over 10 frames' writers, reads from the start-of-second W) is an engineering arm, adopted only if `ttt.batch_tolerance` passes, never by loss.

---

## 7. Training data, objective, and input validity

- **Data:** v8's, unchanged.
  - The Seamless Interaction train split, as 100-ms windows of both people through the harness's loader.
  - Per window: both people's 65 live channels (`face_bs` 52, `head_deg` 3, `voice` 9, log(1 + `stt_word_emits`)), `face_present`, Δt and gap flags, and the reset at a life's start.
  - Lives are 4–40 chained interactions with gaps drawn from the harness's law. Validation and test use the harness's split with `eval_disjoint`.
  - The loader's pair-level turn labels (`who`, `floor`, `silence_kind`, `bc_a`, `bc_b`) are never inputs (`rows.no_named_inputs`). Similar real dyadic data could enter only through the same feature pipeline; none is booked.
- **Objective:** v8's L_total and nothing else:
  - the per-horizon Gaussian NLL of both people's future features over the seven windows (μ, σ² from (3) or (3c));
  - the VIB term;
  - the K4 terms with shares (0.4, 0.2, 0.4), the word clause at factor 1 and (iii)'s two labelled forms.
  
  **The inner loss (1) is not a term of the objective.** Θ_K, Θ_Q, Θ_ω, a^b_η, Θ_λ, e_h and W₀ learn only through what later reads of W forecast, with the outer gradient through every inner step in the 60-s chunk. At `complete` his forecast is still scored on his recorded features (through R† and L G_τ). R is frozen; its L_pair was fitted in v8's pre-fit and is not in this objective.
- **No term rewards his expressions.** His future features are forecast targets, scored symmetrically with hers. The inner loss is a non-negatively weighted fit of each person's network to features already lived: whatever ω learns, it chooses what is stored, and it cannot make any change in what he does better or worse for her. No act is generated or scored.
- **Why this objective makes her state carry what brief.md asks** (EL6's argument, kept):
  - beyond the context window, the only path from a pair's earlier history to a forecast is W;
  - the likelihood pays W₀ for being a good population start, the step for moving toward this pair's regularities, the rate heads for keeping what keeps paying, and ω for storing what later forecasts can use (Principle 2: structure in a learned latent memory, nothing named);
  - the hidden features move during the conversation, so the address space is learned online.
  - **Principle 3:** under `strong`, what she stores of herself is shaped by him only as her own body reads him. Under `complete`, what she stores of him is held in her body's coordinates and read back through her generator: reading him by inverting her own generator (Yoshida and Man), now inside a memory that learns during the conversation.
- **Input validity:**
  - every channel passes v8's `inputs.clean` before any key, weight, target, reading, normaliser or step;
  - invalid frames are "not seen": NaN pitch when unvoiced, a missing voice block, absent-face zeros. They get m = 0 on that channel for every writer, value 0 with a validity bit in `build_x`, and v = 0 into R;
  - a bin with no valid frame of his writes nothing to his network at `complete` (validity weight 0);
  - no NaN reaches an innovation, g, J g, α, the decay or the read;
  - α is computed on masked quantities, and a person with no live writer gets step 0 (numerator 0), not 0/0;
  - **tests:** `ttt.nan_free` (NaN pitch at every position of a 600-frame chunk; every gradient finite and identical to the clean-masked run, both persons, both `rows_other`); `data.face_zero_is_invalid`.

---

## 8. Across gaps (labelled "synthetic gap law: shape in Δt set by construction; only the carry is scored")

### 8.1 What is carried

- On a gap step nothing is written ((2) is the decay alone).
- Per person and hidden unit, W − W₀ keeps a share min(e^{−λ_u Δt^ℓ}, e^{−r_min Δt}) of its departure, with λ read from the last context before the gap.
- **What is carried** is each person's network's departure from the population network.
- **What to carry is learnable:** which units are slow is credited by every forecast after the gap that uses them.
- **The gap law:** gaps are 0 with probability 0.1, otherwise log-uniform from 10 s to 1 day, independent of the recordings (v7-9, one gap-blind definition). So the Δt-shape is exponential by construction, and under this law the population optimum is flat in Δt.
- `gap_carry = blind` (one bounded learned constant Δt_blind on gap steps, the floor on the real Δt) is the baseline cell. It never runs live and decides nothing. Rule A compares blind with clocked per floor level, never pooled.
- **Meta-credit:** the write side is credited for what survives a gap only within the 60-s chunk (≤ 120 s in the L = 1,200 run). Rates slower than a day are "initialisation, plus the floor row, plus ≤ 120 s of pre-gap credit", labelled so; the gap-chunk gradient share is logged per rate head.
- His not returning between sessions is not representable in training (gaps are synthetic). `omission.stings` has no place here.
- Across a partner change in a chained life W is not reset; only a life's birth resets it.

### 8.2 Function-space floor columns (CCEL1 m1; for v8's half-life / one-month / one-year columns)

Under floor level r_min every unit's share ρ_u ≤ ρ̄ = e^{−r_min Δt}.
- **Guaranteed:** each unit's contribution to f_W − f_{W₀} is bounded by ρ̄ (|ΔW₂_{:u}| + |W⁰₂_{:u}| |Δa_u|), because tanh is 1-Lipschitz and bounded. So ‖Δf(ρ̄)‖ ≤ ρ̄·C(Δ), with C(Δ) the first-order envelope of the departure.
- **In the small-departure regime** the departure's bilinear terms give a function-space retention between ρ̄² and ρ̄ (higher tanh orders labelled, no shape claimed).
- **Printed beside each level:**

| Floor level | Weight-space T½ | Function-space T½ interval [T½/2, T½] | One-month share, weight [function interval] | One year |
|---|---|---|---|---|
| none | ∞ (rates only) | — | rates only | rates only |
| 1 per week | 4.85 days | [2.43, 4.85] days | ≤ 1.4·10⁻² [1.9·10⁻⁴, 1.4·10⁻²] | ≈ 0 |
| 1 per day | 16.6 h | [8.3, 16.6] h | ≈ 9·10⁻¹⁴ | 0 |
| 1 per hour | 41.6 min | [20.8, 41.6] min | 0 | 0 |

These are ceilings on what survives at each floor level, not predictions; the learned rates may forget faster. Test `ttt.floor_function_space` (synthetic tensors): ‖Δf(ρ)‖ ≤ ρ·C(Δ) holds at every ρ, and the ratio ‖Δf(ρ)‖/‖Δf(1)‖ is logged against [ρ², ρ].

---

## 9. Memory on the card and budgets

### 9.1 Memory (private arithmetic, not evidence; reserved ≈ allocated × 1.05–1.15 until phase 0's `mem.reserved`)

The run structure is v8's S-row: B = 64, L = 600, single-level checkpoints every 25 steps.
- Boundaries: 24 × (W + carry) ≈ 0.6 GB.
- Inside a segment, per step: W_{t−1}, W̄_t, bit-packed trust-region and box masks, and the writers' h, δ₁, δ₂, the preactivation direction and the two directional derivatives (≈ 14 × 1,150 floats per stream). That is ≈ 48 MB per step × 25 ≈ 1.2 GB (EL6: 1.0).

| Run (B, L) | Allocated (GiB) | Reserved, est. | Headroom with a display / headless |
|---|---|---|---|
| `second = ttt`, `person`, strong (64, 600) | 9.8–12.2 | 10.3–14.0 | ≥ 8.5 / ≥ 9.5 |
| same, K4 phase (c_w stored and read) | 10.0–12.5 | 10.5–14.4 | ≥ 8.1 / ≥ 9.1 |
| `complete` (R and R† detached, frozen) | 10.3–12.9 | 10.8–14.8 | ≥ 7.7 / ≥ 8.7 |
| long run (64, 1,200; two-level 100/25) | 10.4–13.0 | 10.9–15.0 | ≥ 7.5 / ≥ 8.5 |

**Every run fits the 24 GB card at B = 64 with ≥ 7.5 GiB headroom with a display attached.** None needs fp64, a custom `Function` or a fused kernel to be priced as stated.

### 9.2 GPU-hours, both hardware classes (private arithmetic, not evidence)

- **Data-centre** = A100-80G-class hours.
- **Home** = one 24 GB RTX 3090/4090-class card, × κ = 1.3 / 1.6 / 2.0, to be replaced by phase 0's κ̂_ttt (no fp64; many small batched products; no factor above 2.0 expected).
- **Per full run** (one epoch at v8's recipe): **3.2–6.4 (central 4.6)** (EL6: 3.0–6.0 (4.3); the directional derivatives add ≈ 7 %). `complete`: 3.5–7.0 (5.0). A gate run is 20 % of a full run.

| Block | Runs | Data-centre low–high (central) | Home at 1.3 / 1.6 / 2.0 (central) |
|---|---|---|---|
| Phase 0 additions | §10.3's tests on the card; `mem.reserved` and κ̂_ttt | 0.3–0.6 (0.45) | 0.6 / 0.7 / 0.9 |
| Gate (1 seed each) | main (`person`, strong); **`f = linear`** (equal state: d_k = 384, 2 × 65 × 384 = 49,920); **`inner = fixed`** (ω ≡ 1, Θ_Q = Θ_K); `ttt_split = shared` (weak-form reference); **`complete`**; `gap_carry = blind`; `inner_batch = 10` | 4.5–9.1 (6.5) | 8.5 / 10.4 / 13.0 |
| Full | main ×3 seeds; `f = linear` ×1; `inner = fixed` ×1; `shared` (weak) ×1; `complete` ×1; blind ×1 | 25.9–51.8 (37.2) | 48.4 / 59.5 / 74.4 |
| Long run | main, L = 1,200, two-level | 1.6–3.2 (2.3) | 3.0 / 3.7 / 4.6 |
| Evaluation | every operator-row level drawn here; carry per gap decade; route shares for strong and complete; H1 at every level; retention probe; floor columns | 1.3–2.6 (1.9) | 2.5 / 3.0 / 3.8 |
| **Full set** | | **33.6–67.3 (48.4)** | **62.9 / 77.4 / 96.7** (span 44–135; ≈ 3.2 days at 1.6) |
| **Lean set** | gates: main, `f = linear`, `inner = fixed`, blind, `complete`; full: main ×2, **`f = linear` ×1**; evaluation | **14.5–28.9 (20.8)** | **27.1 / 33.3 / 41.7** (span 19–58; ≈ 1.4 days at 1.6) |

- The lean set raises EL6's lean (≈ 18) by ≈ 2.8 data-centre hours. That buys the `complete` gate and the decisive linear comparison at full scale.
- In the lean set `inner = fixed` and `complete` are at gate scale and labelled "gate/one-seed scale".
- **For scale only, not a choice:** any set that booked EL6's lean (CCEL1's set B, ≈ 182) moves by ≈ +2.8 (≈ 185; ≈ 12.3 days at 1.6). Which runs are made is the harness's and the operator's.

---

## 10. Interface for code base v8 (EM1): what v8 must host so this file runs on it unchanged

### 10.1 `Second` protocol (EK1 §2.6, as v7 hosts it)

| Method | `ttt` |
|---|---|
| `forget(Z, cz, dt_learned, dt_real, rates, gap, …)` | W̄ = W₀ + min(e^{−λΔt^ℓ}, e^{−r_min Δt}) ⊙ (W − W₀), per hidden unit and person, through `comp_add` under v7-5's mask (fp32 carry); pull-off bit ↦ factor 1; pull off with floor > 0 raises. **Needs v8 to pass both clocks** (v7's map_step already passes `inp.dt` beside `dt`) |
| `write(Zb, wr, …)` | line (2) over v8's writers `wr` (y by person, m, ς by person, c_w, bin), four blocks, trust region, box |
| `mread(Z, q)` | o = [f_W(nrm(Θ_Q[c; e_h]))]_h, [B, 2, 910] (791 at `complete`): item 0's slot; Π's `mread` block is not used (M q left out) |
| `rates(hd)` | returns (λ [B, 384], η̄ [B, 4]) from c^∘ at the end of the step, used at the next step (CCEL3 m1) |
| `stats` | per-person innovations and masks for trackers (strong: hers only reach x); bind shares; effective step; innovation reduction; ‖W^p − W^p_0‖ per unit — **logs only** |
| `pull_means` | pull off ↦ factor 1 |
| `fast_ref`, `fast_epi`, `aux_step`, `centre`, `table_dtype` | not used (`target = td` not supported); fp32 |
| `ckpt_sizes` | single 25 at L = 600; two-level 100/25 at 1,200 |
| `u_map` | §12.1 |

### 10.2 Flags and items v8 hosts (none is an operator switch)

| Flag | Values | Kind | Rule |
|---|---|---|---|
| `second` | … , `ttt` | setting | — |
| `ttt_split` | `person`, `shared` | **fidelity item** | `shared` only at `p3_form = weak`; raises otherwise; never by loss or Rule A |
| `p3_form`, `rows_other`, `ctx_rows` | v8's (EL2/EM2) | fidelity | `strong` live arm under the record's scope; `complete` booked, labelled broader |
| `f` | `mlp`, `linear` (d_k = 384) | arm | Rule A at full scale (§14.2) |
| `inner` | `learned`, `fixed` | arm | Rule A (§14.2) |
| `step_norm` | `gn_line` (main), `block_bound` (CCEL2's power-iteration form), `gn_frob` (EL6's, test reference), `khat` (S corner) | engineering | main unless `ttt.step_alive` or `ttt.gn_nonexpansive` fails; never by loss |
| `alpha_grad` | `through` (main), `stop` | engineering | `stop` only if `ttt.jac_norm` fails on main |
| `inner_batch` | 1, 10 | engineering | `ttt.batch_tolerance` |
| `store` | off (booked); on (shown only) | — | "store off only" in the support table |
| `d_h` | 192 per person | constant | equal state with EL6 and with `f = linear` |
| ε_a, τ, ε₀ | 1, 1, 10⁻⁸ | numerics | logged; never by loss |

**Needs from v8:**
- the one R and R† (EM2's stable variance) through `harness/reading.py`;
- W3 on Π's input with his-half widths 65 (raw) or 48 (inverse);
- the her-rows-only summary rule at every singular-evening level;
- `singular.py` callable per person (per-person scale);
- v7-9's blind constant;
- the K4 masks by group on his channels;
- the ring storing lived bins by person (48 readings per bin for him at `complete`, fp16).

**Counts for v8's table:** `second = ttt`, weak or strong: 341 tokens; `complete`: 551; store on: 435 (shown, not booked).

### 10.3 Tests (code tests on synthetic tensors; not experiments; phase 0b before `ttt`'s own gate)

- **Nestings:** `nest.gdn_lambda`, `nest.gdn`, `nest.ttt_mlp`, `nest.el6` (EL6 at `shared`, `step_norm = gn_frob`, floor clock v6, η̄ from c_t; a departure test where EM6 departs from EL6), `rows.raw_is_em6`.
- **The step:** `ttt.grad_closed_form`, **`ttt.jvp_closed_form`**, **`ttt.step_alive`**, **`ttt.gn_nonexpansive`** (§3.1 on 10³ random cases, linearised residual ratio ≤ 1), `ttt.live_writers_rule`, `ttt.saved_bytes`, `ttt.bounded` (36,000 adversarial frames, box held, no NaN), `ttt.jac_norm` (alive), `ttt.batch_tolerance`.
- **Validity:** `ttt.nan_free`, `data.face_zero_is_invalid`.
- **Time and floor:** `num.slow_decay_semigroup` on W, `gap.blind_constant`, `gap.blind_floor_real_dt` (extended), `ttt.floor_function_space`.
- **Principle 3 and R:** **`p3.ttt_split_isolated`**, `p3.ttt_no_state_summary`, `p3.ctx_rows` (extended to `ttt`, map not held fixed), `reading.shared`, `decode.pair_identity`, `rdag.var_bf16` (centred variance agrees with the fp64 reference to 10⁻³ relative under bf16 inputs).
- **Rows and guards:** `rows.u`, `rows.no_place`, `g1.ttt` (ω, η̄ and λ have zero Jacobian with respect to the bin being written), `guard.ttt_*` (§12.5).
- **Card:** `perf.card_timing` (κ̂_ttt), `mem.reserved`.

### 10.4 Route registry rows for v12

T1–T5 (EL6) and T6–T7 (§12.5), each labelled "encodes no act path; broader than off; not the record's direct-effect form".

---

## 11. Comparison with existing operations

| Operation | What it keeps | Where EM6 agrees | Where EM6 differs |
|---|---|---|---|
| **Attention** | every past token, read by similarity | a content-addressed recall of what followed similar moments | constant state; nothing kept verbatim; recall generalises through hidden features learned online, not kernel similarity to stored tokens |
| **SSMs (S4, Mamba)** | a linear state with input-dependent decay | exact-in-Δt learned per-unit decay toward W₀ | the update is a curvature-normalised gradient of a learned loss through a nonlinear map, not a linear injection; the state is a function, read by evaluation |
| **Linear attention, fast weights, DeltaNet, gated delta** | an associative matrix written by outer products | **its linear corner with one writer is exactly NLMS, the delta rule**; with v8's keys and `khat`, exactly S's GDN-λ (§3.1; `nest.gdn_lambda`); at `f = linear` the person split is vacuous | the hidden layer moves online, so each person's address space is learned during the conversation; the step length is the exact Gauss–Newton length per block, generalising NLMS's 1/‖k‖² from a linear to a two-layer memory |
| **v8's map write S** | a key-addressed table with an elastic part | same writers, targets, masks, K4, singular factor, decay toward W₀, read slot; rows by person in both | S's sparse keys isolate contexts; EM6's writes generalise across contexts within a person by design and never across persons |
| **Kalman / Bayesian fast weights (v8's C, the coupling's RLS, the mesa layer)** | a posterior with per-entry precision | write by innovation; decay toward a prior | **first-order with second-order step length along one direction**: no per-entry precision, no read variance (σ² from D_θ, or R†'s spread at `complete`). A stated limit; a precision state would be a fourth assignment |
| **LSTM / GRU** | a gated vector | per-unit rates act as forget gates | the state is two networks' weights, fitted to lived futures |
| **NTM / DNC** | slots, content addressing, write heads | learned write strength (η̄, ω), content-based read | no slots or links; the write is an optimisation step, so the memory is a function |
| **TTT, Titans, Miras** | weights updated by a gradient step on an inner loss | the field this starts from | the value view is the lived future (data), so it stores forecasts, not reconstructions; writes are late; the step is the exact Gauss–Newton length per block with a preactivation trust region and a box, not a learned raw step size; decay exact over Δt and through gaps; split by person, with one person's futures in the other's body coordinates at `complete` |
| **MAML** | a learned initialisation adapted by inner steps | W₀ meta-learned; the outer gradient runs through the inner steps (first-order autograd over closed forms) | online inner steps that never end, with decay |
| **EL6 (its parent)** | one shared two-layer memory | everything in (3), the learned inner loss, the closed form | split by person; a step that moves at initialisation and is non-expansive for any η̄^b ∈ (0, 1), against a bound that kept it at 10⁻⁴; the floor on the real Δt; η̄ from the previous context |

**What it can learn that the others here cannot (stated, not shown):**
- that two moments the population network treats alike should, for this pair, be told apart in her own futures, and the same separately in his;
- at `complete`, a feature space of him learned during the conversation that lives in her body's code.

Neither a key-addressed table nor a linear fast weight can learn a new feature online. Whether this pays on Seamless is the booked `f = linear` comparison at equal state.

---

## 12. Configuration: operator rows, switches, guards (none decided; no default, none chosen, none labelled as chosen)

### 12.1 Rows this setting implements (drawn per stream where the harness draws them; settable live by the operator)

| Row | Levels (as recorded) | Code path in `ttt` |
|---|---|---|
| **The singular evening: `innovation_bound`** | off; learned; dilute at 8, 4, 2; `discount` labelled | ς per person in (1). At "off" the trust region's and the box's bite are printed beside the row (§12.2) |
| `keep_singular`, keep criterion | as v8 | keep (n): ω^i → 1 − (1 − ω^i)^n. **Keep with hold and `keep.decay` exempt: not representable** (no per-moment entry), labelled |
| **Permanence floor** | none; 1 per week; 1 per day; 1 per hour | r_min in (2) on the real Δt; function-space columns (§8.2) |
| `keep_vs_floor`, `keep_vs_drain` | as v8 | not representable, labelled |
| **The prior pull on means** (joint (pull, floor) row) | on; off; as the harness draws its cells | off ↦ factor 1; pull off with floor > 0 raises |
| **Erasing or overlaying** | erase; overlay | in place only: a write overwrites; overlay not representable at store off, labelled (it would have a site only in the store join, not booked) |
| `cause_birth`; `write_depth`; `drain_depth` | as recorded | not representable (0), labelled |
| **K4 and its readings; K4b** | D172; (i); (ii-a); (ii-b); (iii)-kept; (iii)-excluded; `k4_write` per group {0, ½, 1} at shares (0.4, 0.2, 0.4); word clause at factor 1 | m carries `k4_write` on his network's channels (his covered groups enter no inner loss; her network never reads his channels); c_w under strict readings for keys and ω; at `complete` his covered groups zeroed in v before R (EL2 W8). K4b coincides with `k4_write` at 0, with his groups still conditioning c |
| **`own.time`** | `absence_clock` raw / warped / stopped; `.sensed`; `gap_replay` budget; absence flow {moves; only fades} | Δt in (2)'s floor factor and, clocked, in the learned factor; stopped ↦ no decay across the absence; **stance: only fades, by construction; "moves" not representable** (placement fact); `gap_replay` not representable at store off; inert under `gap_carry = blind` for the learned part (a baseline, labelled) |
| **`mourn.drains`** | `partner_drain` none / rate / full; `partner_maps` one / per partner | live only: a drain moves W toward W₀ at the drawn rate. **Label:** W is two networks, one holding what he did (his alone) and one holding what she did with him; a drain on W reaches both, so the object is mixed. A drain of his network only is codable at no cost; whether that is a scope reading of this row is not decided here, and it is neither drawn nor chosen. `partner_maps` = one W per partner (an input slot); drawn in training only if phase 0 finds partner changes in chained lives |
| ϑ_N | realised; need-free; mix | **no effect** (no generator of her acts) |
| **`seek.forecast`** | off; on | **no place; every route guarded** (§12.5) |

### 12.2 The singular evening at "off": what still bounds a large moment (G5 line)

- At "off", ς ≡ 1 and nothing learned reads the moment's size.
- The W₂ step is proportional to the innovation (an exact line minimisation).
- The hidden features move by at most ε_a in preactivation per step, and the whole state stays in the box.
- Both bounds are numerics, labelled B-trust and B-box. Their bind shares at "off" are printed beside the row; if either exceeds 0.1 % of steps at "off", ε_a or τ is raised (engineering) and the gate re-run.
- Per-unit rates read the context only, so persistence is never coupled to size by a learned quantity at "off".

### 12.3 Switches with no place here

`hostile.binds`, `bond.any`, `detach`, `letgo.operator` (and `letgo.floor`), L25, L27, `protest.valued`, `ache.ages`, `omission.stings`, `attn.feeds`, `disclose.valued`, K9/Q36, `send_snippets`, the habit exponents, guests' templates, and the harness's further no-place rows. `rows.no_place` checks that none has a config entry, slot, flag or code path.
- **Placement sentence (wires nothing):** a predicted movement that does not come is written as an ordinary innovation of the lived bin, so "no place" for `omission.stings` means "not separable", not "not written".
- **Placement facts, not places:** the per-unit slow rates sit near `ache.ages`; the drain toward W₀ sits near `mourn.drains`'s recorded reading. Nothing is wired to either.

### 12.4 G1–G5 and H1–H3

- **G1:** ω reads only the birth context and bin; η̄ and λ read c^∘_{t−1}; the line-search scalar is not learned and is invariant to the innovation's overall scale. `g1.ttt` checks a zero Jacobian of ω, η̄ and λ with respect to the written bin.
- **G2:** no content-selecting gate; ω's neutral value is 1 (`inner = fixed`).
- **G3, G4:** as S (one keep code through `singular.py`, per person).
- **G5:** §12.2.
- **H1:** rate and step heads see c^∘_{t−1}; logged at every level.
- **H2, H3:** as S; hold not representable.
- **Bounds under their own names:** B-floor; B-dilute (ς); B-box; B-trust (new: the preactivation trust region).

### 12.5 `seek.forecast`: every route to the forecast handle, guarded

No part of this setting scores, ranks or chooses an act. Every guard carries the label **"encodes no act path; broader than off; not the record's direct-effect form."** v8's registry rows hold unchanged.

| Route | What it would be | Guard |
|---|---|---|
| T1 counterfactual write | an inner step with a substituted target | `write` accepts y (and at `complete` the readings) only from the read-only `lived` handle; `guard.ttt_target_lived` |
| T2 live differentiation | a forecast differentiated live through W | at run time the step runs under `no_grad`; W, g and the closed-form adjoints are private to `second/ttt.py`; `guard.ttt_no_live_grad` |
| T3 counterfactual query | f_W queried at a context with part of her substituted, for either person's network | `mread` takes only the present context from `build_x`; `guard.no_counterfactual_key` extended to Θ_Q and both persons |
| T4 rollout of W | several inner steps on imagined futures | `write` is called once per schedule step by `map_step` only; `guard.ttt_single_step` |
| T5 counterfactual Δt | the decay at a chosen Δt | Δt and Δt^ℓ only from the schedule; `guard.chain_dt` extended |
| **T6 directional derivative** (new) | J^b g reused to ask how either person's forecast moves along a chosen weight direction | the JVP is computed only inside `write`, along the inner gradient, never returned; `guard.ttt_jvp_private` |
| **T7 decode of a substituted reading** (new, `complete`) | R† applied to a chosen reading to see "the frame her body would show for him" | R† is called by the read on o^• only; v8's `guard.reading_callers` extended; `guard.ttt_rdag_caller` |

---

## 13. Ingredients (cited to the X-files), and what was left out

**Used:**
- X3 B1 (write by innovation); X3 A3 (matrix fast-weight state, the delta rule as its corner);
- X2 I15 (a step of descent on a learned energy: one per frame);
- X2 I5 and X3 D4 (population slow weights plus a per-pair fast state);
- X2 I4 and X3 B5 (a spectrum of learned timescales, per hidden unit); X3 B7 (a gap is one step, exact in Δt);
- X3 B10 (normalisation of the gain: here by the block's own Gauss–Newton curvature along the step); X3 B11 (bounded-influence weight ς);
- X3 D1 and X2 I32 (the multi-horizon likelihood of both people as the only objective);
- X1 S8 (values filled in by what followed);
- **X3 A9 (reading him through her own generator):** at `complete` his network's targets are R-readings and its read is decoded by R†;
- v8's shared machinery.

**Left out:**
- momentum (a second state, a fourth assignment);
- a learned value view Θ_V (it would mix invalid channels and move the read out of item 0's coordinates);
- a diagonal preconditioner or per-entry precision (a fourth assignment; C keeps that role);
- several inner steps per frame (unbounded compute; route T4);
- LayerNorm inside f_W;
- **CCEL2's carried power iteration** (kept only as the arm `block_bound`; the line search needs no carried state);
- cross-person blocks in the memory (the strong form forbids them; their price is measured at weak);
- the store and the need-query block in booked runs (§4.3);
- `target = td`;
- any mapping of a no-place switch onto a row.

---

## 14. Ablation predictions and decision rules (written before any run; not evidence)

### 14.1 Predictions

1. **`f = linear` against main (equal state 49,920):** if the hidden layer earns its place, the difference concentrates in moments whose context the pair has not shown before but whose structure it has (later in a life, 1–15-s horizons).
2. **`inner = fixed` against learned:** a learned ω moves the step onto channels whose futures are forecastable from the moment; the advantage grows with life length.
3. **`shared` against `person` (weak, equal state):** `shared` gains only where his futures carry features useful for hers. That gain is the strong form's price, reported per target person.
4. **`complete` against `strong`:** his forecasts lose up to the decode floor of R; hers change only through Π now reading his readings. Reported as a price, never a selection.
5. **EM6 against EL6 (at `nest.el6`):** EL6's arm stays within 10⁻³ of W₀ over a life (logged ‖W − W₀‖); EM6's departs. If EM6 still matches `f = linear` within seed spread, the verdict is about the data, no longer about the normaliser.
6. **`gap_carry = blind` against clocked:** if clocked beats blind only through frame-rate forgetting, the difference sits in the first seconds after a gap and does not grow with gap length. The report then says "carry learned, Δt-shape by construction".

### 14.2 Rules (fixed before any run; Rule A as harness v12 states it, applied only inside a Principle-3 row)

- **`f` (the linear-corner decision):**
  - at full scale, if main's ΔL_pred at 2–30 s against `f = linear` is inside the spread of main's three seeds, or the logged share of ‖ΔW‖ in W₁ is below 1 % over held-out lives, the report says "EM6 reduces to its linear corner" and Rule A keeps `f = linear` (the simpler arm keeps ties);
  - at lean scale the comparison is "gate/one-seed scale" for `inner`, and full scale for `f`.
- **`inner`:** the same form; `fixed` keeps ties.
- **`ttt_split`, `p3_form`, `rows_other`:** never by loss or Rule A (fidelity rule, §2.3).
- **Retention probe** (`ttt.retention_probe`, evaluation only): held-out early-life moments are forecast after late writes, against S. If main is worse there than its own W₀, the report labels "interference dominates beside S". It selects nothing.
- **Engineering arms** (`step_norm`, `alpha_grad`, `inner_batch`) move only on their named tests, never on loss.

---

## 15. What could reach Claude

Nothing from this file. No fixed text for Claude is proposed. No weight, rate, step, key, ω, innovation, reading, read or label from either network is written into a prompt, and the forecast handle has no public door (§12.5).

---

## 16. Open items

- **For CCEM1:** R1 extended to J^b g^b (the closed-form directional derivative counts inside (2)); the non-expansion argument of §3.1; the function-space envelope of §8.2; the token figures on its own script.
- **For CCEM2:** κ̂_ttt and the saved-bytes figure (phase 0's); whether the ε_a = 1 trust region binds at the learned η̄ on real streams (logged); whether `alpha_grad = through` passes `ttt.jac_norm`.
- **For CCEM3:** whether a drain of his network only is a scope reading of `mourn.drains` (codable at no cost; not drawn, not chosen here); the per-person `singular.py` scale under the keep criterion (G4).
- **For EM1 (v8):** §10 in full: the four step heads in `rates`, both clocks into `forget`, per-person `singular.py`, W3 at his-half widths 65 and 48, T6–T7 in the registry, the floor columns in the table, the counts 341 / 551 / 435.
- **Joins not written here:** EM6 with EL3's efference path (her emitted frames as known inputs to c, never as targets); EL5 × EM6 (three lines only with (1) folded into (2), admissible under R1).
- **Unrepresentable here, labelled:** hold, `keep.decay` exempt, `keep_vs_floor`, overlay, `cause_birth`, `gap_replay` (store off), "moves" on the absence flow, per-entry calibration.

No experiments, training or simulations were run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
