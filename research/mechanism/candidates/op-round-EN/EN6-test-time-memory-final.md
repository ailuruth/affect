# EN6: test-time memory, final (a memory whose weights learn during the conversation, split by person, with a model-exact step whose overshoot is logged and whose bounds are judged on the moments that matter)

## Count and length, first

- **Count: three display lines, the same three as EM6 and EL6:** (1) the inner loss, (2) the update, (3) the read. Line (1) is a definition, not a recurrence (CCEL1 R1), so the operation is two assignments and a read.
- **Counting convention:** CCEB1's, as CCEM1 restated it. One rule on a stacked state counts once. A recurrence, or a selection that changes state, is an equation. A ring buffer, a running normaliser, a no-gradient decayed ratio and a stated MLP are primitives. A closed form fixed entirely by a displayed line counts inside the line that uses it (R1). R counts once per setting (R2). Tokens come from CCEH1's `len.py`, copied unchanged to /tmp/claude-0/EN6/len.py and run over this file's displays and EM6's (/tmp/claude-0/EM6/em6*.md).
- **No line is added by any repair.** Two changes are on the display. The residual is named in (1) and its derivative is written in (2), as CCEM1 ruled (R4). η̄ moves inside the trust region, which gives one trust-region form (R5 b) at zero tokens. Everything else is a where-list item, a log, a run-level engineering rule or a test: W3′ per target and the keep statistic, the residual-ratio log, the shrink rule, and the flagged-moment bite rule.

| Line set | EL6 | EM6 (parent) | **EN6** | Change against EM6 |
|---|---|---|---|---|
| (1) inner loss | 105 | 121 | **127** | +6 (the residual named, r^i_t(W)) |
| (2) update | 106 | 125 | **131** | +6 (∂_{W^b} r_t(W̄_t) in place of the undefined J^b_t; η̄ inside the clip, ±0) |
| (3) read | 95 | 95 | **95** | identical |
| **main row** (`p3_form` weak or strong, `rows_other = raw`) | 306 | 341 | **353** | **+12 tokens, +3.5 %: longer** (+15.4 % against EL6). CCEM1 reckoned the same repair at +11 (352). The one-token difference is where the underbrace closes; I report my own run |
| **`complete` row = J-tp** ((1c) + (2) + (3c), R and R† written once) | J-tp 541 | 551 | **563** | **+12, +2.2 %: longer** (CCEM1: 562) |
| engineering arm `step_order = seq` ((1) + (2s) + (3)), used only if the shrink rule calls for it (§3.4) | — | — | 385 | +44 against EM6 (+12.9 %); counted as its own setting |
| store join (3st) with (1), (2): shown, not booked | — | 435 | 447 | +12 |

- **In short: three equations, 12 tokens longer than the EM6 parent (+3.5 %).** All 12 tokens are the residual that CCEM1 asked to be displayed. No other change touches a display.

---

## The three equations (main row; `p3_form` ∈ {weak, strong}, `rows_other = raw`)

$$
\textbf{(1) inner loss}\qquad \ell_t(W)\;=\;\tfrac12\sum_{i\in\mathcal W_t}\Big\|\underbrace{\big(\omega^i_t\odot m^i_t\odot\mathrm{sg}(\varsigma^i_t)\big)^{\odot\frac12}\odot\big(y^i_t-f_W(k^i_t)\big)}_{r^i_t(W)}\Big\|^2,\qquad f_W(k)=\big[\,W^{p}_2\tanh(W^{p}_1k+b^{p}_1)\,\big]_{p\in\{\circ,\bullet\}},\quad k^i_t=\mathrm{nrm}\big(\Theta_K[\,c^{w,i};\,e_{h(i)}\,]\big)
$$

$$
\textbf{(2) update}\qquad W_t\;=\;W_0+\operatorname{clip}\!\Big(\bar W_t-W_0-\Big[\operatorname{clip}_{\epsilon^b}\!\Big(\bar\eta^b_t\,\frac{\|g^b_t\|^2\,g^b_t}{\epsilon_0+\|\partial_{W^b}r_t(\bar W_t)\,g^b_t\|^2}\Big)\Big]_{b\in\mathfrak B},\;-\tau,\;\tau\Big),\quad g^b_t=\nabla_{W^b}\ell_t(\bar W_t),\quad \bar W_t=W_0+\min\!\big(e^{-\lambda_t\Delta t^{\ell}_t},\,e^{-r_{\min}\Delta t_t}\big)\odot(W_{t-1}-W_0)
$$

$$
\textbf{(3) read}\qquad\big(\mu^r_t(\tau),\,\sigma^{2\,r}_t(\tau)\big)\;=\;\big(L\,G_\tau\,o^r_t,\ 0\big)\;\oplus\;D_\theta\Big(\mathrm{VIB}\big(\Pi[\,o^r_t;\ \bar\kappa^r_t;\ c^r_t\,]\big),\ \kappa_t,\ \varphi(\tau)\Big),\qquad o^r_t=\Big[f_{W_t}\big(\mathrm{nrm}(\Theta_Q[\,c^r_t;\,e_h\,])\big)\Big]_{h=1}^{7}
$$

### The `complete` row, J-tp (EL6 × EL2's `complete`; line (2) as above; R and R† displayed once and counted)

$$
\textbf{(1c) inner loss, his targets read}\qquad \ell_t(W)\;=\;\tfrac12\sum_{i\in\mathcal W_t}\Big\|\underbrace{\big(\omega^i_t\odot m^i_t\odot\mathrm{sg}(\varsigma^i_t)\big)^{\odot\frac12}\odot\big(\hat y^i_t-f_W(k^i_t)\big)}_{r^i_t(W)}\Big\|^2,\quad \hat y^i_t=\big(y^{\circ i}_t;\ \langle R(y^{\bullet},m^{\bullet})\rangle^i_{\mathcal L}\big),\quad f_W(k)=\big[\,W^{p}_2\tanh(W^{p}_1k+b^{p}_1)\,\big]_{p\in\{\circ,\bullet\}},\quad k^i_t=\mathrm{nrm}\big(\Theta_K[\,c^{w,i};\,e_{h(i)}\,]\big)
$$

$$
\textbf{(3c) read}\qquad\big(\mu^r_t(\tau),\,\sigma^{2\,r}_t(\tau)\big)\;=\;\big(L\,G_\tau\,\hat o^r_t,\ (L\,G_\tau)^{\odot2}\hat v^r_t\big)\;\oplus\;D_\theta\Big(\mathrm{VIB}\big(\Pi[\,o^r_t;\ \bar\kappa^r_t;\ c^r_t\,]\big),\ \kappa_t,\ \varphi(\tau)\Big),\quad o^r_t=\Big[f_{W_t}\big(\mathrm{nrm}(\Theta_Q[\,c^r_t;\,e_h\,])\big)\Big]_{h=1}^{7},\quad (\hat o,\hat v)=\big(o^{\circ},0;\ R^{\dagger}(o^{\bullet})\big),\quad R^{\dagger}(o)=\Big(\textstyle\sum_k\hat q_k\hat g_k,\ \textstyle\sum_k\hat q_k\big(\hat g_k-\textstyle\sum_j\hat q_j\hat g_j\big)^{\odot2}\Big),\ \hat q=\tfrac{[o^{q}]_+}{\mathbf 1^{\top}[o^{q}]_+},\ \hat g_k=G_k(o^{z}),\quad R(y,v)=\Big(\tilde q,\ z_0+\textstyle\sum_k\tilde q_k\,\kappa_0\odot\tilde E_k\big(\tfrac{\varpi}{\langle\varpi\rangle_v}\odot v\odot(y-g_k)\big)\Big),\ \tilde q=\operatorname{softmax}_k\!\Big(\log\pi_k-\tfrac{\psi}{2\bar F_v}\mathbf 1^{\top}\big(\varpi\odot v\odot(y-g_k)^{\odot2}\big)\Big)
$$

### The engineering arm `step_order = seq` (line (2) only; used only if the shrink rule calls for it, §3.4)

$$
\textbf{(2s) update}\qquad W_t\;=\;W_0+\operatorname{clip}\!\Big(\bar W_t-W_0-\big[\Delta^b_t\big]_{b\in\mathfrak B},\;-\tau,\;\tau\Big),\quad \Delta^b_t=\operatorname{clip}_{\epsilon^b}\!\Big(\bar\eta^b_t\,\frac{\|g^b_t\|^2\,g^b_t}{\epsilon_0+\|\partial_{W^b}r_t(\bar W^{<b}_t)\,g^b_t\|^2}\Big),\quad g^b_t=\nabla_{W^b}\ell_t(\bar W^{<b}_t),\quad \bar W^{<b}_t=\bar W_t-\big[\Delta^{b'}_t\big]_{b'<b},\quad \bar W_t=W_0+\min\!\big(e^{-\lambda_t\Delta t^{\ell}_t},\,e^{-r_{\min}\Delta t_t}\big)\odot(W_{t-1}-W_0)
$$

The block order within each person is (p, 1) and then (p, 2). The persons' blocks are disjoint, so their order between persons does not matter. (2s) is the same rule as (2), applied block by block. Each block's gradient and directional derivative are taken at the state its earlier blocks have already moved (one block Gauss–Seidel sweep per step). It adds no parameter and no state.

### Where-list (definitions only: nothing here is a recurrence or a state-changing selection)

- **Persons.** ∘ is her and • is him, by person in every seat. **W = (W^∘, W^•)**, with W^p = (W^p_1, b^p_1, W^p_2):
  - W^p_1 ∈ ℝ^{192×64} and b^p_1 ∈ ℝ^{192};
  - W^∘_2 ∈ ℝ^{65×192};
  - W^•_2 ∈ ℝ^{65×192} at `rows_other = raw`, or ℝ^{48×192} at `complete`.
  - The state is 49,920 floats at `raw` (46,656 at `complete`), unchanged from EM6. W₀ is the same tuple as slow parameters: the meta-learned start and the resting network. nrm(x) = x / max(‖x‖₂, 10⁻⁶).
- **Blocks 𝔅 = {∘, •} × {1, 2}.** Block (p, 2) is W^p_2, and block (p, 1) is (W^p_1, b^p_1). [·]_{b∈𝔅} assembles the four block steps into one tensor of W's shape.
- **r^i_t(W)**, named in (1), is writer i's weighted residual, and r_t stacks it over the writers. **∂_{W^b} r_t(W̄_t) g^b_t** is its Jacobian–vector product along g^b, taken at W̄_t. It is fixed by (1) and the stated MLP, and adds no parameter and no state, so it counts inside (2) (CCEM1 R4). The scalar ‖g^b‖²/(ε₀ + ‖∂r g^b‖²) is the exact minimiser of the Gauss–Newton model of (1) along −g^b: the Cauchy step length ‖g‖²/gᵀJᵀJg (Nocedal and Wright 2006, ch. 4; re-derived by CCEM1, R5). ε₀ = 10⁻⁸ is a numerics constant.
- **η̄^b_t = σ(a^b_η(c^∘_{t−1})) ∈ (0, 1)**: four scalar heads, one per block, read from her previous context (G1). They are computed with the rates at the end of step t − 1. The bias is initialised at −2.2 (η̄ ≈ 0.1). That is an initialisation, not a value chosen by loss.
- **clip_{ε^b}**: one trust-region form, applied to the **actual** block step η̄^b·(Cauchy step) (R5 b repaired; the display and the code now agree):
  - on the (p, 1) blocks it rescales the block step by s^p = min(1, ε_a / max_i ‖ΔW^p_1 k^i + Δb^p_1‖_∞), so no writer's preactivation actually moves by more than ε_a;
  - on the (p, 2) blocks ε = ∞, because f is linear in W₂ and the Gauss–Newton model is exact there; only the box acts.
  - **Why η̄ inside:** the actual preactivation move is what sets the model's error. With η̄ outside, the clip would bind on a large moment even when the learned step is small, which would dilute large moments by an engineering bound (§4).
  - ε_a = 1 at the start. It is a numerics constant that moves only under the rules of §3.4 and §4, never by loss.
- **clip(·, −τ, τ)** is the elementwise box on W − W₀, τ = 1 at the start (B-box). It is a projection applied **after** the step: the non-expansion property of §3.1 holds before the box, and the box's effect is logged separately (R5 a).
- **λ_t = softplus(Θ_λ c^∘_{t−1}) ∈ ℝ^{384}_{>0}**: one rate per hidden unit of each person, applied to row u of W^p_1, entry u of b^p_1 and column u of W^p_2.
  - **Δt^ℓ_t** is the clock of the learned part: Δt_t on frames and on clocked gaps, and Δt_blind = 86,400 s · σ(θ_blind) on gap steps under `gap_carry = blind`.
  - **Δt_t** is the real step time, set by `absence_clock` as the operator row sets it.
  - **r_min** is the permanence floor's level. It is an operator row, never chosen here. The min(·, ·) is v8-13's one floor rule.
  - Pull off maps to λ ≡ 0, and then r_min must be "none", or the configuration raises.
- **Writers 𝒲_t**: v8's writers, store off. These are both seats' pooled closing moments per bin, up to 14 writer–bin pairs per step.
  - y^i_t ∈ ℝ^{130} is the lived bin (read-only, no gradient), split (y^∘; y^•).
  - m^i_t ∈ [0, 1]^{130} is presence × validity × `k4_write` per group × `self_write`, applied once.
  - 𝒲^p_t is the set of writers with any live channel of person p (live writers only, in display, code and test).
- **ω^i_t**: σ(Θ_ω[c^{w,i}; e_{h(i)}]) ∈ (0, 1)^{130} (113 at `complete`), then the keep code (n^{p,i}): ω^{p,i} → 1 − (1 − ω^{p,i})^{n^{p,i}} per person.
  - **n^{p,i} is set by the keep flag of writer i's moment (▲ r10 closed, W3′ (c) as ruled by CCEM3 ruling 3).** Under criterion `common` there is one flag per moment for both persons. Under `strong` and `complete` that flag reads **`keep_ch`: her QC-clean channels' standardised surprise plus his surprise in her body's coordinates.**
    - At `strong`, his part is the standardised distance between R's reading of his recorded frame at t + 0.1 s and R's reading of his forecast mean, computed under no_grad inside `keep_flag` only (route D19, EN2's).
    - At `complete`, his part is the standardised innovation of his reading rows.
    - Under `weak` the flag reads every channel raw, as before.
    - Under criterion `own` each person's writers take that person's own flag: hers from her channels, his from his own statistic (raw at `strong`, which reaches only his own network; in reading units at `complete`).
  - The keep flag is a primitive of the harness (`keep_flag`), not a line. ω never reads y^i or the innovation of the bin being written (G1).
- **ς^i_t**, the singular-evening factor from `singular.py`, is computed per person from that person's innovation channels and that person's running scale. It is 1 at "off", Huber per channel at "dilute at ℓ", and the bounded-influence weight at "learned". It enters with no gradient (sg).
- **c^{w,i}** is the writer's stored birth write context (fp16 in v9's ring; c_w under strict K4 readings). **c^r_t** is seat r's present context from `build_x` and the context MLP. Under `strong` and `complete` both are strong-form contexts. That means `ctx_other = inverse`, the κ mask, e^him with his body inputs absent, and **her rows only in every summary and tracker** (W3′ (a)).
- **Line (3)** is EM6's, token for token. L is the per-person H1 path. **Π → VIB → D_θ is evaluated per target person (`dec_code = per_target`, W3′ (b)) under `strong`.** Code° (his half of o zeroed in Π's input) serves her targets and every exported reader. Code• (unmasked) serves his targets only, as the record's scope permits. EM6's single mask (his half zeroed for every target, "his own decoder correction also loses it") is kept as a gate diagnostic, `dec_code = shared_masked`. Under `weak` and `complete` nothing is masked, because at `complete` nothing of his in o is raw.
- **`complete` only:** ŷ^• is the validity-weighted bin mean of per-frame readings R(y^•_f, m^•_f), 48 per bin. R is v9's one frozen body map (d = 32, K = 16, hash-checked) and is called detached. R† uses the centred variance, with G_k's last layer in fp32 output (EN2's repair of CCEM1 R10 on EM2, taken from v9's single R†). The stored memory carries no variance, so R†'s latent-variance term is 0.

