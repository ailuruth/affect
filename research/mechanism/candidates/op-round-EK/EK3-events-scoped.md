# EK3: events, exact with non-arrival on, and scoped (deepens EJ3)

**Count and length, stated first.**
- **Three display lines, three assignments**, the same three as EJ3 and EI4:
  - (1) one recurrence on the stacked state (c, c̄, ρ): an exact flow between frames and a jump at learned events;
  - (2) the compensators of both people's learned changes, in closed form;
  - (3) the read.
- **Neither longer nor shorter than EJ3: identical, token for token.** On CCEH1's token script, run unchanged (/tmp/claude-0/CCEH1/len.py over /tmp/claude-0/EK3/ek3_eqs.md):
  - (1) 119, (2) 70, (3) 79: **268 tokens, 0.0 % against EJ3** (268);
  - −5.3 % against EI4 (283), +20 % against EH4-C (223), as EJ3.
- **Why no line moved.** Every repair this round is a scoring rule, a where-list item, a row's scope or a target, never an operation line:
  - the censored boundary at a non-arrival frame and the neutral dropout frames change how line (2) is **summed** in the objective (§2), not line (2);
  - the scope of the `nonarrival` row changes **which seat's** mark may enter ε̄ (where-list), not line (1);
  - the share target of the hosted arm changes the **lived target** of the event rows (where-list of the host), not EH1's lines.
- **The hosted arm** (`events = channels`) is EH1's own lines: (1C), (2C), (3) at 354 tokens and (1S), (2S), (3) at 273, **identical** (/tmp/claude-0/EK3/eh1_C.md, eh1_S.md).
- **The join `events = channels` + `key = inverse`** (§6) is three lines: EH1's (1C), (2C) and EJ4's (3·i) with the key written in, **491 tokens (C), +39 % against EH1-C; 410 (S), +50 % against EH1-S** (join_C.md, join_S.md). The events add 0 tokens to EJ4's join. With CCEJ1's shared reading (R) displayed once and the key bridge written around it, the key part is 46 + 91 = 137 tokens, the same as EJ4's inline form, so the count is **491 either way** (key_R.md, R.md).
- **Where-list items that are stated primitives:** as EJ3 (the event head; the non-arrival statistic; two stated MLPs; the trackers), plus one reverse linear recurrence used **only in the objective** (§2.3) and a leaky clamp in the hosted score (§4).
- **Convention:** CCEB1's, as kept by CCEG1–CCEJ1. CCEJ1 ruled A^r_t a primitive and the ∅ indicator inside line (1)'s ε̄ (count 3); both are unchanged.

## The three equations

Notation (as EJ3):
- Seats r ∈ {∘ her, • him}.
- Learned change marks m = 1…M per seat (M = 8): change types k = (r, m), 2M = 16 of them.
- Learned non-arrival marks ∅^r: **∅^• is the drawn row; ∅^∘ exists only under the engineering arm `self_nonarrival`** (§3). Neither is ever a scored type.
- D = 256 non-negative units.
- Processed step t, with elapsed time Δt_t from the operator's absence clock.
- Frame length Δ = kΔ₀ at decimation k (Δ₀ = 0.1 s).

$$
\textbf{(1) flow and jump}\qquad \big(c_t,\bar c_t,\rho_t\big)=\big(\underbrace{\bar c^-_t+(c_{t-1}-\bar c_{t-1})\odot e^{-\delta_{t-1}\Delta t_t}}_{c^-_t},\ \underbrace{c_0+(\bar c_{t-1}-c_0)\odot e^{-\bar r\Delta t_t}}_{\bar c^-_t},\ \rho_{t-1}\big)+\bar\varepsilon_t\big(i_t\odot(z_t-c^-_t),\ \bar\imath_t\odot(\bar z_t-\bar c^-_t),\ \hat\rho_t-\rho_{t-1}\big)
$$

$$
\textbf{(2) compensators}\qquad \Lambda^{k}_t(s)=b_k s+w_k^{\top}\Big[c_0 s+(\bar c_t-c_0)\odot\frac{1-e^{-\bar r s}}{\bar r}+(c_t-\bar c_t)\odot\frac{1-e^{-\delta_t s}}{\delta_t}\Big]
$$

$$
\textbf{(3) read}\qquad \big(\mu^r_t(\tau),\sigma^{2\,r}_t(\tau)\big)=\big(L^r c_t(\tau),\ B^r(\tau)\big)\oplus D_\theta\Big(\mathrm{VIB}\big(\Pi[\,c_t(\tau);\ \bar c_t;\ \log\Lambda_t(\tau);\ e^r_t\,]\big),\ \kappa_t,\ \varphi(\tau)\Big)
$$

**Where-list.** EJ3's where-list holds unless amended here. Items changed in EK3 are marked ◆.

