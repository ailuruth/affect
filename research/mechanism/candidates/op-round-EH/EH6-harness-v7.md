# EH6: harness v7. Re-tabulated from EG1–EG5 as written, with the trackers specified, one operator-row class, the permanence floor spanning the gap law, one rule for every arm choice, and the picks re-priced

Designer EH6, round EH, 2026-12-21. Slot (op-round-EH/00-brief.md, EH6 row): **harness v7, a specification.** It is not an operation, so the three-equation rule does not apply. Every other rule does: nothing named in a mechanism, nothing derived by hand about behaviour, **no operator switch decided**, **no new fixed text for Claude**, no experiments.

**Read, in this order:** op-round-EH/00-brief.md; problem-core-operation.md (the 2026-12-21 decision last, with the home desktop's one 24-GB GPU); brief.md (Goal, Principles); report.md: the summary, the open list with every context note (Report 24 §7 through round EG), Report 132; critic-CCEG1, CCEG2 and CCEG3 in full; EG6 (harness v6) in full; EG1–EG5 as written (equations, where-lists, u layouts, keep and floor rows, K4 tables, recipes, gates, budgets, decision rules, configuration tables). **No data was opened. Nothing was trained, simulated or run. No script was run.** Every GPU-hour figure is arithmetic from the files' and critics' stated per-epoch times; every retention figure in §5.8 is closed-form arithmetic from the harness's own gap law. None of it is a measurement or evidence.

**How this file tabulates.**
- **Every entrant cell is taken from EG1–EG5 as written.** Where v6 assumed something and the EG file says otherwise, the file wins and v6 is corrected. Delivered v6 [owed] and [P-EGn] cells now read "as written, tested by …".
- **EH1–EH5 are written in parallel.** Each table has a column **"Pending (EH slot)"** stating the change that slot is briefed to make, marked **[P-EHn]**. A pending cell does not govern until its file is written and its critics confirm it. Until then the as-written cell governs, and where a v7 harness rule binds anyway, the cell says so.
- A repair the EG critics asked of a file that no EH brief row names is marked **[owed]**, with the critic item. The row-compliance tests (§9) decide what is implemented, whatever any file says: a failing row is reported "not implemented" for that entrant, never as a reading.

---

## 0. What harness v7 changes from v6, in one list

1. **Re-tabulated from EG1–EG5 as written** (§1, §5, §6), with a pending column for EH1–EH5. Every stale v6 cell that CCEG2 S1 listed is corrected (§15, row CCEG2 S1).
2. **The running-percentile tracker is specified** as state (§4): one class, its bins, range, warm rule (population until warm), reset, update order, checkpointing, live parity, and the population hold's tracker runs over (unheld entries).
3. **One `OperatorRows` class** (§3.3): one 39-slot layout imported by every entrant, with a per-entrant reconciliation of 35, 32, 32, 41 and 17 slots. The `gap_replay` bit is dropped (budget 0 ≡ off); the floor gets a log-rate code.
4. **The permanence floor** (§5.8) now has levels that span the gap law: **none, 1 per week, 1 per day, 1 per hour**, drawn at equal shares, none chosen, with the arithmetic of what each level does across one gap and across a life. **The prior pull on means** (§5.9) is stated beside it: every entrant builds it in, and it acts on the same rate from the other end.
5. **One hold layout** (§5.7): hold is its own bit in every entrant; where a line cannot support it, the row is "not implemented", never folded into `keep.decay = exempt`.
6. **The centre column for squared statistics** (§5.6): c(level) for every entrant that squares ς·Z; the squared form is the "off" form; log1p only at a dilute or learned level or as a labelled arm.
7. **`td_evidence` bound** (§7): EG3's φ^TD = 1 − γ and EG3-C's forms are the one TD-certainty interface, with a rate test; EG1's td-C where-list and TT20 give way; vol × td supported.
8. **The cause × td entrant** (§8) enters through the template, pending [P-EH3].
9. **EG3's carry metric** becomes the harness's (§2.3).
10. **Rule A (§11.2): one rule for any arm choice by data**, from CCEG2's repair of EG5's rule: significant flips only, simultaneous intervals over pre-registered cells, minimum detectable differences fixed from the gate, null at every powered cell → the file's labelled engineering tie-break, level-dependent → keep both. "Level-dependent" in the reporting rule 3 means the same.
11. **Budget and run order re-priced from the files** (§12) for the picks EG1, EG2 inside EG1, EG3-C and EG5: each pick priced alone (full and lean), every combination priced, **no final set chosen**; a cut order fixed in advance by run type, not by pick.
12. **An objection table** (§15) answering every objection CCEG1, CCEG2 and CCEG3 made against EG6.
13. **Binding engineering items from the shared H-findings:** per-moment weights recomputed at closing from the stored birth context (H1) as the default; per-stream `where`, never a Python branch on a per-stream row (H4); checkpoints every 10 steps in every long map run (H5); the band in EG3's C pair by default (H7).

Nothing here changes an entrant's equations.

---

## 1. Entrants

### 1.1 The list (as written, pending, nesting)

| Entrant | Code | As written | Pending (EH slot) | Its own nesting baseline (decisive) |
|---|---|---|---|---|
| **EG1-S** (S, S/slot) | EG1 `second = size` | EF1's lines unchanged; per-moment weights (a_ρ, a_π) from c_{w,s} at birth, stored in the ring; surprise feeds only at learned; Y_raw for kept moments; tests T1–T50 | [P-EH1] c_{w,s} stored in every record by default; keys and every weight logit recomputed at closing (H1); trackers as state | the better of GDN-λ/γ; two-rate; EB1 |
| **EG1-C** (delta) | EG1 `second = cert` | G = (I + ΠB)⁻¹Π, closed form at J = 2, fp64 LU at J > 2; additive (2C) with leave-one-out gain; a_ω from c_{w,s} | [P-EH1] **B = 𝐀diag(Σ̄)𝐀ᵀ formed in fp64 at J > 2** with T26″; T26′ tolerance max(10⁻⁶, 4ε√(πΣ̄)); per-row J_eff dispatch; LU timing plan; `hold_stat = certainty` arm | GDN-κ; ν = ∞ |
| **EG1 C/slot** | `write_form = slot` | EF1's per-slot forms; a first-wave full run | [P-EH1] hosts EG2, EG3-C and the cause × td join's nestings | C (delta) |
| **EG1 store** (EE2 reduced) | `store = on` | ψ as EE2's clear probability (T43); T39 live store parity; A0 at B = 48 in its K4 phase and long run | [P-EH1] fp64 B (the store is the only J > 2 path); J_eff per row; +2–4 GPU-h contingency | **A2 ≡ EG1-C** (T27); A1, A1′; A4; R-off |
| **EG1 hold** (EE3's map) | `second = size`, `tau = zero`, slot, `maps = two`, `hold` | hold by accumulated deviation \|M − W₀\| ≥ κ_h at a per-stream percentile, own bit; supported for size and cert only (others raise, T45) | [P-EH1] tracker over unheld entries (CCEG3 m1, CCEG1 m5) | — (a nesting of EG1) |
| **EG2** (cause) | inside EG1 as `second = cause`, `cause_per = moment` | one cause per moment: the moment's posterior carried in a bf16 table; responsibilities pooled per closing; `cause_birth` learned / erase / overlay at A drawn ⅓ each; u ∈ ℝ³²; Python branch on `strict(u)` (H4) | [P-EH2] **log-posterior table**; C2 exact (bypass the table at `lik = off`, or fp32); **overlay scale-free α = A_rel·(N + 1)**; erase labelled a construction, overlay a level; likelihood tempered by w_i; `ctx_at = last` at the gate; far-bin comparison from L = 1,200 with checkpoints every 10; α head's gradient per level | **EE1-C/slot (C2)**; `cause_per = bin`; no births; prior-only filing |
| **EG3-C** (main arm) | inside EG1 as `target = td`, `rows = discounts`, `second = cert`, slot | Kalman TD on C/slot lines; π = m φ^TD ς/ω, φ^TD = 1 − γ; ε̃² against Σ̄(k_{t−1} − γk_t)² + (1 − γ²)ω; weights from c_{t−1}; structural guard; band in both pairs | [P-EH4] **fresh-part statistic z_f** with T17′ on switching keys; key route in G5 with an invariance diagnostic; guard labelled broader than off; (0.4, 0.2, 0.4); band in the C pair by default | **N1-C** (EG1-C/slot at `target = lived`, trained on the band) |
| EG3-V (averager) | `second = spread` | (1 − γ²)-normalised z; B(τ) read | [P-EH4] V pair's band by trigger only; B at a lower envelope | N1-V |
| EG3-A (arm) | `second = vol`, `target = td` | EG4's step on the TD error; refused by EG1 as written | [P-EH4] level-consistent bracket c(level); [P-EH1] vol × td supported | EG3-V; VOL-off on td |
| **cause × td** (new join) | `second = cause`, `target = td`, `rows = discounts` | **not written in round EG** (CCEG1 join 5; CCEG3 join 2) | [P-EH3] three lines; one cause per moment by construction; calibrated surprise of EH4; `cause_birth` as EH2; entry through §8 | EG2 (`target = lived`); EG3-C with one cause per slot |
| **EG4** (vol, second wave) | inside EG1 as `second = vol` | κ²-weighted HGF step; τ from ring key mass (≤ 64 s); signed μ; `vol_pe = sq` with a log1p arm that replaces it if sq fails alive at off; hold tied to `exempt`; u = v6 + 2 duplicate bits; Python branch (H4) | [P-EH5] **c(level) bracket**; squared at off, log1p only at learned or dilute levels; far bins via stored birth context; key-only extended ring for τ (`interval_span = 409.6`); both seats in τ; hold its own bit | **VOL-off**; MOD-const |
| **EG5** (two-tower family) | EE5's code base | arms C (count) and K (KDN, mean-field), decided by §3's rule (every-cell sign, 3 seeds, tie → K); γ̄ override on flagged entries; K4 per stream lifetime; c ∈ ℝ¹⁷ | [P-EH5] **moment-matched arm `kdn_fwd`** (= EF1-C's (2C) at J = 1); corrected stationary gains μβ/n*; a choice rule that can choose (Rule A here); γ̄ on key-flagged entries only | **N-plain**; N-window; N-lin; N-count-off; arm against arm |
| EE3, EE4 | second wave | as v6 | — | as v6 |
| **GRU** | EB6 §5.3 | 1 layer, 512 | — | anchors the seed spread and β |
| **Mamba-2; GDN; TXL; WST** | EB6 §5.3 | as v6 | — | — |
| Floors | EB6 §5.3 | his stream removed; shifted 30 s; interactions reset | — | — |

### 1.2 Supported combinations on EG1's code base (the harness's view)

| Setting | `second` | `target` | `rows` | As written in EG1 | v7 |
|---|---|---|---|---|---|
| S, S/slot; C, C/slot | size; cert | lived | bins | supported | supported |
| store | size, cert | lived | bins | supported | supported (fp64 B pending [P-EH1]) |
| cause (EG2) | cause | lived | bins | supported | supported |
| vol (EG4) | vol | lived | bins | supported, with EF5's interim (2·v) | **EG4's lines behind the interface** [P-EH1] (CCEG1 m3) |
| td-V (EG3-V) | spread | td | discounts | supported | supported |
| td-C (EG3-C) | cert | td | discounts | supported with **EG1's own forms** (π = mς/(ω + γ²v); no evidence clock) | **EG3-C's forms through `td_evidence`** (§7) [P-EH1] |
| vol × td (EG3-A) | vol | td | discounts | **refused** ("four assignments") | **supported**: three lines (M, A, read), CCEG1 m4, CCEG2 EG3-S1 [P-EH1] |
| cause × td | cause | td | discounts | refused, left to a later slot | **entrant through §8** [P-EH3, P-EH1] |
| cause or vol with the store; cause × vol | — | — | — | refused (four or more assignments) | refused |

A combination not in this table raises at construction (EG1's test, kept).

---

## 2. Constants for every entrant

### 2.1–2.2 Kept from v6, confirmed by every EG file
- **τ_max = 60 s**; loss horizons log-uniform on [0.1, 60] s; **primary metric L_pred at 2–30 s** on interactions k ≥ 2, scored on unclipped targets over the shared per-stream mixture. All five EG files state it.
- **1 epoch** (1.0·10⁸ processed steps) per full run; one pre-registered trigger for a second epoch for the final pick only (its dev L_pred falls by more than one seed SD over the last 20 % of epoch 1). All five state it.

### 2.3 The 60–120-s band and the carry metric

**The band (v6, kept; CCEG1 EG6-m3 and CCEG2 H7 applied).**
- A fifth horizon τ ∈ U[60, 120] s on frames with ≥ 120 s left (≈ 45 % of frames at the mean duration; oversamples openings and middles). Scored for every entrant on the same frames, outside the primary metric and every rule.
- **Trained by default only in EG3's C pair** (EG3-C and N1-C, ≈ +3 % per run). The V pair trains it only by trigger (EG3-V entering the plan) [P-EH4]. Because N1-C trains on the fifth horizon, it **cannot share EG1's C/slot run** (CCEG2 H7): it is booked as its own run.
- **In-distribution statement (CCEG1 EG6-m3):** A(τ) and B(τ) are learned functions of φ(τ); they are in distribution at 60–120 s only in a pair trained with the fifth horizon. For every other `rows = discounts` entrant (EG3-V without trigger, EG3-A, cause × td), A(120 s) and B(120 s) are extrapolations of φ, and the band is reported with the label "extrapolated in τ". For bin entrants the band reaches the forecast through the decoder only (G_τ ends at 60 s).
- One gate-scale EG3-C run without the fifth horizon (≈ 0.2 h) shows what the extra horizon does to 2–30 s; EG3-C's cross-family margins carry the label "trained with the fifth horizon".

**The carry-across-gaps metric: EG3's form binds (CCEG2 EG6-S1 table; EG3 §6.4).**
- **Carry_g(τ) = L_pred(lasting state reset to its birth value at the gap) − L_pred(state carried)**, on the first 120 s of each interaction k ≥ 2.
- Reported per gap decade {10 s–1 min, 1–10 min, 10 min–1 h, 1 h–1 day}, at τ = 30 s (the primary band's longest) and in the 60–120-s band.
- **What "reset" means per entrant:** map entrants (M, Z) = (W₀, Z₀) with keys 0 and the ring emptied; EG2 (Λ, H) = (Λ₀, H₀) with the table emptied; store emptied; EG5 (V, n) = (V₀, n₀) with window cleared; GRU hidden state 0; Mamba-2 and GDN state 0; TXL and WST memory cleared. **The trackers (§4) are not reset:** they set levels, not forecasts.
- Positive means the state carried something that predicts these two people after that gap. Reported, never in a rule except where a file's own rule names it (EG3 rule 4; EG5 rule 3, which now reads this metric at gap decades ≥ 10 min [owed: EG5 §3 rule 3 states its own 60-s window]).
- **Cost:** one evaluation re-pass per gap, ≈ +0.5–1 GPU-hour in all (§12).
- v6's form (L_pred at the longest band over the first 5 min after a gap) is withdrawn: it mixes the state with the decoder's prior and does not isolate the state.

### 2.4 One recipe frame

| Item | Value for every entrant | As written, where different |
|---|---|---|
| Chunk L | 600 steps, state carried and detached | — |
| Batch B | map entrants 64; EG5 128; baselines 256 | EG1 A0 at **B = 48** in its K4 phase and long run (all files agree) |
| Checkpoints | every 25 steps; **every 10 in every L = 1,200 run of a map entrant** (CCEG2 H5) | EG2 and EG4 by trigger as written [owed: H5] |
| Curriculum | single interactions for the first 15 % of steps, then chained sessions | EG1, EG2, EG3, EG4 state it; EG5 "the 15 % point" |
| Gap law | Δt_gap = 0 with p = 0.1, else log-uniform on [10 s, 1 day]; a gap is one step | — |
| Optimiser | AdamW, lr ∈ {3·10⁻⁴, 10⁻³} at the gate, cosine, clip 1.0 | — |
| Per-stream rows in code | **one compiled path; every per-stream row is a tensor selected by `where`; no Python branch on a per-stream row** (CCEG2 H4) | EG2, EG4: `hw = … if cfg.strict(u) else hd` [owed: H4; EG1's two lines] |

---

## 3. How every row is drawn, given and timed

### 3.1 One draw per stream from the data seed (kept)
Each stream draws every operator row once, at birth, from its data seed, shared by every entrant. Equal shares wherever a row's levels are all trained settings with no default. **`self_write` and `k4_write` per group: {0, ½, 1} at (0.4, 0.2, 0.4)** in every file. As written: EG1, EG2, EG4, EG5 at these shares; **EG3 at (0.25, 0.25, 0.5)** [P-EH4].

### 3.2 Lifetime settings start only with a stream's life (kept)
- Strict K4 readings: only for streams born after the K4 phase starts (the last 20 % of each run). All five files state it.
- Keep codes, hold, the permanence floor, `keep_vs_floor`, `cause_birth`: only for streams born after the curriculum. EG2 draws `cause_birth` "for the stream's lifetime" [the harness's timing binds].
- The bias run draws its readings at every birth from step 0.

### 3.3 One `OperatorRows` class, imported by every entrant (CCEG2 H3)

**The class.** `harness/rows.py` holds one dataclass `OperatorRows` with the layout below, the per-stream draw from the data seed, the encoding to u ∈ ℝ³⁹, the decoding back, and a registry of each entrant's map (`EntrantMap`: code → parameter, and the list of rows it implements). **Each entrant imports it and keeps only its code-to-parameter map.** u is an MLP input, so one layout means one network shape for every entrant; an entrant's own layout is withdrawn.

**Layout v7 (39 slots; 0 when unset or not implemented).**

| Slots | Row | Encoding | Change from v6 |
|---|---|---|---|
| 1 | `self_write` | {0, ½, 1} | — |
| 4 | `k4_write` face, head, voice, words | {0, ½, 1} each | — |
| 1 | `k4_words_input` | bit | — |
| 6 | K4 reading, one-hot | D172, (i), (ii-a), (ii-b), (iii)-kept, (iii)-excluded | — (EG1's 5-slot one-hot + form bit maps here) |
| 3 | `k4_scope`, one-hot | face; face + head; face + head + voice | — |
| 4 | broader modifiers | rates masked under (i) (also "retention masked" in td); recall masked under (i); codes masked under (i) (cause); `k4_evidence` | — |
| 3 | singular evening | 1/ℓ (0 at off and learned); the learned bit; the `discount` bit (0 in every budgeted run) | — |
| 8 | keep | keep on; level code {⅓, ⅔, 1}; budget code {⅓, ⅔, 1}; criterion bit (common / own); `keep.decay` bit; **hold bit**; **sub-row 1** (own-statistic scope) code {0, ½, 1}; **sub-row 2** (what keep does to the second state) bit | the two entrant bits get one meaning each across entrants (below) |
| 3 | permanence floor | **floor-on bit; log-rate code ln(r_min/r_week)/ln(r_hour/r_week) ∈ {0, 0.380, 1}** for week, day, hour; `keep_vs_floor` bit | **+1** (log-rate code; §5.8) |
| 3 | `cause_birth`, one-hot | learned; erase; overlay | — (EG1's 2-slot form, where "learned" is all-zero, would encode learned as "unset": withdrawn) |
| 3 | store | `ring_seconds` code; ψ; `gap_replay` budget {0, ¼, ½, 1} | **−1**: the `gap_replay` bit is dropped; budget 0 ≡ off (CCEG2 EG6-minor 1; EG1 T48) |
| **39** | | | |

- **Sub-row 1 (own-statistic scope):** td entrants `keep_statistic` {whole TD error, present part} as written; [P-EH4] the fresh part z_f as a third value at code 1. Other entrants: 0.
- **Sub-row 2 (what keep does to the second state):** td-V `keep_second` {once, n-fold}; vol and td-A `keep_changeability` / `keep_second` {lower, unchanged}; C, cause, S, EG5: 0 (the keep is the n-fold count or the reserved columns themselves).
- **Never inputs:** `absence_clock` (acts through Δt); `partner_drain` and its sub-rows (not drawn); ϑ_N (no effect).
- **Baselines** receive only 1/ℓ in κ.

**Reconciliation per entrant, as written → v7.**

| Entrant | As written | Missing against v7 | Extra or different | v7 action |
|---|---|---|---|---|
| EG1 | ℝ³⁵ (v5's 28 + 3 + 4 hosted) | discount bit; codes-masked modifier; `cause_birth` "learned" slot; floor log-rate | K4 reading as 5-slot one-hot + (iii)-form bit; hosted `keep_statistic`, `keep_changeability` bits; no `gap_replay` bit (already budget-only) | map to v7 via `OperatorRows`; T45 tests against v7 [P-EH1 "u from v6/v7"] |
| EG2 | ℝ³² (EF1's 29 + 3-slot `cause_birth`) | (iii) forms as one-hot; hold bit; `keep_vs_floor`; sub-rows; floor log-rate | EF1's 4-slot K4 one-hot | import `OperatorRows` [P-EH2 "on EH1's interfaces"] |
| EG3 | ℝ³² (v5's 28 + own-scope bit, `keep_second`, `keep_vs_floor`, (iii) form) | hold bit; `cause_birth` (zeros); floor log-rate | — | import [P-EH4] |
| EG4 | v6's 39 + 2 bits = **41** | floor log-rate | **`keep_changeability` and `keep_vs_floor` duplicated** (v6 had both); values named `floor_first` / `keep_first` | drop the two duplicates; `keep_changeability` → sub-row 2; `floor_first` = **reaches**, `keep_first` = **exempt** (CCEG2 EG4-minor 4) [P-EH5] |
| EG5 | c ∈ ℝ¹⁷: EF2's 12 (`self_write`, `k4_write` × 4, log(δt + 0.01 s), g_t, r_drain, 1/ℓ, keep level, key-source bit, rates-source bit) + learned bit, budget, criterion, `keep.decay`, floor code | K4 one-hot, scope, modifiers, `keep_vs_floor`, floor log-rate | **r_drain inside c** (constant 0 in training, nonzero live: an out-of-distribution input at the place of `mourn.drains`); log δt and g_t are clock inputs, not operator rows | c = [u (39); log(δt + 0.01 s); g_t] ∈ ℝ⁴¹; **r_drain leaves c** and acts only through the drain's code path (CCEG3's neutral drain: never an input) [owed: v7 finding; P-EH5 for EG5's file]; key/rates-source bits derived from the K4 one-hot and the rates-masked modifier |

- **Input widths change slightly:** EG1's x 562 → 566; EG3's x 517 → 524; EG2's as EG1's; EG5's c projection 17 × 128 → 41 × 128 (+3 k parameters). Every change is under 1 % of the entrant's parameters.

**Tests.** U1: every code of every row round-trips through encode/decode for every entrant's map. U2: rows an entrant does not implement are zero in its u and its compliance test reports "not implemented" (EG1's T45, generalised). U3: one u per stream equals across entrants on the same data seed, bit for bit.

---

## 4. The running-percentile tracker (CCEG2 H2, EG6-S3; CCEG3 m1; CCEG1 m5)

Every keep level, hold level and G2 override flag is "the stream's running percentile" of a statistic. As written, EG1 calls them "the harness's per-stream trackers" (128-bin log histogram over [10⁻³, 10³], warm after 10⁴ samples) and EG2–EG5 give no specification. **v7 specifies one class**, instantiated inside each entrant's state dict, with no gradient and outside the three lines, as EG5's clock and γ̄ are. CCEG1 and CCEG3 count it as an input like ℓ, not a recurrence of the operation.

### 4.1 The class

| Item | Specification |
|---|---|
| Name | `harness/levels.py: PercentileTracker` |
| State | counts **[B, S, G, 128] int64** (S statistics, G row groups) and totals [B, S, G] int64; per stream, statistic and row group |
| Bins | **128 log-spaced bins over [10⁻⁴, 10⁴]** (CCEG2's range; v6/EG1's [10⁻³, 10³] withdrawn): 0.0625 decades per bin, ≈ 15.5 % relative resolution. Values below or above the range fall into the edge bins; the overflow share is logged |
| Read | percentile p by cumulative count, **log-linear interpolation inside the bin** |
| Update order | **the level used at step t is read from the state before step t's samples are added** (leak-safe: a moment never sets the level it is judged against) |
| Warm rule | a level code at percentile p uses the stream's own counts once the total reaches **10/(1 − p)** samples (10³, 10⁴, 10⁵ for the 99th, 99.9th, 99.99th); **before that, the population table** of the same statistic (below) |
| Population table | per entrant, statistic and row group: the same 128-bin histogram pooled over training streams, re-measured without gradient at every 10 % checkpoint and frozen between checkpoints; frozen at the final checkpoint for live use. EG1's fallback, now the pre-warm source |
| Reset | at a stream's birth (a new life), and nowhere else: not at interaction boundaries, gaps or chunk boundaries |
| Forgetting | none, in training and live (parity). Live over months, the level becomes the life's own percentile; this is stated in G5 (§5.5) |
| Checkpoint | part of the state dict; restored bit for bit |
| Cost | one bucketize and one scatter-add per statistic per step; memory at B = 64, S = 4, G = 14: 3.7 MB |

**Why population until warm (an engineering choice, not a switch).** A life is 4–40 interactions, about 35 minutes of session, ≈ 21,000 frames. A per-frame statistic (the common z̄²; EG5's channel extremity) reaches 10⁵ samples only on lives longer than ≈ 2.8 hours. Under a cold start (EG1 as written), the "high" level code would be inactive on most streams for their whole life, so "high" would be scored mostly as "unset": a lean toward no keep at that level. Per-entry map statistics (|z_raw| per row group, |M − W₀|) receive up to J × 65 × 16 samples per step and warm within seconds. The population table keeps "higher = rarer" from birth and the stream's own percentile once it is estimable. **Logged per level code:** the share of steps whose level came from the population table.

### 4.2 Instances (what each entrant tracks)

| Entrant | Statistic | Row groups | Population of samples |
|---|---|---|---|
| **Harness (shared, one per stream)** | common z̄²: mean over QC-clean live channels of the shared decoder's squared 0.1-s standardised error on unclipped targets | 1 | every frame; also the G2 override flag at the stream's 99th percentile |
| EG1-S / C (own-surprise) | \|z_raw\| (δ in S, ε̃ in C) per writer | 14 | every late write, pre-write |
| EG1 hold | \|M_{t−1} − W₀\| | 14 | **touched, unheld, pre-write entries** (CCEG1 m5, CCEG3 m1): held entries never enter, so the level does not ratchet with the held set |
| EG1 C, arm `hold_stat = certainty` | Λ − Λ₀ | 14 | touched, unheld, pre-write [P-EH1] |
| EG1 store (own) | EE2's age-free standing | 1 | records at birth |
| EG2 | own b̃ (birth mass the head would give); hold as EG1 on the mean H/Λ − W₀ | 14 (+ context rows' group) | closings; touched unheld entries |
| EG3 | \|z\| (whole or present; [P-EH4] z_f) per row group; hold as EG1 | 14 | every TD write |
| EG4 | \|Z\| per association; hold as EG1 [P-EH5 own bit] | 14 | touched entries |
| EG5 | own: largest \|standardised value\| of a QC-passed channel in the key moment or box | 1 | entries at eviction |
| cause × td | as EG2 on the TD target [P-EH3] | 14 (+ context) | TD writes |

### 4.3 Tests (phase 0)
- **TR1** accuracy: on synthetic samples (log-normal, Pareto), the tracker's 99th/99.9th/99.99th percentiles lie within one bin of the exact quantile once warm.
- **TR2** reset only at birth: counts survive interaction boundaries, gaps and chunk boundaries; zero at a new life.
- **TR3** checkpoint round trip bit for bit.
- **TR4** live parity: a cached stream run in chunks and run frame by frame live gives identical counts and levels at every step (joins EG1's T24/T39, EG2's C21, EG3's T29, EG5's T-L1).
- **TR5** leak: the level used at step t is invariant to step t's samples.
- **TR6** warm switch: before 10/(1 − p) samples the level equals the population table's; after, the stream's.
- **TR7** hold's population: perturbing a held entry's value leaves κ_h unchanged.

---

## 5. The principle rules G1–G5, the centre column, hold, the floor and the prior pull

### 5.1 G1: at "off", no learned per-moment weight reads the written moment's own size (kept; re-tabulated)

The test (v6, kept): at off, autograd and a finite difference of every per-moment weight with respect to the written moment's own target and innovation are exactly 0 in fp64, on random streams with moments up to 50 SD. A failing entrant's off is "not implemented at off".

| Entrant | As written | Test | **Rates that see the present moment (CCEG3 H1)** | Pending |
|---|---|---|---|---|
| EG1 | **met**: every per-moment weight from c_{w,s} at birth, stored in the ring; surprise feeds only at learned; replays at d₁ and masked standing | T40, T41 | `build_x` carries the bin-0 innovation × m and summaries, so the **forgetting-rate heads read the present innovation** at off; "reported, not removed" (EG1 §7.1) | [P-EH1] recompute weight logits at closing **from the stored birth context** c_{w,s} (H1): G1 holds unchanged because c_{w,s} is still the birth context; T40 extended to the recomputed heads |
| EG2 | **met** for line (1): code, ā and ω from the moment's own c_i | C18 | rates see moment t − 1's bin-0 innovation and the last closing's birth mass | [P-EH2]; filing by size printed in G5 [owed: CCEG1 EG2-m3] |
| EG3 | **met**: gains, seat shares, ω (and u, μ in A) from c_{t−1} | T18 | retention decided at t − 1 from c_{t−1}; **the bootstrap key k_t reads i1, the present innovation** (an index, not a weight; on G5's row) | [P-EH4] key route in G5 with an invariance diagnostic |
| EG4 | **met**: ω, μ, u decided at the moment, stored (V6*) | V6* | rates from the present context | [P-EH5] far bins via stored birth context |
| EG5 | **met**: the gate reads key context and c only | T-G1 | the window clock e^{F_t − F_{t−W}} and forget rates read every frame | — |
| cause × td | — | — | — | [P-EH3] weights from c_{t−1} |

**Rule (CCEG3 H1).** Every G5 column that says "neutral at off" must add: **"rates read the present innovation; the coupling is learned and logged."** v7 logs, per entrant and level, the forgetting-rate response to the moment's statistic beyond the stream's 99th percentile (beside EG4's A log). Masking the innovation from rate heads is an optional labelled arm, not required.

### 5.2 G2: a content-selecting gate's neutral value at off is an ordinary moment's gate (kept)

| Entrant | As written | Pending |
|---|---|---|
| EG1 store | replay drift weight d₁ = 1/(ν_d + 1) on flagged records at off and dilute (T41) | — |
| EG2, EG3, EG4 | no content-selecting gate (evidence conserved, or none) | — |
| EG5 | **γ̄** (running mean gate over unflagged entries, no gradient, two cumulative sums stored as state) on entries flagged by the common statistic at the stream's 99th percentile **in any frame of the key moment or the box** | [P-EH5] **override only entries whose key moment is flagged**; box-only flags keep γ(context) (CCEG3 EG5 m1). γ̄ listed as stored state (72 numbers) |

Test T-G2 (kept).

### 5.3 G3: one keep rule with a cap, in every entrant (all delivered)

| Entrant | As written | Test |
|---|---|---|
| EG1 | keep checked first on the raw innovation; Y_raw written at the keep gain; below it, H_ℓ on Y_clip | T42 |
| EG2 | flagged closings written unclipped at ς = n; the rest at the drawn level | C-tests (§2.7 of EG2) |
| EG3 | unclipped target at the keep gain whatever ℓ is | T24 |
| EG4 | gain 1 − (1 − κ)^n on touched entries, unclipped target | V-tests |
| EG5 | reserved columns, raw box, γ = 1 and zero-noise gain; the rest clipped at ±2ℓ | T-K |

### 5.4 G4: one keep code, one meaning of "level" (all delivered; trackers now specified)

| Entrant | Level (as written) | Budget code → (as written) | `keep.decay` | Hold |
|---|---|---|---|---|
| EG1 | running {99th, 99.9th, 99.99th} percentile of the chosen statistic per row group | (n, n_k, N_keep) = (10, 1, 16), (30, 4, 64), (100, 16, 256) | own bit | own bit |
| EG2 | the same | n ∈ {10, 30, 100}; n_k ∈ {1, 4, 16} | own bit | tied to `exempt` (H3) |
| EG3 | the same, per row group, high = rarer (EF6's inversion withdrawn) | (n, n_k) = (10, 1), (30, 4), (100, 16) | own bit | tied to `exempt` |
| EG4 | the same | n ∈ {10, 30, 100} | own bit | tied to `exempt` |
| EG5 | the same, per stream | R ∈ {2, 4, 8} reserved columns | own bit (ϱ = 0 or 1 on reserved columns; no longer set by level) | n/a |

Levels come from §4's tracker in every entrant.

### 5.5 G5: the size-and-persistence column (re-tabulated from the files' own tables)

"Off" removes every bound on how far one moment moves her at the write. What it then leaves to the operation:

| Entrant | off | learned | dilute at ℓ | keep | Rates at off (H1) |
|---|---|---|---|---|---|
| EG1-S | a larger innovation crosses τ; its excess lasts in the plastic part: larger lasts longer | = off | the cap limits the excess | gain 1 − (1 − β)^n with the raw target; with hold, never overwritten | read the present innovation; logged |
| EG1-C | one confirmation whatever its size (Λ never reads a target) | Student-t: a larger moment counts less, revised sooner; surprise feeds move forgetting | capped; certainty weight ≤ 1 beyond ℓ | n confirmations; decays at the slot's rate, never below r_min | as S |
| EG1 store | records live by age and a size-free standing | standing reads birth surprise | as off | N_keep records survive eviction | — |
| EG2 | **a large misfit opens or joins its own cause, at one confirmation; at a fresh column one moment's gain is π/(Λ₀ + π), so a large moment persists more as its own cause** (CCEG1 EG2-m3; printed [owed]) | as off, extreme closings count less | a moment past ℓ counts ≤ ℓ; may open a weak cause | counts n in evidence and context count; under erase it dominates its context's cause | see bin-0 innovation of t − 1 |
| EG3-C | one confirmation at the write; **the bootstrap key k_t reads the present innovation, so a large moment can change which future it bootstraps from, and so how long its effect persists** (CCEG3 EG3-S1) [P-EH4 diagnostic]; the effect travels backward through later bootstraps | Student-t on calibrated surprise | capped | n repeats, travelling backward | decided at t − 1 |
| EG3-V | neutral for M's lifetime; widens V by ≈ δ², so later moments there are less singular | as above | capped | n-fold gain; V once or n-fold (sub-row 2) | as above |
| EG3-A / EG4 | changes the association's changeability by μκ²[(Z)² − c(off)] in the **learned direction** (signed μ) | as off, with ς | (ςZ)² ≤ ℓ² limits the move: content can last differently at a dilute level than at off | gain of n repeats; changeability lowered by log n or unchanged (sub-row 2) | from the present context |
| EG5 C, K | neutral: the precision increment ignores the size; fresh address nearly replaces; familiar address absorbs (K: down to ≈ μβ/n* on slow heads [P-EH5 corrected]) | the gate may discount on flagged entries | content capped at 2ℓ; persistence as at off | exact in the reserved block; lasts by `keep.decay` | an extreme frame can raise the window's forget rate |
| cause × td | [P-EH3] | | | | |
| Baselines | no separate write | = off | data clip only | none | — |

**Added beside every level:** live over months, the keep and hold levels are the life's own percentiles (§4.1, no forgetting), so the share of moments kept per lived hour stays at the level's tail share whatever happens in her life.

### 5.6 The centre column for squared statistics (CCEG1 EG6-m1, EG4-S1)

A statistic squared inside a line (a bracket [(ςZ)² − 1]) is centred at calibration only at "off". At other levels ς ≠ 1 and the bracket's mean is not 0, which biases every association's changeability by level. **The repair: replace −1 by −c(level), with c(level) = E_{Z~N(0,1)}[(ς(Z)Z)²]** (Huber's Proposal-2 consistency constant).

| Level | c(level) for the squared form | For log1p (labelled arm only) |
|---|---|---|
| off | **1** | c₁ = 0.5335 |
| dilute 8 | 1.0000 | 0.5335 |
| dilute 4 | 0.9999 | 0.5334 |
| dilute 2 | **0.9205** | 0.5211 |
| learned | 32-point Gauss–Hermite of E[(ς_ν(Z)Z)²], differentiable in the learned ν (0.623 at ν = 1; 0.668 at 4; 0.750 at 8; 0.895 at 30) | likewise (0.459–0.515) |

Closed form at dilute ℓ: E[min(Z², ℓ²)] = P(|Z| < ℓ) − 2ℓφ(ℓ) + ℓ²P(|Z| > ℓ). Values from CCEG1's table.

**The column per entrant ("centre of the squared statistic"):**

| Entrant | Squared statistic in a line | Form at off | Centre | Pending |
|---|---|---|---|---|
| EG1 vol interface (2·v) | [(ςZ)² − 1] with EF5's φ_h m K eligibility | squared | −1 at every level, **biased** away from off | [P-EH1] EG4's lines behind the interface |
| EG3-A (2A) | [(ςZ)² − 1] | squared | −1, biased | [P-EH4] c(level) |
| EG4 (2) | [(ςZ)² − 1]; arm `vol_pe = log1p` centred at 0.5335, and rule 5 lets log1p replace sq if sq fails alive at off | squared, **or log1p by rule 5** | −1 / −0.5335 at every level, biased | [P-EH5] c(level) and c₁(level); **log1p never at off**: at off the squared form; log1p only at learned or dilute levels, or as a labelled arm; rule 5's off-level trigger struck (CCEG3 EG4-S1) |
| EG3-V (2V) | δ² written as a variance target (not a centred bracket) | — | not a bracket: V estimates the variance of what the level writes, and z is normalised by it, so the pair is self-consistent; stated, no centre | — |
| EG1-C, EG2, EG3-C | ε̃² inside a Student-t weight (a weight, not a bracket) | — | no bracket | — |
| EG5 | none | — | — | — |

**Rule.** "Off" uses the bound-free squared form in every entrant. A robust form (log1p, Cauchy) is a bound on one moment and belongs only to a dilute level or a labelled arm (CCEG3). **Compliance test T-C:** on a stream of calibrated Z ~ N(0, 1) per association at the true process noise, the bracket's mean is 0 within Monte-Carlo tolerance at every level (EG4's V3′ [P-EH5]). An entrant failing it at a level reports that level "not centred".

### 5.7 One hold layout (CCEG3 H3, EG1 m1/m3)

| Item | v7 |
|---|---|
| **Hold is its own bit** | in u (§3.3), drawn ½ when keep is set, in every entrant that implements it. **Never coupled to `keep.decay`.** |
| Where supported | EG1 S and C (delta and slot) as written. **Elsewhere the row is "not implemented"** and the bit maps to 0 (EG1 T45), until the file implements ℍ with its own bit and passes T-H. As written, EG2, EG3 and EG4 implement hold **only under `keep.decay = exempt`**, which v7 does not accept as hold [P-EH5 for EG4: "hold its own bit"; EG2, EG3: owed]. EG5: n/a (reserved columns). |
| Criterion | **always the accumulated deviation \|M_{t−1} − W₀\| ≥ κ_h**, top n_k per row, at the same level code's percentile of the same quantity (EG1), whatever the criterion bit says; arm `hold_stat = certainty` (Λ − Λ₀) in C [P-EH1] |
| Tracker population | touched, **unheld**, pre-write entries (§4.2) |
| Label | **"broader than singular: a fixed tail share"**: content that drifted far without a singular moment can be held; a singular moment's entries are held only if its kept write pushes them past κ_h. Holding by provenance would need a stored mask (a fourth assignment), not proposed |
| Held entries | take no writes (masked address Ǎ); decay under `keep.decay`: **exempt** factor 1, **ages** their learned rate; floor under `keep_vs_floor`: **exempt** untouched, **reaches** decay at least at r_min; drain under `keep_vs_drain` |
| What "permanent" means (CCEG3 EG1 m3) | held entries are permanent **up to displacement** (a larger deviation in the row takes the place under the top-n_k cap) only under `keep.decay = exempt` with `keep_vs_floor = exempt` or no floor; under `reaches` they last at most ≈ 1/r_min; under `ages` they fade at their learned rate |
| `keep.decay` where nothing is held or kept separately | EG1-C/S keep factor without hold; EG3 without hold: **inert**, drawn anyway on the shared seed, reported "inert in this entrant", never compared |
| Tests | **T-H1** hold bit independent of `keep.decay` (all four combinations defined); **T-H2** held entries take no writes; **T-H3** `keep_vs_floor` both values (EG1 T47); **T-H4** the tracker excludes held entries (TR7) |
| Logs | held share; share held without a keep trigger; κ_h per row group and level |

### 5.8 The permanence floor: one row, levels spanning the gap law, none chosen (CCEG3 H2, EG6-S1)

**The row `permanence_floor`** ("how permanent anything can become") replaces `certainty_bounds`, `volatility_bounds`, `retention_bounds` and `gamma_rate_bounds`. **v6's levels {none, 1 h, 10 min} are withdrawn:** every non-none level then erased essentially everything lived across an overnight gap, so the scored cost of a floor would have been the cost of erasing, which leans toward "none".

**Levels (v7), drawn at equal shares (0.25 each) for streams born after the curriculum, in u; none a default:**

| Level | r_min | Retention bound across one 1-day gap, e^{−r_min·1 day} | Mean retention bound over one gap under the gap law (zero gaps included) | Over a whole training life (≈ 50 h of gaps at 22 interactions; ≈ 93 h at 40) |
|---|---|---|---|---|
| **none** | 0 | 1 | 1 | 1 |
| **1 per week** | 1/604,800 s⁻¹ | 0.87 | 0.99 | 0.74 (0.57) |
| **1 per day** | 1/86,400 s⁻¹ | 0.37 | 0.92 | 0.13 (0.02) |
| **1 per hour** | 1/3,600 s⁻¹ | 4·10⁻¹¹ | 0.63 | ≈ 0 |
| *(v6's 1 per 10 min, withdrawn)* | 1/600 s⁻¹ | ≈ 0 | 0.45 | ≈ 0 |

- **Arithmetic, not evidence.** Column 4 is E[e^{−r_minΔt}] with Δt = 0 at p = 0.1, else log-uniform on [10 s, 1 day]: 0.1 + 0.9·[E₁(10 r) − E₁(86,400 r)]/ln 8,640. Column 5 uses the mean gap of the law (≈ 2.4 h including zero gaps) times the number of gaps. In-session time (≈ 35 min per life) is small beside it.
- **These are bounds,** the most any content can retain at that level: the floor bites only where the learned rate is slower than r_min.
- **"1 per week" is the closest to "none" on a single gap but binds over a whole life; it is labelled so,** not as "≈ none".
- **Why log-spaced:** the gap law is log-uniform over four decades of seconds, so levels a constant factor apart each bind on a different share of gaps. The levels are the operator's; the harness only spans them.
- **u:** floor-on bit + log-rate code ln(r_min/r_week)/ln(r_hour/r_week) ∈ {0, 0.380, 1}. A live value between 1 per week and 1 per hour is inside the trained span of the code (an interpolation, named, not chosen).
- **Slice value:** none (a floor restricts what is kept; v6, kept).

**The map per entrant.**

| Entrant | Name as written | What r_min bounds | Levels as written | `keep_vs_floor` as written | Pending |
|---|---|---|---|---|---|
| EG1-S | permanence floor | r_γ ≥ r_min (the plastic part's decay) | {0, 1/h, 1/10 min} | exempt / reaches, both coded (T47) | [P-EH1] v7 levels via `OperatorRows` |
| EG1-C, C/slot | the same | r ≥ r_min toward Λ₀, W₀; ceiling Λ ≤ Λ₀ + (2π_max + 2/ω_min)/(1 − e^{−r_minΔt}) | the same | the same | the same |
| EG1 store | — | n/a (bounded by `ring_seconds`, N_keep) | — | — | — |
| EG2 | permanence floor | forgetting of every association, count and prototype-relative mean | {0, 1/h, 1/10 min} | both | [P-EH2] |
| EG3-C/V | `permanence_floor` | retention r ≥ r_min on M and Λ or V | {none, 1/h, 1/10 min} | both (T24) | [P-EH4] |
| EG3-A, EG4 | permanence floor (EF5's `volatility_bounds`) | **A ≥ log(2S₀ r_min)**: OU lifetime 2S₀e^{−A} ≤ 1/r_min; A_max none in training, live only | A_min ∈ {none, 1 h, 10 min} | `floor_first` / `keep_first` | [P-EH5] names: reaches / exempt; v7 levels |
| EG5 | permanence floor | r_floor on the clock rate of ordinary columns (values toward V₀, precision toward n₀) | "the harness's" | both; not in c | [P-EH5] slot in u |
| cause × td | — | forgetting of η | — | — | [P-EH3] |
| EE3 | floors ε, ε_W | as v6 | {0, 1/day, 1/h} | — | second wave |
| Baselines | — | n/a | — | — | — |

**`keep_vs_floor`** ∈ {**exempt**: kept or held content is not reached by the floor; **reaches**: it decays at least at the floor's rate}. No default. Drawn ½ / ½ on streams where both keep (or hold) and a floor > 0 are set.

### 5.9 The prior pull on means, beside the floor (CCEG3 EG6-m2; record CCO3, CCS3, CCT3, CCV3)

**The switch as recorded:** the prior pull on means, on / off. **No operator row is wired; no level is drawn.** Facts placed in the row:
- **Every entrant builds the pull in.** Every lived mean relaxes toward its population value at a learned rate: M → W₀ (EG1, EG3, EG4), (Λ, H) → (Λ₀, H₀) (EG2), V → V₀ and n → n₀ (EG5); the second states likewise (Λ₀, V₀, A₀). "Off" is therefore **not represented in any trained entrant**; it would be a live rate ≡ 0 on the means, outside the training distribution.
- **The pull and the floor act on the same rate, from opposite ends.** Pull off ⇒ the rate on means is 0, so permanence is forced on means; floor > 0 ⇒ the rate is ≥ r_min, so permanence is forbidden. They are not the same switch. If both "pull off" and a floor > 0 were ever set, they would demand opposite things of the rate on means; the record has no order between them, and none is proposed here.
- **The floor reaches the second states too** (certainty, spread, changeability, precision), while the recorded pull concerns means.
- Recorded consequences (context only): the pull is the only route to a global stability certificate (CS4) and would erase settled conventions (CCS3); without it conventions lock in early (CT5); in EG5, removing it loses the non-expansion bound (EG5 §7.9).

---

## 6. The configuration table, re-tabulated

### 6.1 The singular evening, dilute side: `innovation_bound`

**Levels, one draw per stream, 0.2 each:** off; learned; dilute at 8, 4, 2. `discount` at ℓ: code path only, labelled, not drawn. Data side: no clip at off and learned; ±2ℓ on inputs, write targets and loss targets at dilute levels. Write side: H_ℓ(z) = z·min(1, ℓ/|z|) in rsqrt form. "Off" replaces every learned weight (G1, G2).

| Entrant | Reference of z (as written) | Where ς enters | Centre (§5.6) | Pending |
|---|---|---|---|---|
| EG1-S | δ against her own recall, standardised | gain β, before seat normalisation | — | — |
| EG1-C | ε̃, predictive normalised surprise | evidence π = m φ ς/ω; ω_min = ℓ⁻² | — | — |
| EG1 store | ε̃ per writer, late and replayed | evidence; ς_R on replays | — | — |
| EG2 | ε̃ against her responsibility-weighted forecast | evidence on bin rows and the context count | — | [P-EH2] likelihood tempered by w_i (filing and write on one observation model) |
| EG3-C | ε̃² = δ²/(Σ̄(k_{t−1} − γk_t)² + (1 − γ²)ω) (the TD error's own scale) | evidence through `td_evidence` (§7) | — | [P-EH4] **z_f, the fresh part** (f − M̄_h k_t)²/ŝ²_h on its per-frame scale; ς still multiplies the whole write |
| EG3-V | z² = δ²/((1 − γ²)V̄k_{t−1} + ω_min) | gain a, and through a the V write | — | [P-EH4] z_f |
| EG3-A | Z with π = m/((1 − γ²)ω) | gain κ, and squared in (2A) | c(level) | [P-EH4] |
| EG4 | Z per association against the spread its changeability and interval predict | gain κ in (1); squared in (2) | c(level) | [P-EH5] |
| EG5 | population-standardised content (no residual) | **no ς**: the data clip and the gate override γ̄ | — | [P-EH5] γ̄ on key-flagged only |
| cause × td | [P-EH3] the calibrated TD surprise of EH4 | evidence | — | — |
| Baselines | — | none | — | write-side cap not representable |

Scored on unclipped targets, every level side by side. Logged: clipped share per channel per level; learned weights on QC-clean residuals above 4 SD against all residuals; content-selecting gates on flagged entries at learned.

### 6.2 The keep side: `keep_singular`, its criterion, its decay

**One keep code per stream** (born after the curriculum): unset at p = 0.5; else level × budget uniform; criterion bit ½ / ½; `keep.decay` ½ / ½; hold ½ (where implemented); sub-rows ½ / ½ (sub-row 1 at ⅓ each where it has three values). **Common criterion** (harness-owned, every entrant): z̄² from the shared decoder, no gradient, as a per-stream percentile (§4). **Own:** each file's statistic. Neither is a default.

| Entrant | Own criterion (as written) | What is kept | Budget | Sub-rows | Accumulated content keepable? | Pending |
|---|---|---|---|---|---|---|
| EG1 keep factor | own-surprise \|z_raw\| per writer, raw innovation | C: n confirmations; S: gain 1 − (1 − β)^n, raw target | n ∈ {10, 30, 100} | — | via hold only | — |
| EG1 hold | accumulated deviation (§5.7) | held entries | n_k ∈ {1, 4, 16} | — | **yes** | [P-EH1] unheld tracker; certainty arm |
| EG1 store | birth surprise or EE2's standing | records exempt from eviction | N_keep ∈ {16, 64, 256} | — | no | — |
| EG2 | **b̃**, the birth mass the trained head and this bin's outcome would give; **the same function at every `cause_birth` level** (C23) | counts n in evidence and (bin 0) context count | n ∈ {10, 30, 100} | — | via hold under exempt (H3) | CCEG3 EG2 m3: "under erase, b̃ reads a different object (one cause absorbs)" stated in the row [owed] |
| EG3 | \|z\|: whole TD error or present part (sub-row 1) | n-fold entry gain; C: ς = n | (n, n_k) as EG1 | sub-row 1: whole / present [P-EH4 fresh]; sub-row 2 (V): once / n-fold; (A): lower / unchanged | via hold (H3) | label: "whole" makes singularity partly a change of context |
| EG4 | \|Z\| against the association's predicted spread | gain of n repeats | n ∈ {10, 30, 100} | sub-row 2: lower / unchanged (dA = 0 on the kept entry) | via hold (H3) | §8 wording "enter EF1's held set" → hold's own bit [owed: CCEG3 EG4 m2] |
| EG5 | largest \|standardised value\| of a QC-passed channel in the key moment or box | reserved columns, raw box, γ = 1, zero-noise gain | R ∈ {2, 4, 8} | — | no | — |
| cause × td | [P-EH3] | | | | | |

**Not decided:** keep or dilute; level; budget; criterion; ages or exempt; hold; every sub-row.

### 6.3 `keep_vs_drain` (kept): {exempt, reaches}, live only, no default
EG1 held entries and store records tagged with him; EG2 kept causes in his pool or kept counts on his rows; EG3 kept entries on his rows (M and the second state); EG4 kept entries and, with `drain_changeability = yes`, their lowered A; EG5 the reserved columns of M^•.

### 6.4 Erasing or overlaying, and `cause_birth`

| Entrant | Erase side (as written) | Overlay side (as written) | Lever |
|---|---|---|---|
| EG1-S, C | in-place revision; certainty slows it in C | held entries (hold) | hold, store, keep; no switch invented |
| EG1 store | the map revises in place | store records, exact copies, restorable | "keep an archive when absorbing" (revision size ‖ΔM‖ as a criterion value; named, live only) |
| **EG2** | `cause_birth = erase`: α_floor = 10⁻⁶ and filing by context alone (O on context rows at bin 0); a contradiction revises its context's cause in place; **exact** (C17) | overlay at A (A = K lived seconds): a contradiction files apart; old cause kept | **`cause_birth`** |
| EG3 | in place; bootstrapping widens what a revision reaches | **not representable** (labelled) | — |
| EG4 | in place, at a gain set by changeability | held entries only | — |
| EG5 | in-place revision at the precision-weighted gain | 30-s window copies; reserved keep block | the keep threshold |
| cause × td | [P-EH3] the native lever of EG2, on TD targets | | `cause_birth` |

**`cause_birth`, all levels, none default.**

| Level | As written (EG2 §8.4) | Pending [P-EH2] (CCEG3 EG2-S1) |
|---|---|---|
| **learned** | α from the new-cause head; "the data's answer on Seamless, a lived default, not neutral" | unchanged; a level |
| **erase** | α_floor and filing by context alone; reachable, exact (T-CB, C17) | **labelled a construction** (exact by construction, not a value on a scale) |
| **overlay** | **overlay at A**, α fixed at A = K lived seconds: a soft level whose meaning drifts with the count mass (with r_min = 0 the CRP prior hardens over months, so overlay slides toward erase live) | **overlay scale-free: α = A_rel·(N_t + 1)**, so the chance of a new cause at equal fit stays constant over life; **labelled a level**; births per lived minute reported at each level over the long run |
| Training | drawn ⅓ each for the stream's lifetime, in u; every rule scored at each level | the same; the α head's gradient norm logged per level; if births at recurrences are near zero on learned streams at the gate, one gate run at a learned share of ½ (≈ 0.2 GPU-h) separates a dead head from a starved one (CCEG2 EG2-minor 4) |

**Rule (EH brief, binding on every slot):** overlay levels are scale-free. A fixed-α overlay level is reported "drifts toward erase" and is not compared across lived lengths.

**T-CB** (kept): under erase, the write responsibility is invariant to y and births are limited by α_floor. **`cause_birth`'s training cell is filled:** EG2 delivers the erase side (v6's "pending EG2's erase side" closed, CCEG3).

### 6.5 K4: readings, word clause, (iii)'s two forms, builds

**Readings** (v6 §5.6.1, kept): D172; (i) target only; (ii-a) any write, a birth counts; (ii-b) any write, a birth does not; **(iii)-kept** (labelled narrower than (iii) in its target half); **(iii)-excluded** (labelled faithful on recorded data, at a large cost: her recorded channels leave the write half as well as her targets); **(iii) "targets-only"** (her targets excluded, her channels kept in x_w): **labelled narrower than (iii)-excluded, not drawn**, named so that the cost of her context (his rows lose conditioning on her) is visible when forms are compared (CCEG3 EG6-m1). (P): not offered.

**Word clause:** both recorded readings (w-L, w-V) are met at `k4_write[words] = 1` in every entrant, since none credits an act (all five files state it). Factor 0 is the broader third reading, labelled broader.

**Phase:** the last 20 %; strict readings only for streams born in it; D172 0.25, (i) 0.25, (ii) 0.25 (split ½/½ into (ii-a)/(ii-b) where births exist), (iii) 0.25 split ½/½ into kept/excluded; broader modifier p = 0.2; c_w by per-stream `where` everywhere without a shadow state; EG5's write stream per stream lifetime.

| Entrant | (i) | (ii) | (iii) forms | Cost over D172 on phase steps | Pending |
|---|---|---|---|---|---|
| EG1 | per-moment weights from c_w at birth; keys and rates from c | + write-key logits ℓ_w; no births in the map | c_w on every write quantity; her rows at factor 0 and her channels out of x_w under excluded | ≈ +10 % (per-stream c_w) | [P-EH1] under a strict reading **c_w (not c) is the stored birth context** (H1) |
| EG1 store | + replay weights, eviction, standing from c_w | (ii-a) his rows masked at the read; (ii-b) births as D172 | on map, replay and store | A0 at B = 48; **A0's strict-reading costs compared within A0 only** (all streams reset at the boundary; CCEG2 EG1-minor 6) | — |
| EG2 | codes and ā from c (indices); a_ω from c_w; his covered rows out of O; "(i), codes masked" labelled broader | code from c_w; (ii-a) = (ii-b) | c_w everywhere; excluded: her rows' evidence 0 | ≈ ×1.1 (**no shadow**; v6's ×1.18 sub-batch withdrawn) | H4 per-stream `where` [owed] |
| EG3 | m = 0 on his rows; weights from c_{w,t−1}; keys and retention from c; "(i), rates masked" (retention) labelled | both keys (ê_{t−1}, k_t) from c_w | as EG1 | +10–15 % | [P-EH4] (0.4, 0.2, 0.4) |
| EG4 | ω, μ, u from c_w at the moment; keys, τ, rates from c | + write keys ℓ_w; τ from write keys | c_w, τ included | ≈ +10 % | [owed: CCEG3 EG4 m4] label "(i), τ from c"; H4 [owed] |
| EG5 | write-stream weights and targets; keys, addresses, clock from the read stream; "(i), rates also filtered" labelled broader | every input to lines (2)–(3) | write stream whole; excluded: her write targets removed | ×1.5–1.9 on phase-born streams (write pass) | — |
| GRU, Mamba-2, TXL, WST | not representable (only "his stream removed") | — | — | — | — |

**Row-compliance tests:** v6 §5.6.3, kept, with T-(iii)-targets-only reported only if an operator asks for the narrower form.

**The bias run** (kept, never cut): EG1-C with the phase's draw at every birth from step 0; every strict-reading cost carries its sentence.

**Fairness:** a strict reading is compared only between entrants that pass its compliance test, paired by stream, never to rank across families.

### 6.6 ϑ_N: `need_acts_stored`
Levels: her realised act; her need-free act; a mix. **No effect in any entrant** (no generator of her own acts; on Seamless realised = need-free). All five files state it. Adjacent: `self_write` (drawn), `need_query` (G_need zero and frozen).

### 6.7 `own.time`

| Coordinate | Levels | Training |
|---|---|---|
| `absence_clock` | raw; warped (α·Δt, α the operator's); stopped | raw under the gap law; zero gaps train "stopped"; not an input |
| `absence_clock.sensed` | raw elapsed time, or the clock's Δt | coincide in training |
| **`gap_replay` budget** (EG1 store) | **{0, ¼, ½, 1}**, 0 ≡ off (the separate bit dropped) | equal shares on store-on streams |

What the clock reaches (as written): EG1 decays (and replay on the gap as one step, capped by the budget); EG2 forgetting of η (after a long absence counts are lighter, so new causes open more easily); EG3 retention only, no TD write on or after a gap step; EG4 the OU step, Ā **and the gap's length in τ**, so how strongly associations reopen; EG5 window, values **and precision** (plasticity reopens).

### 6.8 `mourn.drains`: `partner_drain`, its object and scope; not drawn

`partner_drain`: an extra decay e^{−dΔt_gap} on gap steps of its object; **d ∈ {none, a configured rate, full}**; `partner_maps` ∈ {one; per partner}; scopes and sub-rows, no default. **Not drawn in any main run** (drawing it while the same partner always returns teaches the weights to undo it); live, the drained state is the population state every stream starts in.

| Entrant | His alone (per partner) | Mixed (one map; labelled) | Sub-rows |
|---|---|---|---|
| EG1 | his whole lived part; `maps = two`: his seat's map; store records tagged with him | other-person rows, which also hold what his seat wrote about her | `keep_vs_drain` |
| EG2 | his pool (Λ, H) | `partner_drain_scope` ∈ {other-person rows; + context rows (his causes reopen as new)} | — |
| EG3 | (M, Z) per partner | other-person rows; bootstrapping is row-local | C: whether Λ is drained ("yes" the record's neutral scope); A: `drain_changeability` |
| EG4 | (M, A) | M − W₀ on other-person rows | **`drain_changeability`** {yes (the record's neutral scope under per-partner maps; under one map a mixed object, labelled), no (narrower)} |
| EG5 | M^• at layer 0 and his window entries | scopes: his store at every layer; + M^∘ − M^∘₀ | **`drain_precision`** {yes (neutral scope), no} |
| Baselines | none | — | — |

**`drain_trained`** (EG5's gate arm): **labelled "diagnostic, never adopted"** (CCEG3 EG5 m2, EG6 m3).

### 6.9 `seek.forecast`, L27 and the handles to Claude
- **No entrant scores, ranks or chooses an act.** No training row. `send_snippets`, K9, Q36 untouched. **No new fixed text for Claude.**
- **Every structural guard is labelled the same way** (EG1 T46, EG2 C24, EG3 T23a–d, EG4 V14, EG5 T-S1): **"encodes no act path; broader than off; not the record's direct-effect form."** The record's "off" is the separable or interventional direct effect (rounds CF–CH), narrower than "no path", and no entrant can compute it yet (CCEG3).
- **Handle rows:** "R1-effect in td (EG3; cause × td): w · M at her counterfactual key; sits at `seek.forecast` / L27; not proposed, not wired."
- **Note beside the switch, not a decision:** before "on" is ever wired, the record's "off" form must be computable in that entrant.

### 6.10 Other operator rows in the files

| Row | Entrant | Levels | Training |
|---|---|---|---|
| `ring_seconds` | EG1 store | {∞, 409.6, 64} | equal shares; a live value inside the range is the operator's, named |
| `store_persistence` ψ | EG1 store | **EE2's definition, as written in EG1:** the store is cleared at each interaction start after the first with probability ψ ∈ {0, 0.1, 0.25, 0.5, 1} (T43) | equal shares |
| `partner_maps` / `partner_memories` | all | one / per partner | identical on Seamless |
| `map_rebuild` / `memory_rebuild` | all | live only | n/a |
| `interval_span` | EG4 | 64 s (as written) / 409.6 s [P-EH5] | an architecture arm, not an operator row |

### 6.11 Every switch on the operator's open list: one row each, all levels, none default or chosen

Levels are as recorded in the open list and its context notes. "No place" means no entrant has a quantity the switch could act on; nothing leans on it. A new entrant that gives a switch a place fills its row through §14.

| Switch | Levels (as recorded) | Where it acts in the entrants | Training |
|---|---|---|---|
| **The singular evening: `innovation_bound`** | off; learned; dilute at 8, 4, 2; `discount` at ℓ (labelled, not drawn) | ς or the data clip in every entrant (§6.1); the centre c(level) where squared (§5.6) | drawn, 0.2 each |
| **`keep_singular`** (the singular evening's keep side) | unset; level {low, mid, high} × budget {small, mid, large}; criterion {common, own}; `keep.decay` {ages, exempt}; hold {off, on}; sub-row 1 {whole, present, (fresh, pending)}; sub-row 2 {once, n-fold} or {lower, unchanged} | §6.2, §5.7 | drawn |
| `keep_vs_drain` | exempt; reaches | §6.3 | live only |
| **Permanence floor** | **none; 1 per week; 1 per day; 1 per hour** | §5.8, every entrant with a rate | drawn, 0.25 each |
| `keep_vs_floor` | exempt; reaches | §5.8 | drawn where both set |
| **The prior pull on means** | on; off | **no operator row is wired**; built into every entrant; acts on the same rate as the floor from the other end (§5.9) | not drawn ("off" not represented) |
| **Erasing or overlaying** | erase; overlay; per entrant through hold, store, keep, `cause_birth`; "keep an archive when absorbing" (named) | §6.4 | — |
| **`cause_birth`** | learned; erase (a construction); overlay (as written at A; pending scale-free A_rel·(N + 1), a level) | EG2; cause × td [P-EH3] | drawn, ⅓ each |
| **K4 and its readings** | D172; (i); (ii-a); (ii-b); (iii)-kept (narrower); (iii)-excluded (faithful on data); (iii) targets-only (narrower than excluded; not drawn); broader: rates, recall, codes, retention masked; `k4_evidence`; `k4_words_input = off`; `k4_write[words] = 0`; `k4_pretraining_scope` {lived; lived and population}; `k4_scope` {face; face + head; face + head + voice}; `k4_write` per group {0, ½, 1} | §6.5 | K4 phase; bias run; pretraining scope by own runs |
| K4's word clause | w-L; w-V (both met at factor 1 here); factor 0 broader | §6.5 | — |
| **K4b** | as recorded (conditioning allowed; optimising and learning not); replaced by D172 | coincides with `k4_write` at 0 with his groups still conditioning c | as `k4_write` |
| **ϑ_N** | realised; need-free; mix | `lived`'s source; **no effect** in any entrant | not trainable |
| **`own.time`** | `absence_clock` raw / warped / stopped; `.sensed` raw / clock; `gap_replay` budget {0, ¼, ½, 1} | §6.7 | raw; budget drawn |
| **`mourn.drains`** | `partner_drain` none / configured rate / full; `partner_maps` one / per partner; `partner_drain_scope` per entrant; `drain_changeability` yes / no; `drain_precision` yes / no | §6.8 | not drawn |
| **`ache.ages`** | urgency grows with how long a deficit lasts / does not | **no place** (no need state acts) | — |
| **`seek.forecast`** | off (the separable or interventional direct effect); on (the total effect) | **no place**; every guard labelled broader than off (§6.9) | — |
| **L25, L27** | L25 as recorded / narrowed; L27 off / on | **no place**; handle row at L27 (§6.9) | — |
| **`hostile.binds`** | off / on; scope clauses: whether his comfort relieving strain he caused counts; whether need his harm caused counts; raw or regret form of the test | **no place** | — |
| **`bond.any`** | off / on | **no place** | — |
| **`detach`** | off / on; readings of what it reads (his answers; his live share; his affection toward her) | **no place** | — |
| **`letgo.operator`** (and `letgo.floor`) | off / on | **no place** | — |
| **`protest.valued`** | off / on | **no place** | — |
| **`attn.feeds`** | off / on | **no place** | — |
| **`omission.stings`** | off / on; stance rows: missing at random; not missing at random (exponential tilt); the compensator-in-the-write row; non-arrival entering written state / beliefs only / evidence only | **no row acts on it.** Placement: presence and `vad_live` are recorded channels written like any other; a masked channel writes nothing | — |
| **`disclose.valued`** | off / on | **no place** | — |
| **K9 / Q36** | as recorded (a separate appraisal channel would need a fixed prompt for a second Claude pass) | untouched; no handle wired | — |
| **`send_snippets`** | as recorded | untouched | — |
| **Habit exponents** (curiosity and need exponents; retention exponent ϑ_R) | each open, no value | **no place** (no act generator, no habit) | — |
| **Guests' templates** | as recorded (how a guest's face is read; whether a template is learned) | **no enrolment in any entrant**; placement: `partner_maps` and the partner tag | — |
| `depth.zero_sum`, `depth.falls` | off / on each | **no place** | — |
| `hurt.avoid`, `repay.binds`, `words.return`, `favour.charge` | off / on each | **no place** | — |
| G.reference, G.clock, visible flush, holding-primes (built in or learned) | as recorded | **no place** | — |
| How strict the not-harm test should be | strict / lenient | **no place** | — |
| AB4's return window for a late gift | a fixed window / a coin-estimated discount | **no place** | — |
| The 2 % lever bar in the first months | per year / from the second quarter on | **no place** | — |
| The closing certainty (round AI) | as recorded (0.99 in AI1; the operator's exchange rate) | **no place** | — |
| A partner who looks but has stopped tracking her may feed her; recalling him slows the bond's leak; reliable care earns him more of her; a cold man who understands her feeds the bond | yes / no each | **no place** | — |
| May need-driven acts be remembered as her acts | as recorded | ϑ_N's place; **no effect** | — |
| IS-9's "world" (a recorded reading, not a switch; axes 𝔡, 𝔳, 𝔟) | its cells as recorded | **no place** | — |
| LOW-PAST | its two wordings | **no place** | — |
| Whether a first experiment is allowed (round AL) | the operator's | the 2026-12-21 decision names the home desktop; this harness is what would run | — |

---

## 7. `td_evidence`, bound: one TD-certainty interface (CCEG1 EG6-m2, EG1-m2, EG3-m1; CCEG2 EG3-S1)

**The disagreement as written.** EG1's hosted td-C: π = m ς ⊘ (ω + γ²v), surprise ε̃² = δ²/(ǩᵀΛ̄⁻¹ǩ + ω + γ²v), **no evidence clock**, pinned by TT20. EG3-C: π = m φ^TD ς ⊘ ω with **φ^TD = 1 − γ**, ω on the return scale, surprise against **Σ̄(k_{t−1} − γk_t)² + (1 − γ²)ω** (the KTD innovation variance with a diagonal prior), pinned by T17 and T30. Without the clock, a slow row (1 − γ ≈ 2.4·10⁻⁴) gains certainty ≈ 4,000× too fast per lived second and its gain freezes within seconds; EG1's TT20 cannot see a rate error, and EG3's module would fail EG1's imported test, blocking phase 0.

**The binding (v7):**
- **One function, `harness/td.py: td_evidence(m, ς, ω, γ, k_prev, k_now, Σ̄)`**, returning (π, err_var), shared by every TD entrant (EG3-C, EG3-A's precision, cause × td):
  - π = m ⊙ φ^TD ⊙ ς ⊘ ω, with **φ^TD = 1 − γ** (`td_clock = fresh`);
  - err_var (C) = Σ_j Σ̄_j (k_{t−1,j} − γk_{t,j})² + (1 − γ²) ⊙ ω; (V) = (1 − γ²) ⊙ (V̄k_{t−1} + ω_min); (A) = (1 − γ²) ⊙ ω ⊘ (1 − κ(k));
  - [P-EH4] the fresh-part statistic z_f for ς: z_f² = (f − M̄_h k_t)²/ŝ²_h on the per-frame scale.
- **Arms, chosen under Rule A (§11.2), never by the operator:** `td_clock = step` (no clock; EG3's arm); `td_pi_noise = bootstrap` (EG1's γ²v in π's denominator, which CCEG1 finds consistent beside EG3's surprise denominator).
- **EG1's td-C where-list and TT20 give way** [P-EH1]. EG3's T17–T30 are renumbered into EG1's TT namespace (they collide with EG1's T17–T30) [P-EH1].
- **The ceiling (a bound, stated):** with r_min > 0, Λ ≤ Λ₀ + 2n(1 − γ_min)/(ω_min(1 − e^{−r_minΔt})) (two seats, keep at n). At r_min = 0 there is none: the floor's "none".
- **The label (kept):** TD certainty is a power-likelihood count of confirmations of an outlook per lived discount-length, not a posterior precision; the remaining overcount is the logged mean ε̃² − 1 per row group and level.

**Tests (phase 0):**
- **T-TD1, rate (CCEG1 EG1-m2):** one-hot constant key, i.i.d. features, `fresh`: Λ − Λ₀ grows by 1/ω per lived τ_h (fp64 tolerance at small Δt/τ_h). Run against `td_evidence` and against every entrant that imports it.
- **T-TD2, calibration:** err_var equals the brute-force Var(δ) under N(M̄, diag Σ̄) plus the aleatoric term (EG3 T17, C).
- **T-TD3, switching keys (CCEG1 EG3-S1)** [P-EH4]: a two-state Markov-switching key with i.i.d. features: mean z_f² = 1 per discount; the old statistic's mean ε̃² reported beside it.
- **T-TD4, nesting:** at `target = lived`, `rows = bins`, pooled keys, td-C equals EG1-C/slot bit for bit (EG1 TT19, EG3 T21).
- **T-TD5, vol × td:** EG3-A's lines through EG4's `vol_write` with the TD innovation and err_var(A); δ₂ = κ(Z² − c(level)) at the Riccati fixed point (EG3 T22 with the centre).

---

## 8. The cause × td entrant, through the template (CCEG1 join 5; CCEG3 join 2) [P-EH3]

The join was found by the EG critics and is written by EH3 in parallel. The harness fixes how it enters; every cell is pending EH3's file.

| Template row (§14) | What the harness expects, from the critics' description | Pending |
|---|---|---|
| Lines | (1) a_t = softmax(log(ñ + α_t/K) + ℓ(code_t, y_t)): **a function, not a state**: under `target = td` each moment has exactly one closing, its TD write at t + 1, so **one cause per moment holds by construction** and EG2's carry table (and its bf16 defect) vanishes; (2) EG2's conjugate write in natural parameters with the TD target y = (1 − γ)f + γM̄q_t and π from `td_evidence`; (3) EG2's mixture read through A(τ), B(τ) | [P-EH3] |
| Settings | `second = cause`, `target = td`, `rows = discounts`; enters EG1's supported table | [P-EH1, P-EH3] |
| `innovation_bound` | evidence ς on the calibrated TD surprise (EH4's z_f); a diluted moment may still open a cause | [P-EH3] |
| G1 | code, new-cause logit, ω and gains from c_{t−1} (EG3's discipline) | test: EG3 T18 imported |
| G5 | a large misfit opens its own cause; its effect travels backward through later bootstraps; the bootstrap key's route on the column | [P-EH3] |
| Keep | own statistic b̃ on the TD target; counts n | [P-EH3] |
| Permanence floor | forgetting of η ≥ r_min; `keep_vs_floor` on held entries only if hold is implemented (else "not implemented") | — |
| Erasing or overlaying | **`cause_birth`** with EH2's levels (erase a construction: filing by the previous moment's context alone; overlay scale-free; learned) | [P-EH2, P-EH3] |
| K4 | as EG2 with EG3's two keys: (i) codes and α from c, ω from c_w; (ii) both keys and the code from c_w; (iii) two forms | [P-EH3] |
| `mourn.drains` | as EG2 (pools) | — |
| `seek.forecast` | guard imported; handle row (§6.9) | — |
| Nesting baselines | **EG2** (`target = lived`) and **EG3-C with one cause per slot**; each decisive for one half of the claim | [P-EH3] |
| Band | through A(τ); **extrapolated in τ** unless trained with the fifth horizon (§2.3) | — |
| Budget | an arm of EG1's code base: gate ≈ 6 runs (0.8–1.6); full run and one nesting run not shared with a pick (2 × 2.4–4.2, EF4's per-epoch as a working figure until EH3 states its own); K4 phase (0.2–0.6); evaluation (0.3–0.5): **≈ 6–11, central ≈ 8.5**, no seeds, labelled provisional; **second wave**, not among the picks priced in §12 | [P-EH3] |
| Tests | the one-closing assertion (no carry table under `target = td`); EG2's C-tests that apply; EG3's T17–T30 that apply; T-TD1–T-TD3 | [P-EH3] |

---

## 9. Row-compliance and code tests (phase 0; nothing trains until all pass)

**A row whose test fails is reported "not implemented" for that entrant, never as a reading.**

| Group | Tests |
|---|---|
| **Harness (new in v7)** | **TR1–TR7** trackers (§4.3); **U1–U3** `OperatorRows` (§3.3); **T-C** centring at every level (§5.6); **T-H1–T-H4** hold layout (§5.7); **T-TD1–T-TD5** (§7); **T-CA** carry hooks: the reset re-pass equals a fresh stream from the gap on (EG3 T27 generalised); **T-W** per-stream `where`: a batch with mixed strict readings equals sub-batched runs bit for bit, and the compiled graph has no per-stream Python branch (EG1 T44, generalised; H4) |
| G-rules | G1 invariance (§5.1); T-G2; keep with a cap; `keep.decay = exempt`; `keep_vs_floor` both values; T-CB; T-SF (every guard) |
| K4 | v6 §5.6.3 per reading, both (iii) forms |
| **EG1** | **T1–T50** as written (T23 gradcheck; T26′ with **tolerance max(10⁻⁶, 4ε√(πΣ̄))**; T27 bit for bit; T24; T28′; T39 live store parity; T40–T50); **T26″: J = 10, fp32 inputs, πΣ̄ ∈ {10⁶, 10⁷, 10⁸}, increment against the exact posterior marginal to 10⁻⁶ relative, with B formed in fp64** [P-EH1]; **the H1 regrad test: recomputed key and weight logits equal the stored ones at unchanged parameters, and far-bin writes send gradient to the weight heads** [P-EH1]; `chol_active` gradcheck at π = 10⁻³⁰ [P-EH1]; TC1–TC9, TV1–TV9 (replaced by EG4's when hosted), TT1–TT21 (TT20 replaced by T-TD1/T-TD2) |
| **EG2** | C1–C25 with **C2 exact** (bypass at `lik = off`, or fp32 table) and **C8′** (a forced 200-nat gap at bin 0; forward and gradient finite over six bins) [P-EH2]; C21 live parity |
| **EG3** | T1–T30, renumbered into TT [P-EH1]; T17′ [P-EH4]; T29 compiled = eager |
| **EG4** | V1–V14; **V3′** (bracket mean 0 at every level) [P-EH5]; TV2 (δ₂ = κ(Z² − c) and w₂ = κ at the Riccati fixed point) |
| **EG5** | T-E, T-K (T-K5 on the installed kernel, q/k normalisation off, gates in fp32), T-G1, T-G2, T-L1, T-L2; the probe **capped at 10⁶ writes per head**, with convergence reported [owed: CCEG2 EG5-minor 2]; kdn_fwd's closed-form check [P-EH5] |
| Shared | leak test (including the common keep flag); "first step after reset finite"; "gap = one step"; throughput run per arm at B = 48 and 64, **timing the fp64 LU and the J_eff dispatch** (CCEG2 EG1-minor 1) |

---

## 10. The cross-family comparison slice (kept, with v7's rows)

Every evaluation stream is scored a second time with every row that restricts what an entrant may write, keep or read set to its unrestricted value: `k4_write` 1, `k4_words_input` on; D172 and no modifiers; `self_write` 1; keep unset (hold off, sub-rows 0); **permanence floor none**; `partner_drain` none; EG1 store ψ = 0, `ring_seconds` ∞, `gap_replay` budget 0; `innovation_bound` at the shared draw, every level side by side, unclipped targets; `cause_birth` at the shared draw, every level side by side (three columns, none a headline); `absence_clock` raw. ≈ 0.3–0.6 GPU-hours in all. The band is scored on the slice, reported only.

---

## 11. Decision rules (fixed before training)

### 11.1 Rules 1–10 (v6, kept, with these amendments)
1. **Gate:** stable, competitive, alive (each file's own statistics: EG2's births at recurrences and capacity; EG3's discount spread, key support and calibration; EG4's bracket centred per key-support bin (now with c(level)), μ alive; EG5's ‖V − V₀‖, ρ_amp, n rising, β_eff covered < fresh). Plus: **tracker population-share under 20 % of steps at the low level code**; LU failure share 0 or logged. The gate never ranks entrants.
2. **A candidate counts only if it beats its own nesting baseline** (§1.1) on L_pred at 2–30 s on k ≥ 2, by more than both twice the seed SD (the GRU's where single-seed) and the bootstrap 95 % half-width (1,000 person resamples). Otherwise it is scored as that baseline.
3. **Every level of every row, side by side, no level a reference.** A claim holds only where it holds. **A cell shows a sign flip only if it is significant in the sense of §11.2 step 4;** an opposite sign that is not significant is reported "not resolved at that level", not "level-dependent" (CCEG2 H6). The words "headline" and "robustness" are struck.
4. **Family rules, as each file pre-registered them**, with the level clause replaced by rule 3 and **every arm choice made by Rule A (§11.2)**: EG1 §5.4 (slot replaces delta; R-off; R = 2; the store A0 against A2, A1, A1′ at ψ = 1 and `ring_seconds = 64`); EG2 §5.4 (against EE1-C/slot; one cause per moment against `cause_per = bin`; births; outcome filing; keeps the old beside the new on the recurrence slice; **each at every `cause_birth` level**); EG3 §6.5 (EG3-C against N1-C; C against V; discounts, second state, bootstrapping, B(τ), `td_clock`, `nstep`; reach under rule 4); EG4 §5.4 (against VOL-off; μ against MOD-const; the gain claim; the OU tie; arms; **rule 5's off-level trigger for log1p struck** [P-EH5]); EG5 §3 (**replaced by Rule A**) and §10.
5. **Across families:** nothing averaged; margins over the GRU and the best general baseline on the slice, every ℓ level side by side; two candidates ranked only under rule 2's margin, paired by stream.
6. **Strict K4 readings:** only for compliant entrants, paired by stream, never to rank across families, each with the bias sentence; (iii)-kept always with "narrower than (iii)"; A0's within A0 only.
7. Extras off: a claim that holds only with an extra term is carried by the objective. EG3-C's band training is reported as such.
8. Keep side: reported at each keep code, criterion, decay, hold and sub-row value; never from the unset half alone.
9. Ablation predictions, written before training, are checked as written.
10. The band and the carry metric enter no rule except a file's own reach or secondary rule that names them.

### 11.2 Rule A: one rule for any arm choice by data (CCEG2 EG5-S1, H6; CCEG3 EG5-S1; CCEG1 EG5-S1)

**Applies to every architecture arm a file chooses by comparison:** EG5's `precision_write` {count, kdn, kdn_fwd}; EG3's C against V, `td_clock`, `var_read`, `nstep`, `td_pi_noise`; EG1's slot against delta, R-off, R = 2, `hold_stat`; EG4's μ against MOD-const, the OU tie, `vol_pe`, `vol_weight`, `mod_sign`, `obs_interval`; EG2's `score_lik`, `ctx_at`; and any arm a later file adds. It changes only the statistics of an engineering choice; **it decides no switch.**

1. **Eligibility:** as each file states (gate passed; alive; EG5's amplification number). If one arm fails, the other is chosen; if all fail, the file's fallback order.
2. **Cells, pre-registered before the full runs:** the list of cells over which the choice is evaluated (levels of `innovation_bound`, keep codes, criteria, decays, floor levels, `cause_birth` levels as the file names them), the **number of cells C**, and the **eval streams per cell** (known from the shared draw's equal shares).
3. **Minimum detectable difference per cell,** computed from the gate runs' paired per-stream variance before any full run: MDD_c = (q_{FW} + z_{0.8}) · s_c/√n_c, where q_{FW} is the family-wise critical value of step 4. **A cell whose MDD exceeds the global margin of step 5 is "underpowered":** it is scored and reported, but cannot produce a flip.
4. **A sign flip counts only if significant:** the cell's paired bootstrap interval (streams resampled, seeds pooled) excludes zero on the opposite side, **using simultaneous intervals over the C powered cells** (max-|t| bootstrap, family-wise 95 %). Per-cell 95 % intervals are not enough: with 40 cells and equal arms, the chance that at least one shows a "significant" opposite sign by noise alone would be 1 − 0.975⁴⁰ ≈ 64 %, which is CCEG2's defect again; the simultaneous interval keeps it at ≤ 5 %.
5. **Global margin:** an arm wins if its mean over the shared per-stream mixture is better by more than max(2 × the across-seed SD, the bootstrap 95 % half-width over interactions), with **3 seeds per arm**, **and no powered cell shows a significant flip**. With three or more arms, the best mean wins only if this holds against every other arm.
6. **Outcomes, fixed now:**
   - **winner:** step 5 holds;
   - **level-dependent:** at least one powered cell shows a significant flip: **both (all) arms are kept and reported per cell**; no tie-break hands one arm the cells where it lost (CCEG3);
   - **null at every powered cell** (no global margin and no significant effect in any powered cell): the file's **labelled engineering tie-break**. For EG5 [P-EH5]: `kdn_fwd` (self-consistent in the forward-KL sense) if it passes eligibility, otherwise arm K, **labelled "mean-field"** (CCEG1 EG5-S1).
7. **Secondary rule** (EG5 rule 3, EG4's calibration route): same steps, on its own metric, **borrowing the main runs' seed SD** (a single-seed long pair has none of its own).
8. **Label-permutation check** (zero extra training): the whole rule is re-run on 200 pre-registered permutations of arm labels within the gate runs; the share of permutations that return "level-dependent" or a "winner" is reported beside the real result as the rule's false-positive rate.
9. **Seeds the rule needs are booked and never cut** (§12.6): EG5's arms C and K (and `kdn_fwd` when booked); for any other arm choice, the file's main and alternative arm.

---

## 12. Budget and run order, re-priced from the files (one 24-GB GPU)

**No final set is chosen here.** The critics proposed: CCEG1 — EG1, EG2 inside EG1, EG5 (three arms) plus EG3-C as a shared arm; CCEG2 — EG1 with the store gated and the EG3-C pair hosted, EG2 inside EG1, EG5 arms K and C; CCEG3 — EG1, EG2 inside EG1, EG3-C. Every pick is priced alone (full and lean), and every combination is summed. The choice is the operator's.

### 12.1 Per-epoch figures and peaks (the files'; estimates, not measured)

| Entrant | B | h per epoch | Peak GB |
|---|---|---|---|
| GRU | 256 | 0.4–1.0 | < 4 |
| Mamba-2; GDN; TXL; WST | 256 / per session | 0.3–0.6; 0.3–0.6; 0.5–1.0; 1–2 | < 6–16 |
| EG1-S | 64 | 1.7–3.0 | ≈ 9 |
| EG1-C (+5 % additive increments) | 64 | 2.9–4.9 | 10–14.5 |
| EG1 C/slot | 64 | 2.0–3.5 | 9–12 |
| GDN-λ/γ; GDN-κ; EB1; ν = ∞ | 64 | 1.4–2.4; 2.5–4.2; 0.5–0.8; 2.9–4.9 | ≤ 14 |
| EG1 store A0, A4 | 64 (48 in phase and long run) | 4.6–8.3 | 16–18.5; 13–15.5 at B = 48 (≤ 17 strict) |
| EG1 store A1′ | 64 | 0.5–0.8 | — |
| H1 default (c_w stored, heads recomputed at closing) | — | ≈ +0 (one head pass per closing) | +≈ 0.25 GB |
| **EG2** | 64 | **2.6–4.6** (`split` 3.9–6.9) | 13.5–16; 15.5–18.5 at L = 1,200 (≈ 17–20.5 with the strict pass; checkpoint every 10) |
| **EG3-C; N1-C** (band, +3 %) | 64 | **2.0–3.5; 2.1–3.6** | 8.5–10 |
| EG3-V; N1-V | 64 | 1.9–3.3; 1.5–2.5 | 8–9 |
| EG4 (second wave) | 64 | 2.3–4.0 | 10 compiled, 15 eager; L = 1,200 ≈ 21 eager, ≈ 13–15 with checkpoint every 10 |
| **EG5** arms C, K, N-* | 128 | **1.0–2.2** (N-full 2–3) | 2–4 |

### 12.2 Blocks (GPU-hours; low–high, central = midpoint)

**H: harness items in every set** (always booked)

| Item | GPU-h |
|---|---|
| Phase 0: caches, every test of §9 (trackers, `OperatorRows`, centring, `td_evidence`, T26″, C2 exact, C8′, T17′), throughput incl. the fp64 LU at B = 48 and 64 | 2–3 |
| GRU gate (β) | 0.3–0.4 |
| General baseline gates | 0.3–0.6 |
| K4-phase gates | 0.6–1.5 |
| GRU full; Mamba-2, GDN, TXL, WST full | 0.4–1; 2.1–4.2 |
| **Bias run** (EG1-C, readings at every birth; never cut) | 3.2–6.4 |
| GRU seeds (2 more); GRU long run | 0.8–2; 0.4–1 |
| **H total** | **10.1–20.1, central ≈ 15** |

**E: evaluation** (every level of every row, the slice, the band, the carry metric's reset re-passes, the recurrence slice, Rule A with its permutation check): **6–9 with three picks; 7–10 with four.**

**P1: EG1, map family, store gated** (EG1 §5.2–5.3 as written)

| Item | GPU-h |
|---|---|
| Gate: 31 map runs (3.1–7.8); 9 store runs (2.7–4.5); hosted smokes (≈ 0.1) | 5.9–12.4 |
| Full, 1 seed: S, C, C/slot, the better GDN-λ/γ, GDN-κ, EB1, ν = ∞ | 13.9–23.9 |
| K4 phase inside the runs (+5–9 %) | 0.7–2.2 |
| Seeds (2 more): S, C, the better GDN | 12.0–20.6 |
| Long runs: S and EB1 at L = 1,200 | 2.2–3.8 |
| H1 default and recompute (contingency) | 0.3–0.6 |
| **P1** | **35.0–63.5, central ≈ 49** |
| P1 lean: the better-GDN seeds by trigger only (−2.8–4.8) | 32.2–58.7, central ≈ 45 |

**P2: EG2 inside EG1** (EG2 §5.3 as written; C/slot shared with P1)

| Item | GPU-h |
|---|---|
| Gate ≈ 15 runs (incl. `ctx_at = last`, prior-only, `split`) | 2.5–4.2 |
| Full, 1 seed: EG2; **`cause_per = bin`**; no births; prior-only | 10.4–18.4 |
| K4 phase (+5–9 %) | 0.6–1.7 |
| Seeds (2 more): EG2 (5.2–9.2); C/slot (4.0–7.0) | 9.2–16.2 |
| Paired long run at L = 1,200: EG2 with C/slot, checkpoint every 10 (4.6–8.1 + recompute 0.3–0.8) | 4.9–8.9 |
| EH2 items: log-posterior table (≈ +2 % on EG2's runs), the α-head gate run at a ½ learned share if needed | 0.4–0.6 |
| **P2** | **28.0–50.0, central ≈ 39** |
| P2 lean: prior-only at gate scale only (−2.6–4.6); C/slot one more seed instead of two (−2.0–3.5) | 23.4–41.9, central ≈ 33 |
| P2 short form (EG2's own: no seeds, claims labelled provisional) | 12–22, central ≈ 17 |

**P3: EG3-C pair, hosted in EG1** (EG3 §6.3 restricted to the main arm; CCEG2 H7)

| Item | GPU-h |
|---|---|
| Gate: EG3-C and N1-C at 2 lrs, band-off run, `td_clock = step`, `td_pi_noise`, T17′ check (≈ 7 runs at 0.11–0.19) | 0.7–1.2 |
| Full, 1 seed: EG3-C (band) 2.0–3.5; **N1-C (band; not shared with C/slot)** 2.1–3.6 | 4.1–7.1 |
| K4 phase | 0.2–0.6 |
| Seeds (2 more): EG3-C and N1-C | 8.2–14.2 |
| Paired long run (half epoch at L = 1,200): EG3-C and N1-C | 2.2–3.8 |
| **P3 full** | **15.4–26.9, central ≈ 21** |
| **P3 lean** (gate + one-seed pair + K4 phase; seed term from the GRU, claims labelled provisional) | **5.0–8.9, central ≈ 7** |

**P4: EG5** (EG5 §10 as written, evaluation moved to E; `kdn_fwd` pending [P-EH5])

| Item | GPU-h |
|---|---|
| Gate: 29 runs | 2.0–3.5 |
| Full, 1 seed: arms C, K, N-plain, N-window, N-lin, N-count-off (6 × 1.0–2.2); N-full (2–3) | 8–16 |
| Seeds (2 more): arms C, K, N-plain | 6–13 |
| Long pair L = 1,200: C, K, N-plain | 2.2–4.5 |
| Extras off; L = 1 matched | 1.0–2.2; 0.8–1.7 |
| K4 phase (write pass ×1.5–1.9 on phase-born streams) | 1.5–3 |
| **EG5 as written (without evaluation)** | **22–43.5** |
| `kdn_fwd` [P-EH5]: gate 2 lrs (0.14–0.24); full (1.0–2.2); seeds (2.0–4.4); long run (0.7–1.5) | 3.8–8.3 |
| **P4 with `kdn_fwd`** | **25.8–51.8, central ≈ 39** |
| P4 lean: EG5's lean (gate; C, K, N-plain, N-window, N-lin at 1 seed; 2 more seeds for C and K; K4 phase) + `kdn_fwd` full and seeds | 15–31, central ≈ 23 |

**S: the store tier (conditional on its gate for every set):** A0, A4, A1′ full with the phase at B = 48, one more A0 seed, the A0 long run at (48, 1,208), +2–4 fp64 contingency: **+22–40, central ≈ 31**, the first slot of the second wave if A0 beats A2 at the gate by more than the GRU's seed spread.

### 12.3 The sets, priced (none chosen)

| Set | Blocks | GPU-h (low–high) | Central | Days at the centre |
|---|---|---|---|---|
| **A** EG1 + EG2 + EG3-C (full) | H + E₃ + P1 + P2 + P3 | 94.5–169.5 | **≈ 132** | ≈ 5.5 |
| A-lean | H + E₃ + P1lean + P2lean + P3lean | 76.7–138.6 | ≈ 108 | ≈ 4.5 |
| **B** EG1 + EG2 + EG5 | H + E₃ + P1 + P2 + P4 | 104.9–194.4 | **≈ 150** | ≈ 6.2 |
| B-lean | H + E₃ + P1lean + P2lean + P4lean | 86.7–160.7 | ≈ 124 | ≈ 5.2 |
| **C** EG1 + EG2 + EG5 + EG3-C lean | H + E₄ + P1 + P2 + P4 + P3lean | 110.9–204.3 | **≈ 158** | ≈ 6.6 |
| C-lean | H + E₄ + P1lean + P2lean + P4lean + P3lean | 92.7–170.6 | ≈ 132 | ≈ 5.5 |
| **D** all four, EG3-C full | H + E₄ + P1 + P2 + P4 + P3 | 121.3–222.3 | **≈ 172** | ≈ 7.2 |
| Any set + the store tier | + S | +22–40 | +≈ 31 | +≈ 1.3 |

### 12.4 Reconciliation with the record

| Source | Central | v7's matching set | Difference and why |
|---|---|---|---|
| EG6 (v6) | ≈ 115 / 117 | — (EF picks) | v6 priced the EF files; CCEG2 S2 found it 20–30 low against the EG files |
| CCEG2 §5 | ≈ 135 (lean ≈ 118) | C: ≈ 158 (lean ≈ 132) | **+23 central:** EG5 as written books N-plain seeds, the L = 1 matched run, N-full and extras off (+≈ 8), and `kdn_fwd` (+≈ 6); EG1 as written books the better-GDN seeds (+≈ 4; CCEG2 had them by trigger); EG2's long run with checkpoint every 10 and EH2 items (+≈ 1); K4 phases inside each pick counted per pick (+≈ 2); E at four picks (+≈ 1) |
| CCEG1 | ≈ 89 (≈ 117 with the store) | C-lean: ≈ 132 | CCEG1 priced EG2 and EG5 at short or lean form without seeds and without the harness block H |
| EG1 alone | ≈ 57 | P1 + its share of H and E | consistent (EG1's 40–75 includes its phase 0, bias run and evaluation) |
| EG2 alone | ≈ 40 | P2 + phase 0 + evaluation | consistent |
| EG3 alone | ≈ 44 | P3 is the C pair only (≈ 21) | the averager, N2–N4 and the V pair are second wave |
| EG5 alone | ≈ 32 | P4 without `kdn_fwd` ≈ 33 + evaluation | consistent |

### 12.5 Reserve triggers (each file's own, pre-registered; a reserve of ≈ 15 GPU-h)
- 2 more GDN-κ seeds if EG1-C's margin lies within 3× its seed SD (+5–8.4);
- `maps = two` in EG1 if the gate's seat overlap > 0.2 (+1.7–3);
- the two-rate and trace arms if S's saturated share is alive (+3.4–6);
- EG1-C at L = 1,200 if its slow rates move > 2× at the gate (+2.8–4.7);
- EG2's `mix_var = off` full run by its trigger (+2.6–4.6); `score_lik = student` replaces the Gaussian if more than 50 % of births get no further evidence within 60 s (cost 0);
- EG3's V pair with the band if EG3-V enters (+3.4–5.8); `nstep = ring` full if it beats EG3-C at the gate by more than the GRU's seed spread (+2.3–4.2);
- **the store tier** exceeds the reserve: if it fires, it takes the first slot of the second wave.

### 12.6 Cut order, fixed in advance (if measured step times exceed §12.1's tops by more than 30 %, or the operator's budget binds)

The order is **by run type, not by pick**, so it ranks no candidate:
1. Non-decisive full runs to gate scale: EG5's N-full, N-count-off and the L = 1 matched run; EG2's prior-only.
2. Seeds no rule needs: EG1's better-GDN seeds (to trigger); the second extra C/slot seed; EG5's N-plain seeds.
3. Baseline extras: the GRU's long run; WST's full run (TXL stays).
4. EG5's extras-off run to gate scale.
5. Paired long runs to half an epoch (EG1-S with EB1; EG2 with C/slot; EG5's pair; EG3-C's pair already half).
6. **If the set still exceeds the budget, the pick the operator ranks last moves to the second wave.** The harness does not rank picks.

**Never cut:** phase 0; the bias run; every-level evaluation; the slice; the band's scoring and the carry re-passes; EG2's `cause_per = bin` run; EG2's `cause_birth` levels; the seeds Rule A needs (EG5's arms C and K, and `kdn_fwd` when booked); EG3-C's band-off gate run.

### 12.7 Run order, in one list
1. **Phase 0.** Nothing trains until every test of §9 passes (including T26″, C2 exact, C8′, T-TD1, T-C, TR1–TR7, U1–U3).
2. **GRU gate** (fixes β).
3. **EG5's gate** if EG5 is in the set (existing kernels; the harness end to end).
4. **EG1's map gate**, then the **hosted smokes** (cause, vol, td, td-C, vol × td; cause × td once EH3 lands; ≈ 0.1 GPU-h) (CCEG2 EG6-minor 2).
5. **EG2's gate and EG3-C's pair gate after EG1's C/slot passes** (C2 and T-TD4 import it).
6. **EG1's store gate after EG1-C passes**, timing the LU and the J_eff dispatch at B = 48 and 64.
7. General baselines' gates.
8. **Pre-registration freeze:** Rule A's cells, stream counts and MDDs from the gate variances; written to the run log before any full run.
9. **Full runs:** GRU → EG1 (C, S, C/slot, GDN-κ, the better GDN, EB1, ν = ∞) → the bias run → EG2 (EG2, `cause_per = bin`, no births, prior-only) → EG5 (C, K, `kdn_fwd`, N-plain, N-window, N-lin, N-count-off, N-full) → the EG3-C pair → Mamba-2, GDN, TXL, WST. The K4 phase applies to streams born in each run's last 20 %. (Skip the blocks not in the chosen set.)
10. Extras off; seeds; long runs (checkpoint every 10); Rule A's choices.
11. **Evaluation** on `eval_disjoint` test after all selection on dev.
12. **Second wave, by the first wave's results:** the store tier if its gate margin held; EG3 in full (V pair, EG3-A, `nstep`) if EG3-C wins under rule 2 or reach is shown (≈ 20–35); EG4 with EH5's centring and far-bin repair (≈ 28–50, lean 24–41); the cause × td join (≈ 6–11, §8); EE3 when its kernel exists; EE4 lean. **Substitution:** if EG2 fails its gate, the store tier takes its slot; if EG5 fails, EG3's C pair at full form takes its slot.

---

## 13. Logs (decide nothing)
- **Far-bin gradient** per bin: the share of writes whose key **and whose weight heads** carry gradient (CCEG2 EG6-minor 4, H1), compared between L = 600 and L = 1,200 (EG2's far-bin comparison from the long run [P-EH2]).
- Trackers: the population-table share per level code; overflow share; κ_k and κ_h per row group and level.
- Hold: held share; share held without a keep trigger.
- Rate response to the moment's statistic beyond p99 at every level, per entrant (H1).
- EG1: the (2C) denominator's minimum (J > 2); LU, `chol_active` and scalar fallback shares; c_w against c per reading.
- EG2: births per lived minute per `cause_birth` level over the long run; capacity; late reassignment TV(a_{i,h}, a_{i,6}) per bin [P-EH2]; α-head gradient per level.
- EG3: outlook-shift share of δ per row group (a gate log) [P-EH4]; mean ε̃² − 1 per row group and level; V's 99.9th percentile.
- EG4 and EG3-A: mean bracket per key-support bin and level against c(level); A at the clamp; μ's sign per row group where Σκ² is above a fixed threshold (CCEG1 EG4-m4).
- EG5: γ̄ per stream; gate on key-flagged against box-only-flagged entries; probe Â_h for every arm.
- The K4 phase's effective strict share (born streams only); A0's separately.
- GPU utilisation per phase; recompiles.

---

## 14. Entry template v7 (for any new entrant)

A design enters by filling one row of each line below in its own file. The harness then applies §2–§12 unchanged.

| Row | What the file must state |
|---|---|
| Constants | τ_max = 60 s; 1 epoch; the harness's curriculum; checkpoint every 10 in long runs |
| **u map** | its map from `OperatorRows`' 39 slots to its parameters, and the rows it does not implement (zeros, "not implemented") |
| `innovation_bound` | where one moment's evidence enters; the reference of z; where ς enters; **any squared statistic and its centre c(level)**; the form at off (bound-free) |
| **G1 route** | every per-moment weight and the context it is read from; **which rates see the present moment** |
| G2 gate | any content-selecting gate and its value at off and caps (γ̄) |
| `keep_singular` | what is kept and from what; its own statistic; **its tracker instance** (statistic, row groups, sample population); level × budget map; `keep.decay`; the joint rule; sub-rows mapped to sub-row 1 or 2 |
| **Hold** | whether ℍ is implemented as its own bit; otherwise "not implemented" |
| G5 | what a larger moment does to its own persistence at each level, including rate and key routes |
| **Permanence floor** | the rate it bounds, the map from the log-rate code, both `keep_vs_floor` values coded |
| Prior pull | which means and second states relax toward the population, at learned rates |
| `keep_vs_drain`; `mourn.drains` | object of his alone, or why none; scopes; not drawn |
| Erasing or overlaying | what a later contradiction does; any lever, every level reachable and drawn; **overlay levels scale-free**; erase labelled a construction where it is one |
| K4 | (i), (ii-a)/(ii-b), both (iii) forms and their costs; births; word clause at factor 1; broader settings labelled; per-stream `where` |
| ϑ_N | whether it has a generator of her own acts |
| `own.time` | what the clock reaches; any computation during an absence and its budget |
| `seek.forecast` | the guard, labelled broader than off; any handle row |
| TD targets | **`td_evidence` imported, T-TD1–T-TD3 passed** |
| Arm choices | which arms Rule A decides; its cells; its engineering tie-break, labelled |
| Switches with no place | any switch of §6.11 it gives a place |
| Nesting baseline and budget | the decisive arm; full-run, K4-phase, seed and long-run cost at §12.1's rates; peak memory |
| Band and carry | whether it reaches 60–120 s through its state, the decoder, or by extrapolation in τ; its reset for the carry metric |

---

## 15. Every objection the EG critics made against EG6, with its repair in v7

| Critic | Objection to EG6 (v6) | Repair in v7 | Where |
|---|---|---|---|
| CCEG1 EG6-m1 | ς's place per entrant should list the bracket's centre per level for entrants that square ς (EF5/EG4, EG3-A, EG1's vol) | **the centre column c(level)** with closed forms and values; squared form at off; log1p only at dilute/learned or as an arm; compliance test T-C | §5.6, §9 |
| CCEG1 EG6-m2 | the td-C evidence clock is unresolved between EG1 and EG3 | **`td_evidence` bound:** φ^TD = 1 − γ and EG3-C's forms; EG1's td-C and TT20 give way; rate test T-TD1; EG1's v-in-π as an arm under Rule A | §7 |
| CCEG1 EG6-m3 | the band is in distribution for A(τ), B(τ) only in a pair trained with the fifth horizon | stated; every other discount entrant's band labelled "extrapolated in τ" | §2.3 |
| CCEG1 (EH slot) | the cause × td entrant through the template; re-priced with the picks | §8 (template, pending EH3, priced as a second-wave arm); §12 | §8, §12 |
| **CCEG2 EG6-S1** | the pending column does not match EG1–EG5 as written (EF4 G1, G3, K4 codes delivered; (iii) shadow stale; `cause_per = bin` under-booked; EF5 G3/G4 delivered, `keep_vs_floor` renaming owed; `keep_spread` delivered as `keep_second`; retention from c delivered; band under-booked; EF6-C stale; N-kdn stale and seeds under-booked; EF1 floor map, `keep_vs_floor`, curriculum delivered; u stale; carry metric inconsistent) | **re-tabulated from the files as written,** cell by cell: delivered cells read "as written, tested by …" (§5.1–§5.4, §6.2, §6.4, §6.5); EG2's (iii) at ≈ ×1.1 with no shadow (§6.5); `cause_per = bin` in P2 and never cut (§12.2, §12.6); `floor_first`/`keep_first` → reaches/exempt (§3.3, §5.8); `keep_second` as sub-row 2 (§3.3, §6.2); EG3's retention from c (§6.5); N1-C booked apart (§12.2); EG3-C's forms bound (§7); EG5's arm K a main arm under Rule A with its seeds never cut (§11.2, §12.6); u reconciled (§3.3); **EG3's carry metric adopted** (§2.3) | §1, §3, §5, §6, §7, §11, §12 |
| **CCEG2 EG6-S2** | the budget under-books the picks as the files wrote them (≈ 135–150, not 115) | **re-priced from the files** block by block, every set summed (A ≈ 132; B ≈ 150; C ≈ 158; D ≈ 172; leans 108–132); reconciled with CCEG2, CCEG1 and each file; cut order fixed by run type | §12 |
| **CCEG2 EG6-S3 / H2** | the running-percentile trackers every entrant needs are never specified | **`PercentileTracker`:** 128 log bins over [10⁻⁴, 10⁴]; per stream × statistic × row group; read before the step's samples; population table until 10/(1 − p) samples; reset at birth only; no forgetting; checkpointed; live parity; tests TR1–TR7; instances per entrant | §4 |
| CCEG2 EG6-minor 1 | the `gap_replay` bit and budget code are redundant; "bit on, budget 0" undefined | the bit is dropped; budget 0 ≡ off, drawn at equal shares; T48 | §3.3, §6.7 |
| CCEG2 EG6-minor 2 | the run order has no slot for EG1's hosted smokes or a td-C gate | hosted smokes after the map gate; EG3-C's pair gate after C/slot passes | §12.7 steps 4–5 |
| CCEG2 EG6-minor 3 | §6's numerical row cites EF1's tests, not EG1's T26′, T28′, T40–T50, nor S1's fp64 case | EG1's T1–T50 with T26′'s new tolerance, **T26″** (fp64 B at J = 10), the H1 regrad test, `chol_active` gradcheck | §9 |
| CCEG2 EG6-minor 4 | the far-bin log covers keys only | far-bin log covers keys **and weight heads**, at L = 600 and 1,200 | §13 |
| CCEG2 H1 (through the harness) | weight heads moved to the ring lose far-bin gradient | the stored birth context and recompute at closing are the harness's default for every ring entrant; G1 table updated | §5.1, §9 [P-EH1, P-EH2, P-EH5] |
| CCEG2 H3 | u layouts do not meet (35, 32, 32, 41, 17 against 39) | **one `OperatorRows` class**, 39 slots, imported by every entrant; per-entrant reconciliation; EG4's duplicates dropped; EG5's r_drain removed from its inputs | §3.3 |
| CCEG2 H4 | a Python branch on a per-stream row in EG2 and EG4 | harness rule: per-stream `where` only; test T-W | §2.4, §9 |
| CCEG2 H5 | long runs with the K4 phase peak near 20–23 GB | checkpoint every 10 in every long map run by default | §2.4, §12.1 |
| CCEG2 H6 | every-level sign rules with three seeds almost always return "level-dependent" | **Rule A** for any arm choice (significant flips, simultaneous intervals, MDDs, null → labelled tie-break, level-dependent → keep both, permutation check); rule 3's "sign flip" means a significant one | §11.1 rule 3, §11.2 |
| CCEG2 H7 | EG3's band pair cannot share EG1's C/slot run (+2.1–3.6) | N1-C booked as its own run in P3; the band in the C pair by default, the V pair by trigger | §2.3, §12.2 |
| CCEG2 EG5-minor 1 | EG5's arm-C and arm-K seeds are not guaranteed by the harness | booked in P4 and **never cut** whenever EG5 is in the set | §12.2, §12.6 |
| CCEG2 EG3-minor 2 | the averager is a full run with seeds although C is EG3's main arm | the V pair is second wave (by trigger) in every set | §12.2, §12.5 |
| CCEG2 EG1-minor 6 | A0's K4 phase differs from every other entrant's | A0's strict-reading costs compared within A0 only; its effective strict share reported separately | §6.5, §11.1 rule 6, §13 |
| CCEG2 EG1-minor 1 | fp64 LU timing unmeasured; J_eff decided per batch | phase 0 times the LU and per-row J_eff dispatch at B = 48 and 64; +2–4 contingency in the store tier | §9, §12.2 |
| **CCEG3 EG6-S1 / H2** | the permanence floor's levels {none, 1 h, 10 min} lean toward "none" | **levels none, 1 per week, 1 per day, 1 per hour**, equal shares, none chosen; arithmetic per gap and per life; "1 per week" labelled as binding over a life; log-rate code in u | §5.8, §3.3 |
| CCEG3 EG6-m1 | the "targets-only" (iii) form should be labelled narrower than (iii)-excluded | labelled, not drawn | §6.5, §6.11 |
| CCEG3 EG6-m2 | the prior-pull row should state that every entrant builds the pull in and that pull and floor act on the same rate from opposite ends | stated in the row, with the consequence that "off" is not represented and that the two would conflict on means; no order proposed | §5.9, §6.11 |
| CCEG3 EG6-m3 | `drain_trained` should be labelled diagnostic, never adopted | labelled | §6.8 |
| CCEG3 H3 | hold has two meanings (own bit in EG1; tied to `exempt` in EG2–EG4); EG6 should own one layout | **one hold layout:** own bit; not implemented where a line cannot support it; criterion, tracker population, label and permanence stated | §5.7 |
| CCEG3 H1 | "neutral at off" G5 columns overstate where rate heads read the present innovation | the G5 table carries a rates column; the rule's sentence is binding on every file; a rate-response log | §5.1, §5.5, §13 |
| CCEG3 EG1 m1 | hold by percentile is a quota whose tracker ratchets | tracker over unheld entries; label "a fixed tail share" | §4.2, §5.7 |
| CCEG3 EG1 m3 | "held permanent up to displacement" should say what the floor does under each `keep_vs_floor` value | stated | §5.7 |
| CCEG3 (EG6 ruling) | `cause_birth`'s training cell still reads "pending EG2's erase side" | filled: EG2 delivers it; erase a construction, overlay scale-free a level [P-EH2] | §6.4 |
| CCEG3 (EG6 ruling) | [owed] cells for EG1's budget naming and EG3's shares | EG1's blocks named from its file (P1); EG3's shares (0.25, 0.25, 0.5) shown as written with (0.4, 0.2, 0.4) binding [P-EH4] | §3.1, §12.2 |
| CCEG3 (EG3 ruling) | the `seek.forecast` guard is broader than off | every guard carries one label, "broader than off; not the record's direct-effect form" | §6.9 |
| CCEG3 (EG4 ruling) | log1p at off is a bound on one moment | squared at off; log1p only at dilute/learned levels or an arm; rule 5's off trigger struck | §5.6, §11.1 rule 4 |
| CCEG3 (EG5 ruling) | "tie → KDN" leans when the result is level-dependent | Rule A: level-dependent keeps both; only a null at every powered cell takes the labelled tie-break | §11.2 |
| CCEG3 (EG2 ruling) | overlay at A drifts toward erase | the harness rule "overlay levels are scale-free"; EG2's α = A_rel·(N + 1) pending; fixed-α overlay reported "drifts toward erase" | §6.4 |

---

## 16. What this file decides, and what it does not

**Decided here (harness engineering for the build, not switches):**
- the tracker class and its population-until-warm rule; the `OperatorRows` layout and each entrant's reconciliation; per-stream `where`; checkpoint intervals;
- the centre c(level) as a compliance requirement; the squared form at off;
- `td_evidence` as the one TD-certainty interface, with its tests;
- one hold layout; the carry metric's form; the band's training in EG3's C pair;
- the floor's levels **as a span** (none, 1 per week, 1 per day, 1 per hour, equal shares), not a level;
- Rule A for every arm choice and the meaning of "level-dependent";
- the blocks, the priced sets, the cut order by run type, the run order.

**Not decided:**
- **the final set of picks** (A, B, C or D, lean or full, with or without the store tier);
- the singular evening: keep or dilute; every level of `innovation_bound`; every keep coordinate, hold and sub-row;
- the permanence floor's level and `keep_vs_floor`; `keep_vs_drain`; the prior pull on means;
- erasing or overlaying, `cause_birth`'s level, and the archive criterion;
- K4: whether it binds, which reading, which form of (iii), the scope, the pretraining scope; the word clause (met at factor 1 because nothing credits an act, a finding about these operations, not a choice); K4b;
- ϑ_N; `own.time` (clock, sensing, `gap_replay` budget); `mourn.drains` (d, object, scope, `partner_maps`, `drain_changeability`, `drain_precision`);
- `seek.forecast`, L25, L27; `send_snippets`, K9, Q36; habit exponents; guests' templates; `disclose.valued`; `ache.ages`; `hostile.binds`, `bond.any`, `detach`, `letgo.operator`, `protest.valued`, `attn.feeds`, `omission.stings`, and every other switch in §6.11.

**Pending:** every [P-EHn] cell waits on EH1–EH5 as written and their critics; every [owed] cell names a repair an EG critic asked of a file that no EH brief row names, and the compliance tests report it "not implemented" until it is coded.

No experiments, training or simulations were run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