---

## In words

- She keeps two small networks per conversation-pair, **one for what she does and one for what he does**. Each maps "a moment like this, and how far ahead" to what that person did that far ahead.
- When a stretch of the future has been lived, each network takes **one step**. The step's length is the exact best length along the gradient on the network's own linearised fit, so it is set by the data and not by the network's size. A trust region on the hidden features and a box on the whole state bound it.
- **New in this round:** every step's actual effect is measured. After the step, the memory is re-evaluated on the moments it just wrote. If its fit got worse more often than a fixed share of the time, the step rule is changed (blocks in order, then a smaller trust region) before any full run. The bounds that keep a step small are judged on the moments where a large step matters: the ones the keep statistic flags, and the largest innovations. They are not judged on ordinary moments, where they never bind.
- What she counts as worth fitting is learned: the address view (Θ_K), the per-channel weight of each kind of moment's future (ω), four step sizes (η̄), how fast each hidden unit drifts back to the population network (λ), and that population network (W₀).
- **Read:** both networks, queried with the present moment at seven horizons, give one input to the forecast of both people. Under the record's strong form, his network feeds his own forecast's mean, and his half of the shared code feeds his own forecast's correction only. Her forecasts and every reader see code with his half zeroed.
- **His raw futures move only his network.** Her network, its step, its step weight, its rates and everything that reaches her context or her decoder depend on his raw values only through her body's reading of him. That now includes the keep statistic that sets how strongly a moment is written.
- The learning-to-learn is trained by the forecast alone. The inner loss is never a term of the objective.
- **Nothing names** a situation, a behaviour, a feeling, a kind of moment or a timescale that matters.

---

Designer EN6, round EN, 2026-12-22. Slot: row EN6 of op-round-EN/00-brief.md, **test-time memory, final**. It deepens op-round-EM/EM6-test-time-memory-repaired.md on every objection the three EM critics made against it. The row's items:
1. the r10 route to her step weight closed (W3′ per target);
2. a residual-ratio log and a shrink rule for the joint step;
3. the bites at "off" judged on keep-flagged moments;
4. the residual shown in line (2) (CCEM1 ruling, +11 tokens; +12 on my run);
5. the `complete` row and J-tp;
6. hosted as `second = ttt` in v9.

EN1 writes v9 in parallel; §11 is the interface v9 must host. EN2 owns W3′ and route D19; this file uses them as EN2 defines them and hands back the ttt-specific items.

**Read:** the EN brief (its Rules for a design followed as written); problem-core-operation.md (the decision of 2026-12-21 last); brief.md (Principles, 3 especially); report.md (the summary, the open list with its context notes through round EM, Report 138); critic-CCEM1 (rulings R4, R5; EM6 in full; J-ta; expressivity), critic-CCEM2 (interface items 2, 4, 13; §6 EM6; §9 joins; §11 slots), critic-CCEM3 (§1b checklist; §2.2 on the keep statistic; §2.6 EM6; rulings 3, 9, 12; §5 joins; §8 notes); EM6 in full; EM2's W3′ (a)–(d) and `keep_ch`; EM1's H6 row, v8-13, B.8 and B.10. **No data was opened.** For shapes I relied on what EM6 and v8 quote from training/data/README.md and loader.py: 100-ms frames; f0 is NaN when unvoiced; face zeros where no face is present. **Nothing was trained, simulated or run on data.**