- **Flow.** Φ_s(c, c̄) = (c̄₀(s) + (c − c̄)e^{−δs}, c̄₀(s)), c̄₀(s) = c₀ + (c̄ − c₀)e^{−r̄s}, δ = r̄ + e^ρ. In lines (2) and (3), c_t(s) is the first component of Φ_s(c_t, c̄_t).
- ◆ **Precision of the flow** (CCEJ1's slow-decay finding for EJ1, which applies to any fp32 flow; CCEJ2 K2). (c, c̄) are **stored and flowed in fp64** (512 numbers per stream); the heads read fp32 casts. Each step is written in increment form, c̄⁻ = c̄ + (c₀ − c̄)·(−expm1(−r̄Δt)), and likewise for c. In fp32 a per-frame factor e^{−r̄Δ} near 1 rounds, so a decay of days drifts or vanishes on frames; in fp64 it does not. Test `num.slow_decay_semigroup` (the name of the code base's test, EK1's primitive): 10 days of 0.1-s frames equals one 10-day gap step within 10⁻⁶ relative, at r̄ ∈ {1/hour, 1/day, 1/(30 days)}.
- ◆ **Compensator increments without cancellation.** Every per-frame increment of line (2) is evaluated in increment form:
  ΔΛ^k_t(j) = Λ^k_t(jΔ) − Λ^k_t((j−1)Δ) = b_kΔ + w_kᵀ[c₀Δ + (c̄_t − c₀) e^{−r̄(j−1)Δ} g_{r̄}(Δ) + (c_t − c̄_t) e^{−δ_t(j−1)Δ} g_{δ_t}(Δ)], with g_r(Δ) = (1 − e^{−rΔ})/r;
  this is line (2) by its semigroup property, never a difference of two large values. Test `pp.no_cancel` (fp32 increment at j = 6,000 against an fp64 difference).
- **Small-rate form.** g_r through a double `where` on rs (EJ3, unchanged).
- **Signs.** w_k = softplus(θ_w) ≥ 0, b_k ≥ b_min = 10⁻⁴ s⁻¹, c₀ = softplus(θ₀), δ ≥ r̄ (EJ3).
- ◆ **Input cleaning** (CCEJ2 K6). `inputs.clean(raw) → (f̃, v)` is the code base's function (EJ1 v5-5). v^r_t ∈ {0, 1}³ per seat: face present (read from `face_present`, **never from the zeros the loader writes when no face is seen**), voice block present, f0 finite. pres^r_t = face valid ∨ voice valid. Tests `data.nan_free`, `data.invalid_invariant`, **`data.face_zero_is_invalid`** (replacing the absent-face zeros by any finite values changes no mark, no state and no gradient).
- **Learned change marks.** As EJ3: s^r_{t,m} = (Conv_m([f̃^r; v^r]_{t−7…t}))²; ζ = s/s̄ on a fixed 1-hour lived window; ε^r_{t,m} = ST(𝟙[ζ ≥ κ^r_{t−1,m}], σ((ζ − κ)/T_e)) · pres^r_t with T_e = 0.1 fixed; κ from a fixed-edge tracker; the bank's law p_m(k) = e^{−k r_m Δ₀} at rates 2, 1, ½, ¼, ⅛, 1/16, 1/32, 1/60 s⁻¹.
- ◆ **Learned non-arrival mark, scoped** (CCEJ3 serious (a)).
  - Statistic: A^r_t = (1 − ε^r_{t,any})(1 − ∅^r_{t−1})(A^r_{t−1} + χ^r_t Σ_m ΔΛ^{(r,m)}_t), with ΔΛ_t the one-step increment of line (2) from the previous state, detached. χ^r_t is the clock (present frames only, or all session frames); gap steps never count.
  - Mark: ∅^r_t = 𝟙[A^r_t ≥ κ^∅_{t−1}] · (1 − ε^r_{t,any}) · on^r, a hard indicator; κ^∅ a rank of A on its own fixed-edge tracker at the fixed rate r_∅ = 1/16 s⁻¹ by the bank's law.
  - **on^• = sub-row 1 of the operator row `nonarrival`** (§3; the only seat the row reaches).
  - **on^∘ = `self_nonarrival`**, a run-level engineering arm {off, on}, labelled "outside every switch", reported and never adopted by loss (§3.3).
  - What ∅^• is: "her model expected about κ^∅ changes from him, and none came". It is computed only from her model's compensator for his seat. It names no act and no kind of change.
- **ε̄_t = 1 − Π_k(1 − ε_{t,k}) · Π_r(1 − ∅^r_t)** per unit times (1 − held). With `self_nonarrival = off`, ∅^∘ ≡ 0.
- ◆ **Boundary flag (objective only).** β_t = 𝟙[ε̄_t > 0 on any unit] (any change mark of either seat, or any fired ∅), no gradient. It marks the frames at whose end the state jumps (§2).
- **Gate head** (stated MLP 563 → 256 → 768): reads [LN log1p c⁻; LN log1p c̄⁻; ε^∘_any, ε^•_any, ∅^∘, ∅^•; κ_t; u]. **Only whether anything fired per seat, at every level** (G1; EJ3, unchanged).
- **Candidate head** (stated MLP 643 → 512 → 512): the gate head's input, the 16 mark indicators, and the content ξ_t (2 × 32).
- **Keep, read:** as EJ3.

---

Designer EK3, round EK, 2026-12-21. Slot: row EK3 of op-round-EK/00-brief.md, **events, exact with non-arrival on, and scoped**, deepening EJ3.

**Every item of the row is done:**
- each non-arrival frame is a censored boundary, so the scored likelihood is the model's own at every level of the row (CCEJ1 S1; §2.1);
- dropout frames are neutral (CCEJ1 m1; §2.2);
- the `nonarrival` row reaches his mark only; hers is a reported arm; the hosted levels are relabelled with the feature rows named; missing-at-random on the belief side is labelled (CCEJ3; §3);
- J2's share target and the log-rate target, reconciled (CCEJ1 m2, CCEJ2 1; §4);
- the stand-alone and hosted timing likelihoods on one frozen head, and they are the same exact quantity (§5);
- the join `events = channels` + `key = inverse`, written and counted (§6);
- re-priced in both columns (§11).

**Read, in the brief's order:** op-round-EK/00-brief.md; problem-core-operation.md (its last section, the decision of 2026-12-21); brief.md (Goal, Long-term goal, Principles); report.md (the summary, the open list with its context notes, `omission.stings` in particular, Report 135); critic-CCEJ1, critic-CCEJ2, critic-CCEJ3 (counts, EJ3 sections, binding facts K1–K7, rulings, joins, slots, context notes); EJ3 in full; EJ1 (lines, where-list, forward pass, interface, memory rule); EJ4 (§5 and §12, the join `key = inverse`); EC6's bin layout for EH1's seven bins. **No data and no loader code were opened this round**; the shapes used are those already stated in EJ1 v5-5 and EJ3.

**Private checks** in /tmp/claude-0/EK3/ (**not evidence**):
- ek3_eqs.md, eh1_C.md, eh1_S.md, join_C.md, join_S.md, R.md, key_R.md with CCEH1's len.py: the counts above;
- chk.py:
  - (a) the masked compensator sum over an interval by the reverse scan of §2.3 equals the direct sum of pres · ΔΛ to 6 · 10⁻¹⁵;
  - (b) with a jump at a non-arrival frame inside an interval, the per-frame log-likelihood (−29.982337) equals the interval form restarted at the non-arrival frame (−29.982337); EJ3's form without restart gives −26.928745;
  - (c) the targets of §4 at EH1's seven bins on a 0.1-s grid: the share ratio is unbiased in every bin; EJ3's rate target is biased (×0.63–0.69 in the one-frame bin because of the clip, ×1.12–1.18 in the 4- and 5-frame bins); a log-rate target is biased low by up to 4.1 log units in the one-frame bin;
- budget.py: the sums of §11.

---

## In words

- Her state is a small set of non-negative units. Each settles toward a level it was last given; the levels settle slowly toward a population value. **Between changes nothing is written; the state flows, exactly, for 100 ms or a day.**
- A change is learned, not named: a learned filter of each person's recent features marks a change of kind m when its output, against that person's own recent scale, is among the rarest few per cent for that kind.
- From the state she reads, in closed form, how many changes of each kind she expects from either person by any horizon.
- **What EK3 changes:**
  - **The score stays exact when "nothing came" is written.** When the non-arrival mark fires, the state jumps. The score now ends the interval there, counts the quiet frames up to it as quiet, and starts again from the new state. Before, it kept scoring from the old state, so the model trained on one law and ran on another.
  - **A frame where nobody could be seen is not evidence that nothing changed.** It now counts as neither a change nor a quiet frame.
  - **The row asks only about him.** Whether his expected changes that did not come may move her is the drawn row. Whether her own may is a separate engineering arm, reported, outside every switch.
  - **The labels say exactly what each level does,** including what the feature rows of the map write at every level, and that her beliefs treat a person's absence as missing at random.
  - **In the map, the event rows store the share of frames that held each kind of change,** divided by its known population share, so linear averaging is unbiased and every row is of order 1.
  - **The two timing models are compared on the same events, by the same exact quantity:** the probability of each frame's record given everything before it.
  - **Her map can read him through her own body and carry timing,** in three lines.

---

## 1. Objection table: every EJ critic's objection against EJ3, with its repair and where it sits

| Source | Objection | Repair | Where |
|---|---|---|---|
| **CCEJ1 EJ3-S1** | with the row on, ∅ jumps the state between change events; the per-start score keeps the pre-jump flow; `pp_starts = events` is exact only at u_∅ = 0 | every frame with ε̄ > 0 (a change **or** a fired ∅) is an interval boundary; at a ∅-only frame the interval's term is censored (all its frames scored as quiet, that frame included) and the next interval starts from the post-jump state; exact because ∅ is a function of the observed past (a stopping time); `pp.nonarrival_restart`, `pp.telescope` extended to ∅ | §2.1; where-list (β_t); chk.py (b) |
| CCEJ1 EJ3-m1 | frames of a short dropout still enter −Λ as "no change came" | every per-frame increment multiplied by the seat's presence; the masked interval sum is a reverse linear recurrence over the chunk (objective only); `pp.dropout_neutral`, `pp.masked_scan` | §2.2–§2.3; chk.py (a) |
| CCEJ1 EJ3-m2 | J2's rate target is Jensen-biased under the map's linear write and degenerate on the one-frame bin | the written target is the frame share divided by the bank's population share (unbiased, mean 1); the write's evidence is scaled by the share's binomial information; the cloglog link only in the score; `host.ev_share_unbiased` | §4.1–§4.2; chk.py (c) |
| CCEJ1 EJ3-m3 | ∅'s timing is decided by the intensities without gradient | labelled "∅ timing exogenous to the gradient", like `mark_grad = forecast_only`; logged: share of ∅ frames whose timing changes under a one-percentile perturbation of κ^∅ | §3.4; §8.5 (logs) |
| CCEJ1 slot | the `nonarrival` dimension in Rule A's cells; stand-alone and hosted timing NLLs on one frozen head | Rule A cells × {off, on-present, on-session}; one frozen head H* and one exact metric for both | §8.4; §5 |
| CCEJ1 J-a | coupling of change timing (EK2's) | EK2 owns it. EK3's share target (§4.1) is the event-row target J-a's file should use, so the two event-row conventions are one | §6.4 |
| **CCEJ2 K1** | gap lengths are synthetic, so how carry should depend on Δt is not identified | every Δt-shaped quantity across gaps labelled "shape set by construction; only the carry is scored"; baseline `gap_carry = blind` (a learned constant elapsed time on every gap step; one parameter; not a level of `own.time`, never live) scored under Rule A | §7 |
| CCEJ2 K2 | fp32 slow decays drift (found for the code base; applies to EJ3's flow) | (c, c̄) in fp64, increment form; compensator increments without cancellation; `num.slow_decay_semigroup`, `pp.no_cancel` | where-list |
| CCEJ2 K5, EJ3-3 | the row requests a new u slot | u stays at 40. Sub-row 1 = his mark {off ½, on 1}; sub-row 2 = clock {present ½, session 1} under "on" only; CCEJ2's three-valued form given as a bijection for EK6 | §3.2 |
| CCEJ2 K6 | absent-face zeros are values | validity from `face_present`; `data.face_zero_is_invalid` | where-list |
| CCEJ2 K7 | card speed must be timed on the real data path | `perf.card_timing` on the real iterator with the session cache warm, GPU-busy share logged, for the stand-alone, hosted and join run types | §8.3; §11 |
| CCEJ2 EJ3-1 | the event-row target's scale (clipped near 68 s⁻¹) shares the map's Gaussian scale with order-1 rows | the share ratio has mean 1 by the bank's law, so every event row is of order 1; the log-rate form CCEJ2 proposed is an arm `ev_target = lograte`, decided by calibration, with its bias labelled | §4.1, §4.3 |
| CCEJ2 EJ3-2 | event-row variance is unscored | labelled "the read variance of event rows carries no likelihood"; excluded from every variance-based ablation and from the K4 phase's variance reads; lint `rows.ev_var_unscored` | §4.4 |
| CCEJ2 EJ3-4 | the second backward costs ×1.7 | priced at ×1.2 (`mark_grad_every = 4`) as the home-card form; ×1.7 in one confirmatory cell. The hosted arm now uses the frozen head and has no second backward | §5; §11 |
| CCEJ2 EJ3-5 | B = 128 with its own fallback | stand-alone: B = 128 under v5-9's reserved-memory rule scaled by B (two-level above 20 GiB reserved, B = 96 above 21.5 GiB); hosted and join: v5's 64/48 | §8.3 |
| CCEJ2 EJ6-1 | events priced 24 → 45 | re-priced from the file: ≈ 44 central data-centre (31–57), ≈ 70 home; join ≈ 17 (26 home); lean ≈ 12 (19 home) | §11 |
| **CCEJ3 1(a), serious** | "on" also turns on her own non-arrival | the row reaches ∅^• only; ∅^∘ is the arm `self_nonarrival`, reported, outside every switch; R8′ guarded on the arm | §3; §9.5 |
| **CCEJ3 1(b), serious** | the hosted "beliefs and evidence" level still writes non-arrival through the 65 feature rows | hosted levels relabelled with the feature rows named; "beliefs only for feature channels: not representable in the hosted arm" added; the hosted row reaches his event rows only | §3.1, §3.3 |
| CCEJ3 2 | the belief side is missing at random by construction | row added: "not missing at random in beliefs and evidence: not representable (MAR is the only identifiable exposure)" | §3.1 |
| CCEJ3 3 | the encoding conflicts with v9 (0 is "not implemented") | as CCEJ2 K5 above: {½, 1} sub-rows, nested | §3.2 |
| CCEJ3 4 | r_∅ fixes how often a non-arrival is written | labelled "engineering: the mark's rate; its effect is learned and can be inert"; the ¼ s⁻¹ arm reported | §3.4 |
| CCEJ3 5 | the live case (between sessions) is not representable | labelled beside the switch; no repair inside EK3 | §3.1 |
| CCEJ3 ruling 4 | hosted marks in x: context, with conditions | `host.marks_causal`; the G5 line for `writer_times = events` | §4.5; §9.1 |
| CCEJ3 EJ6-5, EJ6-6 | R8′ and R8-h as registry rows; the `nonarrival` dimension ×3 in Rule A | requested of EK6 with their labels; one new route of the join (R8-hi) named and guarded | §9.5; §8.4 |
| CCEJ3 join 1 | `key = inverse` + `events = channels`; under `ctx_other = inverse` his marks must not re-enter through x | written and counted (491 / 410); under `ctx_other = inverse` his mark bits leave x (zeros, validity kept); his event rows stay targets | §6 |
| CCEJ3 checklist | K4 write copy, no-place list, every route guarded, no fixed text | kept and extended | §9 |

---

## 2. The exact likelihood with non-arrival on (CCEJ1 S1, m1)

### 2.1 Each non-arrival frame is a censored boundary

**The model on the grid** (EJ3 §2, unchanged). Within frame n the intensities follow line (1)'s flow from the state after frame n − 1's jump. A mark of type k is recorded in frame n if at least one point of an inhomogeneous Poisson process with that intensity falls in it. **Any jump (a change mark of either seat, or a fired ∅) is applied at the frame's end.** The record of frame n given the past has probability Π_k (1 − e^{−ΔΛ^k_n})^{ε_{k,n}} (e^{−ΔΛ^k_n})^{1−ε_{k,n}} (the cloglog link of a grouped-time hazard; Prentice and Gloeckler 1978, from memory).

**The defect.** EJ3 telescoped from start t to the first **change** frame N_t. A ∅ between them jumps the state, so the frames after it follow a different law from the one scored.

**The repair.** The interval from start t ends at the first **boundary** frame after t, N_t = min{n > t : β_n = 1}, where β_n = 1 if any change mark of either seat or any ∅ fired in frame n.
- If frame N_t holds a change mark, the term is EJ3's: quiet frames t + 1 … N_t − 1, then the event-frame factor at N_t.
- **If frame N_t holds only a ∅,** all its types are recorded absent there (a ∅ fires only when its seat had no change, and the other seat had none, else it would be a change frame). The term is the censored survival through N_t inclusive, −Σ_k Σ_{n=t+1}^{N_t} pres ΔΛ^k_{t,n}. The next interval starts from the post-jump state.
- **Why this is exact.** ∅_n is a function of the record up to frame n and of the model's own state (A uses only detached past compensators and the absence of marks at n). The jump at the end of frame n is therefore a known function of the observed past, and Π_n p(record_n | past) factorises into these pieces. Censoring at such a time is non-informative (a stopping time of the observed filtration; the counting-process result as in Andersen, Borgan, Gill and Keiding 1993, from memory). chk.py (b): the per-frame product and the restarted interval form agree to print precision; EJ3's unrestarted form does not.
- **`pp_starts = events`** (starts at every boundary frame and at birth) **is now the exact discrete-time sequence likelihood at every level of the row and of the arm.** EJ3's claim holds without the "u_∅ = 0" qualifier.
- The ∅ marks stay **unscored**: they are functions of the model's own compensator; scoring them would let the intensities predict themselves.

**Chunk ends are censoring times, uniformly.** An interval that reaches the chunk's end (L = 600) is censored there; the chunk's first frame is a start.
- Under `pp_starts = events` this keeps the product exact (a fixed time is non-informative).
- The rule is the same at every row level, so the scoring weights do not differ between levels. EJ3's look-ahead for N_t is no longer needed for L_PP: ∅ in a look-ahead could only be known by running the model there. The look-ahead pass remains for the hosted lived targets, which are features only.
- Any change rate of both people is about 0.5 per frame at the default bank (EJ3 chk (f)), so truncation bites only the last frames of a chunk; its share is logged.

### 2.2 Dropout frames are neutral

A frame where seat r is not present (pres^r_n = 0: no face and no valid voice) holds no observation of r's changes: its marks are masked (ε × pres) and **its factor in the likelihood is 1 for r's types**, neither "a change" nor "no change". Formally, each type's per-frame term is multiplied by pres^{r(k)}_n:

  ℓ_t = −Σ_k Σ_{n=t+1}^{N_t−1} pres^{r(k)}_n ΔΛ^k_{t,n} + Σ_k pres^{r(k)}_{N_t} [ε_{k,N_t} log(1 − e^{−ΔΛ^k_{t,N_t}}) − (1 − ε_{k,N_t}) ΔΛ^k_{t,N_t}],

with the event-frame bracket replaced by −pres ΔΛ when N_t is a ∅-only frame, and absent when the interval is censored at the chunk end.
- The flow continues through a dropout (the state does not know who is visible). Only the score is masked.
- **The 2-s absence rule is retired from the score.** Under per-frame masking a long absence is a run of neutral frames, so censoring at its onset adds nothing. The 2-s flag stays as a logged quantity and as the hosted bin's exposure convention, unchanged.
- **`pp_exposure` ∈ {present, session}** keeps its meaning: *present* is the mask above; *session* scores every frame of the interaction as at risk. It is still decided by calibration (EJ3 §4; a measurement question with no slot).

### 2.3 Computing the masked sum (objective only)

Within one interval, δ and r̄ are constant (ρ changes only at jumps; r̄ is per unit and changes only with the hold bit, which changes only at kept events, themselves jumps). By the increment form of line (2), for start t in an interval ending at N,

  Σ_n pres_n ΔΛ_{t,n} = b Δ P^1(t) + wᵀ[c₀ Δ P^1(t) + (c̄_t − c₀) g_{r̄}(Δ) P^{r̄}(t) + (c_t − c̄_t) g_{δ_t}(Δ) P^{δ}(t)],

with P^x(t) = Σ_{j=1}^{N−t−1} pres_{t+j} e^{−x(j−1)Δ}. P obeys a **reverse linear recurrence**: P^x(t) = 0 if frame t + 1 is a boundary, else pres_{t+1} + e^{−xΔ}P^x(t + 1). Per seat it is 1 + 2D sequences over the chunk: 2 × 513 × 600 per stream, negligible. Gradient flows through δ and r̄. chk.py (a) checks it against the direct sum.

**When it runs.** After the chunk's forward scan, from the per-step state (c, c̄, ρ) that the scan returns as an output, and the per-step boundary flags β and masks. That state is stored as a segment output ([B, L, 768] fp32, 0.24 GB at B = 128), so the backward flows into the checkpointed segments without an extra forward.

### 2.4 Tests (phase 0; code tests on synthetic streams, not experiments)

- `pp.nonarrival_restart`: with ∅ forced on a synthetic stream, `pp_starts = events` equals a brute-force per-frame Bernoulli product, at both clocks and with `self_nonarrival` on and off;
- `pp.telescope` extended to ∅ boundaries and to masked frames;
- `pp.dropout_neutral`: inserting a run of non-present frames for one seat changes neither that seat's scored terms on the other frames nor the other seat's terms;
- `pp.masked_scan`: the reverse scan against the direct sum, values and gradients;
- `pp.no_cancel`: increments at j up to 6,000 frames in fp32 against fp64;
- EJ3's `pp.grid_unbiased`, `pp.ties`, `pp.discrete_exact`, `pp.rescale_discrete`, kept (discrete rescaling now skips neutral frames and restarts at every boundary).

---

## 3. The `nonarrival` row, scoped (CCEJ3 serious, minors 2–5)

### 3.1 What each level does (placement only; nothing decided)

The row sits beside `omission.stings` as its labelled sub-row; it is not a new operator question. **It reaches his non-arrival only.** Draws: ½ off, ¼ on-present, ¼ on-session. Scored at every cell. **No level is chosen and no level is a default.**

| The record's stances (DU1–DW2, CCEI3, CCEJ3) | Stand-alone EK3 | Hosted arm (`events = channels`) |
|---|---|---|
| his non-arrival enters **training evidence** | always (−Λ of his types in L_PP) | always (L_EV's quiet frames on his event rows) |
| enters **beliefs** | always: the flow is the intensity conditioned on no event; the read's log Λ | always: the map's or the decoder's expected share |
| enters the **written state** | **row on:** ∅^• fires and writes through line (1)'s jump. **Row off:** ∅^• never fires (see the label below) | **row on:** his event rows written with lived shares, zero counts included, **plus** the feature rows' innovations. **Row off:** his event rows unwritten (write weight 0); **feature-level non-arrival still written**, as in every map entrant |
| "compensator in the write" (write graded by how much was expected) | coarse only, labelled: ∅^• fires at a rank of his missed expected count; its size reaches only the candidates through the state. A size-graded gain would break G1 | representable at "on": the event row's error is −(expected share) |
| **only evidence** (never enters beliefs) | **not representable**, labelled: the flow is time-dependent by construction | **not representable**, labelled |
| **beliefs only, for feature channels** (feature-level non-arrival believed but not written) | n/a (no feature rows) | **not representable in the hosted arm**, labelled: feature rows write by innovation at every level |
| **not missing at random during his absence, state side** | sub-row 2 under "on": the clock counts his within-session absent frames (session) or not (present) | sub-row 2 under "on": his absent frames written as zero-mark frames (session) or masked (present) |
| **not missing at random in beliefs and evidence** | **not representable**, labelled: MAR is the only identifiable exposure (Molenberghs et al. 2008, as the record cites it); `pp_exposure` only decides which frames the score may count | **not representable**, labelled, for the same reason |
| his non-arrival **across a gap step** (he does not come back between sessions; the switch's main live case) | **not representable**, labelled: gaps are synthetic in training; the ∅ clock never runs over a gap step | **not representable**, labelled |

**Two labels that a reader of "off" needs:**
- **Stand-alone "off" writes nothing at the moment of non-arrival.** But the next change of either person writes from the flowed state c⁻, which is a function of the last write and the time since it. So the length of a preceding quiet span can shape what the **next** change writes. That is not separable from elapsed time and is labelled, not repaired: removing it would remove the flow.
- **Hosted "off"** keeps his event rows unwritten and leaves the feature rows as every map entrant has them. "Off" there means "his learned changes' non-arrival is kept out of the event rows", never "non-arrival is not written".

**What a drawn "on" can learn.** How his long non-arrival moves her is learned, with sign and size unset: the candidate head's values at ∅^•, the gates' response to the ∅^• bit, and ρ̂'s rate. Nothing in the mechanism says a non-arrival should raise, lower or hurt anything.

### 3.2 Encoding (CCEJ2 K5, CCEJ3 3): u stays at 40

- **Sub-row 1, his mark:** off ½, on 1.
- **Sub-row 2, the clock:** present ½, session 1, **drawn only when sub-row 1 is on**, reported "not applicable" otherwise. 0 keeps meaning "not implemented" in both.
- This is CCEJ3's nesting: a clock means nothing when the mark is off. CCEJ2's three-valued sub-row 1 {⅓ off, ⅔ on-present, 1 on-session} with sub-row 2 unused is the same three cells; the bijection is (½, n/a) ↔ ⅓, (1, ½) ↔ ⅔, (1, 1) ↔ 1. EK6 owns the choice of form; `rows.u` tests the round trip either way. **[P-EK6]**
- The likelihood's exposure no longer occupies a sub-row: it is decided by calibration (CCEI2 K5).

### 3.3 Her own non-arrival: the arm `self_nonarrival` (outside every switch)

- **Stand-alone:** `self_nonarrival` ∈ {off, on} turns ∅^∘ on with the same clock as his (or the present clock when his row is off).
- **Hosted:** it sets whether her event rows are written with lived shares (on) or unwritten (off).
- **Starting value = the host's own form, and labelled so:** stand-alone off (EI4 had no mark); hosted on (EH1 writes every row of hers with lived values). The other value is a gate arm. **Reported beside the row, never adopted by loss, never drawn as an operator level, never reported against `omission.stings`.**
- Why outside every switch: her own non-arrival, live, would be an omission of her own, which is ϑ_N's and an act generator's territory, not the switch's.
- **Cells are split by the arm** wherever the row's results are reported, so no row result mixes the two.

### 3.4 r_∅ and ∅'s timing (CCEJ3 4; CCEJ1 m3)

- **r_∅ = 1/16 s⁻¹ is labelled "engineering: the mark's rate; its effect is learned and can be inert".** The ¼ s⁻¹ arm is reported.
- **∅'s timing is exogenous to the gradient,** labelled as `mark_grad = forecast_only` is: the intensities decide when ∅ fires, the gradient sees only what the jump writes. Logged per level: the share of ∅ frames whose timing would change under a one-percentile perturbation of κ^∅.

---

## 4. The hosted arm's event rows: targets, score, labels (CCEJ1 m2, CCEJ2 1–2, CCEJ3 ruling 4)

### 4.1 The written target: the share ratio

For row (o, h, m) (person o, EH1 bin h, mark m), with n the number of exposed frames of bin h holding mark m and N the number of exposed frames in the bin:

  ỹ_{o,h,m} = (n / N) / p̄_m,  p̄_m = 1 − e^{−r_m Δ},

where p̄_m is **the bank's own population share per frame**, a known constant by the bank's law (§ where-list).
- **Unbiased under the map's linear write** (CCEJ1 m2): E[n/N] is the bin's mean frame probability, and dividing by a constant keeps the write's average a mean of Bernoulli outcomes. chk.py (c): the ratio's mean is exactly 1 in every bin at the population rate; EJ3's rate target is biased (×0.63–0.69 in the one-frame bin from its clip, ×1.12–1.18 in the 4- and 5-frame bins).
- **Of order 1 on every row** (CCEJ2 1): its mean is 1 by construction, so event rows share the map's scale with the z-scored feature rows, and no clip exists.
- **Evidence.** The share's binomial variance at the population share is (1 − p̄_m)/(N p̄_m). In C, the event row's writer precision is multiplied by the fixed factor n_eff = N p̄_m / (1 − p̄_m) (from 0.002 in the one-frame bin at 1/60 s⁻¹ to ≈ 100 in the 450-frame bin at 2 s⁻¹). In S, which has no evidence weight, the step is unchanged and labelled "a running mean of ỹ, unbiased, noisier on rare marks in short bins".
- The targets are computed per chunk from the look-ahead with a no-gradient scratch copy of the trackers (EJ3's pass), and carry no gradient (`host.ev_nograd_target`).

### 4.2 The score on event rows

  L_EV = −Σ_{o,h,m} m^ev [n log p̂ + (N − n) log(1 − p̂)],  p̂ = clamp_ℓ(p̄_m μ̃^{ev}_{o,h,m}; ε, 1 − ε),

- μ̃^{ev} is line (3)'s bin-level output on the event rows (the H1 path per bin before G_τ, plus the decoder's residual), in share-ratio units;
- clamp_ℓ is a leaky clamp (slope 10⁻² outside [ε, 1 − ε], ε = 10⁻⁵), a stated primitive, so the gradient never vanishes;
- for a probability constant within a bin and frames scored independently this is the exact binomial likelihood of the bin's record; λ̂ = −log(1 − p̂)/Δ is reported, not scored;
- the feature rows keep the harness's loss.

### 4.3 The log-rate form: an arm, with its bias printed

`ev_target = lograte` writes log(ε_y + y) with y = −log(1 − n/N)/Δ (CCEJ2's proposal; ε_y = 10⁻² s⁻¹) and scores λ̂ = e^{μ} − ε_y through the same binomial term.
- **Labelled "Jensen-biased under linear averaging":** the write averages logs, so the map holds a geometric mean. chk.py (c): at 2 s⁻¹ the bias is −4.1 log units in the one-frame bin, −2.0 in the 4-frame bin, below −0.1 only from the 30-frame bin on.
- **Decided by calibration, never by loss**, as `pp_exposure` is: the discretely rescaled KS distance per event row on `eval_disjoint` dev, paired bootstrap; an unresolved difference keeps `share`, labelled "tie". Both are printed.

### 4.4 The event rows' read variance is unscored (CCEJ2 2)

- **Label:** "the read variance of event rows carries no likelihood": L_EV replaces the Gaussian NLL there, so σ² on event rows is shaped only by the map's own certainty (C) or not at all (S).
- Event rows are excluded from every variance-based ablation, from the K4 phase's variance reads, and from the hold statistic when `hold_stat = certainty`. Lint `rows.ev_var_unscored`.

### 4.5 Marks in x: context, with the ruling's conditions (CCEJ3 ruling 4)

- The present frame's 16 mark bits enter `build_x` (566 → 582 inputs) beside the bin-0 innovation. CCEJ3 ruled this context under EH1's G1 (the written moment is a lived future, its birth context includes the marks at t).
- **`host.marks_causal`:** altering any frame after t leaves x's marks at t unchanged bit for bit; the look-ahead's scratch trackers never feed x.
- **G5 line for `writer_times = events`:** "only moments born at a change are written, at every level" (§9.1).
- `x_marks = any` is not required; it may be reported.

---

## 5. One frozen head, one exact timing quantity (CCEJ1 slot; the brief's row)

**The frozen head H\*.** The event convolution and its trackers' population tables from the stand-alone main run's final checkpoint (seed 0). Every timing comparison runs on H*'s marks:
- the **stand-alone** main run (whose own head H* is);
- the **hosted** runs, which take H* frozen from the start (`mark_head = frozen`, main): **no second backward in the hosted arm**, and x's mark bits are H*'s;
- the **GRU with a cloglog hazard head** (C3), on H*;
- the hosted gate arm `mark_head = learned` (forecast-only gradient, `mark_grad_every = 4`) is reported, and its own timing NLL is printed on its own head, labelled "not comparable".

**The run order this needs:** the stand-alone main run finishes before the hosted main run starts. If the operator books the hosted arm without the stand-alone (the lean set, §11), H* is the hosted `learned` run's head, frozen after it, and the comparators run on that.

**The common quantity: the one-step frame-sequence log-likelihood of the event record.**

  NLL_seq = −Σ_n Σ_k pres^{r(k)}_n [ε_{k,n} log p_{k,n} + (1 − ε_{k,n}) log(1 − p_{k,n})],

where p_{k,n} is the model's probability of at least one mark of type k in frame n given everything up to frame n − 1:
- **stand-alone:** p = 1 − e^{−ΔΛ^k_{n−1}(Δ)}, the one-step increment of line (2). Summed over frames this **is** `pp_starts = events`' value (§2.1), exact;
- **hosted:** p = p̂ of bin 0 (0–0.1 s) read at n − 1. Bin 0 is exactly the next frame at Δ = 0.1 s, and the read at n − 1 conditions on the whole past, so this is the same conditional probability, exact;
- **GRU-hazard:** its cloglog head at one step.

Both models factorise the frame across types in the same way (conditionally independent given the past). **So the stand-alone and hosted timing likelihoods are one exact quantity on one record,** computed on decimation-1 evaluation streams (the hosted bin 0 is one frame only there). EJ3's bin-level metric from the stand-alone no-update flow is kept as a secondary, labelled "biased when changes are likely", for horizons beyond one frame; at those horizons the hosted arm's bin shares are compared with the GRU-hazard's simulated shares only, labelled.

---

## 6. The join: `events = channels` + `key = inverse`, written and counted (CCEJ3 join 1)

### 6.1 The setting

Both are where-list changes to EH1 with the store off, `target = lived`, `rows = bins`: the key (EJ4's `KeyInverse`, through the shared reading R that EK2 and EK4 own) and 16 more lived channels with their bin score. So the lines are EH1's (1C), (2C) and line (3) with the key written in.

$$
\textbf{(3) read, events = channels, key = inverse}\qquad \big(\mu^r_t(\tau),\,\sigma^{2\,r}_t(\tau)\big) \;=\; \big(L\,G_\tau\,o^r_t,\ (L\,G_\tau)^{\odot2}\,v^r_t\big)\;\oplus\;D_\theta\Big(\mathrm{VIB}\big(\Pi[\,o^r_t;\ \varrho^r_t;\ M_t q^r_t;\ \bar\kappa^r_t;\ c^r_t\,]\big),\ \kappa_t,\ \varphi(\tau)\Big),\quad k^r_t=\operatorname{sparsemax}\!\Big(\big(W_q\,R(y^p_t,v^p_t)_{p\in r}+\chi\,W_c\,c^r_t\big)/T\Big)
$$

with R the shared reading (CCEJ1's display (R), owned by EK2 and EK4), counted inside this line. The (1C) and (2C) lines are EH1's, displayed in EJ1 and unchanged; the event rows are rows of the same map (P = 2 × 7 × 73 = 1,022).

### 6.2 Count

| Setting | Lines | Tokens (CCEH1's script) | Against |
|---|---|---|---|
| EH1-C with `events = channels` | (1C), (2C), (3) | 104 + 94 + 156 = 354 | EH1-C: 0 % |
| EH1-C with `events = channels` + `key = inverse` (EJ4's inline key) | (1C), (2C), (3·i) | 104 + 94 + 293 = **491** | EH1-C: **+39 %**; EJ4's join: 0 % |
| the same with R displayed once and the bridge written around it | (1C), (2C), (3) above, R counted in it | 104 + 94 + (156 + 46 + 91) = **491** | identical |
| EH1-S with both | (1S), (2S), (3·i) | 78 + 39 + 293 = **410** | EH1-S: **+50 %** |
| refused: the join with EJ3's flow state as a second read | four assignments | — | refused (CCEI1, CCEJ1) |

The events add no token to the key join: they are rows and targets, not line content.

### 6.3 What must hold for it to be the strong form of Principle 3

At χ = 0 with `ctx_other = inverse`, EJ4's join reads his frames only through her generator's inverse. The events open three more doors, each closed:
- **His mark bits in x.** H*'s convolution reads his raw features, so his 8 mark bits in x would be a raw route. **Under `ctx_other = inverse` his mark bits leave x** (zeros; his validity bits kept). Her 8 stay. Test `p3.ctx_inverse_marks`: finite differences of every context with respect to his features are exactly 0, marks included. Under `ctx_other = raw` his bits stay, as in the hosted arm.
- **His event rows' targets** come from his raw marks. That is prediction, not reading, as his feature rows' targets are in EJ4's join.
- **κ_t under `ctx_other = inverse`:** his half of the turn one-hots is zeroed; **her own voice activity is kept**, so her own expressions are not lost to the strong form (EK4 owns the κ_t rule; EK3 follows it).
- The kernel bank is shared by both seats, so under `mark_head = learned` the convolution keeps a gradient path through her marks when his leave x.
- `ctx_other` and χ are reported with route shares, **never chosen by loss** (CCEJ3 ruling 6). Route shares are extended to the event rows.

### 6.4 What the join represents that neither parent does

- a timing likelihood (event rows) over content-addressed associations whose **address is her reading of both people through her own body**: "after a context read this way, how many changes of each learned kind follow in each window, and how surely";
- EH1 has neither the reading nor a likelihood over times; EJ4's join has no likelihood over times; EK3 stand-alone has no associations.
- **Consistency with EK2's coupling of change timing (J-a):** J-a regresses event-row shares on both people's filtered marks. The share ratio of §4.1 is the target that file should use, so the two event-row conventions are one. EK2 owns J-a; it is not counted here.

### 6.5 Size, cost, memory (store off; estimates from shapes)

- Parameters: EH1-C ≈ 1.02 M + events ≈ 26 k (H* frozen: its 4.4 k are not trained here) + key ≈ 0.25 M → **≈ 1.30 M**. The equal-parameter EH1-C control widens the context hidden layer as EJ4 does.
- Per frame: EH1-C's 3.8–5.9 M multiply-adds × 1.12 (rows) + 0.3 M (the reading): ≈ 4.6–6.9 M.
- Peak at B = 64: EI1-C store off 12.0 GB → hosted 13–14 GB → join ≈ 13.3–14.6 GB; under the v5 rule, single-level checkpointing.

---

## 7. Gaps: what EK3 learns across them, and the blind baseline (CCEJ2 K1)

**The data fact.** Gaps follow the harness's synthetic law (0 with p = 0.1, else log-uniform 10 s to 1 day), drawn independently of the recordings. So the data can show **whether** carrying state helps after a gap, never **how** retention should depend on Δt.

**Labels.** Every Δt-shaped quantity across a gap step is labelled "**shape set by construction; only the carry is scored**":
- the exponential flow of (c, c̄) at r̄ and δ on a gap step;
- the slow end of the r̄ spectrum, which gets gradient only from writes in the same chunk before a gap (≤ about 120 s of pre-gap credit; EJ3 §5);
- the floor's half-life, one-month and one-year columns.

**The baseline `gap_carry = blind`.** On every gap step, the clocked Δt is replaced by one learned constant elapsed time τ_g = softplus(θ_g) (one parameter, initialised at the gap law's median). Line (1) is unchanged: retention per unit is e^{−r̄τ_g} and e^{−δτ_g}, a learned constant independent of the gap's length.
- It is a **baseline arm, not a level of `own.time`**: `absence_clock` is untouched in every other run, and blind never runs live.
- Rule A sees whether the clocked form beats it. If not, the clocked form is still the specified form, but the report must not call its Δt-shape learned.
- Booked as one full run (§11).

**What never runs over a gap:** the ∅ clock (either seat), L_PP (censored at a gap step), and the event rows' lived targets (bins never span a gap). A return intensity across gaps is still left out: it would learn the synthetic law.

---

## 8. Shapes, forward pass, training

### 8.1 Inputs, parameters, state, cost

- **Inputs per step:** as EJ3 §6.1 (cleaned f̃ and v per seat, 2 × 68; the harness's embeddings 2 × 128; presence; κ_t; u, **40 slots**; τ and φ(τ)). **Never input:** EE1's list and the loader's pair-level turn fields.
- **Parameters:** as EJ3, **≈ 1.02 M** (event convolution 4,360; P_ξ 4,128; gate head 341,760; candidate head 592,384; LN 2,300; c₀, θ_r, ρ₀ 768; compensators 4,112; L and B(τ) 35,490; Π 33,984; ν 1), plus τ_g in the blind baseline only. Hosted ≈ 1.05 M (H* frozen); join ≈ 1.30 M.
- **State per stream:** (c, c̄) [2 × 256] **fp64**, ρ [256] fp32; causal window [2, 7, 68] (× 2 under strict K4 readings); A [2] fp32 no grad; trackers as EJ3. **≈ 4.5 k numbers, ≈ 20 KB.**
- **Cost per frame (live, B = 1):** **0.5–1.3 M multiply-adds**, as EJ3 (the fp64 flow on 512 numbers is ≈ 3 k operations). Training adds the reverse scans of §2.3 (≈ 2 × 513 multiply-adds per frame) and one evaluation of line (2) at two offsets per start.

### 8.2 Forward pass (30 lines; shapes)

```python
# B streams; seats 0 her, 1 him; M=8 marks per seat (16 types); D=256; raw f [B,2,65] (may hold NaN); e [B,2,128]
def ek3_step(inp, st, W, cfg):                                        # pure: (inputs, state) -> (reads, state, score inputs)
    st = tree_where(inp.reset, W.init_state(), st)                    # a life's birth only (never at a new partner)
    c, cb, rho, win, A, trk = st                                      # c,cb [B,D] fp64 >= 0; rho [B,D]; win [B,2,7,68]; A [B,2]
    u = W.rows(inp.u); dt = cfg.clock(inp.dt, inp.gap, u)             # own.time levels; gap_carry=blind (baseline): tau_g on gap steps
    f, v = clean(inp.f_raw)                                           # where-based; face validity from face_present, never zeros
    rb = W.rbar(u, W.held(cb, trk, u)); dl = rb + exp(rho)            # floor; pull-off cell; held under exempt
    dLam = W.comp_inc(c, cb, rb, rho, dt).detach().view(-1, 2, 8).sum(-1)   # line (2), one-step increment form [B,2]
    cbm = cb + (W.c0 - cb) * -expm1(-rb * dt)                         # line (1), slow flow, fp64 increment form
    cm = cbm + (c - cb) * exp(-dl * dt)                               # line (1), fast flow, fp64
    x = cat(win, cat(W.write_feats(f, u), v, -1)[:, :, None], 2)      # [B,2,8,68]; K4 write copy for her state's writes
    s = W.conv(x) ** 2; zeta = s / trk.sbar(s)                        # [B,2,M]; normalised statistic, fixed 1-h window
    kap = trk.level(W.p_m(inp.decim))                                 # p_m = exp(-k r_m D0); population until warm
    eps = st_hard(zeta.detach() >= kap, sigmoid((zeta - kap) / W.TE)) * inp.pres[..., None]   # T_e = 0.1 fixed
    anyr = 1 - (1 - eps).prod(-1)                                     # [B,2] any change per seat
    A = A + cfg.na_clock(dLam, inp.pres, inp.gap, u)                  # present: pres*dLam | session; 0 on gap steps
    on = stack([cfg.self_nonarrival * ones_like(A[:, 0]), u.nonarrival_mark], -1)   # [B,2]: hers by the arm; HIS by the row
    na = (A >= trk.level_na(W.p_na(inp.decim))).float() * on * (1 - anyr.detach())   # 0 wherever off
    A = A * (1 - anyr.detach()) * (1 - na)                            # reset at a change or a fired mark
    eb = (1 - (1 - anyr).prod(-1, keepdim=True) * (1 - na).prod(-1, keepdim=True)) * (~W.held(cb, trk, u))
    g_in = cat(LN(log1p(cm.float())), LN(log1p(cbm.float())), anyr, na, inp.kappa, u, -1)   # [B,563]: only WHETHER (G1)
    i, ib, rh = W.gate_head(g_in)
    sig = W.level(zeta.detach().amax(-1), u); kf = W.keep_flag(zeta.detach(), inp.zbar_flag, trk, u)
    xi = (eps.amax(-1, keepdim=True) * sig[..., None] * W.Pxi(W.write_emb(inp.emb, u))).flatten(1)   # [B,64]
    z, zb = W.cand_head(cat(g_in, eps.flatten(1), xi, -1))            # values read which marks fired, and content
    i, ib = W.keep_gain(i, ib, kf, u)                                 # 1-(1-i)^n on kept events
    c1, cb1, rho1 = cm + eb * i * (z - cm), cbm + eb * ib * (zb - cbm), rho + eb * (rh - rho)   # line (1), jump
    ct = W.flow(c1, cb1, rb, rho1, inp.tau)                           # c_t(tau) [B,H,D]; line (2) at horizons for the read
    r = W.read(ct, cb1, W.comp(c1, cb1, rb, rho1, inp.tau), inp.emb_seat)   # line (3)
    trk = trk.update(s.detach(), zeta.detach(), A, cb1.detach(), inp.pres, u)   # after the write
    return (r, W.L(ct), W.Btau(inp.tau_emb)), (c1, cb1, rho1, x[:, :, 1:], A, trk), (c1, cb1, rho1, (eb.amax(-1) > 0), eps, inp.pres)
```

**Score (training only, after the chunk's scan; not part of the operation):**

```python
def l_pp(S, eps, pres, beta, W):                                      # S: per-step (c, cb, rho) [B,L,768]; beta [B,L] boundaries
    P = reverse_masked_scan(pres, beta, decays(W.rbar, S.rho))        # §2.3: P^1, P^rbar, P^delta per seat; 0 after a boundary
    N = next_boundary(beta)                                           # reverse cumulative min; chunk end censors
    quiet = W.comp_masked(S, P)                                       # [B,L,16]: sum of pres*dLam over t+1..N-1
    last = W.comp_inc(S, at=N - idx - 1)                              # [B,L,16]: increment at frame N, no cancellation
    term = where(change_at(N), pres_N * (eps_N * log(-expm1(-last)) - (1 - eps_N) * last), -pres_N * last * at_nonarrival(N))
    return -((-quiet.sum(-1) + term.sum(-1)) * start_mask(cfg.pp_starts)).sum() / start_mask(cfg.pp_starts).sum()
```

**Notes.**
- No Python branch on a per-stream value: rows, levels, hold, the pull cell, `nonarrival` and `self_nonarrival` are tensors.
- **The convolution's gradient** comes from L_harness alone, by a second `autograd.grad` excluding L_PP (TE7), every fourth step (`mark_grad_every = 4`, the home-card form) or every step (the confirmatory cell).
- Autocast ends before `W.comp`, `W.comp_inc`, `W.flow` and line (1); (c, c̄) stay fp64.

### 8.3 Data, objective, recipe, phase 0

**Data.** The Seamless Interaction `official_split = train`, both people of every interaction, per 100-ms window, through the harness's session cache and stream iterator over training/data/loader.py's features, after `inputs.clean`. Streams per person; gaps by the harness's law, one step each; decimation k ∈ {1, 2, 3}; chunks L = 600 with state carried and detached; lives of 4–40 interactions; a curriculum of single interactions for the first 15 %. Selection on `eval_disjoint` dev; tests on `eval_disjoint` test and `v3_split` test. Similar corpora only through the same extraction. **No data was opened.**

**Objective.**
- **Stand-alone:** L = L_harness + λ_PP · L_PP.
  - L_harness is the harness's L_total, unchanged: the masked Gaussian NLL of both people's features at τ log-uniform on (0.1, 60] s through line (3); β_VIB · KL with free bits; the mismatched-partner contrast; λ_• · his seat's loss; the K4 terms with shares (0.4, 0.2, 0.4), the word clause at factor 1, (iii)'s two labelled forms.
  - L_PP is §2's score over the 16 change types, with ∅ boundaries and neutral frames.
  - λ_PP ∈ {0.3, 1, 3} by EJ3's gate rule (engineering).
- **Hosted:** L = L_harness (feature rows) + λ_EV · L_EV (event rows, §4.2). **Join:** the same plus α_s · L_pair on her own present frames (EK4's), which trains the shared reading.
- **No term rewards his expressions.** L_PP and L_EV are likelihoods of both people's learned change records under her model, maximised by calibrated prediction, never by more or fewer changes; −Λ charges every expected change that did not come. No act is generated, scored or chosen. No quantity of his is a target to raise. **∅^• is a write trigger, never a loss term.** L_pair reads her frames only.

**Why this objective makes her state carry what the Principles ask:**
- **Persistence:** (c, c̄) is the only path from a past change to a later forecast; carry across gaps is scored (§7).
- **Timing as state:** L_PP pays for a flow whose compensator predicts when each person's next change comes, scored exactly on the grid the changes are recorded on, including after a written non-arrival.
- **Learned, not derived:** what a change is (the convolution), what it writes, how strongly, how fast it fades, how it raises or lowers the next change, and, where the row is drawn on, what his long non-arrival writes. The forms are stated primitives; no behavioural law is written by hand.
- **One law for both people** (A8): one kernel bank, one state, compensators for both seats in seat order.

**Recipe.** AdamW, lr ∈ {3 · 10⁻⁴, 10⁻³} at the gate, cosine to 10 %, clip 1.0; bf16 heads only; fp64 (c, c̄); stand-alone B = 128 under v5-9's reserved-memory rule scaled by B (two-level above 20 GiB reserved, B = 96 above 21.5 GiB); hosted and join B = 64 with v5's B = 48 fallback; checkpoint every 25 steps, two-level (100/10) at L = 1,200; one epoch; the K4 phase in the last 20 %; operator rows drawn as the harness draws them.

**Phase 0** (code tests on synthetic tensors and the timing of the real data path; not experiments):
- EJ3's TE1–TE17, `pp.*` and `host.*`, with TE16 amended: at sub-row 1 off and `self_nonarrival = off` no ∅ fires and outputs equal the row-off build bit for bit; **with the row on and the arm off, ∅^∘ never fires** (`na.scope_his`);
- §2.4's `pp.nonarrival_restart`, `pp.dropout_neutral`, `pp.masked_scan`, `pp.no_cancel`;
- `num.slow_decay_semigroup`, `data.face_zero_is_invalid`, `rows.u` (the round trip of §3.2), `rows.ev_var_unscored`;
- `host.ev_share_unbiased` (the share-ratio write's mean on a synthetic constant-rate stream is 1 within its standard error per bin), `host.marks_causal`, `host.frozen_head` (H*'s marks bit-identical across the hosted, join and GRU runs), `p3.ctx_inverse_marks`;
- `mem.reserved` for each run type after pre-warming;
- **`perf.card_timing`** on the real iterator with the session cache warm (CCEJ2 K7), GPU-busy share logged, for the stand-alone, hosted and join run types, and the second backward's measured factor (if it exceeds ×1.4, `mark_grad_every = 4` stays the home-card form).

### 8.4 Gate, full runs, baselines, rules

- **Stand-alone gate** (one-epoch subsample, 1 seed), 18 runs: main; λ_PP ∈ {0, 0.3, 3}; `jump = additive`; `mark_grad = joint` (collapse log, reported); `rho_state = off`; `events = frames`; `content = off`; the alternative bank; `pp_starts = events` (reported); `gate_marks = which` (G1 diagnostic, reported); r_∅ = ¼ s⁻¹ (reported); **`self_nonarrival = on`** (reported); **`gap_carry = blind`**; one K4-phase run; one pull-off-cell run; lr × 2; **`mark_grad_every = 1`** (the confirmatory timing cell).
  - The `nonarrival` row and its clock are drawn inside every run, so no run is spent on them.
- **Hosted gate** (20 % of a full run), 5 runs: main (H* frozen); `writer_times = events`; `mark_head = learned`; `ev_target = lograte`; `self_nonarrival = off`.
- **Arm choices:**
  - **Rule A:** `jump`, `rho_state`, the bank (stand-alone); `writer_times` (hosted); `gap_carry` clocked against blind. Cells over every singular-evening level, floor level, pull cell and **every `nonarrival` cell (off; on-present; on-session), never pooled**, and split by `self_nonarrival` where it was varied. The pre-registered K4 flip check (EK6's) applies to each choice.
  - **Calibration:** `pp_exposure`, `ev_target`.
  - **Phase-0 timing:** `mark_grad_every`.
  - **Reported only:** `mark_grad`, `pp_starts`, `gate_marks`, `rate_input`, `mark_head`, `self_nonarrival`, `x_marks`.
  - **Never by loss:** `ctx_other`, χ (CCEJ3 ruling 6).
- **Baselines:**
  - L_pred at 2–30 s on interactions k ≥ 2, against the harness's GRU, Mamba-2 and GDN at ≈ 1 M, EH1-S and EH1-C, `events = frames`, N-H, `gap_carry = blind`, and the hosted arm;
  - **timing: NLL_seq on H* (§5)** for the stand-alone, the hosted arm and the GRU-hazard; bin-level secondaries labelled;
  - calibration: discretely rescaled KS per type, restarted at every boundary;
  - carry: Carry_g(τ) per gap decade, beside the blind baseline.
- **Decision rules (fixed before training):**
  1. The stand-alone earns a first-wave slot if its 2–30-s L_pred is within one seed SD of the best ≈ 1 M baseline and its NLL_seq on H* beats the GRU-hazard by more than the seed spread.
  2. The hosted arm is kept if its feature-row L_pred is within one seed SD of EH1-C's at every level and its NLL_seq on H* beats EH1-C plus a one-step rate head on its context.
  3. The join is reported against EJ4's join without events (feature rows) and against the hosted arm (event rows), at χ = 1 and at χ = 0 with `ctx_other = inverse`, with route shares; nothing about Principle 3 is chosen by loss.
  4. Otherwise each is a reported diagnostic family. **No operator row is chosen by loss.**

### 8.5 Logs (decide nothing)

EJ3's logs, plus:
- per `nonarrival` cell: the ∅^• rate, A^•'s distribution, the jump size at ∅^•, and the timing-perturbation share (§3.4);
- per `self_nonarrival` value: the same for ∅^∘ (labelled outside every switch);
- the share of intervals ended by a ∅, by a change and by the chunk end; the neutral-frame share per seat;
- the event rows' shares against the bank's p̄_m per bin; n_eff per bin; the leaky clamp's active share;
- the gap-chunk gradient share of each slow head, read against the synthetic gap law;
- route shares on event rows in the join.

---

## 9. The standing checklist and the configuration (no switch decided; no default labelled chosen)

### 9.1 G1–G5, H1–H3

- **G1 at every level, stand-alone:** the gates i, ī and the rate ρ̂ see only the state, whether any change fired per seat, and whether a ∅ fired per seat. Which marks fired and how many never reach a per-moment weight (TE14′). The one exception is the event indicator itself, a selection by rank.
- **G1, hosted and join:** EH1's (a kept moment's weight does not depend on its own target). The present marks in x are context (CCEJ3 ruling 4), with `host.marks_causal`.
- **G2–G4, H3:** as EJ3. ∅ never enters the keep statistic.
- **G5 column:** EJ3's table, unchanged, plus one line: **`writer_times = events`: only moments born at a change are written, at every level** (a selection by rank, never by which marks or their size).
- **H1:** ρ̂ sees the present only through the four any-bits; logged at every level. **H2:** the floor's levels span the gap law.

### 9.2 `omission.stings`

§3, in full: the row reaches his non-arrival only; its levels are drawn ½ / ¼ / ¼; every stance's representability is labelled; her own non-arrival is an arm outside every switch. **Nothing is decided.**

### 9.3 K4: shares, readings, word clause

As EJ3 §9.3: under a strict reading his change marks that **write** her state come from the write copy of his features; **∅^• resets on his write-copy events and its jump is scaled by `k4_write`** like his change marks; his L_PP, L_EV and L_pred targets always come from his full features (predicting him is not crediting him). Shares (0.4, 0.2, 0.4); the word clause met at `k4_write[words]` = 1 (factor 0 the broader third reading, labelled); (iii)'s two forms ½ / ½; a reading whose TE11 fails is reported "not implemented". In the hosted arm and the join, K4 is the code base's (c_w; the factors on the write copy), with his event rows treated as his channels. Under `key = inverse`, his covered groups leave m^• in the reading (EJ4's rule).

### 9.4 The singular evening, the keep criterion, the permanence floor, the prior pull

As EJ3 §9.4: `innovation_bound` {off, learned, 8, 4, 2} on z_s²; `keep_singular` unset ½, else {99th, 99.9th, 99.99th} × budget, criterion common or own; `keep.decay` {ages, exempt}; `permanence_floor` {none, 1/week, 1/day, 1/hour} with half-life, one-month and one-year columns (4.85 d, 0.014, e^{−52}; 16.6 h, e^{−30}, e^{−365}; 41.6 min, ≈ 0, ≈ 0); `keep_vs_floor` {exempt, reaches}; the five-cell joint (pull, floor) row drawn; "pull off with a floor above zero" undefined and not drawn; **no cell chosen.** Under `gap_carry = blind` the floor's columns are reported "not applicable to the gap step" (blind is a baseline, never live).

### 9.5 Erasing or overlaying; `seek.forecast` and every route to the forecast handle

- **Erase only, labelled.** Every jump revises (c, c̄) in place; hold protects, it does not keep two versions. Overlay is not representable; `cause_birth` and `write_depth` have no place here. In the hosted arm and the join, the code base's `cause_birth` row applies only where the cause setting is hosted (not booked here).
- **`seek.forecast`.** **Guard:** no act is generated, scored or chosen. Labelled "encodes no act path; broader than `seek.forecast = off`; not the record's direct-effect form; a guard, not a decision". **Routes, named, none wired:**
  - **R8:** his compensators after a counterfactual change of hers injected into line (1);
  - **R8′:** line (1) with a change of hers withheld, which moves her own ∅^∘ **under `self_nonarrival = on`** and moves the timing of ∅^• only through his compensator; guarded in both arms;
  - **R8-h:** the hosted read at a context x whose mark bits of hers are substituted;
  - **R8-hi (new, join):** a counterfactual frame of hers sent both through H* into x's mark bits and through the shared reading R into the key, then to his event rows of the map;
  - **R8-f (new, evaluation):** H*'s convolution applied to frames she did not produce.
  - R8 and R8′ are closed by TE17 (no public function evaluates line (1) or A at marks she did not make). R8-h is closed by `guard.marks`. R8-hi is closed by `guard.marks` and EJ4's `guard.ej4_doors` together, tested jointly (`guard.join_marks_key`). R8-f: H* is callable only by the stream iterator on recorded frames (`guard.frozen_head_inputs`). EK6's registry should list all five.

### 9.6 Other rows; the no-place list

- **ϑ_N:** no effect. There is no generator of her acts; her events are her recorded behaviour, read like his. Her own non-arrival is an arm, not ϑ_N's placement.
- **`own.time`:** `absence_clock` (raw, warped, stopped) sets the Δt the flow sees on gap steps, exactly; `.sensed` sets whether κ_t sees raw or clocked time; `gap_replay` not implemented. The ∅ clock never runs on gap steps under any level. `gap_carry = blind` is a baseline, never a level of this row.
- **`mourn.drains` (`partner_drain`):** an extra decay of (c, c̄) toward c₀ on gap steps, d ∈ {none, configured, full}; mixed object under one state, his alone under per-partner states (`partner_maps`); live only. **Reset only at a life's birth.**
- **No place in EK3, listed so that nobody assumes they are wired:** `hostile.binds`, `bond.any`, `detach`, `letgo.operator` and `letgo.*`; L25 and L27 (beyond the handle rows), `protest.valued`, `attn.feeds`, `disclose.valued`, `ache.ages`; K4b beyond conditioning, K9/Q36, `send_snippets`; the habit exponents, guests' templates (placement `partner_maps`), `cause_birth`, depth.\*. **`detach` in particular:** ∅^• writes; it never releases, zeroes or ends anything about him.
- **`omission.stings`** is the one switch with a placement here: §3's row, drawn, none chosen.

### 9.7 Entry template rows

| Row | Stand-alone | Hosted arm | Join |
|---|---|---|---|
| Constants | τ_max = 60 s; 1 epoch; curriculum; two-level in long runs | EI1's | EI1's |
| u map | **40 slots**; `nonarrival` in v9's sub-rows 1 and 2 (§3.2) [P-EK6]; not implemented: `cause_birth`, store rows, `gap_replay` | the code base's + the same sub-rows | as hosted |
| G1 route | the four any-bits | EH1's; marks in x as context; `host.marks_causal` | as hosted; his bits out of x under `ctx_other = inverse` |
| Trackers | ζ per seat × mark; A per seat; z_s² among events; hold | EI1's + H*'s tables, frozen | as hosted |
| Arm choices | Rule A: `jump`, `rho_state`, bank, `gap_carry`; calibration: `pp_exposure`; timing: `mark_grad_every` | Rule A: `writer_times`; calibration: `ev_target` | `key` by EJ4's Rule A; χ, `ctx_other` never by loss |

---

## 10. Comparison with existing operations

| Operation | What it shares | What EK3 adds, or why it is not just that |
|---|---|---|
| **Softmax attention; Transformer Hawkes, self-attentive Hawkes** (Zuo et al. 2020; Zhang et al. 2020, from memory) | a learned summary of past events; an intensity read | attention's state grows with history and its compensator needs Monte Carlo; EK3 keeps a fixed ≈ 4.5 k-number state, an exact compensator, one step per gap, and a likelihood exact on the recording grid with ties, dropouts and self-generated jumps. The join's read is attention-like only if the code base's store is on |
| **S4, S4D, Mamba, LRU** | diagonal exponential flows exact in Δt | selection by a hard, rank-thresholded learned change on a scale-free ruler; a two-level flow; a gated jump whose strength is blind to the event's size; a hazard read with an exact integral; **a selection event generated by the model's own unrealised expectation** (∅^•). An SSM has no likelihood over times and no input that is "an expected input that did not come" |
| **Linear attention, DeltaNet, GDN, fast weights** | an input-gated write | stand-alone: no associative memory. Hosted: a gated delta (S) or Kalman (C) fast-weight map whose rows include learned event shares scored by a binomial likelihood; in the join, addressed by her inverse reading of both people. No fast-weight model scores event timing |
| **LSTM, GRU, CT-LSTM** (Mei and Eisner 2017) | gated cells; per-event decays | c tracks its level's drift and relaxes to it at δ; non-negative cells read linearly, so the integral is closed; kin to N-C, not a nesting |
| **NTM, DNC, memory networks** | — | stand-alone none; hosted and join: EH1's content-addressed map with event rows |
| **Neural CDEs, jump ODEs** (Kidger et al. 2020; Rubanova et al. 2019; Jia and Benson 2019; De Brouwer et al. 2019, from memory except Kidger) | a path-driven state with jumps | closed-form flow; the control is the counting process of learned events **plus the model's own non-arrival marks**, which are predictable times, so the likelihood stays exact by restarting there |
| **Discrete-time point-process GLMs, grouped survival** (Truccolo et al. 2005; Prentice and Gloeckler 1978; Haslinger et al. 2010, from memory) | the per-bin cloglog likelihood; discrete rescaling | their hazard is a fixed-basis function of the past; EK3's comes from a learned continuous state's closed-form compensator, exact at every decimation; neutral frames and stopping-time censoring (Andersen et al. 1993, from memory) handled within the same score |
| **Intensity-free and neural TPPs** (Shchur et al. 2020; Omi et al. 2019, from memory) | closed-form next-time likelihoods | per-type compensators for both people; ties explicit; one state serves the feature forecast |
| **Hawkes 1971** | λ = μ + Σα e^{−β(t − t_h)} | nested at c̄ ≡ c₀ ≡ 0 with an additive jump (TE5′) |
| **EH1 / EI1 / EJ1** | the harness, A8, K4, the read's form | stand-alone: a likelihood over times, no associations; hosted: EH1 with an exact one-step timing likelihood at its bins; join: that, addressed through her own body |

**In short:** a fixed-size, event-driven state, exact over any gap, whose closed-form compensator gives each person's next change of each learned kind, scored exactly on the recording grid **even when the model writes its own "expected and absent" events**. No operation listed represents that at once. **What none of EK3's forms represents:** overlay of two versions, recall of one moment, the within-bin waiting law inside the map, and anything across a gap beyond the carry.

---

## 11. Budget (estimates from shapes; data-centre class and the 24-GB home card)

**Factor.** Home-card hours = data-centre-class (A100-80G) hours × κ_type, assumed 1.3–2.0 (central 1.6) until phase 0's `perf.card_timing` measures κ̂ on the real iterator. Low home figures are data-centre low × 1.3; high are data-centre high × 2.0; central is central × 1.6.

**Per-epoch cost, stand-alone:** EI4's base × 1.2 (the second backward every fourth step) = **0.89–1.78 h**; × 1.7 in the confirmatory cell = 1.26–2.52 h. **Hosted full run:** EI1-C store off (3.6–6.2 h) × 1.15 (rows and x) × 1.0 (H* frozen: no second backward) = **4.1–7.1 h**. **Join full run:** × 1.07 for the reading = **4.4–7.6 h**.

**Stand-alone**

| Phase | Runs | Data-centre GPU-h | Home-card GPU-h |
|---|---|---|---|
| 0 | tests (§8.3), `perf.card_timing`, `mem.reserved` | 0.5–0.8 | 0.7–1.6 |
| Gate | 18 runs (§8.4) | 1.7–3.4 | 2.2–6.8 |
| Full runs | main; λ_PP = 0; `events = frames`; N-H; `gap_carry = blind` | 4.5–8.9 | 5.9–17.8 |
| Confirmatory | main at `mark_grad_every = 1` (× 1.7) | 1.3–2.5 | 1.7–5.0 |
| Timing comparator | GRU + cloglog hazard on H* | 0.5–1.0 | 0.7–2.0 |
| Seeds | main, 2 more | 1.8–3.6 | 2.3–7.2 |
| Long run | L = 1,200, two-level | 0.9–1.8 | 1.2–3.6 |
| K4 | phase in each full run; bias run | 1.1–2.3 | 1.4–4.6 |
| Evaluation | every level, floor, pull, `nonarrival` cell × `self_nonarrival`; exposure calibration; NLL_seq on H*; carry | 1.2–2.2 | 1.6–4.4 |
| **Total** | | **13.5–26.5, central ≈ 20.0** | **17.6–53.0, central ≈ 32** |

**Hosted (EI1-C store off, `events = channels`, H* frozen)**

| Phase | Runs | Data-centre GPU-h | Home-card GPU-h |
|---|---|---|---|
| 0 | `host.*`, `rows.*`, `perf.card_timing` | 0.2–0.4 | 0.3–0.8 |
| Gate | 5 runs at 20 % (§8.4) | 4.3–7.4 | 5.6–14.8 |
| Full | C main + 2 seeds | 12.4–21.4 | 16.1–42.8 |
| Evaluation | NLL_seq on H*; every level and `nonarrival` cell; `ev_target` calibration | 0.6–1.2 | 0.8–2.4 |
| **Total** | | **17.5–30.4, central ≈ 23.9** | **22.8–60.7, central ≈ 38** |

**Both together: ≈ 31–57, central ≈ 44 data-centre; ≈ 40–114, central ≈ 70 home-card (≈ 2.9 days at full occupancy).** Against CCEJ2's re-price of EJ3 (45): about the same. The new cells (blind, confirmatory, `self_nonarrival`, `ev_target`) are paid for by the hosted arm's frozen head.

**The join (`events = channels` + `key = inverse`)**, marginal to the hosted arm and to EJ4's booked join:

| Phase | Runs | Data-centre GPU-h | Home-card GPU-h |
|---|---|---|---|
| 0 | `p3.ctx_inverse_marks`, `guard.join_marks_key` | 0.1–0.2 | 0.1–0.4 |
| Gate | 3 runs at 20 %: χ = 1; χ = 0 + `ctx_other = inverse`; the equal-parameter EH1-C control with events | 2.7–4.6 | 3.5–9.2 |
| Full | χ = 1; χ = 0 + `ctx_other = inverse` | 8.9–15.3 | 11.5–30.5 |
| Evaluation | NLL_seq on H*; route shares including event rows | 0.5–1.0 | 0.7–2.0 |
| **Total** | | **12.1–21.0, central ≈ 16.6** | **15.8–42.1, central ≈ 27** |

**Lean (hosted only, learned head, no stand-alone):** phase 0, 3 gate runs, one full run with `mark_head = learned` (× 1.18), evaluation: **8.5–14.8, central ≈ 11.6 data-centre; 11.1–29.5, central ≈ 19 home-card.** H* is that run's head, frozen after it; the comparators run on it.

**All three (stand-alone, hosted, join):** ≈ 61 central data-centre, ≈ 97 home-card (≈ 4 days).

**Memory on the 24-GB card** (estimates from shapes, not measured): stand-alone B = 128, L = 600: 6.7–10.7 GB (EJ3's 6.5–10.5 plus the stored per-step state for the score, 0.24 GB); L = 1,200 two-level: 8.3–12.5 GB. Hosted 13–14 GB at B = 64; join 13.3–14.6 GB. All under v5-9's reserved-memory rule with headroom; the rule is not expected to fire.

As in every critic's picks so far, this is a second-wave item unless the operator wants timing in the first; **the final training set is the operator's**.

---

## 12. What could reach Claude (named; nothing decided)

As EJ3 §12: the expected time to each person's next change of each kind, the total expected rate, whose change is expected, and the slow levels c̄; with the row on, whether ∅^• has fired recently. They drive nothing inside the operation. Whether any is offered to a coupling is the operator's (`send_snippets`, K9, Q36). **No numbers or words are proposed for Claude's prompt, and no fixed text.**

---

## 13. Ablation predictions (Principle 5; written before training; not evidence)

| Removed or changed | Predicted change |
|---|---|
| EJ3's unrestarted score with the row on | on "on" streams: discretely rescaled KS fails on intervals that contain a ∅; the fitted intensities after a ∅ biased toward the pre-jump law; at "off" no change |
| dropouts scored as quiet (EJ3) | rates biased low for the seat with more dropouts; a spurious dependence of his rates on her visibility |
| `ev_target = lograte` against `share` | rare marks' rows biased low in the short bins (chk (c)); worse calibration there; long bins about equal |
| `nonarrival` on against off | stand-alone: after long quiet spans from him, his compensator falls faster and her carry after those spans changes; within ordinary conversation about equal. Hosted: his event rows follow quiet stretches at "on" and stay at the decoder's level at "off"; feature rows equal at both |
| `self_nonarrival` on against off | stand-alone: her own quiet spans also jump the state; her timing NLL slightly changed; his rows about equal |
| `gap_carry = blind` against clocked | if carry after gaps is about equal, the Δt-shape is "set by construction" in the report |
| hosted against EH1-C | feature L_pred about equal; NLL_seq better than EH1-C with a one-step rate head |
| join at χ = 0 + `ctx_other = inverse` against χ = 1 | largest cost on his rows at short horizons, event rows included; her rows about equal |
| fp32 flow in place of fp64 | the slowest units' decay drifts over long lives; carry at the 1/week floor level misreported |

---

## 14. Ingredients (cited to the X-files) and what was left out

| Ingredient | X-file (reports) | Where |
|---|---|---|
| a point-process likelihood of both people's events, learned kernels | X2 I29 (R54) | line (2), L_PP |
| an event-gated write with learned events | X2 I9 (R35, R39) | line (1)'s ε̄ |
| unwriting on omission (I9's second half), now his only, as a drawn row | X2 I9 (R35, R39) | ∅^• |
| a hazard read for timing | X3 C3 (R91, R102, R106) | the GRU comparator, NLL_seq |
| an elapsed-time step; a gap is one step; rate invariance | X3 B7 (R79, R80, R122–R125) | the flow; the bank's law |
| presence as a point of the domain | X3 B8 (R73, R77, R120, R121) | neutral frames; the clock |
| a log-spaced bank of timescales | X1 S5; X2 I4 | r̄, ρ₀, the bank |
| a state-dependent timescale | X1 U6 | ρ̂ |
| a store of "when" | X2 I7 (R34, R37, R38, R40) | the flow |
| learned forgetting hazards | X3 B5 | r̄, δ |
| one law for both people | X3 A8; X2 I2; X1 S2 | one kernel bank, one state |
| a population prior plus a per-pair fast part | X3 D4; X2 I5 | c₀ and the levels; p̄_m as the event rows' unit |
| births at zero weight | X3 B13 | reset to c₀ |
| a bounded-influence weight | X3 B11 | ς |
| divisive normalisation by a pooled lived scale | X3 B10 | ζ = s/s̄; the share ratio |
| the map family | X3 B2 | hosted arm, join |
| reading him through her own generator | X3 A9; X1 R1 (through EJ4) | the join's key |
| a multi-horizon likelihood; contrast; sufficiency | X3 D1–D3; X2 I31, I32 | the harness's loss |

**Outside the X-files (all from memory, nothing rests on a quotation):** Mei and Eisner 2017; Kidger et al. 2020; Hawkes 1971; Prentice and Gloeckler 1978; Truccolo et al. 2005; Haslinger, Pipa and Brown 2010; Andersen, Borgan, Gill and Keiding 1993 (censoring by stopping times); Molenberghs et al. 2008 (as the record cites it); Bengio, Léonard and Courville 2013. No web page was read this round.

**Left out, deliberately:** named onsets; a return intensity across gaps and a ∅ clock across gap steps (they would learn the synthetic law); Monte-Carlo compensators; spline CDEs; an attention memory over events; scoring the ∅ marks (self-prediction); a size-graded write gain at "off" (G1); a learned T_e; a look-ahead model pass to find ∅ beyond the chunk (censoring at the chunk end is exact and level-neutral); a one-sided write of event rows at "off" (arrivals written, shortfalls not), which would drift the rows upward; any act head, value or reward.

---

## 15. Principles served, own objections, and what is left open

**Principles:**
- **Long-term goal ("the timing feels right"):** following with a lag is a cross-compensator, learned and scored exactly on the grid.
- **P1:** events are learned changes in continuous features.
- **P2, partly:** the total expected rate is a candidate arousal-like reading, never a variable; no valence-like quantity.
- **P3:** weak form (one law for both seats) stand-alone and hosted; **the strong form in the join** at χ = 0 with `ctx_other = inverse`, with his marks out of x (§6.3).
- **P4:** the fast loop never waits. **P5:** §13. **P6:** not served, and no reward; ∅^• is not a need.
- **P10:** one core; a two-term objective (three with L_pair in the join).

**Own objections, each with a repair or a stated limit:**
1. **The hosted run now depends on the stand-alone run's head.** *Limit and repair:* it orders the runs; the lean set takes H* from the hosted `learned` run instead (§5). The hosted arm's own learned head is reported.
2. **The share ratio makes rare marks' short-bin rows noisy** (variance (1 − p̄)/(N p̄)). *Repair:* in C the evidence weight n_eff makes such writes small; in S it is labelled. The log-rate arm is the alternative, decided by calibration.
3. **Censoring every interval at the chunk end truncates a few starts.** *Limit:* exact under `pp_starts = events` and level-neutral; its share is logged; L = 1,200 halves it.
4. **"Off" in the stand-alone is not "no trace of quiet":** the next change writes from a flowed state (§3.1). *Limit:* labelled; removing it would remove the flow.
5. **His mark bits leave x under `ctx_other = inverse`, so the join's strong form loses the timing context of his changes,** which the raw arm keeps. *Limit:* that is the price of the strong form, reported with route shares, never chosen by loss. A mark head on his inverse reading would restore it, but it would be a different event definition for him than for her (A8), so it is not proposed.

**Left open (for the critics, EK1 and EK6):**
- the form of the two sub-rows (CCEJ3's nested pair or CCEJ2's three values; a bijection either way) [P-EK6];
- whether EK1's v6 hosts `events = channels` with the share-ratio target and `mark_head = frozen` as written here, and the event-row precision factor n_eff in C;
- the shared reading R's display and its d (EK2 and EK4 own it); the join's count holds at 491 for either display;
- whether the K4 flip check (EK6) is run on the `nonarrival` cells too, which this file asks for.

No experiments, training or simulations were run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
