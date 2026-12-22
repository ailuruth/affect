# EO2: test-time memory with her acts (J-ta″): EN6's memory on its ordered step, with a certified-decrease log, D19 in EN2's form, and EN3's act head with its twin read at W₀

## Count and length, first (the equations follow at once)

- **Count: three display lines**, (1·ta″) inner loss, (2s) update, (3·ta″) read and act. Line (1·ta″) is a definition, not a recurrence, so the operation is two assignments and a read, as in EN6.
- **Length: 161 + 163 + 399 = 723 tokens. Longer than both EN parents taken alone, and one token longer than the join they were asked to make:** +1 token (+0.1 %) against CCEN1's J-ta″ (722); +32 (+4.6 %) against EN3's J-ta′ as filed (691); +338 (+87.8 %) against EN6's ordered-step setting (385); +370 (+104.8 %) against EN6's main row (353). The memory alone (acts off) is EN6's (1) + (2s) + (3), **385, identical to EN6's ordered-step count.** The counting convention and the table come after the equations.

## The three equations (`p3_form = strong`, `rows_other = raw`, `step_order = seq` as the setting, `twin = w0`)

$$
\textbf{(1·ta″) inner loss}\qquad \ell_t(W)\;=\;\tfrac12\sum_{i\in\mathcal W_t}\Big\|\underbrace{\big(\omega^i_t\odot m^i_t\odot\mathrm{sg}(\varsigma^i_t)\big)^{\odot\frac12}\odot\big(y^i_t-f_W(k^i_t)\big)}_{r^i_t(W)}\Big\|^2,\qquad f_W(k)=\big[\,W^{p}_2\tanh(W^{p}_1k+b^{p}_1)\,\big]_{p\in\{\circ,\bullet\}},\quad k^i_t=\mathrm{nrm}\big(\Theta_K[\,c^{w,i};\,e_{h(i)}\,]\big),\quad y^{\circ}_t=\tilde y^{\circ}_t-(1-\upsilon)\odot\mathrm{sg}\big(a^{w}_t-a^{{\rm tw},w}_t\big)
$$