**Private checks** in /tmp/claude-0/EN6/ (numpy on random tensors; **not evidence**; the text derives what each confirms):
- `len.py` (CCEH1's, unchanged) over en6.md, en6c.md, en6seq.md and EM6's em6.md, em6c.md, em6st.md: the counts above.
- `chk.py`: one person's network (192 hidden, 65 outputs, 1–14 writers, random weights in [0.05, 1]), Xavier start, 300 random cases per cell. It compares the actual (not linearised) weighted-residual ratio after a joint step (2) and after an ordered step (2s), at innovation scales 1, 3 and 10, with η̄ = 0.5 or 0.9 and ε_a ∈ {1, 2, 4, 8}:
  - joint, ε_a = 1: ratio > 1 in 0–0.7 % of cases (largest 1.15), only at η̄ = 0.9;
  - joint with ε_a raised at scale 10: ratio > 1 in 18 % (ε_a = 2), 64 % (4) and 82 % (8) of cases, largest 5.95;
  - ordered (2s): ratio > 1 in no case at any ε_a, largest 0.89;
  - the trust region at ε_a = 1 binds in 0–2 % of cases at scale 1, 73–100 % at scale 3 and 100 % at scale 10.
  
  The check confirms the shape of three claims in §3–§4: (i) the joint step's overshoot comes from the two blocks moving together; (ii) raising ε_a so that "off" stays off is safe in the ordered form and not in the joint form; (iii) the trust region's bite concentrates on large moments, so a rule over all steps cannot see it. None of these is a figure for Seamless.

**Primary sources** (as in EM6, plus those marked new; content from memory where not checked):
- Sun et al. 2024 (TTT layers); Behrouz, Zhong and Mirrokni 2024/25 (Titans); Behrouz, Razaviyayn, Zhong and Mirrokni 2025 (Miras);
- Schlag, Irie and Schmidhuber 2021; Yang et al. 2024 (DeltaNet, Gated DeltaNet); von Oswald et al. 2023 (mesa layer);
- Finn, Abbeel and Levine 2017 (MAML); Widrow and Hoff 1960 (normalised LMS);
- Nocedal and Wright, *Numerical Optimization*, 2nd ed. (2006), ch. 4: the Cauchy point and trust regions;
- **new:** S. J. Wright, "Coordinate descent algorithms", *Mathematical Programming* 151 (2015): block coordinate descent, the frame for (2s) (from memory; not checked);
- **new, for the step left out:** Levenberg (1944) and Marquardt (1963), damped Gauss–Newton (from memory); Armijo (1966), backtracking (from memory).

---

## 1. Objection table: every EM critic's objection against EM6, with the repair and where it sits

| # | Source | Objection | Repair | Where |
|---|---|---|---|---|
| 1 | **CCEM1 EM6-S1 (serious)**; CCEM3 ruling 3 | Route r10: keep (n) sets ω^i by a per-moment flag that, under `common`, pools both persons' raw surprise, so W^∘ depends on his raw frame at every keep level. `p3.ttt_split_isolated` did not run over keep levels × criterion | **W3′ (c) as CCEM3 ruled:** under `strong` and `complete` the flag reads `keep_ch`, her channels plus his surprise through R (D19 at `strong`; reading innovations at `complete`). `keep_stat_rows = hers` is kept as a labelled value ("broader than Principle 3: his surprise leaves the common criterion"), reported beside, never the only form under the live arm. **Isolation test `p3.her_state` (the one name; `p3.ttt_split_isolated` an alias)** runs at every singular-evening level × keep level × criterion × hold × floor level × K4 reading × `gap_carry` cell, memory not held fixed. `p3.keep_stat_through_R` is extended to the ttt keep code | where-list (ω, n); §2 |
| 2 | **CCEM1 EM6-m1 (R4)**; Report 138 | J^b is undisplayed: the object it differentiates is not named in (1) | r^i_t(W) named by an underbrace in (1); ‖∂_{W^b} r_t(W̄_t) g^b_t‖² in (2). +12 tokens on my run (353; CCEM1: 352). `complete` 563 | (1), (2) |
| 3 | CCEM1 R5 (a); EM6-m2 | The box is a projection, so non-expansion holds before the box only | Stated so in §3.1. `ttt.gn_nonexpansive` tests the pre-box step. The box's own effect is a separate log (ρ against ρ̃, §3.3) | §3.1, §3.3 |
| 4 | CCEM1 R5 (b); EM6-m2 | The display had η̄ outside clip_ε, §3.2 had it inside; they bind at different moves | **One form: η̄ inside**, a trust region on the actual move, in display, where-list, code and test. It is the less diluting of the two at "off" (§4.1) and the one that bounds the model's actual error. 0 tokens | (2); where-list; §7 line 21 |
| 5 | CCEM1 EM6-m3 | The function-space interval [T½/2, T½] is not guaranteed | Labelled "small-departure heuristic; the ceiling ρ̄·C(Δ) is the guarantee". `ttt.floor_function_space` logs the share of streams whose ratio falls outside [ρ̄², ρ̄] | §9.2 |
| 6 | CCEM1 expressivity | Several writers: Cauchy point, not C's joint least squares. The writer-span Gauss–Newton step is a possible deepening | Stated in §12. The writer-span step (`step_norm = span_gn`, a ≤ 14 × 14 damped solve per person, still inside (2) under R1) is described and **not booked**: its damping constant would be a new numerics choice at the centre of the step, and it moves the operation toward C's role. It is offered to EN1 as an unbooked arm | §12; §14 |
| 7 | **CCEM2 §6 (main)** | W₁ and W₂ step together, and h can move by ≈ 0.76 at ε_a = 1, so the W₂ step computed at the old h can overshoot | **Residual-ratio log:** per person and step, the actual weighted-residual ratio after the step, before the box (ρ̃) and after it (ρ), over the same writers (§3.3). **Shrink rule** (§3.4), written before any run, never by loss: if ρ̃ > 1 on more than 1 % of live steps or of flagged moments, per person, then **rung 1** is `step_order = seq`, (2s) (CCEM2's alternative, W₁ first and W₂ at the recomputed h); **rung 2** halves ε_a, at most twice; **rung 3** is `step_norm = block_bound`, labelled | §3.3–§3.4; (2s) |
| 8 | CCEM2 item 4; CCEM3 EM6 m1 | EM6 kept the shared-mask cost (W3 zeroes his half of o for his own targets too), against EM2's per-target code | **`dec_code = per_target` (W3′ (b))** in ttt's read. `complete` is priced against `strong` with per_target. `shared_masked` is a gate diagnostic on his targets in the full set (`dec.her_targets_equal` extended to ttt: bit-identical on her targets) | where-list; §5.2; §10.2 |
| 9 | CCEM2 item 13 | EM1's H6 described a power iteration with a clip relative to ‖W₀‖. Test named `ttt.step_alive` here and `ttt.alive_step` there. EM1 lacked per-person `singular.py`, the four step heads and T6–T7 | §11 gives v9's H6 row in full. One name, **`ttt.step_alive`**, with `ttt.alive_step` as an alias. Per-person `singular.py`, the four step heads, `keep_ch`, the ratio log, the flagged-moment logs and routes T6–T9 are handed to EN1 | §11 |
| 10 | CCEM2 item 2 | One function, three names | ttt calls v9's one Principle-3 function. Its test is `p3.her_state`, extended to ttt (item 1) | §2.3; §11.3 |
| 11 | CCEM2 §9 | "v8's S as EM6's linear corner is not identical unless step size and decay coincide" | Both statements are kept, each where it holds. **Exact by flags:** `f = linear`, `key_map = kron_sparsemax`, `step_norm = khat`, S at S ≡ 0 gives GDN-λ (`nest.gdn_lambda`; CCEM1 ✓). **The comparison arm `f = linear`** (gn_line step, Θ_K keys) is a delta-rule memory of S's kind, never reported as S. `ttt.linear_is_S` logs the distance when only some flags coincide | §5.3; §12 |
| 12 | CCEM2 §6 (gaps) | The flat optimum under the synthetic gap law pushes λ ≪ 10⁻⁵: carry with a Δt-shape set by construction | Label beside the gap results: "λ below 10⁻⁵ s⁻¹ is carry whose Δt-shape is set by construction; not a defect". The share of units below it is logged per rate head | §9.1 |
| 13 | CCEM2 §11 (EN6 slot) | Step names unified; per-person `singular.py` handed to EN1 | Items 7 and 9 | §11 |
| 14 | **CCEM3 §2.6 (serious); ruling 12** | At "off" the trust region's and box's bites were judged on "> 0.1 % of steps". Singular moments are rarer than that, so B-trust could bind on every one of them and still pass: "off" would quietly be a dilute level on hidden features | **Bites judged on flagged moments F^p** (§4.2): the moments the keep statistic flags at the top keep level under each criterion (computed as a log at every keep level, "off" included), together with the top 0.1 % by person p's standardised innovation norm. The share of F^p on which B-trust or B-box binds, and the mean shrink there, are printed beside the singular-evening row at "off", per person and per `p3_form`. If either share exceeds 1 %: the **raise path** (§4.3). If no raise passes: the row at "off" is printed "bounded on hidden features at ε_a = …" (or "in state at τ = …") for this setting, a labelled placement, not a level | §4 |
| 15 | CCEM3 §7 (EN6 slot) | "A raise path for ε_a and τ that keeps `ttt.gn_nonexpansive`" | `gn_nonexpansive` holds on the model at every ε_a (§3.1). What a raise can break is the actual ratio, so the raise path is bounded by the shrink rule. **Precedence:** a step setting that fails the ratio rule is not implemented at any level. Among those that pass, the one with the smallest bite at "off" is used. The raise is tried in the joint form, then in the ordered form (2s). The private check suggests that (2s) is where a raise is safe | §4.3 |
| 16 | Own (new) | CCEM2's shrink (ε_a down) and CCEM3's raise (ε_a up) pull the same constant opposite ways | The precedence in row 15, plus the ladder's ordering: shrink first by changing the block order, which shrinks nothing, and only then by ε_a | §3.4; §4.3 |
| 17 | CCEM3 §2.6 m2 | `own.time`: λ is read from the last context before the gap, so the last pre-gap moment sets the whole absence's rates | Placement fact beside the `own.time` row (§13.1); logged per gap decade | §9.1; §13.1 |
| 18 | CCEM3 §2.6 m3 | Pull off sets λ ≡ 0, so at (pull off, floor none) the memory forgets only by overwriting | Label beside the joint (pull, floor) row | §13.1 |
| 19 | CCEM3 §2.6 m4 | Keep (n) under per-person ς: keep results should be per person and per `p3_form` | n^{p,i} per person (one flag under `common`; each person's own under `own`); keep results reported per person, per criterion and per `p3_form`, never pooled (G4) | where-list; §13.1; §15 |
| 20 | **CCEM3 ruling 9** | Is "drain his network only" a scope reading of `mourn.drains`? Yes | **`drain_scope` ∈ {both networks; his network only}**, a scope sub-row tabulated beside `drain_depth`. Both networks is the neutral scope under per-partner W; his network only is narrower; both are mixed objects under one W. Live only, not drawn, no default | §13.1 |
| 21 | CCEM3 §1b (G5) | G5 line: bite on the wrong denominator | G5 restated on flagged moments (§4.4) | §4.4 |
| 22 | CCEM3 §2.1 item 5 (EM1's B.8) | B.8's "weak on the memory's features unless J-tp" is stale | v9 B.8 text for ttt: "strong with `ttt_split = person` and W3′ (a)–(c); `shared` exists only at weak; `complete` = J-tp, booked, labelled broader" | §11.4 |
| 23 | CCEM3 §2.1 item 6 | Route rows T6–T7 owed | T1–T7 carried. New: **T8** (the ratio log's re-evaluation) and **T9** (offline screening at substituted numerics constants), each guarded and labelled. D19 is EN2's and is used here only inside `keep_flag` | §13.5 |
| 24 | CCEM3 §7 (slot) | Store join priced, or kept shown only | Kept **shown only** (447 tokens): v9 gates the store tier after C passes, and pricing it here would book an untested tier | §5.4 |
| 25 | CCEM1 J-ta; CCEM3 §5 join 2 | J-ta (EM3's act on EM6) and EM6 with the per-target code | The per-target code is now the main strong row (no line change). J-ta: (2) is this file's (2), and (1·ta) takes the same underbrace (≈ +12, about 678 on my reckoning). EN3 owns J-ta's display, count and price; ϑ_N's levels are not touched here | §5.3; §11 |
| 26 | Report 138 (EN6 row) | Hosted as `second = ttt` in v9 | §11: protocol, flags, needs, tests, H6 text, counts 353 / 563 / 385 / 447 | §11 |
| 27 | Own (new) | The ratio log is a forward of the memory after the write; screening at a raised ε_a is a counterfactual write | Guards T8, T9 (§13.5): logs only and evaluation only, read by the engineering rules alone | §13.5 |

**Every objection the three EM critics made against EM6 has a repair above. None adds a line; one adds 12 tokens.**

---

## 2. Principle 3: W3′ per target inside the test-time memory

### 2.1 What the split closed, and what it did not

The split by person makes (1) separable: ℓ = ℓ^∘(W^∘) + ℓ^•(W^•), so g^{(∘,·)} reads only her innovations. Per-person blocks keep his curvature out of her step length. That closes the inner gradient and the step length.

The **step weight** ω^{∘,i} was still open. It passes through the keep code 1 − (1 − ω)^n, and n is a per-moment flag. Under criterion `common` the flag pooled both persons' raw surprise (EM2's route r10, found by its defining test). So her network's write strength depended on his raw frame at every keep (n) level. That is CCEM1's EM6-S1.

### 2.2 The repair, and why it is the faithful form and not the narrowest one

- **Under `strong` and `complete` the flag reads `keep_ch`:** her channels' surprise plus his surprise in her body's coordinates (CCEM3 ruling 3; EN2 hosts the statistic). His raw frame reaches her step weight **only through R**, which Principle 3 permits: she reads him through her own body.
- **Why not "her channels only"** (EM2's first repair, CCEM1's suggestion): by the record, `common` keeps a moment by the pair's joint surprise, so a moment can be singular because of what he did. Removing his surprise would make `common` mean "her surprise" under the live arm, close to `own`. A fidelity flag would then decide what a drawn operator column means live. `keep_stat_rows = hers` stays a labelled, reported value.
- **His network** takes the same flag under `common`. Under `own` it takes his own statistic, which reaches only his own network and through it only his own forecast.
- **Cost:** the flag is computed once per moment by the harness. Under `strong` it adds two R evaluations at t + 0.1 s (≈ 0.03 M MACs), under no_grad.

### 2.3 Routes from his raw values to her network or her decoder, and how each is closed (updated)

| Route | Closed by |
|---|---|
| Inner gradient (shared hidden layer) | the split by person (EM6) |
| N: a step length pooled over persons | per-person blocks (EM6) |
| Joint clip; joint live count | per-block trust region; elementwise box; 𝒲^p_t from presence and validity bits |
| ς at "learned" or "dilute" | ς per person, from that person's channels and scale |
| **r10: the keep flag sets ω^{∘,i}** | **`keep_ch` (W3′ (c)): her channels + his surprise through R** |
| Trackers into c (κ̄, novelty, summaries) | her rows only under `strong` and `complete` (W3′ (a)) |
| Summaries of W (‖W − W₀‖, bind shares, **ρ, ρ̃, s^p**) | logs only; none enters c, x or any head (`p3.ttt_no_state_summary`, extended to the new logs) |
| Keys, ω's sigmoid, η̄, λ | read c_w or c^∘_{t−1}: strong-form contexts |
| **His half of o into Π, D_θ** | **per_target (W3′ (b)):** code° for her targets and every reader; code• for his targets only |
| L G_τ | per person by construction |
| The shrink and raise rules | run-level engineering choices made at the gate from pooled logs of both persons. They set a numerics constant for the whole run, never a per-moment quantity. Labelled "population-level, like any hyperparameter" |

The last row needs a sentence. The shrink and bite rules read his network's ρ and bites as well as hers. What they set is a constant that is fixed for the run, before any live use. It is the same standing as a learning rate or as v9's gradient clip: population learning, not live state. The record's scope concerns live state (CCEM3 on code• in §2.2). Live, nothing of his reaches her through these rules.

### 2.4 The defining test

**`p3.her_state` extended to ttt** (synthetic tensors; phase 0b, before ttt's gate). Over a 600-frame chunk, it takes finite differences with respect to his body channels, **with the memory not held fixed**, at every cell of singular-evening level × keep level × criterion × hold × floor level × K4 reading × `gap_carry`. The difference must be exactly 0 for:
- W^∘_t at every step, including the keep-coded ω^{∘,i};
- o^∘_t;
- every input of x, κ̄, Π for code°, and D_θ for her targets;
- η̄, λ, every key and every ω;

except through R, including D19 inside `keep_flag`. Under `weak` the test is reported, not required.

### 2.5 The three rows (`p3_form` is decided by the record, not by an operator row)

| `p3_form` | `ttt_split` | His network's targets | Decoder code | Keep flag | What of his raw frames reaches her network, context, step weight and decoder, live |
|---|---|---|---|---|---|
| weak | `shared` or `person` | raw | one, unmasked | all channels raw | raw |
| **strong** (the record's accepted scope; **the live arm**) | `person` (required) | raw | **per_target** | **her channels + his through R** | R, presence, words. His stored raw futures reach only his own forecast (mean and decoder correction) |
| complete (booked; **broader than the record's scope on the value route**) | `person` (required) | readings ⟨R(y^•)⟩ | one (nothing raw) | her channels + his reading innovations | R, presence, words only, his own forecast included |

- The live arm under the record's scope is **`strong` with W3′**. `complete` is booked beside it and labelled broader. Making `complete` live would widen a decided Principle's scope, which is the operator's. Nothing here ranks it.
- No row is chosen by loss or by Rule A. A row that fails its checks is reported "not implemented", never "worse".

---

## 3. The step: one form, non-expansive before the box, its actual effect logged, a shrink rule

### 3.1 The property (re-derived by CCEM1, R5; restated with the one trust-region form)

Per person p, with stacked weighted residual r (over 𝒲^p), block gradient g^b = −J^{bᵀ}r and u^b = α^b J^b g^b (the projection of r on the line of J^b g^b):
- a block step scaled by any factor η′^b ∈ (0, 1] changes the linearised residual to r′ = r − Σ_b η′^b u^b;
- ‖r′‖² ≤ ‖r‖² − (2 − Σ_b η′^b) Σ_b η′^b ‖u^b‖² by Cauchy–Schwarz, and with two blocks per person Σ_b η′^b < 2.
- **With the one trust-region form, η′^{(p,1)} = s^p η̄^{(p,1)} with s^p ∈ (0, 1], and η′^{(p,2)} = η̄^{(p,2)}.** So the bound holds whatever the trust region does. It shrinks a block step and never turns it.
- **The property is a statement about the step before the box.** The box clip(·, −τ, τ) is a projection of W − W₀ onto a cube and can undo part of the decrease. Its effect is measured, not assumed (ρ against ρ̃, §3.3).
- **What it does not cover:** the actual residual differs from the linearised one by (i) tanh's curvature within the trust radius, and (ii) **the cross term −ΔW₂·Δh when both blocks move together** (CCEM2). The W₂ step is computed at the old h, and h moves by up to tanh(ε_a) ≈ 0.76. Neither term is bounded by the Cauchy–Schwarz argument. Hence the log and the rule below.

**In the ordered form (2s)** the cross term is gone. Block (p, 1) steps first, on its linear model. Then block (p, 2) takes an exact line step at the **actual** h′ = tanh(W′₁k + b′₁), and r is linear in W₂ given h′, so

‖r″‖² = ‖r′_actual‖² − (2η̄^{(p,2)} − (η̄^{(p,2)})²) ‖u′^{(p,2)}‖² ≤ ‖r′_actual‖².

**The step's actual ratio is then at most that of the W₁ step alone**, and only tanh's curvature within ε_a can make it exceed 1. In the private check it never did, at any ε_a up to 8 (not evidence).

### 3.2 The closed forms (counted inside (2) under R1)

Per person p, for writers i ∈ 𝒲^p, with h_i = tanh(W̄^p_1 k_i + b̄^p_1) and w_i = ω_i ⊙ m_i ⊙ ς_i on p's channels:
- δ₂_i = −w_i ⊙ e_i and δ₁_i = (W̄^{pᵀ}_2 δ₂_i) ⊙ (1 − h_i²);
- g^{(p,2)} = Σ_i δ₂_i h_iᵀ, and g^{(p,1)} = (Σ_i δ₁_i k_iᵀ, Σ_i δ₁_i);
- ∂_{W^{(p,2)}} r · g^{(p,2)} = [√w_i ⊙ (g^{(p,2)} h_i)]_i;
- ∂_{W^{(p,1)}} r · g^{(p,1)} = [√w_i ⊙ W̄^p_2((g_{W1} k_i + g_b) ⊙ (1 − h_i²))]_i (up to sign);
- **the trust-region scale for (p, 1):** s^p = min(1, ε_a / (η̄^{(p,1)} α^{(p,1)} max_i ‖g_{W1} k_i + g_b‖_∞)), the actual move. This is the display's form now (row 4).
- **Under (2s):** h′_i, e′_i and δ′₂_i are recomputed after the (p, 1) step, before g^{(p,2)} and its directional derivative. That is one more forward of the memory at the writers.

Each is a batched contraction. The outer backward is ordinary first-order autograd over them: no `create_graph` and no double backward. `ttt.jvp_closed_form` checks against autograd's `jvp` at relative error ≤ 10⁻⁵.

### 3.3 The residual-ratio log (CCEM2's repair; logs only)

After each write, under no_grad, per person p with live writers:
- **ρ̃^p_t = ‖r^p_t(W^{pre}_t)‖² / ‖r^p_t(W̄_t)‖²**, where W^{pre}_t is the stepped state before the box: the actual ratio of the weighted inner loss over the same writers, weights and targets;
- **ρ^p_t** is the same ratio at W_t, after the box. It is computed only on stream-steps where the box bound, and equals ρ̃ elsewhere;
- with the ratios: s^p (the trust scale), a box-bind bit, and the step's flag membership (§4.2).

They are accumulated as histograms per person, `p3_form`, singular-evening level and criterion: deciles of ρ̃, P(ρ̃ > 1), P(ρ > ρ̃). They are never per-step tensors, and nothing reads them but the rules in §3.4 and §4.3 and the report.

- **Cost:** one forward of the memory at the writers per person, ≈ 0.7 M MACs per frame (+11 % of the step's MACs, ≈ +4 % of run time). In (2s) the post-(p, 1) forward is already computed, and ρ̃ follows from it and the exact W₂ reduction at no extra cost.
- **Under `strong`** his ρ̃^• is a statistic of his raw values. It is a log, read by no reader of her state (§2.3 last row; T8).

### 3.4 The shrink rule (engineering; run-level; written before any run; never by loss)

**The ratio rule R-ratio**, per person: P(ρ̃ > 1) ≤ 1 % over live steps **and** ≤ 1 % over flagged moments F^p (§4.2). Both denominators are used because an overshoot matters most on large moments, where the cross term is largest.

The 1 % is a numerics constant fixed here, before any run, as CCEM2 asked ("x set at the gate, not decided here" is resolved by writing it now). It is the same constant as the bite rule's, so one number governs both.

**If R-ratio fails at the gate, the ladder:**
1. **Rung 1, `step_order = seq`** (display (2s), 385 tokens). This removes the cross term and shrinks nothing, so it costs no fidelity at "off". It adds ≈ 3 % step time (CCEM2's figure) and ≈ 34 MB.
2. **Rung 2: halve ε_a**, at most twice (ε_a ≥ ¼), in the step order of rung 1. Each halving is logged, and its effect on the bite at "off" is printed (§4).
3. **Rung 3: `step_norm = block_bound`** (CCEL2's power-iteration bound, which is provably small). Labelled "the model-exact step was not implementable on this data".

Each rung is first **screened** on the gate checkpoint by one evaluation pass over validation lives (offline, T9). The rung that passes is then **re-gated once**. Nothing here reads loss. A rung is adopted on R-ratio, `ttt.step_alive`, `ttt.jac_norm` and the bite rule, never on ΔL.

**Why not a per-step backtrack** (Armijo-style: halve a step whose own ρ̃ exceeds 1): it would be a selection that changes state per moment, which counts as an equation under the convention. It would also make the write's size depend on the moment's own content through an engineering test, which is a G5 coupling. The run-level rule changes a constant, never a moment.

---

## 4. The singular evening at "off": bites judged on the moments that matter

### 4.1 What bounds a large moment at "off"

- ς ≡ 1, and nothing learned reads the moment's size: η̄ and λ read c^∘_{t−1}, and α is invariant to the innovation's scale.
- The W₂ step is proportional to the innovation (an exact line minimisation).
- **B-trust:** the hidden features move by at most ε_a in actual preactivation per step.
- **B-box:** the state stays in |W − W₀| ≤ τ.
- With η̄ now inside the trust region, B-trust binds only when the actual learned step is large. With η̄ outside, it bound whenever the Cauchy step was large, even at a small learned step size. That is stricter, and it would dilute large moments more.

### 4.2 The flagged set and the bites (CCEM3's repair)

**F^p, per person, per run cell:**
- (a) the moments the keep statistic flags at the **top keep level's** threshold under each criterion. `common` uses `keep_ch` under strong and complete, and all channels under weak; `own` uses each person's own statistic. The statistic and the flags are computed as logs at every keep level, `keep_singular` off included, so F exists at "off";
- (b) the top 0.1 % of moments by person p's standardised innovation norm ‖e^p / scale^p‖ over live channels.

F^p is reported as (a)-common, (a)-own, (b) and their union. A sample floor: if a gate run yields fewer than 1,000 flagged moments of a person, the evaluation pass continues over validation lives until it has 1,000, and the count is printed.

**Printed beside the singular-evening row, per person, per `p3_form`, at every level:**
- the share of F^p on which B-trust binds, and the mean s^p there;
- the share of F^p on which B-box binds, and the mean post-box/pre-box step-norm ratio there;
- the same two shares over all live steps, for contrast;
- P(ρ̃ > 1) on F^p (from §3.3).

### 4.3 The bite rule and the raise path (acts at "off" only; engineering; never by loss)

**R-bite at "off":** B-trust and B-box each bind on ≤ 1 % of F^p, per person.

If R-bite fails, the **raise path** runs at the gate, each step screened on the checkpoint (T9) and then re-gated once:
1. raise τ ×2 where the box binds (cap 4), and ε_a ×2 where the trust region binds (cap 8), in the current step order;
2. a raise is **kept only if R-ratio still passes**, together with `ttt.step_alive` and `ttt.jac_norm` ≤ 1.05 (else `alpha_grad = stop` is tried as v9 states);
3. if a raise fails R-ratio in the joint form, the same raise is tried in **(2s)**;
4. **stop at the first setting where R-ratio and R-bite both pass.**

**If none passes:** keep the largest setting that passes R-ratio, and print beside the row at "off", for this setting: **"bounded on hidden features at ε_a = … (B-trust binds on x % of flagged moments, mean shrink y)"**, or "bounded in state at τ = …". This is a labelled placement, not a level, and "off" is not renamed.

**Precedence, stated once:** stability first (a setting that fails R-ratio is not implemented at any level), then fidelity at "off" (among those that pass, the smallest bite). Neither is chosen by loss. This settles the opposite pulls of CCEM2's shrink and CCEM3's raise without deciding the singular-evening row.

**Prediction, written before any run (not evidence):** at ε_a = 1, B-trust will bind on most of F^p. In the private check it binds on 73–100 % of cases at innovations 3–10 times the unit scale, so R-bite is likely to fail at main. In the joint form, raising ε_a is likely to fail R-ratio (private check: 18–82 % overshoot at ε_a = 2–8). The ladder is therefore likely to end at (2s) with ε_a ≥ 4. The run would then use the 385-token setting, and the report must say so.

### 4.4 G5 line (restated)

At "off" no learned quantity couples a moment's size to its persistence: rates and step heads read the previous context, and α is scale-invariant. Two numerics bounds can still couple them, B-trust and B-box. **Their bite is measured on the flagged moments themselves** (§4.2). If they bind there, they are raised until the step's own stability forbids it, and what remains is printed as a labelled placement beside the row. The same denominator is handed to EN1 for every EK4-rule bound in v13 (CCEM3 ruling 12): EK4's box, EL4's r_b and the others.

---

## 5. The `complete` row (J-tp), nestings and the store join

### 5.1 The row

- **His network stores readings:** W^•_2 ∈ ℝ^{48×192} (16 responsibility means and 32 latent means per bin). His inner targets are the validity-weighted bin means of per-frame readings R(y^•_f, m^•_f), computed once per frame and shared with the key.
- **K4 under `complete`:** his covered groups are zeroed in v before R (EL2 W8): for the write reading under (i), and for every use under (ii) and (iii).
- **Read:** her half as in (3). His half o^• is decoded by **her own generator R†** to a 65-channel mean and mixture spread, then mapped by L G_τ. Π reads o unmasked, because nothing of his in o is raw.
- **The step, the ratio log, the shrink rule and the bite rule** apply unchanged. His ρ̃^•, F^• and innovation norm are in reading units, and the keep flag reads his reading innovations.
- **Labels carried from EL2 and EM6:** R† of a bin-mean reading is not the mean of R† over frames; R†∘R equals the pairing reconstruction at one frame only; the generator share is reported; his half of the inner loss is in R's units and limited by the decode floor (ω is 113 wide).
- **What it represents that neither parent has** (CCEL1 J-tp): a test-time-trained memory of him that lies in her body's code, whose features of him are learned during the conversation.

### 5.2 Prices (training measures, never selections; CCEM2 item 4)

ΔL_pred at 2–30 s, paired by stream, per target person, per seat, at every operator cell, never pooled over floor levels or keep criteria:
- **Δ(strong-per_target ‖ weak):** the live arm's price, no longer inflated by the over-closure;
- **Δ(complete ‖ strong-per_target):** what `complete` costs beside the live arm;
- **Δ(shared_masked ‖ per_target) on his targets** (gate scale, full set only): the price of EM6's old over-closure. On her targets it is 0 by `dec.her_targets_equal`;
- **Δ(keep_stat hers ‖ through R)** at keep (n) × `common` only (gate scale, full set only): how much his surprise in her body's coordinates changes what is written;
- the generator share of R† at `complete`.

### 5.3 Nestings and special cases (each pinned by a test)

- `rows_other = raw` gives (1c) = (1) and (3c) = (3), bit for bit (`rows.raw_is_en6`).
- `dec_code = shared_masked` with `keep_stat_rows = all` and `step_order = joint`, with η̄ outside the clip, is **EM6** (`nest.em6`, a departure test, because the clip form changed).
- **EL6** is `nest.el6`, as EM6 states it.
- `step_order = seq` with one block per person (f linear) equals `joint`, since there is no (p, 1) block (`nest.seq_linear`).
- One writer, `f = linear`: **NLMS** (α = 1/‖k‖²). `f = linear`, `key_map = kron_sparsemax`, `step_norm = khat`: **v9's S at S ≡ 0, GDN-λ** (`nest.gdn_lambda`). The `f = linear` comparison arm itself is not S (row 11).
- `complete` and `strong` are not nested (EL2 N5); they are compared only as paired prices.

### 5.4 The store join: shown, not booked

With `store = on`, replayed records join 𝒲_t as extra writers (a where-list set, so no line changes), and line (3) becomes v9's store read with item 0's value f_{W_t}(nrm(Θ_Q[c^r_t; e_h])) (display (3st), 189 tokens; 447 with (1) and (2)). It would give hold, overlay through `cause_birth`, and `gap_replay` a site (placement facts only). **Not booked:** v9 gates the store tier after C passes, so pricing it here would book a tier that has not passed its own gate. Every booked run is labelled "store off only".

---

## 6. Shapes, parameters, state and cost

### 6.1 Inputs and outputs (per stream, per 100-ms step)

| Object | Shape | Source |
|---|---|---|
| present contexts c^r_t; previous context c^∘_{t−1} | 2 × 512; 512 | v9's `build_x` + context MLP |
| writers' birth write contexts c^{w,i} | ≤ 14 × 512, fp16 | v9's ring |
| lived bins y^i, masks m^i | ≤ 14 × 130 each (≤ 14 × 113 at `complete`) | v9's `lived`; at `complete` his part from R |
| keep flags n^{p,i} | ≤ 14 × 2 (small integers) | v9's `keep_flag` with `keep_ch`, stored in the ring at the moment's closing |
| Δt_t, Δt^ℓ_t, gap flag, reset, u | scalars; operator rows | v9's schedule and `OperatorRows` |
| **output** o^r_t | 2 × 910 (2 × 791 at `complete`) | item 0 of v9's read |
| **output** (μ, σ²) | both seats' 65 channels × 7 windows × horizons | v9's read |
| **logs** (no gradient, read by nothing live) | per person: ρ̃, ρ, s^p, box bit, flag membership → histograms | §3.3, §4.2 |

### 6.2 Parameters (slow, learned; unchanged from EM6)

| Parameter | Shape | Count |
|---|---|---|
| W₀ (both persons) | 2 × (192 × 64 + 192) + 65 × 192 + 65 × 192 | 49,920 (46,656 at `complete`) |
| Θ_K, Θ_Q | 64 × 528 each | 67,584 |
| Θ_ω + bias | 130 × 528 + 130 (113 at `complete`) | 68,770 (59,777) |
| e_h | 7 × 16 | 112 |
| a^b_η (four step heads) | 4 × (512 + 1) | 2,052 |
| Θ_λ + bias | 384 × 512 + 384 | 196,992 |
| **this operation's own** | | **≈ 0.385 M** |
| v9's shared parts (context MLP, heads, Π, D_θ, VIB, L) | as EM6 | ≈ 0.83–0.95 M |
| R (frozen, `complete` and `keep_ch` under strong) | v9's one body map | 0.24 M, frozen |
| **total trained** | | **≈ 1.21–1.34 M** |

No repair adds a parameter. The numerics constants ε_a, τ, ε₀ and the 1 % rule constant are not learned.

### 6.3 State (per stream)

W: 49,920 fp32 (0.20 MB), plus the fp32 no-gradient compensated-sum carry of the same shape, used where v7-5's mask says. At B = 64 that is 12.8 MB plus ≤ 12.8 MB. The log histograms are a few kB per run cell, outside the state. Nothing new is carried.

### 6.4 Cost per frame (both persons, B = 1, forward; multiply-adds)

| Item | MACs |
|---|---|
| writer keys, ω | 1.43 M |
| per writer, both persons: forward, closed-form gradient, two directional derivatives | 2.9 M |
| decay, trust region, box, `comp_add` | ≈ 0.5 M |
| reads (2 seats × 7 bins) | 1.17 M |
| rates and step heads | 0.20 M |
| keep flag under strong (two R evaluations, no_grad) | ≈ 0.03 M |
| **ratio log** (one memory forward at the writers, no_grad) | **≈ 0.7 M** |
| **total, main** | **≈ 6.9 M** (EM6: 6.2) |
| under (2s): the recomputed h′, e′ (the ratio log then comes almost free) | ≈ 7.0 M |
| at `complete`: + R† on the read (≈ 2.8 M) and R on his frames (≈ 0.1 M) | ≈ 9.8 M |

All sit inside v7's 1.9–19 M range and a live 10-Hz budget. Live, the ratio log can be off: it is a training and evaluation log, with `log_ratio = live_off` an engineering flag.

---

## 7. Forward pass (30 lines; shapes)

B streams; persons p ∈ {0 her, 1 him}; J ≤ 14 writer–bin pairs; per person W1 [B,192,64], b1 [B,192], W2 [B,R_p,192] (R_p = 65; his 48 at `complete`); cz is the fp32 carry; `ein` is a batched einsum and `sq` a summed square.

```python
def ttt_step(inp, sch, st, P, cfg):                                   # pure; second='ttt' inside v9's map_step
    st = tree_where(inp.reset, P.init_state(), st)                    # a life's birth only: W <- W0, cz <- 0
    W, cz, ring, trk, nrm, lam, eta, lg = st                          # lam [B,384], eta [B,4] read from c°_{t-1}; lg: log histograms
    f, v = inputs.clean(inp.raw, inp.face_present, P.pop)            # NaN pitch, missing voice, absent face -> value 0, m = 0
    dtl, dtr = cfg.step_time(inp.dt, inp.gap, inp.u, P.theta_blind), inp.dt_real    # learned-part clock; real clock (floor)
    a = minimum(exp(-lam*dtl), exp(-cfg.r_min(inp.u)*dtr)) if cfg.pull_on(inp.u) else ones_like(lam)   # v8-13's one floor rule
    Wb, cz = decay_toward(W, P.W0, a, cz)                             # per hidden unit and person; comp_add under v7-5's mask
    hd = P.heads(P.mlp(LN(P.build_x(f, v, inp, cfg))))               # W3′(a): her rows only in summaries and trackers (strong, complete)
    rec = ring.gather(sch.pos)                                        # c_w16 [B,J,512], bin h, y and m by person, keep n [B,J,2], flag bits
    kin = cat(rec.cw.float(), P.e[rec.h]); k = nrm(P.ThK(kin)); steps, logs = [], []                    # k [B,J,64]
    om = keep_code(sigmoid(P.ThW(kin)), rec.n)                        # [B,J,130|113]: 1-(1-ω)^n per person; n from keep_ch (W3′(c), r10)
    for p in (0, 1):                                                  # persons share nothing below
        Wp, yp, mp = Wb[p], rec.y[p], rec.m[p]
        h = tanh(ein(Wp.W1, k) + Wp.b1); e = yp - ein(Wp.W2, h)       # [B,J,192], [B,J,R_p]
        w = om[p] * mp * W_sing(e, nrm.scale[p], cfg, inp.u)         # sg; per-person singular.py; 1 at off
        g2, g1, gb = closed_grad(Wp, h, k, w, e)                      # δ2=-w e; δ1=(W2ᵀδ2)(1-h²); live writers of p only
        a2 = sq(g2) / (EPS0 + sq(sqrt(w) * ein(g2, h)))               # ‖g‖²/‖∂r·g‖², block (p,2)
        pre = ein(g1, k) + gb[:, None]                                # preactivation direction per writer
        a1 = (sq(g1) + sq(gb)) / (EPS0 + sq(sqrt(w) * ein(Wp.W2, pre * (1 - h*h))))
        s1 = minimum(1., cfg.eps_a / (eta[:, 2*p] * a1 * pre.abs().amax((-1, -2)) + 1e-12))   # trust region on the ACTUAL move (η̄ inside)
        steps.append((eta[:, 2*p+1]*a2*g2, s1*eta[:, 2*p]*a1*g1, s1*eta[:, 2*p]*a1*gb)); logs.append((sq(sqrt(w)*e), s1, w))
    W1 = P.W0 + clip_elem(Wb - P.W0 - assemble(steps, cfg.step_order, k, rec), cfg.tau)   # line (2); 'seq' recomputes h before (p,2): (2s)
    lg = lg.add(ratio_log(W1, Wb, P.W0, k, rec, logs, cfg.tau))      # no_grad: ρ̃, ρ, s1, box bit; all steps and flagged F^p (§3.3, §4.2)
    q = nrm(P.ThQ(cat(hd.c[:, :, None].expand(-1, -1, 7, -1), P.e.expand(B, 2, -1, -1))))   # [B,2,7,64]
    o = cat([mlp_eval(W1[p], q) for p in (0, 1)], -1).flatten(-2)    # [B,2,910] (791 at complete)
    mu, var = P.read(o, hd, inp, cfg)                                 # line (3): dec_code=per_target (W3′(b)); (3c) decodes his half by R†
    lam1, eta1 = softplus(P.ThL(hd.c[:, 0])), sigmoid(P.a_eta(hd.c[:, 0]))   # used next step: read from c°_{t-1} there (G1)
    ring = ring.append(sch.head, ctx=(hd.c16, hd.cw16), n=keep_flag(hd, inp, cfg.keep_ch))   # keep_ch: hers + his through R (D19)
    trk, nrm = trk.update_by_person(hd.e_all, rec.m, cfg), nrm.update_by_person(hd.e_all, rec.m, dtr)   # no grad; strong: only hers reach x
    return (mu, var), (W1, cz, ring, trk, nrm, lam1, eta1, lg)
```

**Notes.**
- Every Python branch is on a run-level flag. Per-stream choices go through `tree_where`, `where` or masks.
- `assemble(steps, 'joint', …)` sums the four block steps. `assemble(steps, 'seq', …)` applies each (p, 1) step, recomputes h, e and the (p, 2) step at the new h, and then applies it. That is display (2s), and its trust region uses the same s1.
- `ratio_log` runs under no_grad and is skipped live when `log_ratio = live_off`. Flag membership of each writer's moment comes from `rec`.
- `keep_flag` takes `keep_ch` from `p3_form` (EN2's bundle): her channels plus D19 under strong, reading innovations under complete, all channels under weak. Under `own`, n is per person.
- `inner_batch = 10` remains an engineering arm, adopted only if `ttt.batch_tolerance` passes.

---

## 8. Training data, objective, and input validity

- **Data:** v9's, unchanged.
  - The Seamless Interaction train split, as 100-ms windows of both people through the harness's loader (training/data/loader.py).
  - Per window: both people's 65 live channels (`face_bs` 52, `head_deg` 3, `voice` 9, log(1 + `stt_word_emits`)), `face_present`, Δt and gap flags, and the reset at a life's start.
  - Lives are 4–40 chained interactions with gaps drawn from the harness's law. Validation and test use the harness's split with `eval_disjoint`.
  - The loader's pair-level turn labels are never inputs (`rows.no_named_inputs`). Similar real dyadic data could enter only through the same feature pipeline; none is booked.
- **Objective:** v9's L_total and nothing else:
  - the per-horizon Gaussian NLL of both people's future features over the seven windows (μ, σ² from (3) or (3c));
  - the VIB term;
  - the K4 terms with shares (0.4, 0.2, 0.4), the word clause at factor 1 and (iii)'s two labelled forms.
  
  **The inner loss (1) is not a term of the objective. The residual-ratio log, the shrink rule and the bite rule are not terms either:** they read no loss and change only numerics constants and the step order, at the gate. Θ_K, Θ_Q, Θ_ω, a^b_η, Θ_λ, e_h and W₀ learn only through what later reads of W forecast, with the outer gradient through every inner step in the 60-s chunk.
- **No term rewards his expressions.** His future features are forecast targets, scored symmetrically with hers. The inner loss is a non-negatively weighted fit of each person's network to features already lived. The keep flag decides how strongly a lived moment is written, and cannot make any change in what he does better or worse for her. No act is generated or scored.
- **Why this objective makes her state carry what brief.md asks** (kept from EL6 and EM6):
  - beyond the context window, the only path from a pair's earlier history to a forecast is W;
  - the likelihood pays W₀ for being a good population start, the step for moving toward this pair's regularities, the rate heads for keeping what keeps paying, and ω for storing what later forecasts can use. This is Principle 2: structure in a learned latent memory, nothing named.
  - **Principle 3:** under `strong`, what she stores of herself, and how strongly, is shaped by him only as her own body reads him: the keep statistic now included. Under `complete`, what she stores of him is held in her body's coordinates and read back through her generator. That is reading him by inverting her own generator (Yoshida and Man), inside a memory that learns during the conversation.
  - **The new rules serve the same objective without entering it:** a step that overshoots stores a moment less faithfully than the step's own model says, and a bound that bites on singular moments stores them less than the moment's size warrants. The rules keep the write honest to what the objective's learned parts ask of it.
- **Input validity:**
  - every channel passes `inputs.clean` before any key, weight, target, reading, normaliser, flag or step;
  - invalid frames are "not seen": NaN pitch when unvoiced, a missing voice block, absent-face zeros. They get m = 0 on that channel for every writer, value 0 with a validity bit in `build_x`, and v = 0 into R;
  - a bin with no valid frame of his writes nothing to his network at `complete`, and gives no D19 term to the keep flag;
  - no NaN reaches an innovation, g, the directional derivatives, α, s^p, ρ̃, the decay or the read. α is computed on masked quantities, and a person with no live writer gets step 0 (numerator 0) and no ratio entry (0/0 is skipped, not logged);
  - **tests:** `ttt.nan_free` (NaN pitch at every position of a 600-frame chunk; every gradient finite and identical to the clean-masked run, both persons, both `rows_other`, both step orders); `data.face_zero_is_invalid`; `ttt.ratio_log_finite`.

---

## 9. Across gaps (labelled "synthetic gap law: shape in Δt set by construction; only the carry is scored")

### 9.1 What is carried

- On a gap step nothing is written: (2) is the decay alone, and no ratio is logged.
- Per person and hidden unit, W − W₀ keeps a share min(e^{−λ_u Δt^ℓ}, e^{−r_min Δt}) of its departure. **λ is read from the last context before the gap, so the last pre-gap moment sets the whole absence's rates** (placement fact, CCEM3 m2). The rates' spread across gap decades is logged.
- **What to carry is learnable:** which units are slow is credited by every forecast after the gap that uses them.
- **The gap law:** gaps are 0 with probability 0.1, otherwise log-uniform from 10 s to 1 day, independent of the recordings (one gap-blind definition). So the Δt-shape is exponential by construction, and under this law the population optimum is flat in Δt.
- **Label (CCEM2):** "rates below 10⁻⁵ s⁻¹ are carry whose Δt-shape is set by construction; not a defect". The share of units below it is logged per rate head.
- `gap_carry = blind` is the baseline cell. It never runs live and decides nothing. Rule A compares blind with clocked per floor level, never pooled.
- **Meta-credit:** the write side is credited for what survives a gap only within the 60-s chunk (≤ 120 s in the L = 1,200 run). Rates slower than a day are "initialisation, plus the floor row, plus ≤ 120 s of pre-gap credit", labelled so.
- His not returning between sessions is not representable in training (gaps are synthetic). `omission.stings` has no place here.
- Across a partner change in a chained life W is not reset; only a life's birth resets it.

### 9.2 Floor columns (for v9's half-life, one-month and one-year columns)

Under floor level r_min every unit's share satisfies ρ_u ≤ ρ̄ = e^{−r_min Δt}.
- **Guaranteed (the ceiling):** ‖f_{W(ρ)} − f_{W₀}‖ ≤ ρ̄·C(Δ), with C(Δ) the first-order envelope of the departure. tanh is 1-Lipschitz and bounded, so each unit contributes at most ρ̄(|ΔW₂_{:u}| + |W⁰₂_{:u}||Δa_u|) (CCEM1 ✓).
- **Heuristic only (CCEM1 m3):** in the small-departure regime, function-space retention lies between ρ̄² and ρ̄. If the first- and second-order parts of the departure partly cancel, the ratio can leave this interval. Printed with the label **"small-departure heuristic; the ceiling is the guarantee"**.

| Floor level | Weight-space T½ | Function-space T½, heuristic [T½/2, T½] | One-month share, weight [heuristic] | One year |
|---|---|---|---|---|
| none | ∞ (rates only) | — | rates only | rates only |
| 1 per week | 4.85 days | [2.43, 4.85] days | ≤ 1.4·10⁻² [1.9·10⁻⁴, 1.4·10⁻²] | ≈ 0 |
| 1 per day | 16.6 h | [8.3, 16.6] h | ≈ 9·10⁻¹⁴ | 0 |
| 1 per hour | 41.6 min | [20.8, 41.6] min | 0 | 0 |

These are ceilings on what survives at each level, not predictions. `ttt.floor_function_space` (synthetic tensors) checks the ceiling at every ρ and **logs the share of streams whose ratio falls outside [ρ², ρ]**.

---

## 10. Memory on the card and budgets

### 10.1 Memory (private arithmetic, not evidence; reserved ≈ allocated × 1.05–1.15 until phase 0's `mem.reserved`)

The run structure is v9's S-row: B = 64, L = 600, single-level checkpoints every 25 steps.
- The ratio log runs under no_grad and saves nothing for backward: +0.
- (2s) saves h′ and δ′₂ per writer: ≈ 14 × 2 × 192 × 4 B per stream-step, ≈ 34 MB at B = 64 over 25 steps.
- The flag bits and n sit in the ring: + 2 bytes per record.

| Run (B, L) | Allocated (GiB) | Reserved, est. | Headroom with a display / headless |
|---|---|---|---|
| `second = ttt`, `person`, strong, per_target (64, 600) | 9.8–12.2 | 10.3–14.0 | ≥ 8.5 / ≥ 9.5 |
| same, `step_order = seq` | 9.9–12.3 | 10.4–14.1 | ≥ 8.4 / ≥ 9.4 |
| same, K4 phase (c_w stored and read) | 10.0–12.5 | 10.5–14.4 | ≥ 8.1 / ≥ 9.1 |
| `complete` = J-tp (R, R† detached, frozen) | 10.3–12.9 | 10.8–14.8 | ≥ 7.7 / ≥ 8.7 |
| long run (64, 1,200; two-level 100/25) | 10.4–13.0 | 10.9–15.0 | ≥ 7.5 / ≥ 8.5 |

**Every run fits the 24 GB card at B = 64 with ≥ 7.5 GiB of headroom with a display attached, well above the 1.8 GiB rule.** None needs fp64, a custom `Function` or a fused kernel.

### 10.2 GPU-hours, both hardware classes (private arithmetic, not evidence)

- **Data-centre** = A100-80G-class hours. **Home** = one 24 GB RTX 3090/4090-class card, × κ = 1.3 / 1.6 / 2.0, to be replaced by phase 0's κ̂_ttt.
- **Per full run** (one epoch at v9's recipe): **3.3–6.7 (central 4.8)**, against EM6's 4.6; the ratio log adds ≈ 4 %. `complete`: 3.6–7.3 (5.2). A gate run is 20 % of a full run (0.96 central).

| Block | Runs | Data-centre low–high (central) | Home at 1.3 / 1.6 / 2.0 (central) |
|---|---|---|---|
| Phase 0 additions | §11.3's tests on the card; `mem.reserved`, κ̂_ttt | 0.3–0.7 (0.5) | 0.7 / 0.8 / 1.0 |
| Gate (1 seed each) | main (`person`, strong, per_target); `f = linear` (equal state); `inner = fixed`; `ttt_split = shared` (weak reference); **`complete` (J-tp)**; `gap_carry = blind`; `inner_batch = 10`; **`dec_code = shared_masked`** (diagnostic) | 5.4–10.9 (7.8) | 10.1 / 12.4 / 15.5 |
| Full | main ×3 seeds; `f = linear`; `inner = fixed`; `shared`; `complete`; blind (one seed each) | 27.0–54.5 (38.8) | 50.4 / 62.1 / 77.6 |
| Long run | main, L = 1,200, two-level | 1.7–3.3 (2.4) | 3.1 / 3.8 / 4.8 |
| Evaluation | every operator-row level drawn here; carry per gap decade; route shares; H1 at every level; retention probe; floor columns; **ratio histograms and flagged-moment bites per person, per `p3_form`, per criterion** | 1.4–2.8 (2.0) | 2.6 / 3.2 / 4.0 |
| **Full set** | | **35.6–71.4 (51.3)** | **66.7 / 82.1 / 102.6** (≈ 3.4 days at 1.6) |
| **Lean set** | gates: main, `f = linear`, `inner = fixed`, blind, `complete`; full: main ×2, `f = linear` ×1; evaluation | **15.1–30.2 (21.7)** | **28.2 / 34.8 / 43.4** (≈ 1.45 days at 1.6) |
| **Contingent** (only if §3.4 or §4.3 fires) | ≤ 3 screening passes on the gate checkpoint (≈ 0.07 each); one re-gate (0.99); if (2s) is adopted, its +3 % on every later run (≤ 0.45 lean, ≤ 1.2 full) | ≤ +1.7 lean; ≤ +2.4 full | ≤ +2.7 / +3.8 at 1.6 |

- **The lean set rises from EM6's 20.8 to 21.7 (+0.9 data-centre hours).** That is the ratio log on every run plus the larger phase-0 group. The shrink and raise ladders are contingent and priced separately, never folded into the central figure.
- **For scale only, not a choice:** CCEM1's set B′ (187.3) with EN6's lean in place of EM6's is ≈ 188.2 (≈ 12.55 days at κ 1.6), or ≤ 189.9 if the ladder fires. Which runs are made is the harness's and the operator's.

---

## 11. Hosting in code base v9 (`second = ttt`): what EN1 must host so this file runs unchanged

### 11.1 `Second` protocol

| Method | `ttt` |
|---|---|
| `forget(Z, cz, dt_learned, dt_real, rates, gap, …)` | W̄ = W₀ + min(e^{−λΔt^ℓ}, e^{−r_min Δt}) ⊙ (W − W₀), per hidden unit and person, through `comp_add`; pull-off bit ↦ factor 1; pull off with floor > 0 raises. **Both clocks are passed** |
| `write(Zb, wr, …)` | line (2) or (2s) over v9's writers `wr` (y by person, m, ς by person, keep n by person, c_w, bin, flag bits): four blocks, trust region on the actual move, box; returns the log tuple |
| `mread(Z, q)` | o = [f_W(nrm(Θ_Q[c; e_h]))]_h, [B, 2, 910] (791 at `complete`): item 0's slot. Π's `mread` block is not used |
| `rates(hd)` | (λ [B, 384], η̄ [B, 4]) from c^∘ at the end of the step, used at the next step |
| `stats` | per-person innovations for trackers (strong: hers only reach x); **ρ̃, ρ, s^p, box bits, flag membership as histograms**; effective step; ‖W^p − W^p_0‖ per unit. **Logs only** |
| `pull_means` | pull off ↦ factor 1 |
| `fast_ref`, `fast_epi`, `aux_step`, `centre`, `table_dtype` | not used (`target = td` not supported); fp32 |
| `ckpt_sizes` | single 25 at L = 600; two-level 100/25 at 1,200 |
| `u_map` | §13.1 |

### 11.2 Flags (none is an operator switch)

| Flag | Values | Kind | Rule |
|---|---|---|---|
| `second` | …, `ttt` | setting | — |
| `ttt_split` | `person`, `shared` | fidelity | `shared` only at `p3_form = weak`; raises otherwise |
| `p3_form` bundle (EN2) | weak / strong / complete, expanding to `ctx_rows`, **`dec_code`**, **`keep_stat_rows` / `keep_ch`**, `rows_other`, … | fidelity | `strong` with W3′ is the live arm under the record's scope; `complete` booked, labelled broader |
| `dec_code` | `per_target` (strong form), `shared_masked` (diagnostic) | fidelity / diagnostic | never by loss |
| `keep_stat_rows` | `through_R` (strong and complete), `hers` (labelled broader), `all` (weak) | fidelity | as CCEM3 ruling 3 |
| `f` | `mlp`, `linear` (d_k = 384) | arm | Rule A at full scale (§15.2) |
| `inner` | `learned`, `fixed` | arm | Rule A |
| `step_norm` | `gn_line` (main), `block_bound`, `gn_frob` (EL6's, test reference), `khat` (S corner); `span_gn` described, not booked | engineering | §3.4 rung 3 only |
| **`step_order`** | **`joint` (main), `seq` (2s)** | **engineering** | **§3.4 rung 1, §4.3 step 3; never by loss** |
| `alpha_grad` | `through`, `stop` | engineering | `stop` only if `ttt.jac_norm` fails |
| `inner_batch` | 1, 10 | engineering | `ttt.batch_tolerance` |
| **`log_ratio`** | `on` (training and evaluation), `live_off` | engineering | logs only |
| `store` | off (booked); on (shown only) | — | "store off only" |
| ε_a, τ, ε₀, the 1 % constant | 1, 1, 10⁻⁸, 1 % at the start; ε_a ∈ [¼, 8], τ ∈ [1, 4] by §3.4 and §4.3 only | numerics | logged with every run; never by loss |

### 11.3 Tests (code tests on synthetic tensors; not experiments; phase 0b before ttt's gate)

- **Nestings:** `nest.gdn_lambda`, `nest.gdn`, `nest.ttt_mlp`, `nest.el6`, **`nest.em6`** (departure test: the clip form and the decoder code changed), **`nest.seq_linear`**, `rows.raw_is_en6`; `ttt.linear_is_S` logged, never claimed.
- **The step:** `ttt.grad_closed_form`, `ttt.jvp_closed_form` (both step orders), **`ttt.step_alive`** (one name; `ttt.alive_step` an alias), **`ttt.gn_nonexpansive`** (§3.1 on 10³ random cases, **pre-box**, linearised ratio ≤ 1, with the trust scale applied), **`ttt.seq_w2_exact`** (under (2s) the (p, 2) step's actual reduction equals (2η̄ − η̄²)‖u‖² to 10⁻⁵), **`ttt.clip_form`** (the trust region bounds the actual move: max preactivation change ≤ ε_a + 10⁻⁶), `ttt.live_writers_rule`, `ttt.saved_bytes`, `ttt.bounded` (36,000 adversarial frames, box held, no NaN), `ttt.jac_norm` (alive), `ttt.batch_tolerance`.
- **Logs and rules:** **`ttt.ratio_log_exact`** (ρ̃ from the log equals a direct recomputation), **`ttt.ratio_log_finite`**, **`ttt.flag_set`** (F^p reproduced from stored flags and innovation norms), **`ttt.rules_read_no_loss`** (the shrink and bite rules' inputs contain no loss tensor).
- **Validity:** `ttt.nan_free`, `data.face_zero_is_invalid`.
- **Time and floor:** `num.slow_decay_semigroup` on W, `gap.blind_constant`, `gap.blind_floor_real_dt`, `ttt.floor_function_space` (with the outside-share log).
- **Principle 3 and R:** **`p3.her_state` extended to ttt** (§2.4; alias `p3.ttt_split_isolated`), **`p3.keep_stat_through_R`** on the ttt keep code, `p3.ttt_no_state_summary` (extended to ρ̃, ρ, s^p, bites), **`dec.her_targets_equal`** on ttt's read, `reading.shared`, `decode.pair_identity`, `rdag.var_bf16`.
- **Rows and guards:** `rows.u`, `rows.no_place`, `g1.ttt`, `guard.ttt_*` including T8 and T9 (§13.5).
- **Card:** `perf.card_timing` (κ̂_ttt, both step orders), `mem.reserved`.

### 11.4 The H6 row and B.8 text for v9 (replacing EM1's)

- **H6:** `second = ttt`; `ttt_split` ∈ {person, shared}; `f` ∈ {mlp, linear}; `inner` ∈ {learned, fixed}; `step_order` ∈ {joint, seq}. **EN6; 353 tokens (main), 563 (`complete` = J-tp), 385 (seq), 447 (store, shown).** The step is `gn_line`: the Gauss–Newton Cauchy length per block (four blocks, person × layer), η̄ from c^∘_{t−1}, a trust region on the actual preactivation move (ε_a), the box τ, live writers only, and v8-13's floor rule. Its tests are the `ttt.*` above. The ratio log and the flagged-moment bites are logged at every level, and the shrink and bite rules are as in §3.4 and §4.3. Π goes through v9's one Principle-3 function, with `dec_code = per_target`, and the keep flag takes `keep_ch`. His half of the targets is read at `complete`.
- **B.8:** "EN6's `ttt`: strong with `ttt_split = person` and W3′ (a)–(c); `shared` exists only at weak; `complete` = J-tp, booked beside, labelled broader."
- **B.10, singular-evening row:** "EN6: B-trust's and B-box's bites printed on flagged moments per person; raise path within the ratio rule; if none passes, 'bounded on hidden features at ε_a = …' for this setting (a labelled placement)." The same flagged-moment denominator applies to every EK4-rule bound (CCEM3 ruling 12).
- **B.10, `mourn.drains` row:** the `drain_scope` sub-row (§13.1).
- **Route registry:** T1–T9 (§13.5).

---

## 12. Comparison with existing operations

| Operation | What it keeps | Where EN6 agrees | Where EN6 differs |
|---|---|---|---|
| **Attention** | every past token, read by similarity | a content-addressed recall of what followed similar moments | constant state; nothing kept verbatim; recall generalises through hidden features learned online, not kernel similarity to stored tokens |
| **SSMs (S4, Mamba)** | a linear state with input-dependent decay | exact-in-Δt learned per-unit decay toward W₀ | the update is a curvature-normalised gradient step of a learned loss through a nonlinear map, not a linear injection; the state is a function, read by evaluation |
| **Linear attention, fast weights, DeltaNet, gated delta, Longhorn** | an associative matrix written by outer products | **its linear corner with one writer is exactly NLMS**, the normalised delta rule; with v9's keys and `khat`, exactly S's GDN-λ | the hidden layer moves online, so each person's address space is learned during the conversation; the step length generalises NLMS's 1/‖k‖² to the exact Gauss–Newton length of a two-layer memory, per block |
| **v9's map write S** | a key-addressed table with an elastic part | same writers, targets, masks, K4, singular factor, keep code, decay toward W₀, read slot | S's sparse keys isolate contexts; EN6's writes generalise across contexts within a person and never across persons |
| **Kalman / Bayesian fast weights (v9's C, the coupling's RLS, the mesa layer)** | a posterior with per-entry precision; the joint least-squares solve over writers | write by innovation; decay toward a prior | first order with a second-order step length along one direction per block: the steepest-descent Cauchy point of the writers' joint fit, not C's GLS. No per-entry precision and no read variance (σ² from D_θ, or R†'s spread at `complete`). The writer-span damped Gauss–Newton step (`span_gn`) would lie between the two; described, not booked |
| **LSTM / GRU** | a gated vector | per-unit rates act as forget gates | the state is two networks' weights, fitted to lived futures |
| **NTM / DNC** | slots, content addressing, write heads | learned write strength (η̄, ω, keep code), content-based read | no slots or links; the write is an optimisation step, so the memory is a function |
| **TTT, Titans, Miras** | weights updated by a gradient step on an inner loss | the field this starts from | the step length is a closed form of the displayed loss (model-exact), not a learned or fixed scalar; **its actual effect is measured every step, and the step rule changes at the gate if the model is wrong too often**; the value view is the lived future (data), so it stores forecasts, not reconstructions; decay exact over Δt and through gaps; split by person, with one person's futures in the other's body coordinates at `complete` |
| **MAML** | a learned initialisation adapted by inner steps | W₀ meta-learned; the outer gradient runs through the inner steps | online inner steps that never end, with decay |
| **Block coordinate descent** (Wright 2015) | one block optimised at a time | (2s) is one Gauss–Seidel sweep over two blocks per person, with an exact line step on the linear block | one sweep per step, inside an online memory, trained end to end through the sweep |
| **EM6 (its parent)** | the same networks and step | everything in (1)–(3) and the closed forms | the residual displayed; one trust-region form on the actual move; the keep weight closed to his raw values (r10); per-target decoder code; the step's actual effect logged, with a shrink ladder; bounds judged where they bind |

**What it can learn that the others here cannot (stated, not shown):**
- that two moments the population network treats alike should, for this pair, be told apart in her own futures, and separately in his;
- at `complete`, a feature space of him, learned during the conversation, that lives in her body's code.

Neither a key-addressed table nor a linear fast weight can learn a new feature online. Whether this pays on Seamless is the booked `f = linear` comparison at equal state.

**Originality, briefly:** CCEM1 found the model-exact step new in the TTT line. This round adds two things I cannot place in the cited literature as such. One is a test-time learner whose bounds are judged on the moments a separate statistic marks as singular, not on average steps. The other is a precedence of stability over fidelity for its numerics, stated before training.

---

## 13. Configuration: operator rows, switches, guards (none decided; no default; none chosen or labelled as chosen)

### 13.1 Rows this setting implements (drawn per stream where the harness draws them; settable live by the operator)

| Row | Levels (as recorded) | Code path in `ttt` |
|---|---|---|
| **The singular evening: `innovation_bound`** | off; learned; dilute at 8, 4, 2; `discount` labelled | ς per person in (1). **At "off", B-trust's and B-box's bites are printed on flagged moments per person** (§4.2); raise path within the ratio rule; if none passes, "bounded on hidden features at ε_a = …" for this setting, a placement, not a level |
| `keep_singular`, keep criterion | as v9 | keep (n) per person: ω → 1 − (1 − ω)^n. **Under `strong` and `complete`, `common` reads her channels plus his surprise through R; under `weak`, every channel.** Label: "`keep_stat_rows = hers` would make `common` her surprise only: broader than Principle 3, reported beside". Results per person, per criterion, per `p3_form`, never pooled (G4). Keep with hold and `keep.decay` exempt: not representable (labelled) |
| **Permanence floor** | none; 1 per week; 1 per day; 1 per hour | r_min in (2) on the real Δt; columns with the heuristic label (§9.2) |
| `keep_vs_floor`, `keep_vs_drain` | as v9 | not representable, labelled |
| **The prior pull on means** (joint (pull, floor) row) | on; off; as the harness draws its cells | off ↦ λ ≡ 0; pull off with floor > 0 raises. **Label beside the row: at (pull off, floor none) the memory forgets only by overwriting** |
| **Erasing or overlaying** | erase; overlay | in place only: a write overwrites; overlay not representable at store off, labelled |
| `cause_birth`; `write_depth`; `drain_depth` | as recorded | not representable (0), labelled |
| **K4 and its readings; K4b** | D172; (i); (ii-a); (ii-b); (iii)-kept; (iii)-excluded; `k4_write` per group at shares (0.4, 0.2, 0.4); word clause at factor 1 | m carries `k4_write` on his network's channels; her network never reads his channels; c_w under strict readings for keys and ω; at `complete` his covered groups zeroed in v before R. K4b coincides with `k4_write` at 0, with his groups still conditioning c |
| **`own.time`** | `absence_clock` raw / warped / stopped; `.sensed`; `gap_replay` budget; absence flow {moves; only fades} | Δt in (2)'s floor factor and, clocked, in the learned factor; stopped ↦ no decay. **Stance: only fades, by construction; "moves" not representable** (placement fact). **Placement fact: λ is read from the last context before the gap, so the last pre-gap moment sets the whole absence's rates.** `gap_replay` not representable at store off |
| **`mourn.drains`** | `partner_drain` none / rate / full; `partner_maps` one / per partner; **`drain_scope` {both networks; his network only}** (new scope sub-row, CCEM3 ruling 9) | live only: a drain moves the scoped networks toward W₀ at the set rate. **Labels:** under `partner_maps = per partner`, both networks is the record's neutral scope (everything lived with him) and his network only is narrower (it leaves what she did in his company, the same position as `drain_depth = top`); under `partner_maps = one`, both are mixed objects. **Not drawn, no default**, tabulated beside `drain_depth` |
| ϑ_N | realised; need-free; mix | **no effect** in ttt alone (no generator of her acts). J-ta (EN3) reads this file's (2) unchanged; its levels are EN3's to host, not touched here |
| **`seek.forecast`** | off; on | **no place; every route guarded** (§13.5) |

### 13.2 Switches with no place here

`hostile.binds`, `bond.any`, `detach`, `letgo.operator` (and `letgo.floor`), L25, L27, `protest.valued`, `ache.ages`, `omission.stings`, `attn.feeds`, `disclose.valued`, K9/Q36, `send_snippets`, the habit exponents, guests' templates, and the harness's further no-place rows. `rows.no_place` checks that none has a config entry, slot, flag or code path. The engineering rules of §3.4 and §4.3 map onto none of them.
- **Placement sentence (wires nothing):** a predicted movement that does not come is written as an ordinary innovation of the lived bin, so "no place" for `omission.stings` means "not separable", not "not written".
- **Placement facts, not places:** the per-unit slow rates sit near `ache.ages`; the drain toward W₀ sits near `mourn.drains`'s recorded reading. Nothing is wired to either.

### 13.3 G1–G5 and H1–H3

- **G1:** ω reads only the birth context and bin, and its keep code reads a flag of the moment's own closing statistic, not the innovation of the bin being written. η̄ and λ read c^∘_{t−1}. α is not learned and is invariant to the innovation's overall scale. The trust scale s^p reads the step's size; that is B-trust, a numerics bound with its bite printed. `g1.ttt` checks a zero Jacobian of ω's sigmoid, η̄ and λ with respect to the written bin.
- **G2:** no content-selecting gate; ω's neutral value is 1 (`inner = fixed`).
- **G3, G4:** one keep code through `singular.py`, per person; keep results never pooled over `p3_form` or criterion.
- **G5:** §4.4.
- **H1:** rate and step heads see c^∘_{t−1}; logged at every level.
- **H2, H3:** as S; hold not representable.
- **Bounds under their own names:** B-floor; B-dilute (ς); B-box; B-trust. The last two have bites printed on flagged moments.

### 13.4 Nothing decided by code or default

- The shrink rule and the raise path change numerics constants and the step order only. They are triggered by named tests on logs, never by loss, and they set no operator row's level or meaning.
- If they cannot make "off" unbounded on flagged moments, they print a label beside the row and leave the row's levels as recorded.
- `keep_stat_rows = through_R` is the faithful form under the record's scope, not a choice among operator levels. `hers` is reported beside it.

### 13.5 `seek.forecast`: every route to the forecast handle, guarded

No part of this setting scores, ranks or chooses an act. Every guard carries the label **"encodes no act path; broader than off; not the record's direct-effect form."** v9's registry rows hold unchanged.

| Route | What it would be | Guard |
|---|---|---|
| T1 counterfactual write | an inner step with a substituted target | `write` accepts y (and at `complete` the readings) only from the read-only `lived` handle; `guard.ttt_target_lived` |
| T2 live differentiation | a forecast differentiated live through W | at run time the step runs under `no_grad`; W, g and the closed-form adjoints are private to `second/ttt.py`; `guard.ttt_no_live_grad` |
| T3 counterfactual query | f_W queried at a context with part of her substituted, for either network | `mread` takes only the present context from `build_x`; `guard.no_counterfactual_key` extended to Θ_Q and both persons |
| T4 rollout of W | several inner steps on imagined futures | `write` is called once per schedule step by `map_step` only (one sweep under (2s)); `guard.ttt_single_step` |
| T5 counterfactual Δt | the decay at a chosen Δt | Δt and Δt^ℓ only from the schedule; `guard.chain_dt` extended |
| T6 directional derivative | ∂r·g reused to ask how a forecast moves along a chosen weight direction | computed only inside `write`, along the inner gradient, never returned; `guard.ttt_jvp_private` |
| T7 decode of a substituted reading (`complete`) | R† applied to a chosen reading | R† is called by the read on o^• only; `guard.ttt_rdag_caller` |
| **T8 the ratio log** (new) | the memory's post-step fit used as a score of what was written | computed under no_grad on lived targets only, accumulated into histograms, read only by §3.4 and §4.3 and the report; never returned to `map_step`, a head or a reader; `guard.ttt_ratio_log_private` |
| **T9 screening at substituted numerics** (new) | a write replayed at a chosen ε_a, τ or step order | runs only in `eval/ttt_screen.py`, offline, on validation lives, never live; its output is a pass/fail of R-ratio and R-bite; `guard.ttt_screen_offline` |
| D19 (EN2's) | R evaluated at his forecast mean inside the keep flag | used here only through `keep_flag`; EN2's guard |

---

## 14. Ingredients (cited to the X-files), and what was left out

**Used:**
- X3 B1 (write by innovation); X3 A3 (matrix fast-weight state, the delta rule as its corner);
- X2 I15 (a step of descent on a learned energy: one per frame);
- X2 I5 and X3 D4 (population slow weights plus a per-pair fast state);
- X2 I4 and X3 B5 (a spectrum of learned timescales, per hidden unit); X3 B7 (a gap is one step, exact in Δt);
- X3 B10 (normalisation of the gain, here by each block's Gauss–Newton curvature along its step); X3 B11 (bounded-influence weight ς);
- X3 D1 and X2 I32 (the multi-horizon likelihood of both people as the only objective);
- X1 S8 (values filled in by what followed);
- X3 A9 (reading him through her own generator): at `complete`, and now in the keep statistic under `strong`;
- v9's shared machinery (W3′, `keep_flag`, `singular.py`, R and R†).

**Left out:**
- momentum (a second state, a fourth assignment);
- a learned value view Θ_V;
- a diagonal preconditioner or per-entry precision (a fourth assignment; C keeps that role);
- **the writer-span damped Gauss–Newton step** (`span_gn`): admissible inside (2), but its damping is a new central numerics choice, and it moves the memory toward C's role; described, not booked;
- **a per-step backtrack** (Armijo): a state-changing selection per moment (a fourth equation by the convention) and a G5 coupling (§3.4);
- several inner steps per frame (unbounded compute; route T4);
- LayerNorm inside f_W;
- CCEL2's carried power iteration (kept only as `block_bound`, rung 3);
- cross-person blocks in the memory (forbidden by the strong form; their price is measured at weak);
- the store and the need-query block in booked runs;
- `target = td`;
- any mapping of a no-place switch onto a row.

---

## 15. Ablation predictions and decision rules (written before any run; not evidence)

### 15.1 Predictions

1. **`f = linear` against main (equal state 49,920):** if the hidden layer earns its place, the difference concentrates in moments whose context the pair has not shown before but whose structure it has (later in a life, 1–15-s horizons).
2. **`inner = fixed` against learned:** a learned ω moves the step onto channels whose futures are forecastable from the moment; the advantage grows with life length.
3. **`shared` against `person` (weak, equal state):** `shared` gains only where his futures carry features useful for hers. That gain is the strong form's price, reported per target person.
4. **`complete` against `strong` with per_target:** his forecasts lose up to R's decode floor; hers change only through Π reading his readings. **`shared_masked` against per_target:** a positive price on his targets only, largest at 2–30 s, and 0 on hers.
5. **The ratio log at main:** P(ρ̃ > 1) is small over all steps and larger on flagged moments; the overshoot concentrates where (p, 1) and (p, 2) both move far.
6. **The bites at "off":** at ε_a = 1, B-trust binds on most flagged moments (private check: 73–100 % at innovations 3–10× unit scale). The ladder is expected to end at (2s) with ε_a ≥ 4 (§4.3). If it does, the report states that the booked runs use the 385-token setting.
7. **(2s) against joint, if run:** a smaller per-step decrease on ordinary moments (the private check's median ratio is higher under (2s)), compensated by a larger learned η̄; no difference beyond seed spread at 2–30 s on ordinary moments, and a gain on flagged moments' later forecasts if the raise there is what (2s) buys.
8. **`keep_stat_rows` hers against through R** (keep (n) × `common` only): her forecasts after moments where his surprise is large and hers is small differ; elsewhere none.
9. **EN6 against EM6 (`nest.em6`):** equal on ordinary moments within seed spread; any difference is on flagged moments and his targets.
10. **`gap_carry = blind` against clocked:** if clocked beats blind only through frame-rate forgetting, the difference sits in the first seconds after a gap and does not grow with gap length; the report then says "carry learned, Δt-shape by construction".

### 15.2 Rules (fixed before any run; Rule A as harness v13 states it, applied only inside a Principle-3 row)

- **`f` (the linear-corner decision):** at full scale, if main's ΔL_pred at 2–30 s against `f = linear` is inside the spread of main's three seeds, or the logged share of ‖ΔW‖ in W₁ is below 1 % over held-out lives, the report says "EN6 reduces to its linear corner" and Rule A keeps `f = linear` (the simpler arm keeps ties).
- **`inner`:** the same form; `fixed` keeps ties.
- **`ttt_split`, `p3_form`, `rows_other`, `dec_code`, `keep_stat_rows`:** never by loss or Rule A (fidelity rule).
- **`step_order`, `step_norm`, ε_a, τ, `alpha_grad`, `inner_batch`, `log_ratio`:** only on their named tests and rules (§3.4, §4.3), never by loss.
- **Retention probe** (`ttt.retention_probe`, evaluation only): held-out early-life moments are forecast after late writes, against S. It selects nothing.

---

## 16. What could reach Claude

Nothing from this file. No fixed text for Claude is proposed. No weight, rate, step, key, ω, keep flag, ratio, bite, innovation, reading, read or label from either network is written into a prompt, and the forecast handle has no public door (§13.5).

---

## 17. Open items

- **For CCEN1:**
  - the count on its own script (353 / 563 / 385 / 447; CCEM1's 352 / 562 differ by one token at the underbrace);
  - whether (2s)'s W̄^{<b} is admissible as "one rule applied block by block" or must be judged as its own setting (I count it as its own setting, 385);
  - the bound of §3.1 under the actual-move trust region;
  - the exactness claim for the (p, 2) step under (2s).
- **For CCEN2:**
  - κ̂_ttt for both step orders;
  - whether the ratio log's +4 % holds on the card;
  - whether 1,000 flagged moments per person are reached at gate scale;
  - the contingent ladder's price.
- **For CCEN3:**
  - whether the precedence "stability before fidelity at off" is faithful;
  - whether "bounded on hidden features at ε_a" is the right placement label if the raise path fails;
  - `drain_scope`'s wording;
  - whether the run-level rules reading both persons' logs (§2.3 last row) sit inside the record's scope as population learning.
- **For EN1 (v9):** §11 in full: H6 text, `step_order`, `log_ratio`, `keep_ch` and `dec_code` reaching ttt's read and keep code, per-person `singular.py` and keep n, the flagged-moment denominator for every EK4-rule bound, T8–T9 in the registry, the `drain_scope` sub-row in B.10, and the counts.
- **For EN2:** D19's guard and `keep_flag`'s signature as ttt calls it (per person under `own`).
- **For EN3:** J-ta's (1·ta) with the residual named (≈ 678 on my reckoning) and its (2) as here.
- **Unrepresentable here, labelled:** hold, `keep.decay` exempt, `keep_vs_floor`, overlay, `cause_birth`, `gap_replay` (store off), "moves" on the absence flow, per-entry calibration.

No experiments, training or simulations were run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