$$
\textbf{(2s) update}\qquad W_t\;=\;W_0+\operatorname{clip}\!\Big(\bar W_t-W_0-\big[\Delta^b_t\big]_{b\in\mathfrak B},\quad \Delta^b_t=\operatorname{clip}_{\epsilon^b}\!\Big(\bar\eta^b_t\,\frac{\|g^b_t\|^2\,g^b_t}{\epsilon_0+\|\partial_{W^b}r_t(\bar W^{<b}_t)\,g^b_t\|^2}\Big),\;-\tau,\;\tau\Big),\quad g^b_t=\nabla_{W^b}\ell_t(\bar W^{<b}_t),\quad \bar W^{<b}_t=\bar W_t-\big[\Delta^{b'}_t\big]_{b'<b},\quad \bar W_t=W_0+\min\!\big(e^{-\lambda_t\Delta t^{\ell}_t},\,e^{-r_{\min}\Delta t_t}\big)\odot(W_{t-1}-W_0)
$$

$$
\textbf{(3·ta″) read and act}\qquad\big(\mu^r_t(\tau),\,\sigma^{2\,r}_t(\tau)\big)\;=\;\big(L\,G_\tau\,o^r_t,\ 0\big)\;\oplus\;D_\theta\Big(\mathrm{VIB}\big(\Pi[\,o^r_t;\ \bar\kappa^r_t;\ c^r_t\,]\big),\ \kappa_t,\ \varphi(\tau)\Big),\qquad o^r_t=\Big[f_{W_t}\big(\mathrm{nrm}(\Theta_Q[\,c^r_t;\,e_h\,])\big)\Big]_{h=1}^{7},\quad R(y,v)=\Big(\tilde q,\ z_0+\textstyle\sum_k\tilde q_k\,\kappa_0\odot\tilde E_k\big(\tfrac{\varpi}{\langle\varpi\rangle_v}\odot v\odot(y-g_k)\big)\Big),\ \tilde q=\operatorname{softmax}_k\!\Big(\log\pi_k-\tfrac{\psi}{2\bar F_v}\mathbf 1^{\top}\big(\varpi\odot v\odot(y-g_k)^{\odot2}\big)\Big),\quad \hat c_t=\big(\hat q_t,\hat z_t,\hat s_t\big)=\mathrm{MLP}_g\big(\mathrm{LN}[\mathrm{sg}(\breve r_{t-1});\,\mathrm{Conv}_g(e^{\circ}_{t-8:t-1});\,\kappa^{\circ}_t]\big),\ c_t=\big(\hat q_t,\,\hat z_t+e^{\hat s_t/2}\odot\epsilon_t\big),\ a_t=\textstyle\sum_k\hat q_{t,k}G_k\big(c^{z}_t\big),\ c^{\rm tw}_t=c_t\big|_{W_{t-1}\to W_0},\ e^{\circ}_t=R(\tilde y^{\circ}_t,v^{\circ}_t)-(1-\upsilon)\odot\mathrm{sg}\big(c^{w}_t-c^{{\rm tw},w}_t\big),\ x^{\rm cd}_t=\big[e^{\circ}_t;\,v^{\circ}_t\odot(y^{\circ}_t-\mathrm{sg}(\bar a^{\circ}_t))\big],\ \epsilon_t\overset{\rm train}{=}\operatorname{clip}\big(\mathrm{sg}\big((z^{R}_t-\hat z_t)\oslash e^{\hat s_t/2}\big),\,\pm\epsilon_{\max}\big)
$$

### Counting convention and the table

- **Convention:** CCEB1's as kept through CCEN1, with CCEN1's one rule for what sits in a line (R-N1): a function of the input or of the state is displayed in the line that uses it; a function of parameters and operator rows only, a schedule fact, a primitive (clip, a running scale, masked LayerNorm, a ring, a stated MLP) and any log read by nothing are where-list items. A closed form fixed by a displayed line counts inside the line that uses it (CCEL1 R1). R counts once per setting, inside a line that reads it (CCEM1 R2). An evaluation read by nothing is not a line (CCEM1 R3). D19 is the harness's keep statistic and is in no file's count (CCEN1 R-N7). The ordered step (2s) is one admissible rule (CCEN1 R-N4). The certified-decrease log is a log (no gradient, read only by the run-level rules and the report), so it is not a line.
- **Tokens:** CCEH1's `len.py`, copied unchanged to /tmp/claude-0/EO2/len.py and run over this file's displays (eo2.md), EN3's J-ta′ displays (/tmp/claude-0/EN3/ta.md) and EN6's (/tmp/claude-0/EN6/en6.md, en6seq.md).

| Line set | EN3's J-ta′ (as filed) | CCEN1's J-ta″ (joint / seq) | **EO2** | Change |
|---|---|---|---|---|
| (1) inner loss | 161 | 161 | **161** | identical to (1·ta′); label only |
| (2) update | 132 (η̄ outside the clip, EM6's form) | 131 / 163 | **163** | EN6's (2s) as filed, η̄ inside the clip (CCEN1 EN3-m1); `(2s)` label |
| (3) read and act | 398 | 398 | **399** | **+1: the twin's argument is written as the state it replaces**, c^tw = c\|_{W_{t−1}→W₀}, in place of c\|_{r̆→r̆⁰} with r̆⁰ in the where-list. The twin reads the memory at W₀ for every frame, so under R-N1 its argument belongs in the line |
| **total** | 691 | 690 / 722 | **723** | +1 against CCEN1's 722 |
| memory only (`acts = off`) | — | — | **385** = (1) 127 + (2s) 163 + (3) 95 | identical to EN6's (2s) setting |
| `complete` memory row (J-tp-seq, gate only) | — | 595 | 595 (CCEN1's figure, taken unchanged) | — |

**No repair below adds a line.** One token is added, by R-N1. The rest of this round's repairs sit in the where-list, the harness's keep statistic, logs, run-level engineering rules, labels and tests.

### Where-list (definitions only; nothing here is a recurrence or a state-changing selection)

**Memory (EN6's, unchanged except where marked ▲)**
- **Persons.** ∘ her, • him. W = (W^∘, W^•), W^p = (W^p_1 ∈ ℝ^{192×64}, b^p_1 ∈ ℝ^{192}, W^p_2 ∈ ℝ^{65×192}); 49,920 floats. W₀ is the same tuple as slow parameters (meta-learned start, resting network). nrm(x) = x / max(‖x‖₂, 10⁻⁶).
- **Blocks 𝔅 = {∘, •} × {1, 2}, ordered (p, 1) then (p, 2) within each person** ▲ (the order is now the setting, not a ladder rung). The persons' blocks are disjoint, so the order between persons is immaterial. W̄^{<b} is defined inside the line and never carried (R-N4).
- **r^i_t(W)** is writer i's weighted residual, r_t its stack over writers. ∂_{W^b} r_t(W̄^{<b}_t) g^b_t is its Jacobian–vector product along g^b at the state the earlier block left; fixed by (1·ta″) and the stated MLP, so counted inside (2s). ‖g‖²/(ε₀ + ‖∂r g‖²) is the Gauss–Newton Cauchy length; ε₀ = 10⁻⁸.
- **η̄^b_t = σ(a^b_η(c^∘_{t−1}))**: four scalar heads from her previous context (G1), bias initialised at −2.2.
- **clip_{ε^b}**: the trust region on the **actual** block move (η̄ inside): on (p, 1) the step is rescaled by s^p = min(1, ε^p_a / max_i ‖ΔW^p_1 k^i + Δb^p_1‖_∞); on (p, 2), ε = ∞ (f is linear in W₂ given h). **▲ ε^p_a and τ^p are per person** (CCEN3's optional repair, adopted, zero tokens: the trust region is already per block), each set only from that person's network's logs by §2.4's rules; both start at 1.
- **clip(·, −τ, τ)**: the elementwise box on W − W₀, a projection after the sweep (per person τ^p).
- **λ_t = softplus(Θ_λ c^∘_{t−1}) ∈ ℝ^{384}_{>0}**, one rate per hidden unit per person; Δt^ℓ the learned part's clock (Δt_blind on gap steps under `gap_carry = blind`); Δt the real step time from `absence_clock`; r_min the permanence floor's level (an operator row); the min is v8-13's one floor rule. Pull off maps to λ ≡ 0, and then r_min must be "none", or the configuration raises (reason in §13).
- **Writers 𝒲_t**: v9's writers, store off; y^i the lived bin (read only), split (y^∘; y^•); m^i = presence × validity × `k4_write` × `self_write`. 𝒲^p_t: writers with a live channel of person p. **Her rows of y^i are bin means of her typed frames y°** (line (1·ta″)); at υ = 1 they are her lived frames.
- **ω^i_t = σ(Θ_ω[c^{w,i}; e_{h(i)}])**, then the keep code ω^{p,i} → 1 − (1 − ω^{p,i})^{n^{p,i}}.
  - **▲ n^{p,i} reads EN2's keep statistic, `keep_stat = hers_reading`, in both strong rows (route D19 in EN2's form):** her QC-clean channels' surprise against her own 0.1-s forecast (code° and her blocks only), plus **his 0.1-s step in her body's coordinates against persistence**, m•_t = (1/48)Σ_d ((R_d(Y•_{t+0.1}) − R_d(Y•_t))/ŝ_{t,d})², weighted by his valid channel count c•_t exactly as EN2 W3′.2 writes it (c• = 0 with no valid frame at t, across a gap, when his validity pattern changes between the two frames, or at a life's first frame). R is evaluated **only at his recorded frames t and t + 0.1**, from the cached fp32 readings; no forecast of him enters (EN2's door argument).
  - **Label beside it:** "his part measures his movement as her body reads it, not his departure from expectation."
  - **▲ Running scale, pre-registered here (never chosen by loss):** ŝ starts at `R.step_rms` at a life's birth, is floored at ¼ of it, has a half-life of 10 lived minutes, does not update on gap steps, and resets only at a birth (EN2's constants, taken as written).
  - **▲ Constant-velocity reference, printed beside, read by nothing:** m•,cv_t = (1/48)Σ_d ((R_d(Y•_{t+0.1}) − 2R_d(Y•_t) + R_d(Y•_{t−0.1}))/ŝ^{cv}_{t,d})². It has no parameter and evaluates R only at his recorded frames t − 0.1, t and t + 0.1, so it passes the pinned door. ŝ^{cv} follows ŝ's rule and starts at `R.step2_rms`, the population RMS of the reading's second difference, computed on R's pre-fit frames and stored with R's hash (handed to EO1). Only its flag agreement with persistence is logged per keep level. It sets no n.
  - Under `weak` the flag reads every channel raw. Under criterion `own` each person's writers take that person's own statistic: hers as above without his part; his from his own surprise, which reaches only W• and through it only his own forecast.
- **ς^i_t**: per person from that person's innovations and running scale (`singular.py`), 1 at "off", under sg.
- **c^{w,i}**: the writer's stored birth write context (fp16 ring). **c^r_t**: seat r's present context from `build_x` and the context MLP, now including her typed x block and x^cd (113 inputs) as EN3 widens it. Under `strong`: `ctx_other = inverse`, the κ mask, his body inputs absent, her rows only in every summary and tracker (W3′ (a)), and **▲ masked LayerNorm over the live entries (`mLN`, v9-4)** wherever EN6's forward called plain LN.
- **Line (3·ta″)'s read part is EN6's (3).** Π → VIB → D_θ per target person (`dec_code = per_target`): code° (his half of o zeroed) serves her targets, the act head and every exported reader; code• serves his targets only.

**Acts (EN3's J-ta′ machinery, unchanged except where marked ▲)**
- **r̆_{t−1}**: her seat's read vector at t − 1 through `p3.mask_him` (target: her): ttt's item-0 block of o with his network's half zeroed, κ̄°, c°, LayerNorm over unmasked entries. It is read from W_{t−1} **after the whole sweep and the box of step t − 1** (▲ CCEN2's "act head reads code° while the step runs seq": nothing of the sweep at t reaches a_t; test `ta.causal_order`).
- **▲ The twin, c^tw = c|_{W_{t−1}→W₀}:** the same head, the same draw ε, the same context, ring and κ°, with r̆ recomputed from the resting network W₀ in place of W_{t−1} (`read_at = w0`). Under `strong`, his half is zeroed in both, so the twin differs from the act only through her network W^∘. **a − a^tw is what her conversation-trained memory put into her act: a lived share, not need.**
- **υ ∈ [0, 1] = `lived_share`**, an engineering code: drawn {1, 0, U(0, 1)} at gate and stage-B scale only as a diagnostic; never in u; never settable live; **1 live**; never reported against ϑ_N. Live, υ = 1 makes the twin unused, so the twin's read is not computed live (`twin_live = skip`, engineering; `ta.twin_skip_live` checks bit-identity).
- **G_k, R**: v9's one frozen body map (d = 32, K = 16), hash-checked; R is displayed once in (3·ta″). a_t is her command rendered as a 65-channel frame; ā^∘ the corollary discharge (ε = 0); x^cd her typed reading plus her typed residual.
- **ε_t**: live, one draw from 𝒩(0, I₃₂) truncated at ±ε_max; in training, the draw implied by her recorded frame, clamped to ±ε_max (one constant). Scheduled-sampling frames use a fresh truncated draw ε′, and **the typing draw follows the frame** (EN3's sixth route).
- **Write copies** a^w, a^{tw,w}, c^w, c^{tw,w}: the head on K4's write copy of r̆ (and of r̆ at W₀), under no_grad; in stage B from the EMA target copy (0.999).

### In words

- She keeps two small networks per conversation-pair, **one for what she does and one for what he does**. Each maps "a moment like this, and how far ahead" to what that person did that far ahead.
- When a stretch of the future has been lived, each network takes **one ordered step**: first its hidden layer, by the exact best length along its gradient on its own linearised fit, inside a trust region; then its output layer, by the exact best length at the hidden features the first move actually produced. A box bounds the whole departure from the population network.
- **Every step's effect is measured, and part of it is proved.** After each step the memory knows exactly how much its fit improved, and it also checks a sufficient condition, from quantities it already has, under which the improvement is guaranteed whatever the curvature of its units. The share of steps whose improvement is proved is printed beside the share observed.
- **Her face and head frame come from a generator in her own body's coordinates**, reading what her memory forecasts (with his part masked), her last 0.8 s of her own readings, and her speech path. Beside each act sits **its twin: the same act, at the same random draw, with her memory replaced by the population network.** The difference is what living with this partner put into her act.
- What she stores as her own act is what she did (`lived_share` = 1 live). In training, a diagnostic draw stores only part of the difference, to measure how much of her acts her memory carries.
- **His raw futures move only his network.** Her network, her act, its twin, her context and everything she reads depend on his raw values only through her body's reading of him: this now includes the keep statistic, which reads his movement through her body map at his recorded frames only.
- **Nothing names** a situation, a behaviour, a feeling, a kind of moment or a timescale that matters.

---

Designer EO2, round EO, 2026-12-22. Slot: row EO2 of op-round-EO/00-brief.md, **test-time memory with her acts (J-ta″)**: EN6 with the ordered step as its setting and a certified-decrease log; D19 in EN2's form; EN3's act head on it with the twin read at W₀; three lines; priced on its own and as an adder; every EN critic objection against EN6 and against J-ta′ answered.

**Read:** the EO brief (its Rules for a design followed as written); problem-core-operation.md (the decision of 2026-12-21 last); brief.md (Goal, Principles); report.md (the summary, the open list with its round-EN context notes, Report 139); critic-CCEN1, critic-CCEN2 and critic-CCEN3 in full where they concern EN6, EN3's J-ta′, D19, the v9.1 list, the joins and the EO slots; EN6 in full; EN3 in full; EN1's count section, v9-1, v9-9, v9-16 and the H6 interface; EN2's W3′.2 (D19 exact) and its forms table. The X-files X1–X3 were consulted for the ingredient tags only. **No data was opened.** For shapes I relied on what EN6, EN3 and v9 quote from training/data/README.md and loader.py: 100-ms frames; f0 NaN when unvoiced; face zeros where no face is present.

**Private checks** in /tmp/claude-0/EO2/ (numpy on random tensors; **not evidence**):
- `len.py` (CCEH1's, unchanged) over eo2.md and the parents' display files: the counts above.
- `chk.py`, `chk3.py`: one person's network (192 hidden, 65 outputs, 1–14 writers, weights in [0.05, 1], Xavier start), 300 random cases per cell, the ordered step at η̄ = 0.9, innovation scales 1, 3, 10, ε_a ∈ {¼, ½, 1, 2, 4, 8}. They compute the actual ratio ρ̃ after (2s) and the certificate of §2.2.
  - Soundness: no case was certified with ρ̃ > 1 (as the derivation requires).
  - Observed ρ̃ > 1 in no case (largest 0.86), as EN6's check found.
  - **Certified share:** 88–100 % at ε_a ≤ ½; 4–27 % at ε_a = 1; 0–3 % at ε_a ≥ 2.
  - With CCEN1's Frobenius form of the curvature bound the certified share was 0 % at ε_a ≥ 1 (`chk.py`); the entrywise form below is the usable one.

  This confirms only the shape of one claim in §2.3: **raising ε_a moves the step's safety from proved to observed.** None of this is a figure for Seamless.

**Primary sources** (as in EN6 and EN3, plus those marked new; content from memory where not checked):
- Sun et al. 2024 (TTT layers); Behrouz, Zhong and Mirrokni 2024/25 (Titans); Behrouz, Razaviyayn, Zhong and Mirrokni 2025 (Miras); Schlag, Irie and Schmidhuber 2021; Yang et al. 2024 (DeltaNet, Gated DeltaNet); von Oswald et al. 2023 (mesa layer); Finn, Abbeel and Levine 2017 (MAML); Widrow and Hoff 1960 (NLMS).
- Nocedal and Wright, *Numerical Optimization*, 2nd ed. (2006), ch. 4 (Cauchy point, trust regions) and ch. 10 (nonlinear least squares); Golub and Pereyra 1973 (variable projection, the order of (2s), as CCEN1 placed it); S. J. Wright 2015 (block coordinate descent).
- von Holst and Mittelstaedt 1950; Sperry 1950; Wolpert, Ghahramani and Jordan 1995 (efference copy, comparator); Pearl 2001; Nasr-Esfahany, Alizadeh and Shah 2023 (counterfactual identifiability under bijective mechanisms, as CCEN1 cited it); Bengio et al. 2015, Huszár 2015 (scheduled sampling and its improperness).
- **New:** Wilson 1927 (the score interval for a binomial proportion), for the ratio and bite rules (from memory). Goguen and Meseguer 1982 (non-interference), the frame CCEN1 gave EN2's defining test (from memory).

---

## 1. Objection table: every EN critic objection against EN6 and against J-ta′ (EN3), with the repair and where it sits

| # | Source | Objection | Repair | Where |
|---|---|---|---|---|
| 1 | **CCEN1 EN6-S1 (serious)**; CCEN2 v9.1 item 1; Report 139 | EN6 stated D19 at `strong` as R(his recorded frame at t + 0.1) against R(his forecast mean). In `ttt` his forecast is f_{W•}, trained on his raw futures, so with R pinned at his recorded frames his raw frames still move the flag, n and ω^{∘,i}: r10 reopened through his own network | **EN2's `hers_reading` in both strong rows** (persistence in her body's coordinates; R at his recorded frames t and t + 0.1 only). The forecast forms survive only as the evaluation D19-e, read by nothing (`guard.d19e_unread`). **`p3.her_state` with EN2's pinned door and its power check** (unpinned: her key must move) runs over every singular-evening × keep × criterion × hold × floor × K4 × `gap_carry` cell, memory not held fixed, **now with her act, its twin and x^cd in the list** | where-list (n); §3; §5 |
| 2 | **CCEN1 EN6-m1** | The 1 % ratio rule could be a certificate | **Certified-decrease log**, per person and step, pre-box: an exact sufficient condition (not a first-order one) for ρ̃ ≤ 1 under (2s), with an entrywise curvature bound that is usable at ε_a ≤ 1 (CCEN1's Frobenius form certifies nothing there; private check). The certified share is printed beside P(ρ̃ > 1) on all live steps and on F^p. `ttt.cert_sound` is a code test of the theorem (no certified step with ρ̃ > 1 + 10⁻⁵) | §2.2–§2.3 |
| 3 | **CCEN1 EN6-m2**; CCEN2 §0; CCEN3 EO slot | (2s) is predicted to be the operation actually trained, so a run could report 353 for a run that used 385 | **(2s) is the setting** (the brief's row). Every run reports 385 (memory) or 723 (with acts). The joint form survives only as the departure test `nest.en6_joint` and as an unbooked flag value. The ladder loses its first rung | Count; (2s); §2.4 |
| 4 | **CCEN1 EN6-m3**; CCEN1 expressivity (Kalman) | The writer-span step (a damped ≤ 14 × 14 Gauss–Newton solve of W₂, the VarPro solve of the linear block) is still open; the memory is uncalibrated against Kalman fast weights | **Left open, labelled.** It is admissible inside (2s) under R1, and under (2s) it would replace only the (p, 2) step, so it composes with this file unchanged. Not booked here: the brief's row asks for the ordered step and the certificate, and the span solve brings a damping constant at the centre of the step. `w2_step ∈ {line, span_gn}` is reserved as a flag value with no code path (`rows.reserved_flag`), offered to EP. The read variance stays D_θ's (labelled "uncalibrated memory") | §12; §14; §17 |
| 5 | CCEN1 EN1-m3; **CCEN1 EN3-m1** | One trust-region form (η̄ inside) in v9; J-ta′ kept EM6's form (η̄ outside) | (2s) as EN6 filed it, η̄ inside, in display, where-list, code and `ttt.clip_form` | (2s) |
| 6 | **CCEN2 item 2**; **CCEN3 EN6 m2** | Three names, two types for the keep statistic (`keep_ch`, `keep_stat_rows = through_R`, `hers_R`) | **Canonical: EN2's bundle `keep_stat ∈ {all, hers_reading, hers}`** expanding to `keep_ch` (a channel set) and `keep_his ∈ {raw, reading, none}`. `keep_stat_rows`, `through_R`, `hers_R` are aliases; `names.aliases` checks type and value set, not only the object | where-list; §11.2 |
| 7 | **CCEN2 item 3** | EN6's forward calls plain LN under `strong`, so his zeroed slots shift her LN statistics | `mLN(·, live_mask)` in the forward (line 9 of §7); `p3.ln_unmasked` extended to ttt and to the act head's LN | where-list; §7 |
| 8 | CCEN2 item 9 | Take EN6 §11 whole; `ttt_order` an alias; freeze 2 holds "the adopted rung" | Taken; `ttt_order` ≡ `step_order`; freeze 2 holds "the adopted rung, ε^p_a and τ^p per person" | §11 |
| 9 | CCEN2 item 12; CCEN1 EN1-m2 | Counts quoted at owners' figures | 723 (acts), 385 (memory), 595 (J-tp-seq) | Count; §11 |
| 10 | **CCEN2 §6 (ladder cost)** | The ladder is predicted to fire along three re-gates (+3.8), not one | With (2s) as the setting, the shrink rung and its re-gate are gone. **The raise path is screened offline in one pass on the gate checkpoint (T9) and only the final setting is re-gated once** (CCEN2's second form), labelled "screened on a checkpoint trained at ε_a = 1". **The predicted path is booked as the central figure (+1.2); "nothing fires" is the low end** | §2.4; §10 |
| 11 | **CCEN2 §6 (noise)** | 1 % on 1,000 flagged moments is close to a coin flip near the threshold | **Floor 5,000 flagged moments per person**; **Wilson rule**: pass if the 95 % Wilson upper bound ≤ 1.5 %, fail if the lower bound > 1 %, otherwise extend the evaluation over validation lives up to a cap of 50,000 flagged moments, where the point estimate ≤ 1 % decides. Written before any run, reads no loss. Applies to R-ratio and R-bite alike | §2.4 |
| 12 | CCEN2 §6 (gradient) | Where s^p < 1 binds, η̄ gets no gradient from those moments | Logged: share of η̄'s gradient mass from steps with s^p < 1, per person, beside the bite shares. No change to the step | §2.4; §8 |
| 13 | CCEN2 §6 (ratio log price) | v13 omits the ratio log's cost | Booked here (free under (2s), §6.4); handed to EO1 with the certificate's +0.35 M MACs | §6.4; §11 |
| 14 | CCEN2 §8 (J-tp) | J-tp must book `per_target` and EN2's `all_fp32` R† | The `complete` memory row is J-tp-seq (595) at the gate, with `all_fp32` (≥ 7 GiB). **Acts at `complete` are not booked** (labelled) | §10 |
| 15 | **CCEN3 EN6 m1**; Report 139 ("stale text") | §13.5's D19 row read "R evaluated at his forecast mean" | Registry row rewritten: "**D19: R at his recorded frames t and t + 0.1 only (t − 0.1 for the printed constant-velocity reference); no forecast or candidate frame of his can be passed in**" (`guard.keep_his_recorded`); D19-e for every forecast form | §13.5 |
| 16 | CCEN3 EN6 m3; CCEN3 §2.1 m7 | (pull off, floor > 0) raises; the reason belongs in the label | Label: "in `ttt` the floor's only destination is W₀, which is the pull's, so (off, > 0) cannot be separated from a pull at rate r_min" | §13.1 |
| 17 | CCEN3 EN6 m4 | `omission.stings`' placement sentence ("not separable", not "not written") | Kept. Added: under the strong forms, his expected change that does not come cannot make a moment singular through `common` (D19 measures movement) | §13.2 |
| 18 | **CCEN3 ruling 15 (condition)** | Run-level rules reading both persons' logs are population learning only on the training population | Label beside the shrink and bite rows: "run-level rules read the training population's logs only". **`guard.ttt_rules_population`**: the rules accept only lives tagged as the training population; any re-gate on lives recorded with the operator reads her network's logs only under `strong` | §2.4; §13.5 |
| 19 | CCEN3 §2.6 optional repair | One shared ε_a and τ lets his network's overshoot set her network's bound | **Adopted: ε^p_a and τ^p per person**, each set from that person's logs only (zero tokens). Her network's bound at "off" is then independent of his network entirely | where-list; §2.4 |
| 20 | **CCEN3 ruling 16** | The precedence (stability, then fidelity at "off") and its placement label belong in v13's row and the live display | The label "bounded on hidden features at ε^p_a = … (B-trust binds on x % of flagged moments, mean shrink y)" is printed beside "off" in the configuration display, per person, when the raise path ends short of R-bite | §2.4; §13.1 |
| 21 | CCEN3 ruling 14 | `drain_scope` faithful; a drain moves toward W₀ | Placement fact kept, plus the act's form of it: **after a full drain of her network, act ≡ twin exactly**, so a full drain returns her manner to the population's manner as well as her memory (`ta.twin_at_w0`) | §4.2; §13.1 |
| 22 | CCEN3 §7 (EO3 slot on EN6) | State the ladder's prediction as a gate rule; D19's wording | §2.4's gate rule (screen ε^p_a ∈ {2, 4, 8} and τ^p ∈ {2, 4} in one pass when R-bite fails at 1); D19 as row 15 | §2.4 |
| 23 | **CCEN1 (J-ta′ sharpened label)**; CCEN3 ruling 7 | The shared-draw coupling should be labelled precisely | Beside every `lived_share` result: "**lived share under the shared-draw (W₂-optimal, comonotone) coupling: the only one of the three named that is zero when act and twin laws coincide; identified within the location–scale model class, not beyond it**". `twin_draw = independent` (E16) prints its sensitivity | §4.3 |
| 24 | CCEN1 EN3-m3 | On clamped frames the training act is not her recorded latent | Label: "on clamped frames the lived share is computed at the boundary quantile"; clamped share logged | §4.3 |
| 25 | **CCEN2 EO6 slot** (J-ta′) | The act head reads code° while the step runs seq; price J-ta′ on a set without a chain | **Order:** a_t reads r̆_{t−1}, built from W_{t−1} after the whole sweep and box; no quantity of the sweep at t reaches a_t; her act reaches W only through bins the schedule closes later (`ta.causal_order`). **Stage A** trains on the host's adopted numerics; **stage B** re-reads R-ratio, R-bite and the certificate on its own gate run, because x^cd and her typed x block change the memory's inputs; if a rung or constant changes, it is printed and stage A's head is kept as stage B's start. **Priced on its own, with no chain** (§10) | §4.5; §10 |
| 26 | CCEN2 §3 (J-ta′ price) | J-ta′ lean 8.3 (7.85 net) on a set with EN6's checkpoint | Re-priced with this round's items: act adder 8.7 (8.25 net) central | §10 |
| 27 | **CCEN3 §5 join 3** | J-ta′ under EN2's flag | This file is that join: ω's keep code reads `hers_reading` in both strong rows | where-list; §3 |
| 28 | **CCEN3 §2.3 (label)** | On an H′ or J-ta′ host live, ϑ_N has no site, and an operator setting must not look as if it acted | The configuration display prints "**ϑ_N: no site on this host; its setting has no effect**", and the harness **warns, not raises**, when ϑ_N is set to need-free or mix on this host (`rows.theta_no_site_warn`). `rows.u` asserts the ϑ_N slot is read only where `twin = delta0_zero`, which never holds here | §13.1 |
| 29 | CCEN2 §3 obj. 1; CCEN3 §2.3 m1 (affine typed partner slot) | Against J-ae′'s body: an affine typed input fed to a law trained on convex ones | **No body here, so not applicable as such. The analogue is checked:** her typed frame y° = ỹ° − (1 − υ)(a^w − a^{tw,w}) is affine in frame space and can leave the recorded per-channel range at υ < 1, and it feeds her network's targets and both networks' keys. **Coverage log `ta.typed_range`**: share of y° entries outside the per-channel range of recorded frames, per υ draw; if it exceeds 5 % at υ = 0, the υ = 0 diagnostic is printed with "typed targets outside the recorded range". υ = 1 live, so nothing live is affected | §4.3 |
| 30 | EN3 §6 ("E15 has no analogue in J-ta′"); CCEN3 ruling 8 | — (EN3's own statement) | **Found here: there is an analogue.** His network's keys read contexts that include her typed frames, so inside E1's Φⁿ a substituted act of hers moves where his futures are written in W•, and so her forecast of him, with his frames held. Registered as **E15-ta**, guarded (`guard.ta_partner_keys`): W•'s write keys come from realised contexts only, except inside Φⁿ; Φⁿ exports no forecast of him. D gains the parts ΔW° and ΔW•, labelled | §4.4; §13.5 |
| 31 | CCEN1 EN3 expressivity | Influence identified under feedback (her live ε as an instrument) is not represented | Left out here (EO6's slot). Placement: any such evaluation on this host would be a new route to the forecast handle and must be registered and wired to nothing, like D | §14 |
| 32 | CCEN1 R-N1 (own application) | The twin's argument (r̆ at W₀) is a function of the state and sat in the where-list | Displayed in (3·ta″) as c\|_{W_{t−1}→W₀} (+1 token) | (3·ta″) |
| 33 | CCEN2 item 13; EN2 | `p3.her_state` takes EN2's batched grid and pinned door | Taken: the grid's operator cells are u values, one per stream, 13 batches of 64 per (`p3_form`, `k4_phase`, host) | §5 |

**Every objection the three EN critics made against EN6, and against J-ta′ in EN3, has a repair above. None adds a line; one token is added by R-N1.**

---

## 2. The ordered step as the setting, and the certified-decrease log

### 2.1 Why the ordered step is the setting

- f = W₂ tanh(W₁k + b) is a separable nonlinear least-squares model. Under (2s) the nonlinear block moves first on its linear model, then the linear block takes an exact line step at the **actual** h′ = tanh(W′₁k + b′₁). This is variable projection's order (CCEN1, Golub and Pereyra).
- For person p with live writers, let r be the stacked weighted residual at W̄, r′ the actual residual after the (p, 1) move, and u′₂ the projection of r′ on the line of J₂g₂ at h′. Since r is linear in W₂ given h′, the (p, 2) step with factor η₂ = η̄^{(p,2)}·‖Jg‖²/(ε₀ + ‖Jg‖²) ∈ (0, 1) gives exactly
  ‖r″‖² = ‖r′‖² − (2η₂ − η₂²)‖u′₂‖² ≤ ‖r′‖².
- So **the step's ratio is at most that of the W₁ move alone**, and only tanh's curvature within the trust radius can push it above 1 (CCEN1 ✓; EN6 §3.1).
- **The joint step's cross term −ΔW₂·Δh is gone by construction.** The ladder's first rung therefore disappears, which is most of CCEN2's +3.8.
- **Cost:** one more forward of the memory at the writers per person (h′, e′), which also makes the residual-ratio log exact and free: ρ̃ = (‖r′‖² − (2η₂ − η₂²)‖u′₂‖²)/‖r‖², with no further forward.

### 2.2 The certificate (exact sufficient condition; derived here)

Per person p, writers i ∈ 𝒲^p, w_i = ω_i ⊙ m_i ⊙ ς_i, pre-activations a_i = W̄₁k_i + b̄₁, and the actual (trust-scaled) pre-activation move Δa_i = ΔW₁k_i + Δb₁ with ‖Δa_i‖_∞ ≤ ε^p_a.
1. **Taylor with remainder, per unit:** tanh(a + Δa) = tanh a + (1 − tanh²a)Δa + ½tanh″(ξ)Δa², with |½tanh″| ≤ c_t := 2/(3√3) ≈ 0.385.
2. So the actual residual after the (p, 1) move is r′ = r_lin − E, where r_lin = r − J₁Δ₁ is the linear model's residual and E_i = √w_i ⊙ W̄₂ρ_i with |ρ_{i,u}| ≤ c_t Δa²_{i,u}.
3. **Entrywise bound:** |E_{i,c}| ≤ c_t √w_{i,c} Σ_u |W̄₂|_{cu} Δa²_{i,u}. Hence
   ‖E‖₂ ≤ B_E := c_t ‖[√w_i ⊙ (|W̄₂| (Δa_i ⊙ Δa_i))]_{i∈𝒲^p}‖₂.
4. ‖r_lin‖² is known exactly from quantities the step already forms: ‖r‖² − 2⟨r, J₁Δ₁⟩ + ‖J₁Δ₁‖², with J₁Δ₁ the directional derivative of (2s) scaled by the actual step. (For an exact Cauchy step this equals ‖r‖² − η₁(2 − η₁)‖u₁‖², η₁ = s^p η̄^{(p,1)}α/α*.)
5. **Certificate:** if ‖r_lin‖ + B_E ≤ ‖r‖, then ‖r′‖ ≤ ‖r‖, and by §2.1 ‖r″‖ ≤ ‖r′‖, so **ρ̃ ≤ 1 before the box, proved.** This is exact (no first-order truncation), uses no post-step forward, and adds no parameter.
6. **The box** can undo part of a decrease (a projection of W − W₀). The certificate is a statement before the box, as EN6's non-expansion is. The box's effect stays its own log (ρ against ρ̃).

**Against CCEN1's form.** CCEN1 bounded the remainder by ‖√w ⊙ W̄₂‖·ε²_a·√|𝒲^p| to first order. Two changes: the bound is exact rather than first-order, and |W̄₂| acts on the per-unit squared moves rather than a norm times ε²_a. In the private check, the Frobenius form certified nothing at ε_a ≥ 1, while the entrywise form certified 4–27 % at ε_a = 1 and 88–100 % at ε_a ≤ ½ (not evidence).

**Cost:** one product |W̄₂|(Δa ⊙ Δa) per writer and person (≈ 0.17 M multiply-adds per person per frame) under no_grad, training and evaluation only (off live with `log_ratio = live_off`).

### 2.3 What is logged, and what it means

Per person, `p3_form`, singular-evening level and criterion, as histograms (never per-step tensors, never read by any live reader): deciles of ρ̃; P(ρ̃ > 1); P(ρ > ρ̃) (the box); the **certified share**; s^p; the box bit; flag membership; and the share of η̄'s gradient mass from steps with s^p < 1. Each is reported on all live steps and on the flagged set F^p.

- **Reading:** certified share + observed P(ρ̃ ≤ 1) say how much of the step's safety is proved and how much is only observed. **Prediction (not evidence):** at the ε_a the raise path is likely to end on (2–8), almost nothing is certified and nearly everything is observed safe. So the run is safe by observation, and the report says so.
- **`ttt.cert_sound`** (code test, synthetic tensors, 10⁴ cases per ε_a): no certified step has ρ̃ > 1 + 10⁻⁵. A failure is a code bug, not a finding.

### 2.4 The rules at the gate (engineering; run-level; per person; written before any run; never by loss)

- **F^p** (EN6 §4.2): (a) the moments the keep statistic flags at the top keep level under each criterion (computed as a log at every keep level, "off" included), and (b) the top 0.1 % by person p's standardised innovation norm. **Floor: 5,000 per person**, extended over validation lives as needed.
- **R-ratio (per person):** P(ρ̃ > 1) ≤ 1 % on live steps and on F^p, each decided by the Wilson rule (row 11).
- **R-bite at "off" (per person):** B-trust and B-box each bind on ≤ 1 % of F^p, by the same Wilson rule.
- **Gate rule (the prediction stated as a rule):**
  1. Gate at ε^p_a = τ^p = 1 under (2s).
  2. If R-ratio fails: halve ε^p_a (at most twice), then `step_norm = block_bound` (labelled "the model-exact step was not implementable on this data"). Under (2s) this is not predicted.
  3. If R-bite fails: **one offline screening pass** (T9) over ε^p_a ∈ {2, 4, 8} where B-trust binds and τ^p ∈ {2, 4} where B-box binds, on the gate checkpoint and validation lives. Keep only settings passing R-ratio, `ttt.step_alive` and `ttt.jac_norm` ≤ 1.05. Adopt the smallest that also passes R-bite.
  4. **Re-gate once** at the adopted setting, labelled "screened on a checkpoint trained at ε_a = 1".
  5. **If none passes R-bite:** keep the largest setting passing R-ratio and print beside "off", per person: "bounded on hidden features at ε^p_a = … (B-trust binds on x % of flagged moments, mean shrink y)" or "bounded in state at τ^p = …". This is a labelled placement, not a level; "off" is not renamed.
- **Precedence, stated once:** stability first (a setting failing R-ratio is not implemented at any level), then fidelity at "off" (the smallest bite). Neither is by loss.
- **Population only:** the rules read the training population's logs; each person's constants are set from that person's logs only (rows 18, 19). His constants never set hers.

---

## 3. D19 in EN2's form inside the ttt keep code

- **The statistic** is EN2's (where-list, n). In ttt it reaches the memory only through n^{p,i} in ω's keep code. Under criterion `common`, one flag per moment serves both networks; under `own`, each network takes its own person's statistic.
- **Why no forecast of him can be the reference here**, in ttt's terms: his forecast mean is L G_τ f_{W•}(…), and W• is a function of his raw futures. Pinning R at his recorded frames does not pin R at f_{W•}(…). The pinned door would see the flag move with his raw frames, and with it n, ω^{∘,i} and W^∘ (CCEN1 EN6-S1). Persistence evaluates R only at recorded frames, so pinning R pins the flag exactly.
- **One rule in both strong rows.** EN6 used "the innovation of his reading rows" at `complete`. EN2's single rule (`hers_reading` in both) keeps `strong` and `complete` paired, so Δ(complete ‖ strong) carries no change of keep criterion (CCEN1 EN1-S1's last point).
- **Constant-velocity reference, printed beside, read by nothing** (where-list), together with EN2's flag-agreement rates among all, hers_reading, hers and D19-e per keep level. It sets no n and no rule reads it (`guard.keep_ref_unread`).
- **Cost:** none beyond v9's. The readings are cached from the key, and the constant-velocity reference adds one cached reading (t − 0.1).
- **Label beside the keep row and `omission.stings`:** under the strong forms his part counts his movement as her body reads it, so a change of his that was expected and does not come cannot make a moment singular through `common`.

---

## 4. Her acts on the test-time memory

### 4.1 What the act head reads and writes

- **Reads:** r̆_{t−1} (her seat, code°, under sg); her ring of typed readings e°_{t−8:t−1}; κ°_t (her speech path's timing features, as EN3). **Never:** u, D, his raw frames or stored raw values under `strong`, the loader's turn labels, `lived_share`.
- **Writes, under sg:** her typed frame y° into her rows of the writers' targets (bin means), her typed x block and x^cd (113 inputs) into `build_x`, and her typed reading e° into the ring.
- **Live:** a_t is rendered as her face and head frame; her voice and word channels are a prediction of her speech act, which Claude's words and the speech path realise (EN3 §2; Principle 4: the act head never waits for Claude, and Claude never reads it).

### 4.2 The twin at W₀, and what it measures

- **c^tw = c|_{W_{t−1}→W₀}**: same head, same draw, same ring, same κ°; only the memory read is the resting network's. Under `strong` the act head sees only her network's half (code°), so **a − a^tw is what her network W^∘, learned during this conversation-pair's life, put into her act.**
- **Exact cases (each a test):**
  - at a life's birth, W = W₀, so a ≡ a^tw and every υ writes the same (`ta.twin_at_birth`);
  - after a full drain of her network (`partner_drain = full` with `drain_scope = both networks`), the same holds (`ta.twin_at_w0`);
  - with the pull on, W^∘ relaxes toward W₀ at the learned rates over an absence, so act and twin converge at those rates (placement fact beside `own.time`).

  **This is the J-ta analogue of ϑ_N's satiation identity: the lived share is exactly zero where her memory holds nothing of this life.**
- **It is not need.** There are no body variables here, so the twin cannot remove a need share. **ϑ_N has no site on this host** (CCEN3 ruling 6), and the display says so (row 28).

### 4.3 `lived_share` (υ): typing, labels, coverage

- υ is engineering, 1 live: her memory stores what she did. Drawn {1, 0, U(0, 1)} at gate and stage-B scale only, it measures how much of her acts her lived memory carries.
- **Typing routes closed at υ < 1** (EN3's six routes, as they exist without a body):
  1. her rows' targets (y°);
  2. ring, her x block, x^cd (e°, y°);
  3. the twin's read (W₀, not only the head);
  4. the spread of her random part (act and twin at one draw);
  5. **his network's keys**, which read contexts built from her typed block (this file; the analogue of EN3's typed partner slot);
  6. the draw of a generated context frame (typed at ε′).
- **Labels:** the coupling label (row 23); the clamped-frame label (row 24); the coverage log `ta.typed_range` (row 29).

### 4.4 `seek.forecast`: the direct effect, on validation only, read by nothing

- **D^{(n)}_t(a′, a″) = Φⁿ(S_{t−1}; a′, ĥ) − Φⁿ(S_{t−1}; a″, ĥ)**: n ∈ {1, 10} steps of the three lines with her frame at t set to a′ or a″, his frames held at the forecast of him made at t − 1, evaluated at (ā, ā^tw), on 1 % of validation frames, under no_grad. Two rows side by side, none chosen: `dir_form = controlled` and `interventional`.
- **Parts:** ΔW^∘ (her network), Δc (her context), and **ΔW• (his network's writes moved by her substituted act through the keys, his frames held)**: her model of him taking in her act. Label: "direct-effect contrast on her state, including her memory of him (the ingredient of off's score; nothing scores)".
- **D is a vector, never a score.** The "on" form is not written. Routes E1–E14 and E16 hold as EN3 registers them, with T1–T9 and the new E15-ta (§13.5).
- **Placement fact (EN3's, kept):** the act head is a fit of how people act; if recorded people chose acts by forecasting their partner, that regularity is in the fit; nothing here computes, scores or optimises an effect.

### 4.5 Order inside a step, and the closed loop

- **Order:** a_t ← head(r̆_{t−1}); then decay, the ordered sweep, the box, the read, r̆_t. Her act reaches W only as a lived frame inside a bin the schedule closes at a later step (`ta.causal_order`).
- **The fast self-loop (new on this host; stated, not hidden):** live, her rendered acts become her network's targets, and the next act reads her network's forecast. This is a self-loop through a learner that adapts within seconds, faster than the chain's slots.
  - **Bounded by construction:** ‖a‖_∞ ≤ B_G (convex mixtures of bounded generators); W − W₀ stays in the box; every quantity EN3's Proposition B′ bounds stays bounded at every υ.
  - **Not bounded: settling into a fixed manner.** `ta.closed_loop` logs, per υ draw, the power-iteration estimate of ∂a_{t+10}/∂a_t **through W** (his frames from a held-out recording), the 60-s drift of her act statistics, of ‖W^∘ − W^∘₀‖ and of the forecast of him. Logged, never a condition. Label: "open-loop data, closed-loop use; his frames do not respond to her generated acts".
  - **In training the loop is open:** her targets are recorded frames, except under the Rule A arm `own_src = sched_all`, which is the only arm that trains the loop through W^∘ (label: "under `sched_all`, what training writes as hers is partly her generated act").

---

## 5. Principle 3: routes and the defining test

| Route from his raw values | Closed by |
|---|---|
| inner gradient, step length, clip, live count | the split by person; per-person blocks; per-block trust region; per-person writer sets (EN6) |
| ς at "learned" or "dilute" | per person |
| **r10: the keep flag into ω^{∘,i}** | **`hers_reading` (D19 in EN2's form): R at his recorded frames only** |
| trackers into c (κ̄, novelty, summaries) | her rows only (W3′ (a)); **masked LayerNorm** |
| his half of o into Π, D_θ | per_target (W3′ (b)) |
| **into her act, its twin, x^cd and the ring** | r̆ through `p3.mask_him` (code°); the twin's read masked the same way; x^cd and e° from her own frames and R |
| **ε^p_a, τ^p, the step order** | run-level, per person, from the training population's logs only; her constants from her logs |
| summaries of W, ρ, ρ̃, certificate, s^p | logs only (`p3.ttt_no_state_summary`, extended) |
| his network W• | his raw futures reach only his own forecast (mean and decoder correction via code•), as the record's scope permits |

**`p3.her_state`, extended** (phase 0b, synthetic tensors, EN2's pinned door with its power check, EN2's batched grid). The finite difference with respect to his body channels, **memory not held fixed**, must be exactly 0 except through R (D19 included) for: W^∘ at every step; ω^{∘,i} and n; η̄, λ, every key; o^∘; code°; κ̄; every input of x; **a_t, a^tw_t, ĉ_t, x^cd, e°, y° and the ring**. The difference runs at every cell of singular-evening × keep × criterion × hold × floor × K4 reading × `gap_carry` × `p3_form`. Under `weak` it is reported, not required.

---

## 6. Shapes, parameters, state and cost

### 6.1 Inputs and outputs (per stream, per 100-ms step)

| Object | Shape | Source |
|---|---|---|
| both people's cleaned frames, validity | 2 × 65; 2 × 65 | `inputs.clean` |
| contexts c^r_t; previous c^∘_{t−1} | 2 × 512; 512 | v10's `build_x` (with her typed block and x^cd) + context MLP |
| writers' c^{w,i}, y^i, m^i, n^{p,i} | ≤ 14 × 512 (fp16); ≤ 14 × 130; ≤ 14 × 130; ≤ 14 × 2 | v10's ring; n from `hers_reading` |
| r̆_{t−1}, r̆⁰_{t−1} | [B, 1,728] each (r̆⁰ training only, when υ < 1 or for D) | `p3.mask_him` on ttt's read |
| typed ring | [B, 8, 49] fp16 | her typed readings + validity |
| κ°_t, ε_t | speech features; 32 | EN3 |
| **outputs** | a_t (65; 55 rendered live); (μ, σ²) of both people × 7 windows; o^r [2, 910]; logs (histograms) | (3·ta″) |

### 6.2 Parameters

| Parameter | Count |
|---|---|
| ttt's own (W₀ 49,920; Θ_K, Θ_Q 67,584; Θ_ω 68,770; e_h 112; four step heads 2,052; Θ_λ 196,992) | ≈ 0.385 M |
| v9's shared parts (context MLP, heads, Π, D_θ, VIB, L) | ≈ 0.83–0.95 M |
| act head: Conv_g (49 → 64, width 8); MLP_g with LN (1,796 → 256 → 256 → 145); `build_x` widened by x^cd | ≈ 0.66 M |
| **trained in total** | **≈ 1.88–2.0 M** |
| EMA target copy of the act head (stage B, no gradient) | 0.59 M stored |
| R, G_k (frozen, hash-checked) | 0.24 M |

No repair adds a parameter. ε^p_a, τ^p, ε₀, ε_max, the 1 % and Wilson constants, ŝ's constants and `R.step2_rms` are not learned.

### 6.3 State (per stream)

W: 49,920 fp32 (0.20 MB) with its fp32 compensated-sum carry; the fp16 write ring (v10's); the typed act ring [8, 49] fp16; r̆_{t−1} (and r̆⁰_{t−1} in training) [1,728]; trackers and running scales (ŝ, ŝ^{cv}). No body.

### 6.4 Cost per frame (both persons, B = 1, forward, multiply-adds; private arithmetic)

| Item | MACs |
|---|---|
| EN6's step under (2s), with the exact ratio log | ≈ 7.0 M |
| certificate (training and evaluation only) | ≈ 0.35 M |
| act head, one pass live (act); two in training (act, twin) | 0.55 M / 1.1 M |
| twin's read at W₀ (training only, when needed) | ≈ 1.2 M |
| G mixtures, R on her frame | 0.4–0.8 M |
| **live** | **≈ 8.0–8.4 M** (10-Hz budget on the Mac: well inside v7's 1.9–19 M range) |
| **training** | **≈ 10.0–10.5 M**, plus the EMA copy's two passes in stage B |

---

## 7. Forward pass (30 lines; shapes)

B streams; persons p ∈ {0 her, 1 him}; J ≤ 14 writer–bin pairs; per person W1 [B,192,64], b1 [B,192], W2 [B,65,192]; `ein` a batched einsum, `sq` a summed square. `head_step` is EN3's §8 lines 271–293 with `twin = 'w0'` and share = υ.

```python
def ta2_step(inp, sch, st, P, cfg, u, live):                              # J-ta″: second='ttt', acts='efference', step_order='seq'
    st = tree_where(inp.reset, P.init_state(), st)                           # a life's birth: W <- W0, rings cleared, scales at population
    W, cz, ring, ar, trk, nrm, lam, eta, rb, rb0, lg = st                    # rb, rb0: r̆_{t-1} at W_{t-1} and at W0 (code°), sg
    f, v = inputs.clean(inp.raw, inp.face_present, P.pop)                   # invalid -> value 0, m = 0 (NaN pitch, absent face, no voice)
    act, ar = P.head_step(rb, rb0, ar, inp, f, v, cfg, live, ups=1. if live else cfg.lived_share)   # a, y_own, x_her, x_cd, L_self
    a = minimum(exp(-lam*cfg.step_time(inp)), exp(-cfg.r_min(u)*inp.dt_real)) if cfg.pull_on(u) else 1.  # v8-13's floor rule
    Wb, cz = decay_toward(W, P.W0, a, cz)                                    # per hidden unit and person
    hd = P.heads(P.mlp(mLN(P.build_x(f, v, act.x_her, act.x_cd, inp, cfg), cfg.live_mask)))   # masked LN; her rows only (strong)
    rec = ring.gather(sch.pos); kin = cat(rec.cw.float(), P.e[rec.h]); k = nrm(P.ThK(kin))     # k [B,J,64]
    om = keep_code(sigmoid(P.ThW(kin)), rec.n)                               # n from keep_stat='hers_reading' (D19, EN2's form)
    for p in (0, 1):                                                         # persons share nothing below
        Wp, yp, mp, et = Wb[p], rec.y[p], rec.m[p], eta[:, 2*p:2*p+2]        # her yp: bin means of typed y°
        h = tanh(ein(Wp.W1, k) + Wp.b1); e = yp - ein(Wp.W2, h); w = om[p]*mp*W_sing(e, nrm.scale[p], cfg, u)
        g1, gb = grad_W1(Wp, h, k, w, e); pre = ein(g1, k) + gb[:, None]     # δ1=(W2ᵀ(-w e))(1-h²); live writers of p only
        a1 = (sq(g1) + sq(gb)) / (EPS0 + sq(sqrt(w)*ein(Wp.W2, pre*(1 - h*h))))
        s1 = minimum(1., cfg.eps_a[p] / (et[:, 0]*a1*pre.abs().amax((-1, -2)) + 1e-12))   # trust region on the ACTUAL move, per person
        st1 = s1*et[:, 0]*a1; W1p = Wp.with_W1(Wp.W1 - st1*g1, Wp.b1 - st1*gb)            # block (p,1)
        h1 = tanh(ein(W1p.W1, k) + W1p.b1); e1 = yp - ein(Wp.W2, h1)       # recomputed at the moved W1: the order of (2s)
        g2 = grad_W2(h1, w, e1); a2 = sq(g2) / (EPS0 + sq(sqrt(w)*ein(g2, h1)))
        Wb[p] = W1p.with_W2(Wp.W2 - et[:, 1]*a2*g2)                          # block (p,2): exact line step at the actual h'
        lg = lg.add(cert_log(w, e, e1, h, -st1*pre, Wp.W2, et[:, 1]*a2, g2, h1, rec.flags), on=cfg.log_ratio)  # no_grad: ρ̃, cert, s1
    W1 = P.W0 + clip_elem(Wb - P.W0, cfg.tau)                                # the box, per person τ^p, after the sweep
    q = nrm(P.ThQ(cat(hd.c[:, :, None].expand(-1, -1, 7, -1), P.e.expand(B, 2, -1, -1))))   # [B,2,7,64]
    o = cat([mlp_eval(W1[p], q) for p in (0, 1)], -1).flatten(-2)           # [B,2,910]
    mu, var = P.read(o, hd, inp, cfg)                                        # (3·ta″) read: dec_code = per_target
    rb, rb0 = [p3.mask_him(P.read_vec(Wx, q, hd), cfg.p3_form, target=0).detach() for Wx in (W1, None if live else P.W0)]
    lam, eta = softplus(P.ThL(hd.c[:, 0])), sigmoid(P.a_eta(hd.c[:, 0]))    # used next step: read from c°_{t-1} there (G1)
    ring = ring.append(sch.head, ctx=(hd.c16, hd.cw16), y=(act.y_own, f[:, 1]), n=keep_flag(trk, inp, cfg.keep_stat))  # D19: R at his recorded t, t+0.1
    trk, nrm = trk.update_by_person(hd, rec.m, cfg), nrm.update_by_person(hd.e_all, rec.m, inp.dt_real)
    return (mu, var, act.a, act.loss), (W1, cz, ring, ar, trk, nrm, lam, eta, rb, rb0, lg)
```

**Notes.**
- Every Python branch is on a run-level flag; per-stream choices go through `tree_where`, `where` or masks. `P.read_vec(None, …)` returns nothing, so the twin's read is skipped live.
- `keep_flag` closes moment t at t + 0.1 from cached fp32 readings (EN2); it takes recorded caches only (`guard.keep_his_recorded`).
- `cert_log` forms ‖r‖², ‖r_lin‖² (from the step's directional derivative), B_E, ρ̃ (exact under (2s)), the certified bit, s1 and flag membership, as histograms. It is skipped live (`log_ratio = live_off`).
- `step_order = joint` survives as the flag value that `nest.en6_joint` exercises (a departure test); no booked run uses it.

---

## 8. Training data, objective, recipe and baselines

- **Data:** the Seamless Interaction train split through the harness's loader (training/data/loader.py), 100-ms windows of both people.
  - Per window: both people's 65 live channels (`face_bs` 52, `head_deg` 3, `voice` 9 with f0 NaN where unvoiced, log(1 + `stt_word_emits`)), `face_present`, Δt and gap flags, and the reset at a life's start.
  - Lives of 4–40 chained interactions under the harness's synthetic gap law (labelled). Validation and test use the harness's split with `eval_disjoint`.
  - Whoever the loader puts in seat 0 is "her" for that stream. The loader's pair-level turn labels are never inputs (`rows.no_named_inputs`). Similar real dyadic data only through the same pipeline; none booked. **No data was opened.**
- **Objective (one likelihood of the recorded features):**
  - **L_total**: v9's per-horizon masked Gaussian NLL of both people's future features over the seven windows, from (3·ta″)'s (μ, σ²) (her targets from code°, his from code•), the VIB term, and the K4 terms with shares (0.4, 0.2, 0.4), the word clause at factor 1 and (iii)'s two labelled forms;
  - **plus L_self** on her **recorded** frame (EN3's): −Σ_t m°_t[log 𝒩(z^R_t; ẑ_t, e^{ŝ_t}) + Σ_k q̃^R_{t,k} log q̂_{t,k}] − Σ_{t,c} m°_{t,c} log 𝒩(ỹ°_{t,c}; ā_{t,c}, e^{ŝ^y_{t,c}}).
  - The two share no gradient (r̆ under sg; every act quantity enters the host under sg; `guard.el3_grad_split`): an engineering split, not a second objective.
  - **The inner loss (1·ta″) is not a term of the objective**, and neither are the ratio log, the certificate or the gate rules (they read no loss and change only numerics constants). Θ_K, Θ_Q, Θ_ω, the step heads, Θ_λ, e_h and W₀ learn only through what later reads of W forecast, with the outer gradient first-order through every inner step of the 60-s chunk, through both blocks of the sweep (no `create_graph`).
- **No term rewards his expressions.** His frames are forecast targets, scored symmetrically with hers, and never a target of L_self. Nothing rewards, maximises or scores any change in what he does. D is never a loss.
- **Why this objective makes her state carry what brief.md asks:**
  - *Principle 2:* the only path from a pair's earlier history (beyond the context) to her forecasts and her acts is W. The likelihood pays W₀ for being a good population start, the step for moving toward this pair's regularities, the rates for keeping what keeps paying, and ω for storing what later forecasts use. What her acts carry of this partner is structure in a learned memory; nothing is named.
  - *Principle 3:* under `strong`, what she stores, how strongly, and what her act reads are shaped by him only as her own body reads him (§5).
  - *Principle 5:* each part has an ablation written before training (§15).
  - *Principle 6:* no act is chosen by any value; the act head imitates her seat, and its output re-enters her memory as what she did.
- **Input validity:** `inputs.clean` before any key, weight, target, reading, normaliser, flag, step or the act head; invalid channels are "not seen" (m = 0, v = 0 into R, value 0 with a validity bit in `build_x`). ε is 0 where no channel of her frame is valid. A person with no live writer gets step 0 and no ratio or certificate entry (0/0 skipped). Tests: `ttt.nan_free` (NaN pitch at every position of a 600-frame chunk, both orders of evaluation identical to the clean-masked run, every gradient finite), `el3.nan_pitch`, `data.face_zero_is_invalid`, `ttt.ratio_log_finite`, `ttt.cert_finite`.
- **Recipe:**
  1. R pre-fitted and frozen (hash; `R.step_rms`, `R.step2_rms` stored with it).
  2. Memory: v10's S-row structure, B = 64, L = 600, single-level checkpoints every 25 steps; AdamW on the harness's schedule; the §2.4 gate.
  3. **Stage A:** the act head on the frozen memory checkpoint (`el3_train = frozen_host`). Only L_self trains MLP_g and Conv_g. υ = 1 and x^cd off, so the host is untouched.
  4. **Stage B (full set only):** joint, x^cd and her typed x block in `build_x`, υ drawn per stream, EMA target copy, `own_src` and `ring_src` as Rule A arms with the fresh draw (criterion: free-running 60-s self-likelihood, with v9's L_pred on recorded context within Rule A's tolerance). The §2.4 logs are re-read on stage B's gate run (row 25).
- **Baselines:**
  - memory: v9's S at equal state; `f = linear` (a delta-rule memory of S's kind, labelled not S); `inner = fixed`; `gap_carry = blind`; `ttt_split = shared` (weak reference); J-tp-seq at the gate;
  - acts: persistence of her last frame; **the reflex forms** (context-only head; ring-only head), the decisive Principle-5 comparison; the frame-space head (no G_k); a matched GRU and a Mamba-style SSM reading both people's frames (his through R under `strong`), full set only;
  - **the memory-ablated twin as a head** (r̆ ≡ r̆⁰ always): act ≡ twin, the lived share 0;
  - **J-ta″ against J-ae′**, on one data stream and seed, if both are ever in a set.

---

## 9. Across gaps (labelled "synthetic gap law: shape in Δt set by construction; only the carry is scored")

- On a gap step nothing is written: (2s) is the decay alone; no ratio or certificate is logged. Per person and hidden unit, W − W₀ keeps min(e^{−λ_uΔt^ℓ}, e^{−r_min Δt}) of its departure; λ is read from the last context before the gap (placement fact beside `own.time`).
- **The act across a gap:** the typed ring is masked at a gap or a birth. After the gap, r̆ reads the decayed W, so **her act moves toward the twin at the learned rates**. This is the only way her manner with this partner fades over an absence here, and it fades only (placement fact: "only fades, by construction; 'moves' not representable").
- Rates below 10⁻⁵ s⁻¹ are carry whose Δt-shape is set by construction; not a defect (CCEM2's label). The share of units below it is logged per rate head.
- **Meta-credit:** the write side and the rates are credited for what survives a gap only within the 60-s chunk (≤ 120 s at L = 1,200). Rates slower than a day are "initialisation, plus the floor row, plus ≤ 120 s of pre-gap credit". The act head learns nothing from gaps.
- His not returning between sessions is not representable in training. Across a partner change W is not reset; only a life's birth resets it.
- **Floor columns:** EN6 §9.2's ceilings hold unchanged (weight-space T½ 4.85 days, 16.6 h, 41.6 min at 1 per week, day, hour; function-space interval a small-departure heuristic, "the ceiling is the guarantee").

---

## 10. Memory on the card and budgets (private arithmetic, not evidence)

### 10.1 Memory (24 GB home card; reserved ≈ allocated × 1.05–1.15 until `mem.reserved` measures it; rule: ≥ 1.8 GiB with a display)

| Run (B = 64, L = 600) | Allocated (GiB) | Reserved, est. | Headroom display / headless |
|---|---|---|---|
| memory, `strong`, per_target, (2s) | 9.9–12.3 | 10.4–14.1 | ≥ 8.4 / ≥ 9.4 |
| memory, J-tp-seq (`complete`, `all_fp32` R†) | 10.4–13.3 | 10.9–15.3 | ≥ 7.2 / ≥ 8.2 |
| **stage A** (memory frozen under no_grad; gradient through the act pass only) | 9.0–11.5 | 9.5–13.2 | ≥ 9.3 / ≥ 10.3 |
| **stage B** (joint; EMA copy, twin and r̆⁰ under no_grad) | 10.4–13.7 | 10.9–15.7 | **≥ 6.8 / ≥ 7.8** |
| long run (L = 1,200, two-level 100/25) | 10.5–13.1 | 11.0–15.1 | ≥ 7.4 / ≥ 8.4 |

The certificate and ratio log save nothing for backward. (2s) adds ≈ 34 MB. **Every row fits with ≥ 6.8 GiB of headroom with a display attached.** No fp64, no custom `Function`, no fused kernel.

### 10.2 GPU-hours

Data-centre = A100-80G-class GPU-hours, low–high (central). Home = one 24 GB card at κ = 1.3 / 1.6 / 2.0, replaced by phase 0's κ̂_ttt per block (CCEN2 §1.3). Days = home hours ÷ 24.

**The memory (EN6's lean with (2s) as the setting):**

| Item | Data-centre |
|---|---|
| EN6's lean as filed (phase 0 additions; gates: main, `f = linear`, `inner = fixed`, blind, J-tp-seq; full: main ×2, `f = linear`; evaluation) | 15.1–30.2 (21.7) |
| (2s) on every run (+3 % step time; the ratio log then costs nothing extra) | +0.65 |
| certificate log (gate and evaluation runs; 1 in 10 steps in full runs, by step index) | +0.3 |
| 5,000-moment floor and Wilson extension (evaluation) | +0.1 |
| **the predicted raise path** (one screening pass ≈ 0.2, one re-gate ≈ 1.0); 0 if nothing fires | **+1.2** (booked central) |
| contingent only: R-ratio rungs under (2s) (not predicted) | ≤ +1.2, not in the central figure |
| **memory lean** | **15.8–34.0 (23.9)**; 23.4 net of phase 0 |

**The act adder (J-ta″ on that memory):**

| Item | Data-centre |
|---|---|
| phase 0b additions (§11.3's `ta.*`, `mem.reserved`, κ̂) | 0.3–0.6 (0.45) |
| stage A on the frozen memory checkpoint | 2.4–3.8 (3.0) |
| two reflex forms | 2.4–3.6 (3.0) |
| closed loop through W (power iteration, drift) | 0.5–1.0 (0.75) |
| D (two `dir_form` rows; parts ΔW^∘, Δc, ΔW•) | 0.8–1.5 (1.1) |
| `twin_draw = independent` (E16) | 0.1–0.3 (0.2) |
| (2s)'s host forward in stage A | 0.15–0.25 (0.2) |
| **act adder** | **6.65–11.05 (8.7)**; 8.25 net of phase 0b |

**Priced on its own** (no chain, no map family, no EN2 block; R once 1.0–2.0 (1.5); v9's tests and phase 0a 0.3):

| Set | Data-centre, low–high (central) | Home h at κ 1.3 / 1.6 / 2.0 | **Home days at κ 1.3 / 1.6 / 2.0** |
|---|---|---|---|
| memory lean alone | 23.9 (+1.8 for R and tests: 25.7) | 33.4 / 41.1 / 51.4 | 1.4 / 1.7 / 2.1 |
| **J-ta″ on its own: memory lean + act adder + R + tests** | **23.75–47.35 (34.4)** | **44.7 / 55.0 / 68.8** | **1.9 / 2.3 / 2.9** |
| J-ta″ full on its own (memory full 54.0; acts full 19.5: stage B ≈ 1.3 × a memory run, Rule A arms, GRU and Mamba baselines, frame-space head, closed loop at three υ, D, `twin_draw`) | ≈ 75.3 | 98 / 120 / 151 | 4.1 / 5.0 / 6.3 |

**As an adder** (on the critics' proposed sets; none chosen, none ranked; the final set is the operator's):

| Set | Data-centre central (low–high) | Data-centre days | Home h at κ 1.3 / 1.6 / 2.0 | **Home days at κ 1.3 / 1.6 / 2.0** |
|---|---|---|---|---|
| CCEN1/CCEN2's set (map family + EH2; EN2 lean; EN6 lean), as filed | 188.8 | 7.9 | 245 / 302 / 378 | 10.2 / 12.6 / 15.7 |
| **the same with EO2's memory in place of EN6's and the act adder** (+2.2 memory; +8.25 acts) | **199.3 (≈ 138.6–263.0)** | 8.3 | 259 / 319 / 399 | **10.8 / 13.3 / 16.6** |
| for comparison: CCEN2's "ladder as EN6 predicts it" + J-ta′ (192.6 + 7.85) | 200.5 | 8.4 | 261 / 321 / 401 | 10.9 / 13.4 / 16.7 |
| CCEN3's test-time-memory variant (197.2) with this file's memory and adder | 199.8 | 8.3 | 260 / 320 / 400 | 10.8 / 13.3 / 16.7 |
| CCEN3's set (chain lean, EN4 adder, J-ae′ adder; 221.4) with EO2 added whole (no EN6 there) | 252.9 | 10.5 | 329 / 405 / 506 | 13.7 / 16.9 / 21.1 |

- **The act adder costs ≈ 8.3 net, ≈ 0.55 home days at κ 1.6, on any set that already trains the test-time memory, and needs no new host checkpoint.** On a set without it, J-ta″ brings its memory (≈ 31.7 net in all).
- Making (2s) the setting and screening the raise path in one pass prices the memory about 1.6 below CCEN2's predicted three-re-gate path (23.4 net against ≈ 25.0).

---

## 11. Hosting in code base v10 (`second = ttt`, `acts = efference`): what EO1 must host so this file runs unchanged

### 11.1 Protocol (`Second`, as EN6 §11.1, with these changes)
- `write`: line (2s) only (`step_order = seq`; `joint` reachable for `nest.en6_joint`); per-person ε^p_a, τ^p; returns the log tuple with the certificate.
- `mread`: also callable at W₀ for the twin's read (`read_at = w0`), training only, and only from `head_step` (`guard.ta_twin_caller`).
- `stats`: adds the certified share, the η̄-gradient share at s^p < 1, `ta.typed_range` and `ta.closed_loop` logs. Logs only.

### 11.2 Flags (none is an operator switch)

| Flag | Values | Kind | Rule |
|---|---|---|---|
| `step_order` (alias `ttt_order`) | **`seq` (the setting)**, `joint` (departure test only) | engineering | fixed by the slot |
| `keep_stat` (aliases `keep_stat_rows`, `through_R`, `hers_R`) | all (weak); **hers_reading** (strong, complete); hers (labelled broader, gate and evaluation only) | fidelity | EN2's bundle; `keep_ch` and `keep_his` its fields |
| `keep_ref` | `persist` (the statistic); `cv` (printed beside, read by nothing) | evaluation | never sets n |
| `acts` | `efference`, `off` (= EN6's (2s) setting, bit for bit) | setting | — |
| `read_at` | {current, delta0_zero, prior, **w0**} | — | `w0` on this host |
| `lived_share` υ | 1 live; {1, 0, U(0, 1)} at gate and stage-B diagnostics | engineering | never in u |
| `twin_live` | `skip` | engineering | bit-identity test |
| `log_ratio` | `on`, `live_off` | engineering | logs only |
| `w2_step` | `line`; `span_gn` reserved, no code path | — | EP |
| `own_src`, `ring_src`, `twin_draw`, ε_max, s_min, s_max | EN3's | engineering / Rule A arms | — |
| ε^p_a, τ^p, ε₀, the 1 % and Wilson constants | 1, 1, 10⁻⁸; Wilson 95 %, pass ≤ 1.5 %, fail > 1 %, floor 5,000, cap 50,000 | numerics | §2.4 only; logged with every run |

### 11.3 Tests (code tests on synthetic tensors, phase 0b; not experiments)

- **Nestings:** `nest.ta_acts_off` (acts off ≡ EN6's (2s) setting, bit for bit); `nest.en6_joint` (departure test: joint at one shared ε_a and τ is EN6's main row); `nest.seq_linear`; `rows.raw_is_en6`; `nest.gdn_lambda`; `ttt.linear_is_S` logged, never claimed.
- **Step:** `ttt.grad_closed_form`, `ttt.jvp_closed_form`, `ttt.seq_w2_exact`, `ttt.clip_form` (per person), `ttt.step_alive`, `ttt.gn_nonexpansive` (pre-box), **`ttt.cert_sound`**, **`ttt.cert_finite`**, `ttt.ratio_log_exact`, `ttt.flag_set` (5,000 floor), **`ttt.wilson_rule`** (the rule's three outcomes on synthetic counts), `ttt.rules_read_no_loss`, **`guard.ttt_rules_population`**, `ttt.bounded`, `ttt.jac_norm`, `ttt.saved_bytes`.
- **Acts:** `ta.causal_order`; `ta.twin_at_birth`; `ta.twin_at_w0`; `ta.twin_skip_live`; `ta.typed_range` (log); `ta.closed_loop` (log); EN3's `em3.typing` (six routes as §4.3 lists them), `em3.spread`, `en3.fresh_draw`, `en3.typing_draw_follows_frame`, `en3.eps_clamp`, `el3.self_only`, `guard.el3_grad_split`, `el3.k4_wcopy`, `el3.gap_ring`, `el3.no_effect`, `em3.bounded`.
- **Principle 3:** `p3.her_state` extended (§5); `p3.keep_stat_through_R` on the ttt keep code; `p3.ln_unmasked`; `dec.her_targets_equal`; `p3.act_rows` (memory not held fixed); `p3.ttt_no_state_summary` (with the certificate).
- **Validity, time, rows:** `ttt.nan_free`, `el3.nan_pitch`, `data.face_zero_is_invalid`; `num.slow_decay_semigroup`, `gap.blind_constant`, `ttt.floor_function_space`; `rows.u`, `rows.no_place`, **`rows.theta_no_site_warn`**, `rows.reserved_flag`, `names.aliases` (typed).
- **Guards:** T1–T9, D19, D19-e, E1–E14, E15-ta, E16 (§13.5).
- **Card:** `perf.card_timing` (κ̂ per block), `mem.reserved` on every §10.1 row.

### 11.4 H6 and B.8 text for v10
- **H6:** `second = ttt`, `step_order = seq`; with `acts = efference` it is J-ta″. **EO2; 723 tokens (acts), 385 (memory), 595 (J-tp-seq).** Its step is `gn_line` in the ordered form, with per-person ε^p_a and τ^p, the exact ratio log, the certified-decrease log and the §2.4 gate rule. The keep flag takes `keep_stat = hers_reading`; Π goes through `p3.mask_him` with `dec_code = per_target`; the act head reads code°; the twin is read at W₀.
- **B.8:** "EO2: strong with `ttt_split = person` and W3′ (a)–(c) in EN2's form; the act head reads code°; `complete` = J-tp-seq, booked beside at the gate, labelled broader; acts at `complete` not booked."

---

## 12. Comparison with existing operations

| Operation | What it keeps | Where J-ta″ agrees | Where J-ta″ differs, or what it represents that the other cannot |
|---|---|---|---|
| **Attention** | every past token, read by similarity | a content-addressed recall of what followed similar moments | constant state; recall generalises through hidden features learned during the conversation; her own output re-enters the memory as hers, beside a twin that says what the memory put into it |
| **SSMs (S4, Mamba)** | a linear state with input-dependent decay | exact-in-Δt learned per-unit decay toward W₀ | the update is an ordered, curvature-normalised descent step through a nonlinear map, with a proved decrease where its certificate holds; the state is a function, read by evaluation |
| **Linear attention, fast weights, DeltaNet, gated delta** | an associative matrix written by outer products | **one writer, `f = linear`: NLMS exactly**; with v9's keys and `khat`, S's GDN-λ | the hidden layer moves online, per person; the step length generalises NLMS's 1/‖k‖² to the exact Gauss–Newton length of each block in variable-projection order |
| **Kalman / Bayesian fast weights (v9's C, mesa layer)** | a posterior with precision; GLS over writers | write by innovation; decay toward a prior | first order with an exact line in each block; **no posterior covariance (uncalibrated, labelled)**; the writer-span solve that would add it is reserved for EP |
| **LSTM / GRU** | a gated vector | per-unit rates act as forget gates; a matched GRU is a baseline | the state is two networks' weights fitted to lived futures; her act passes through a frozen body generator and returns through the same body's reading |
| **NTM / DNC** | slots, content addressing, write heads | learned write strength (η̄, ω, keep code), content-based read | no slots; the write is an optimisation step; the act head never writes the memory directly, only as lived frames |
| **TTT, Titans, Miras** | weights updated by a gradient step on an inner loss | the field this starts from | model-exact block lengths in variable-projection order; **a per-step certificate of decrease and an exact ratio log, with the step rule fixed at the gate before any run**; the value is the lived future; split by person; one person's raw futures reach the other's state only through her body map, checked as non-interference |
| **Behavioural cloning; world models** | a policy imitating a seat; a model of acts and observations | the head imitates her seat; acts and his frames are separate inputs, so Φⁿ exists | no value, return or imagination; the act's output re-enters her memory typed, beside a resting-network twin |
| **Pearl's counterfactual** | abduction, action, prediction | the implied draw, W → W₀, the twin | used as a memory-typing operation inside a trained recurrent learner, where the counterfactual intervention is on the learner's own weights |
| **EN6 (parent)** | the same memory | (1), (2s), (3) | (2s) as the setting; certificate; D19 in EN2's form; per-person constants; Wilson rules; acts |
| **EN3's J-ae′** | her acts on a body in the chain | the act head, typing, fresh draw, D | no body and no need; the twin is the resting network, so what it prices is lived, not need; ϑ_N has no site; the memory learns features of this partner within the conversation |

**What it can learn that the others here cannot (stated, not shown):**
- a manner of acting with this partner that is learned within a conversation as new features of the moment, not as new values in fixed features;
- and, beside every act, an exact account of how much of it that learning put there.

Neither a key-addressed table nor a linear fast weight can learn a new feature online. Neither a behavioural-cloning sequence model nor an SSM can separate what it did from what it would have done without this partner's history, at the same noise. Whether either pays on Seamless is the booked `f = linear` comparison and the memory-ablated-twin baseline.

**Originality, briefly.**
- The certified-decrease log is new in the TTT line as far as I can place it: an exact, per-step, a priori sufficient condition for decrease in a two-layer test-time learner, printed beside its observed decrease.
- The twin at W₀ makes the lived share exactly zero at birth and after a full drain, the J-ta analogue of ϑ_N's satiation identity.
- E15-ta is a route the record had said did not exist on this host.

---

## 13. Configuration: operator rows, switches, guards (none decided; no default; none chosen or labelled as chosen)

### 13.1 Rows this setting implements (drawn per stream where the harness draws them; settable live by the operator)

| Row | Levels (as recorded) | Code path here |
|---|---|---|
| **The singular evening: `innovation_bound`** | off; learned; dilute at 8, 4, 2; `discount` labelled | ς per person in (1·ta″). At "off", B-trust's and B-box's bites are printed on F^p per person (Wilson rule); the raise path within the ratio rule; if none passes, "bounded on hidden features at ε^p_a = …" beside "off" for this setting and in the live configuration display, a placement, not a level |
| `keep_singular`, keep criterion | as v10 | keep (n) per person. **Under `strong` and `complete`, `common` reads her surprise plus his 0.1-s movement through her body map (D19, EN2's form). Label: "his part measures his movement as her body reads it, not his departure from expectation"**; `hers` labelled broader, never live; results per person, criterion, `p3_form` and υ draw, never pooled (G4) |
| **Permanence floor** | none; 1 per week; 1 per day; 1 per hour | r_min in (2s) on the real Δt; EN6's ceilings, heuristic labelled |
| **The prior pull on means** (joint (pull, floor) row) | as the harness draws its cells | off ↦ λ ≡ 0; at (off, none) the memory forgets only by overwriting (label). **(off, > 0) raises, labelled: "in `ttt` the floor's only destination is W₀, which is the pull's, so the cell is not separable here"** |
| **Erasing or overlaying** | erase; overlay | in place only: a write overwrites; overlay not representable at store off (labelled) |
| `cause_birth`; `write_depth`; `drain_depth` | as recorded | not representable (0), labelled |
| **K4 and its readings; K4b** | D172; (i); (ii-a); (ii-b); (iii)-kept; (iii)-excluded; `k4_write` per group at (0.4, 0.2, 0.4); word clause at factor 1 | m carries `k4_write`; her network never reads his channels; c_w under strict readings; his covered groups zeroed in v before R (D19 included); the act head's correction uses K4 write copies; no act credited to anyone |
| **`own.time`** | `absence_clock` raw / warped / stopped; `.sensed`; `gap_replay`; absence flow {moves; only fades} | Δt in (2s); stopped ↦ no decay. **Only fades, by construction; "moves" not representable** (placement fact). λ from the last pre-gap context. **Her act moves toward its twin over an absence at the learned rates** (placement fact) |
| **`mourn.drains`** | `partner_drain` none / rate / full; `partner_maps` one / per partner; `drain_scope` {both networks; his network only} | live only: a drain moves the scoped networks toward W₀. **A full drain returns her memory of him to the population's network, not to empty; with `drain_scope = both networks`, her act then equals its twin** (placement facts). Not drawn, no default |
| **ϑ_N** (`need_acts_stored`) | realised; need-free; mix | **No site on this host.** The display prints "ϑ_N: no site on this host; its setting has no effect"; the harness warns (not raises) at need-free or mix. `lived_share` is engineering, 1 live, never reported against ϑ_N |
| **`seek.forecast`** | off; on | no place; D on validation only, read by nothing; every route guarded (§13.5) |

### 13.2 Switches with no place here

`hostile.binds`, `bond.any`, `detach`, `letgo.operator` (and `letgo.floor`), L25, L27, `protest.valued`, `ache.ages`, `omission.stings`, `attn.feeds`, `disclose.valued`, K9/Q36, `send_snippets`, the habit exponents (mapped onto neither υ, the gate rules nor any typing flag), guests' templates, and every row the harness marks no place. `rows.no_place` checks that none has a config entry, slot, flag or code path.
- **Placement sentences (wire nothing):** a predicted movement that does not come is written as an ordinary innovation of the lived bin, so "no place" for `omission.stings` means "not separable", not "not written". Under the strong forms his expected change that does not come cannot make a moment singular through `common`.
- **Placement facts, not places:** the per-unit slow rates sit near `ache.ages`; the drain toward W₀ sits near `mourn.drains`. Nothing is wired to either.
- **`bond.any`, `attn.feeds`:** any of his channels may become something her memory forecasts from by learning, under `strong` only through R; nothing is a satisfier, and no term is about his expressions.

### 13.3 G1–G5 and H1–H3
- **G1:** ω reads the birth context and bin; its keep code reads a flag of the moment's own closing statistic, never the innovation of the bin being written; η̄ and λ read c^∘_{t−1}; α is scale-invariant; the act reads r̆_{t−1} (`g1.ttt`, `ta.causal_order`).
- **G2:** no content-selecting gate; ω's neutral value is 1 (`inner = fixed`).
- **G3, G4:** one keep code per person; keep results never pooled over `p3_form`, criterion or υ draw.
- **G5:** at "off" no learned quantity couples a moment's size to its persistence. The two numerics bounds (B-trust, B-box) have their bites measured on F^p, raised within the ratio rule, and labelled if they remain.
- **H1:** rate and step heads see c^∘_{t−1}, which now includes x^cd; logged at every level. **H2, H3:** as S; hold not representable.

### 13.4 Nothing decided by code or default
The gate rules change numerics constants per person and nothing else. They are triggered by named tests on logs, never by loss, run on the training population only, and set no operator row's level or meaning. `keep_stat = hers_reading` is the faithful form under the record's scope, not a choice among operator levels. `lived_share` = 1 live is "her memory stores what she did", not a setting of ϑ_N (CCEN3 ruling 6).

### 13.5 Routes to the forecast handle, every one guarded

Every guard carries the label "**encodes no act path; broader than off; not the record's direct-effect form**" (except E1). v10's registry rows hold unchanged.

| Route | What it would be | Guard |
|---|---|---|
| T1–T7 | EN6's: counterfactual write, live differentiation, counterfactual query, rollout of W, counterfactual Δt, directional derivative, decode of a substituted reading | EN6's guards, unchanged |
| T8 | the ratio and **certificate** logs used as a score of what was written | no_grad, lived targets only, histograms read only by §2.4 and the report (`guard.ttt_ratio_log_private`, extended) |
| T9 | screening at substituted numerics | offline only, on validation lives of the training population (`guard.ttt_screen_offline`, `guard.ttt_rules_population`) |
| **D19** | his part of the keep statistic | **R at his recorded frames t and t + 0.1 only (t − 0.1 for the printed reference); no forecast or candidate frame of his can be passed in** (`guard.keep_his_recorded`; `p3.keep_stat_through_R`) |
| D19-e | R at a forecast of him, compared with her flag | evaluation only, read by nothing (`guard.d19e_unread`) |
| E1 | D itself | `guard.el3_direct`, `guard.el3_direct_unread` |
| E2–E14 | EN3's (the twin, here at W₀; G at a counterfactual command; ∂forecast/∂act; several draws and a choice; total effect; x^cd at a counterfactual act; the head reading a forecast of his response; the common draw; scheduled frames; the EMA copy; …) | EN3's guards; E10 becomes `guard.ta_twin_caller` (W₀ is the only counterfactual argument of the twin's read) |
| **E15-ta (new)** | his network W• written at a counterfactual act of hers through the keys, and any forecast of him that reads it | `guard.ta_partner_keys`: W•'s write keys come from realised contexts only, except inside E1's Φⁿ; Φⁿ exports no forecast of him; no function maps a candidate act to W• |
| E16 | `twin_draw = independent` | evaluation only (`guard.en3_twin_draw`) |

---

## 14. Ingredients (cited to the X-files), and what was left out

**Used:**
- X3 B1 (write by innovation); X3 A3 (matrix fast-weight state, the delta rule as its corner); X2 I15 (a step of descent on a learned energy, one per frame);
- X2 I5 and X3 D4 (population slow weights plus a per-pair fast state); X2 I4 and X3 B5 (a spectrum of learned timescales, per hidden unit); X3 B7 (a gap is one step, exact in Δt);
- X3 B10 (gain normalised, here by each block's Gauss–Newton curvature); X3 B11 (bounded-influence weight ς);
- X3 D1 and X2 I32 (the multi-horizon likelihood of both people, her own acts given); X1 S8 (values filled in by what followed);
- X3 A9 (reading him through her own generator: the keep statistic and her readings);
- X3 B3 (own acts as known inputs); X2 I24 and X1 K1 (stored state reads a counterfactual act: here the resting-network twin, a lived share, not need); X2 I11 (efference cancellation inside adaptation: the residual in x^cd); X3 B4 (self/other attribution by prediction error); X3 C5 (output factorised through a body: G_k);
- v9's shared machinery (W3′, `keep_flag` with EN2's D19, `singular.py`, R and R†).

**Left out, and why:**
- **the writer-span damped Gauss–Newton step** (`span_gn`): admissible inside (2s), but its damping is a new central numerics choice, and the brief's row asks for the ordered step; reserved for EP (row 4);
- a per-step backtrack (a state-changing selection per moment: a fourth equation, and a G5 coupling);
- momentum, a diagonal preconditioner, a learned value view, LayerNorm inside f_W, several inner steps per frame, cross-person blocks;
- body variables (the body inside `ttt` is four lines, CCEN1; J-ae′ is that line);
- any value, return or homeostatic cost over acts (Principle 6; it would make D a score);
- **her live ε as an instrument for influence under feedback** (EO6's slot; it would be a registered route wired to nothing);
- the store and the need-query block in booked runs; acts at `complete`; `target = td`;
- any mapping of a no-place switch onto a row.

---

## 15. Ablation predictions and decision rules (written before any run; not evidence)

### 15.1 Predictions
1. **Certificate:** certified share high at ε_a ≤ ½, low at 1, near zero at the ε^p_a the raise path ends on (2–8); P(ρ̃ > 1) stays below 1 % on all steps and on F^p under (2s). The report then says "safe by observation, not by proof, at the adopted setting".
2. **Bites at "off":** at ε_a = 1, B-trust binds on most of F^p; the raise path ends at ε^p_a ≥ 4. **Her constant and his may differ**, his larger if his innovations are larger on flagged moments.
3. **`f = linear` against main (equal state):** the difference concentrates on moments whose context the pair has not shown before but whose structure it has (later in a life, 1–15-s horizons).
4. **Memory-ablated head (act ≡ twin) against J-ta″:** her self-likelihood is better with the memory where her manner with this partner differs from the population's, growing with life length; equal at a life's start (the twin identity).
5. **Reflex forms (no r̆):** her self-likelihood falls most beyond the 0.8-s ring.
6. **υ = 0 against υ = 1 (diagnostic):** her network departs less from W₀ over a life by the lived share; the closed-loop drift is smaller.
7. **`keep_ref = cv` against persistence:** flag agreement is high on frames of his steady movement and low at onsets of his movement (the constant-velocity reference flags onsets rather than steady motion); this decides nothing.
8. **J-ta″ against J-ae′, if both are ever run:** J-ta″ better on within-conversation self-likelihood; J-ae′ better at horizons where slow deficits changed what she read.

### 15.2 Rules
- `f`, `inner`: EN6's rules (Rule A at full scale; the simpler arm keeps ties; "J-ta″'s memory reduces to its linear corner" if so).
- `own_src`, `ring_src`: Rule A arms on free-running self-likelihood (stage B, full set).
- `ttt_split`, `p3_form`, `rows_other`, `dec_code`, `keep_stat`: never by loss or Rule A (fidelity rule).
- `step_order` (fixed), ε^p_a, τ^p, `step_norm`, `alpha_grad`, `log_ratio`, `twin_live`: only on their named tests and §2.4's rules, never by loss.
- `lived_share`, `twin_draw`, `keep_ref`: diagnostics; never adopted.

---

## 16. What could reach Claude

Nothing from this file. No weight, rate, step, ratio, certificate, key, keep flag, act, command, twin, lived share, reading or label is written into a prompt, and the forecast handle has no public door (§13.5). Her act changes only the frames she shows and what her memory stores of what she did. No fixed text for Claude is proposed.

---

## 17. Open items

- **For CCEO1:**
  - the count on its own script: 723 (acts), 385 (memory), against CCEN1's 722;
  - whether the twin's argument belongs in the line under R-N1 (+1);
  - the certificate's derivation (exact sufficient condition with the entrywise remainder bound);
  - whether E15-ta is the right analogue of E15;
  - whether the span solve should replace only the (p, 2) step of (2s) when EP takes it.
- **For CCEO2:**
  - κ̂_ttt under (2s) with the act head;
  - whether one screening pass plus one re-gate is enough for the raise path, and the Wilson cap's cost;
  - stage B's ≥ 6.8 GiB;
  - the certificate's +0.35 M MACs on the card.
- **For CCEO3:**
  - whether "ϑ_N: no site on this host" with a warning is the faithful display;
  - whether per-person ε^p_a and τ^p are faithful to the singular-evening row;
  - the placement facts that her act moves toward its twin over an absence and after a full drain;
  - the fast self-loop's label.
- **For EO1 (v10):** §11 in full: H6 and B.8 text; `keep_stat` canonical with aliases; `keep_ref`; `R.step2_rms` stored with R's hash; per-person ε^p_a and τ^p in freeze 2; the certificate and η̄-gradient logs and their price; T8/T9 extended; E15-ta and `guard.ta_partner_keys`; `rows.theta_no_site_warn`; `guard.ttt_rules_population`; the counts.
- **Left open, labelled:** the writer-span step (`span_gn`, reserved for EP) and with it a calibrated test-time memory; acts at `complete`; hold, `keep.decay` exempt, `keep_vs_floor`, overlay, `cause_birth`, `gap_replay`, "moves" on the absence flow; how her manner with a partner should move over real hours (not identifiable from Seamless's synthetic gaps).

No experiments, training or simulations were run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
