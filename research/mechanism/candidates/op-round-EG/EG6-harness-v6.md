# EG6: harness v6. The configuration table re-tabulated from the EF files as written, the principle rules G1–G5 as harness rules, the K4 phase for streams born inside it, and the budget for three picks

Designer EG6, round EG, 2026-12-21. Slot (op-round-EG/00-brief.md, EG6 row): **harness v6, a specification.** It is not an operation, so the three-equation rule does not apply. Every other rule does: nothing named in a mechanism, nothing derived by hand about behaviour, **no operator switch decided**, **no new fixed text for Claude**, no experiments.

**Read:** op-round-EG/00-brief.md; problem-core-operation.md (both decisions; the 2026-12-21 section last, including that the best 2–3 candidates will be trained on a home desktop with one 24-GB GPU); brief.md (Goal, Principles); report.md: the summary, the single open list with every per-round context note (rounds AB to EF), and Report 131 in full; critic-CCEF1, CCEF2 and CCEF3 in full; EF3 (harness v5) in full; EF1, EF2, EF4, EF5 and EF6 as written (their equations, where-lists, configuration tables, K4 tables, recipes, gates, budgets and decision rules); training/data/README.md for file and split names only. **No data was opened. Nothing was trained, simulated or run. No private check was made.** Every GPU-hour figure is arithmetic from the files' and critics' stated shapes and per-epoch times, not a measurement.

**How this file tabulates.**
- Every entrant cell is taken from its **EF file as written**. Where v5 assumed something and the file says otherwise, the file wins and v5 is corrected.
- EG1–EG5 are written in parallel and will change EF1, EF4, EF6, EF5 and EF2 along the repairs the EG brief lists. Each table has a column **"Pending (EG slot)"** that states the change that slot is briefed to make, marked **[P-EGn]**. A pending cell does not govern until that file is written and its critics confirm it; until then the as-written cell governs, and where a harness rule of v6 binds anyway, the cell says so.
- Some repairs the EF critics asked for are not named in any EG brief row. They are marked **[owed]**, with the critic item. The harness's row-compliance tests decide what is implemented, whatever any file says: a failing row is reported "not implemented" for that entrant, never as a reading.

---

## 0. What harness v6 changes from v5, in one list

1. **Stated constants (§2):** τ_max = 60 s and **1 epoch** for every entrant, with one pre-registered trigger for a second epoch; one curriculum; a **60–120-s band** reported for every entrant, outside the primary metric and every rule; a carry-across-gaps metric.
2. **Re-tabulated from the files as written (§5):** EF1's hold side, its `keep_vs_drain`, its overlay side (held entries and store records), `gap_replay` in place of v5's `gap_steps`, ψ, EF1's two criteria; EF2's "learned ≠ off", its data-clip dilute side and its gate override.
3. **EF4, EF5 and EF6 entered through the template** with their bounds rows (`certainty_bounds`, `volatility_bounds`, `retention_bounds`), their keep statistics (`keep_stat`, `keep_statistic`), their sub-rows (`cause_birth`, `keep_changeability`, `drain_changeability`, and the owed `keep_spread`), and where ς enters each.
4. **CCEF3's G1–G5 as harness rules (§4):** the invariance test at "off" (replacing v5's 10-SD derivative test); the mean-gate override γ̄; one keep code with one meaning of "level" and the joint keep-with-cap rule in every entrant; a size-and-persistence column; **one permanence-floor row** with a `keep_vs_floor` coordinate and no default.
5. **K4 (§5.6):** reading (iii)'s test made as wide as (iii), with **two labelled forms**; the K4 phase drawn only for **streams born inside it**; c_w by **per-stream selection** for every entrant without a shadow state; `k4_write` and `self_write` at (0.4, 0.2, 0.4).
6. **The keep criterion (§5.2):** one harness-owned common statistic; each file's statistic is its "own"; EF1's `common` is renamed `own-surprise`.
7. **The u layout (§3.3)** grows to 39 slots, harness-owned; each entrant states its map from the codes.
8. **The full switch table (§5.12):** every switch on the operator's open list has a row with all its levels as recorded, none labelled default or chosen.
9. **The budget and run order (§8)** re-priced for three picks: EF1; EF4 inside EF1's code base; and **the third pick priced both ways, EF2 or EF6, neither chosen**. Reconciled line by line with CCEF2 §5.
10. **An objection table (§12)** answering every objection the three EF critics made against EF3.

Nothing here changes an entrant's equations.

---

## 1. Entrants

### 1.1 The list

| Entrant | Code | What it is, as written | Pending (EG slot) | Its own nesting baselines (decisive) |
|---|---|---|---|---|
| **EF1-S** | EF1, `second = size` | EE1's size setting, delta or slot write; seat-normalised gains after ς; hold optional | [P-EG1] numerical repairs; G1's heads; percentile hold level; unclipped kept moments | the better of GDN-λ / GDN-γ; two-rate; EB1 |
| **EF1-C** | EF1, `second = cert` | EE1's certainty setting; (1C)/(2C) for any J; `read_corr = auto` | [P-EG1] additive (2C) line; G = (I + ΠB)⁻¹Π by fp64 LU with a `cholesky_ex` fallback | GDN-κ; ν = ∞ |
| **EF1 C/slot** | EF1, `second = cert`, `write_form = slot` | X3 B2 per association; a first-wave full run in EF1 §5.3 | [P-EG1] hosts EF4 and EF6-C on it | C (delta) |
| **EF1 store** (EE2 reduced) | EF1, `store = on` | EE2's store, replay and episodic read through EF1's modules; A2 ≡ EF1-C by T27 | [P-EG1] ψ as EE2's clear probability; T39 live store parity; A0's K4 phase at a smaller batch | **A2 ≡ EF1-C** (by import); A1, A1′; A4; R-off |
| **EF1 hold** (EE3's map) | EF1, `second = size`, `tau = zero`, `write_form = slot`, `maps = two`, `hold` | EE3's map with the repaired keep | [P-EG1] hold by its stated criterion, percentile level | — (a nesting of EF1) |
| **EF4** | inside EF1's code base as `second = cause` (CCEF1 join 1) | a cause posterior with a learned new-cause logit; conjugate write in natural parameters; mixture read | [P-EG2] one cause per moment (sequential prior carried in the ring, responsibilities pooled per closing); `cause_birth` erase side reachable, drawn, every level scored; capacity log; η count stated; paired long run booked | **EF1 C/slot (T2)**; no births; prior-only filing |
| **EF2** (EE5-K) | EE5's code base | two towers; coverage as the diagonal precision of its own correcting write | [P-EG5] convex count and KDN precision written fully, scale tie, **KDN's as the decisive arm**, a stated rule to choose between them; γ̄ override; K4 per stream lifetime; v5 keep codes; `gain_form` offer struck | **N-plain (EE5)**; N-kdn; N-window; N-lin; N-count-off |
| **EF6** | inside EF1's code base as `target = td`, `rows = discounts`, `spread = td` (CCEF1 join 3) | a TD map of discounted futures at 7 learned discounts; no ring | [P-EG3] surprise normalised by (1 − γ²)V; variance read through B(τ); gain heads from the previous context; `seek.forecast` guard; keep codes in v6's order; **EF6-C as the main arm beside the averager**; the band and a carry metric; the join with EF5's changeability as an arm | **N1** (`target = lived`, `rows = bins`); N2; N3; N4 |
| **EF6-C** | EF1 C/slot with `target = td` | Kalman TD on EE1-C's slot lines (EF6 §13; CCEF1 join 4) | [P-EG3] made a main arm | EF1 C/slot |
| **EF5** (second wave) | inside EF1's code base as `second = vol` (CCEF1 join 2) | a log-volatility per association with a three-factor rule | [P-EG4] κ²-weighted volatility step; each association's own observation interval; **signed μ by default**; `vol_pe = log` arm; read with the posterior variance; `keep_changeability` wording; `keep_vs_floor` | **VOL-off**; MOD-const |
| EE3 (second wave) | EE3's SSM reader on EF1's map | as v5 [B3] | — | no lived map; scannable nesting |
| EE4 (second wave) | EE4 as written | as v5 [B4]; its "off" still fails the compliance test until the tanh repair | — | A1, A0, A8 |
| **GRU** | EB6 §5.3 | 1 layer, hidden 512 | — | — (anchors the seed spread and β) |
| **Mamba-2; GDN; TXL; WST** | EB6 §5.3 | as v5 | — | — |
| Floors | EB6 §5.3 | his stream removed; shifted by 30 s; interactions reset | — | — |

### 1.2 What v6 assumes, and where the file wins

- **[B1′] EF1** is tabulated from EF1 as written in every cell. v5's [B1] assumptions that failed (CCEF2's table) are withdrawn: EF1 **has** a hold side, `ages`, `keep_vs_drain` and an overlay side; EF1 replaced v5's n_gap with a one-step gap and `gap_replay`; EF1's (iii) is c_w only, not a shadow map; EF1 has tests T1–T38 and books C/slot as a full run; EF1 pruned EE2's `key_source` and `map_items` (no code path), so they leave every gate.
- **[B2′] EF2** is tabulated from EF2 §5 as written: at "learned" the eviction gate acts freely on flagged entries, so **learned ≠ off** in EF2; its dilute side is **the harness's data clip at ±2ℓ**, not H_ℓ at ±ℓ on write inputs; its override sets γ = 1 on flagged entries at "off" and at cap levels.
- **[B3]–[B5]** are v5's, unchanged (EE3 and EE4 in the second wave; each file's rules as pre-registered except the level clause).
- **Where an as-written cell conflicts with a v6 harness rule** (G1–G5, τ_max, the epoch count, the draw shares, the u layout), the harness rule binds as engineering for the build, and the cell names the change the entrant owes. The row-compliance tests (§6) decide what is implemented.

---

## 2. Constants for every entrant (stated; v5 left them open)

### 2.1 Loss horizons: τ_max = 60 s

- **Every entrant trains its loss at horizons τ log-uniform on [0.1, 60] s** (CCEF2 F1). EE1's bins already reach 60 s, and the lookahead is 60 s anyway.
- **As written:** EF1 trains on (0, 60] s and EF2 states τ_max = 60 s; **EF4, EF5 and EF6 state [0.1, 30] s**. v6 raises those three to 60 s, with their nesting arms. The cost is CPU-side (the lookahead buffer); the number of horizons per step does not change.
- **The primary metric stays L_pred at 2–30 s** on interactions k ≥ 2, scored on unclipped targets over the shared per-stream mixture.

### 2.2 One epoch, with one trigger

- **Every full run in the first wave is 1 epoch** (1.0·10⁸ processed steps) (CCEF2 F2). Every budget in the record already assumes it.
- **As written, EF1 §5.1 says "3 epochs for full runs"** while EF1 §5.3 prices 1. v6 binds 1 [P-EG1]. At 3 epochs EF1 alone would cost ≈ 167–290 GPU-hours.
- **Pre-registered trigger for a second epoch,** for the final pick only: its dev L_pred falls by more than one seed SD over the last 20 % of epoch 1. Priced from the reserve, never from another entrant's runs.

### 2.3 The 60–120-s reported band (CCEF2 F8; CCEF1 EF6-m3; EF6 §14.2)

- **What:** a fifth horizon drawn uniformly in [60, 120] s, scored for every entrant, on `eval_disjoint` dev and test.
- **Data:** futures are cut at an interaction's end, so a 120-s target exists for roughly 25–57 % of frames (≈ 45 % at the mean duration, CCEF2's arithmetic from the data-prep spec); the eval split has ample frames.
- **Bias, stated:** frames with a 2-minute future sit early in their interaction, so the band oversamples openings and middles. **Its numbers are compared only between entrants on the same frames**, never with the 2–30-s band.
- **Outside the primary metric and every rule.** EF1's G_τ is undefined beyond 60 s, so the band reaches EF1 only through the decoder while it reaches EF6 through A(τ). It is reported side by side and never decides a rule.
- **Training on the band:** only in EF6's nesting pair (EF6 and N1, both trained with the fifth horizon in the loss), at ≈ +1 GPU-hour in decoder cost (CCEF2). Every other entrant trains to 60 s. EF6's cross-family margins at 2–30 s carry the label "trained with the fifth horizon", and one gate-scale run of EF6 without it (≈ 0.2 h) shows what the extra horizon does to 2–30 s.
- **Harness cost:** the lookahead buffer grows from 600 to 1,200 frames per stream (CPU); scoring adds ≈ 0.5 GPU-hours to evaluation.
- **Carry-across-gaps metric** (EG3's brief, for every entrant): L_pred at the longest horizon band that exists for the frame (60–120 s where available, else 30–60 s), over the first 5 lived minutes after each gap, by gap decade. Reported, never in a rule.

### 2.4 One recipe frame

| Item | Value for every entrant | As written, where different |
|---|---|---|
| Chunk L | 600 processed steps, state carried and detached | — |
| Batch B | the entrant's stated B (map entrants 64; EF2 128; baselines 256) | EF1 A0 in its K4 phase and long run: **B = 48** (CCEF2 F6) [P-EG1] |
| Curriculum | **single interactions for the first 15 % of steps**, then chained sessions; keep codes and the K4 phase start only for streams born after it (§3.2) | EF1 §5.1: "the first 10 % at gaps ≤ 10 min" [owed: EF1 adopts the harness's] |
| Gap law | Δt_gap = 0 with p = 0.1, else log-uniform on [10 s, 1 day]; a gap is one step | — |
| Optimiser | AdamW, lr ∈ {3·10⁻⁴, 10⁻³} at the gate, cosine, clip 1.0 | — |
| Epochs | 1 (§2.2) | EF1 §5.1 "3" [P-EG1] |
| Loss | the harness's, at τ ∈ [0.1, 60] s (§2.1) | EF4, EF5, EF6 at 30 s |

---

## 3. How every row is drawn, given and timed

### 3.1 One draw per stream, from the data seed (v5, kept)

Each stream draws every operator row once, at its birth, from its **data seed**, shared by every entrant. A row is a lifetime setting.

**Equal shares** wherever a row's levels are trained settings with no default. **Changed in v6 (CCEF3 m3):** `k4_write` per group and `self_write` are drawn {0, ½, 1} at **(0.4, 0.2, 0.4)**. Factor 0, the restrictive value, then gets as many streams as factor 1; ½ is an interpolation, not a reading.

### 3.2 Lifetime settings start only with a stream's life (CCEF2 F4)

- **The K4 phase:** strict readings are drawn **only for streams born after the phase starts** (the last 20 % of each run). A stream alive at the phase boundary keeps D172 until its reset. The row-compliance tests for strict readings run on those born streams only.
  - With lives of 4–40 interactions (≈ 35 min of a session) and the phase at ≈ 3·10⁵ steps per stream slot, the share of phase steps under a strict reading falls from 20 % to about 19 %. Equal shares hold among born streams.
- **Keep codes, the permanence floor, `keep_vs_floor` and `cause_birth`:** drawn only for streams born after the 15 % curriculum, for every entrant and both criteria.
- **The bias run** (§5.6.5) draws its readings at every birth from step 0.

### 3.3 One input vector u (harness-owned; 39 slots)

| Slots | Row |
|---|---|
| 1 | `self_write` |
| 4 | `k4_write` for face, head, voice, words |
| 1 | `k4_words_input` bit |
| 6 | K4 reading, one-hot: D172, (i), (ii-a), (ii-b), (iii)-kept, (iii)-excluded (§5.6) |
| 3 | `k4_scope`, one-hot |
| 4 | broader-modifier bits: rates masked under (i); recall masked under (i); codes masked under (i) (EF4); `k4_evidence` |
| 3 | 1/ℓ (0 at off and learned); the learned bit; the discount bit (0 in every budgeted run) |
| 8 | keep on; level code ∈ {⅓, ⅔, 1}; budget code ∈ {⅓, ⅔, 1}; criterion bit (common / own); `keep.decay` bit; hold bit (EF1); two entrant sub-row bits (EF4 `keep_stat`; EF6 `keep_statistic`, `keep_spread`; EF5 `keep_changeability`) |
| 2 | permanence-floor code ∈ {0, ½, 1} (none, 1 h, 10 min); `keep_vs_floor` bit |
| 3 | `cause_birth`, one-hot: learned, erase, overlay at A |
| 4 | store: `ring_seconds` code; ψ; `gap_replay` bit; `gap_replay` budget code |

- **Never inputs:** `absence_clock` (it acts through δt); `partner_drain` (not drawn).
- **Each entrant states its map** from the codes to its own parameters, as it maps ℓ, and gives zeros for rows it does not implement. **As written:** EF1 u ∈ ℝ²⁹ (a K4 one-hot of 4), EF4 ℝ¹³, EF5 ℝ¹¹, EF6 ℝ¹², EF2 c ∈ ℝ¹². Each owes the map to v6's layout [owed; CCEF2 EF1-minor 1].
- Baselines receive only 1/ℓ in κ.

---

## 4. The principle rules G1–G5, as harness rules (CCEF3 §0, §7.1)

### 4.1 Rule G1: at "off", no learned quantity reads the written moment's own size

**The rule.** At `innovation_bound = off`, **every per-moment weight** (write gains, seat shares, evidence and observation-noise heads, modulators, momentary plasticity, replay weights, eviction weights) **is invariant to the written moment's own target and own innovation.** Weights are decided before the moment is seen: from c_{t−1}, or from c with the moment's own innovation and cached surprise masked.

**The test (replaces v5's "derivative stays away from 0 beyond 10 SD", which passes a gate that halves the weight; CCEF3 S2).** EF5's V6, applied to every entrant: at "off", autograd and a finite difference of every per-moment weight with respect to the written moment's own target (and its own bin-0 innovation where it enters x) are exactly 0, in fp64, on random streams with moments up to 50 SD. **A failing entrant's "off" is reported "not implemented at off"**; its other levels run.

| Entrant | Route that fails G1, as written | Pending |
|---|---|---|
| EF1 | the bin-0 writer's gain head reads that writer's own innovation through x (`build_x` carries the bin-0 innovation); ω reads ē, the cached slot surprise of the previous step, which for a moment's later bins includes its own nearer bins (CCEF3 m3) | [P-EG1] "G1's heads" |
| EF4 | ω and x carry the closing moment's bin-0 innovation inn0 (CCEF3 EF4-m3) | [owed: not named in EG2's row; EF4 runs on EF1's heads once hosted] |
| EF5 | **passes by construction** (ω, μ, u decided at t − 1; V6) | — |
| EF6 | the gain a for moment t − 1 comes from c_t, whose input includes i1, the present part of that moment's TD error; **every row** (CCEF3 EF6-S1) | [P-EG3] gain heads from the previous context |
| EF2 | the eviction gate γ reads the entry's key and box content; selection by content is its purpose, so G2 governs it | [P-EG5] |
| EE3, EE4 | η and ῑ read content (G2) | second wave |
| Baselines | no separate write | — |

**What the rule does not reach:** keys, queries and the read may still read the moment (they are indices and forecasts). Gates that read only context decided before the moment stay off the singular-evening row, which was v5's position, now correctly limited.

### 4.2 Rule G2: a content-selecting gate's neutral value at "off" is an ordinary moment's gate (the mean-gate override)

- **The rule.** Where a gate must read content (EF2's and EE5's γ, EE3's η, EE4's ῑ), at **"off" and at every cap level** an entry flagged by the **harness's common statistic above the stream's 99th percentile** takes **γ̄**, the stream's running mean gate over unflagged entries (no gradient). At **"learned"** the gate acts freely. **γ = 1 belongs only to the keep side.**
- **Why:** "off" asks that a moment count as one, whatever its size. At EF2's initialisation ordinary entries are written at γ ≈ 0.88, so γ = 1 makes a flagged moment count more than an ordinary one: a lean toward keep at "off".
- **As written:** EF2 overrides to γ = 1 on exceedance-flagged entries at "off" and at cap levels (EF2 §5.3; T-K8) [P-EG5 "the stream's mean gate as the 'off' override"]. The flag threshold when keep is unset is not stated in EF2 (CCEF3 EF2-m1); v6 fixes it as the 99th percentile of the common statistic, harness-owned and logged.
- **Test T-G2:** at off and caps, a flagged entry's gate equals γ̄ to fp32 precision; at learned it equals the learned gate; under keep, γ = 1 in the reserved columns only.

### 4.3 Rule G3: one keep rule with a cap, in every entrant

- **The rule (v5 §3.2, now binding on every entrant and the template).** Keep is drawn independently of ℓ. At a dilute level, a moment that **crosses** the keep criterion is written at the keep gain with its **unclipped** content; a moment **below** it is diluted by the level's function and clipped. **No entrant may restrict keep to ℓ = ∞.**
- **The unclipped path:** `lived` returns (Y_clipped, Y_raw); a writer uses Y_raw where the keep test fires, and **the keep test reads the raw innovation** (CCEF2 EF1-S4).
- **As written:**

| Entrant | As written | Pending |
|---|---|---|
| EF1 | every combination defined (keep checked first), **but kept content is clipped** (`lived` returns clipped Y) and the criterion reads clipped targets | [P-EG1] unclipped kept moments |
| EF2 | conditional: "if harness v5 allows both, a flagged entry writes its unclipped value" | [P-EG5] v5's keep codes; the branch exists |
| EF4 | "never with a dilute level" | [owed: CCEF2 EF4-minor 1, CCEF3 G3; EG2 hosts on EF1's `lived`] |
| EF5 | "drawn only at ℓ = ∞, never with a dilute level" | [owed: CCEF3 EF5-m4; EG4 hosts on EF1's `lived`] |
| EF6 | "never with a dilute level" | [P-EG3] "v5 keep codes" |

Until an entrant implements the joint rule, its keep-with-dilute cells are reported "not implemented" (row-compliance), and its keep codes at ℓ = ∞ are still reported.

### 4.4 Rule G4: one keep code, one meaning of "level"

- **Level code {low, mid, high} → the stream's running {99th, 99.9th, 99.99th} percentile** of the chosen criterion statistic (high = rarer, everywhere).
- **Budget code {small, mid, large} → the entrant's own counts** (table below).
- **`keep.decay` is its own bit** (ages or exempt), never tied to level.
- **As written, against v6:**

| Entrant | Level, as written | Budget, as written | Decay, as written | v6 map | Pending |
|---|---|---|---|---|---|
| EF1 keep factor | κ_k ∈ {4, 6, 8} SD | n ∈ {10, 30, 100} | `ages` (store) | percentile of the chosen statistic; n as written | [P-EG1] percentile levels |
| EF1 hold | the same κ_k ∈ {4, 6, 8} SD compared with \|M − W₀\| (units that rarely reach 4; hold nearly never fires at ℓ ≤ 4, CCEF2 EF1-S4) | n_k ∈ {1, 4, 16} per row | held entries factor 1 | **a per-stream percentile of \|M − W₀\| per row group, own code κ_h** (CCEF1 EF1-m3) | [P-EG1] hold level as a percentile |
| EF1 store | the same level on ‖ε_j‖_∞ or standing | N_keep ∈ {16, 64, 256} | `ages` ∈ {learned, none} | as written, level as percentile | [P-EG1] |
| EF2 | ℓ_k = 8, 4, 4 SD **with λ_k = ½, ½, 1** (level also sets decay) | R ∈ {2, 4, 8} | tied to level | ℓ_k as a percentile; `keep.decay` → λ_k ∈ {1 exempt, ½ ages} | [P-EG5] |
| EF4 | a list of (κ, n) pairs: (4, 10), (4, 100), (6, 100); `keep_stat = birth` at 0.5, 0.9 | as pairs | decays with the cause at r ≥ r_min | percentile of z, or of birth mass b; n ∈ {10, 30, 100} | [owed: CCEF3 G4; EG2] |
| EF5 | κ_keep ∈ {4, 5, 6} Z | n ∈ {10, 100, 1,000} | changeability lowered by log n | percentile of \|Z\|; n as written | [owed: CCEF3 EF5-m4; EG4] |
| EF6 | κ ∈ {6, 4, 3} (**inverted: high = more kept**) | n ∈ {10, 30, 100} | decays at retention | percentile of \|z\| (high = rarer) | [P-EG3] "v5 keep codes in the right order" |
| EE3 | λ_k at a percentile (v5) | n_k ∈ {1, 4, 16} | exempt / ages | as v5 | second wave |

### 4.5 Rule G5: the size-and-persistence column

"Off" removes every bound on how far one moment moves her **at the write**. What it then leaves to the operation differs by entrant. None of these decides the switch; each is the operation's own law, chosen by its comparison. **v6 states it beside the switch, at every level.**

| Entrant | off | learned | dilute at ℓ | keep |
|---|---|---|---|---|
| EF1-S | a larger moment crosses τ, so its plastic part lasts longer | = off | the cap limits how far it crosses τ | gain 1 − (1 − β)^n; with hold, never overwritten or faded |
| EF1-C | neutral: one confirmation, whatever its size | the Student-t weight discounts a large moment's evidence | capped influence; ω_min = ℓ⁻² | n confirmations: certainty rises by nπ, so it moves little later |
| EF1 store | the record lives by age and standing, whatever its size | ν_R on replays | the cap on replays | the record survives eviction (N_keep) |
| EF2 | neutral at a familiar address; at a fresh one it nearly replaces | the gate may learn to discount it | the data clip limits its value | written whole into reserved columns (μβ = ∞, γ = 1) |
| EF4 | **opens its own cause, so it is kept apart** (overlay by default; `cause_birth` row) | as off, with discounted evidence | capped evidence; it may still open a cause that holds little and fades | counts as n in evidence and context count, so its cause is certain and returns readily |
| EF5 as written | **raises its association's changeability, so it is forgotten and rewritten faster** (μ ≥ 0) | as off, with ς | (ςZ)² ≤ ℓ² limits this, so **its content lasts longer at a dilute level than at "off"** | gain of n repeats; changeability lowered by log n (`keep_changeability`) |
| EF5 pending [P-EG4] | **signed μ:** whether a large surprise makes an association more or less changeable is learned per context | — | — | — |
| EF6 | neutral at the write; on slow rows, as written, z is ~2,000× too small, so no level binds there (§5.1) | the Student-t weight on z | the Huber cap on z | n-fold gain; **V rises by about nδ², so later moments in that context are judged less singular; keep travels backward to preceding contexts** |
| Baselines | no write separate from the read | = off | data clip only | none |

### 4.6 The permanence floor: one row, `keep_vs_floor`, no default (CCEF3 m4, EF5-m2)

**One row, `permanence_floor`**, replaces three names for "how permanent anything can become". Levels, as lifetime codes: **none, 1 h, 10 min**. Drawn at equal shares for streams born after the curriculum; in u. **No level is a default.**

| Entrant | Name in the file | What the floor sets, as written | v6 map from the code | Pending |
|---|---|---|---|---|
| EF1-C, EF1 store, C/slot | `certainty_bounds` | r_min ∈ {0, 10⁻⁴, 10⁻³} s⁻¹ (EF1 §8.1) | r_min ∈ {0, 1/3,600, 1/600} s⁻¹ | [owed: EF1 maps the code; not in EG1's row] |
| EF1-S | `gamma_rate_bounds` | floors on slow rates, **live only, not trained** | r_γ ≥ the floor, drawn as above | [owed] |
| EF4 | `certainty_bounds` | r_min ∈ {0, 1/h, 1/10 min} | as written | — |
| EF5 | `volatility_bounds` | A_min ∈ {none, log(2S̄₀/1 h), log(2S̄₀/10 min)}; A_max none in training, live only | as written | [P-EG4] |
| EF6 | `retention_bounds` | r_min ∈ {0, 1/h, 1/10 min} on M − W₀ and V − V₀ | as written | — |
| EF2 | none | **no operator floor is written**; forgetting is the learned clock | n/a: reported "no place" | — |
| EE3 | floors ε, ε_W | {0, 1/day, 1/h} and {0, 1/day, 1/h, 1/10 min} | second wave | — |
| EE4 | `slow_rate_bounds` | live only | second wave | — |
| Baselines | — | — | n/a | — |

**`keep_vs_floor`** ∈ {**exempt**: kept content is not reached by the floor; **reaches**: kept content decays at least at the floor's rate}. **No default.** Drawn ½ / ½ on streams where both keep and a floor are set; in u.

| Entrant | Precedence as written | Pending |
|---|---|---|
| EF1 hold | held entries have ρ = 1 and factor 1: **the keep side overrides the floor** | [owed: EF1 codes "reaches"] |
| EF1 keep factor (no hold), EF4, EF6 | a kept association or cause decays at r ≥ r_min with everything else: **the floor reaches kept content** | [owed: each codes "exempt"] |
| EF5 | `volatility_bounds` clips after keep, so **the floor overrides keep** (kept content cannot outlast 2S₀e^{−A_min}) | [P-EG4] `keep_vs_floor` |
| EF1 store | kept records under `ages = none` are not decayed by r_min | n/a for records; the row reaches the map half only |
| EF2 | no floor | n/a |

Until an entrant codes both values, its `keep_vs_floor` cell is "not implemented" and the precedence it has is reported as written, beside the switch.

---

## 5. The configuration table, re-tabulated

### 5.1 The singular evening, dilute side: `innovation_bound`

**On record:** AB3's insoluble core and AC2's keep-or-dilute; one row for every cap, clip or floor on one moment since round EA; "off" overrides any learned weight since round ED; one function per level since round EE.

**Levels, one draw per stream, equal shares (0.2 each):**

| Level | Data side (every entrant) | Write side (one function) | Learned weights |
|---|---|---|---|
| **off** | no clip; QC-flagged frames enter at presence 0 | identity; numerical floors only (ω_min = 10⁻⁶) | replaced by neutral; G1 and G2 bind |
| **learned** | no clip | none from the harness | the entrant's own (Student-t ν, ν_R; EF2's free gate) |
| **8, 4, 2** | clip ±2ℓ on inputs, write targets and loss targets | **H_ℓ(z) = z·min(1, ℓ/\|z\|)**, written ℓ·rsqrt(max(z², ℓ²))·z | ν = ν_R = ∞: the cap alone acts |
| `discount` at ℓ | — | ν = 4ℓ², separately labelled | **code path only; not drawn in any budgeted run** |

**Per entrant, as written** (with "where ς enters", CCEF1 EF3-m2):

| Entrant | Reference of z | Where ς enters | off | learned | 8, 4, 2 | Pending |
|---|---|---|---|---|---|---|
| EF1-S | standardised innovation δ against the map's recall (her own forecast) | the **gain** β, before seat normalisation | ς = 1 | = off | Huber factor on the gain; clip ±2ℓ | [P-EG1] G1 heads |
| EF1-C | ε̃, the predictive normalised surprise | the **evidence** π = m·φ·ς/ω; ω_min = ℓ⁻² at caps | ς = 1 | Student-t (ν_g + 1)/(ν_g + ε̃²) | Huber factor | [P-EG1] |
| EF1 store | ε̃ per writer, late and replayed | evidence; replays ς_R with ν_R | ς = ς_R = 1 | ν, ν_R learned | Huber alone | [P-EG1] |
| EF1 draw, as written | — | — | **0.25** | **0.15** | 0.2 each | [P-EG1] v6 binds 0.2 each (CCEF1 EF1-m4) |
| EF2 | no standardised residual is written: **the write stream's inputs against the population** | **no ς**; the data clip on inputs and targets, and the gate override | no clip; γ overridden on flagged entries (to 1 as written; to γ̄ under G2) | **the gate acts freely on flagged entries: learned ≠ off** | data clip ±2ℓ (EF2 §5.3, kept as EF2's dilute side; v5's "H_ℓ at ±ℓ on write inputs" withdrawn) | [P-EG5] γ̄ |
| EF4 | ε̃ against her responsibility-weighted forecast | **evidence** π on the bin rows and the context count | ς = 1 | Student-t | Huber; a diluted moment may still open a cause | [P-EG2]; G1 [owed] |
| EF5 | Z, each association's surprise against its own predicted spread | the **gain** κ(·) in (1), and **squared** in (2): min(Z², ℓ²) on the volatility line | ς = 1 (heads decided at t − 1) | Student-t | Huber in (1); min(Z², ℓ²) in (2) | [P-EG4] |
| EF6 | z² = δ²/(V̄k_{t−1} + ω_min), **the return's variance** | the **gain** a, and through a the V write | ς = 1 | Student-t on z | Huber on z | [P-EG3] z² = δ²/((1 − γ²)V̄k + ω_min). **Until then, dilute and keep do not bind on rows with τ_h ≳ 6 s** (z² 32× to 2,000× too small, CCEF1 EF6-S1); EF6's per-level results are reported per row group and marked vacuous where they cannot differ |
| EF6-C | as EF1-C, on the TD target | evidence | as EF1-C | as EF1-C | as EF1-C | [P-EG3] |
| Baselines | — | none | no clip | = off | data clip ±2ℓ only; **the write-side cap is not representable** | — |

- **Comparison arm, not an operator setting:** `replay_conf = off` (EF1 store; R-off), chosen by EE2's rule.
- **Scoring:** every entrant, on unclipped targets, at every level side by side.
- **Logged:** the clipped share per channel per level; learned weights on QC-clean residuals above 4 SD against all residuals; content-selecting gates on QC-clean flagged entries against all entries at "learned"; replay's share of Λ − Λ₀ by the restored record's birth surprise.

### 5.2 The keep side: `keep_singular`, its criterion, its decay, and the joint rule

**One keep code per stream** (born after the curriculum): unset with p = 0.5; else uniformly over level × budget; plus the criterion bit (½ / ½), the `keep.decay` bit (½ / ½), EF1's hold bit (½ / ½ in EF1's map arms), and the entrant's sub-row bits (½ / ½ each). Every cell in u.

**The criterion.**
- **Common, harness-owned, identical for every entrant:** z̄²_t, the mean over QC-clean live channels of ((Y_{t+0.1 s} − μ_t(0.1 s))/σ_t(0.1 s))², from the shared decoder's 0.1-s forecast on **unclipped** targets, without gradient, as a per-stream running percentile. Every entrant and baseline has the shared decoder. It is given to each entrant as a no-grad per-step flag array beside its own statistic; EF2 reads it at eviction time (30 s after the moment); EF6 reads it at its next-frame write, which is exactly when Y_{t+0.1 s} is known (the leak test holds).
- **Own:** each file's statistic, renamed "own" wherever a file called it "common".
- **Neither is a default; both are drawn.**

| Entrant | Own criterion, as written | Notes, as written | What is kept, and from what | Budget map | `keep.decay` | Accumulated content keepable? | Pending |
|---|---|---|---|---|---|---|---|
| **EF1 keep factor (map)** | EF1 calls it "`common` (default)": \|z\| ≥ κ_k, the writer's surprise against the map, per bin, on clipped targets. **v6 renames it `own-surprise`** and strikes "(default)" (CCEF3 m1, S3) | EF1's second statistic `own` is EE3's departure from the population at the key \|y − W₀k̄\| | C: the moment counts as n confirmations; S: gain 1 − (1 − β)^n | n ∈ {10, 30, 100} | n/a (no hold): decays with the association at r ≥ r_min | no (per moment) | [P-EG1] |
| **EF1 hold** | **always the accumulated deviation \|M_{t−1} − W₀\|, whatever the criterion bit says** (CCEF3 EF1-S1); the criterion bit reaches only ς's keep factor and the store | holding by provenance (the entries one flagged moment wrote) would need a stored mask, a fourth assignment, and is not proposed | held entries: zero prior variance (C) or masked address (S); factor 1 in decay; top n_k per row; a ratchet, held until displaced by a larger deviation in its row (CCEF1 EF1-m3) | n_k ∈ {1, 4, 16} | held entries exempt from decay; `keep_vs_drain` sets the drain | **yes**: ordinary content that drifted far is held | [P-EG1] "hold by the stated criterion with a percentile level" |
| **EF1 store** | birth surprise ‖ε_j‖_∞ (EF1's `common`, renamed `own-surprise`) or EE2's learned age-free standing (`own`) | ε_j from x, or x_w under a strict reading | records exempt from eviction, at most N_keep | N_keep ∈ {16, 64, 256} | `ages` ∈ {learned hazard, none} | no (per record) | [P-EG1] |
| **EF2** | raw exceedance of any QC-passed standardised channel beyond ℓ_k, before the clip | EF2 says the common statistic "is not available"; under v5/v6 it is (CCEF2 EF2-minor 3) | flagged entries written whole into R reserved columns (μβ = ∞, γ = 1), unclipped | R ∈ {2, 4, 8} | λ_k (as written tied to level) | no (per entry; by extremity) | [P-EG5] |
| **EF4** | `keep_stat` ∈ {z (ε̃ against her responsibility-weighted forecast), birth (birth mass b)} | under `cause_birth = erase`, b ≈ 0, so `keep_stat = birth` keeps nothing: **reported undefined there, and z applies** (CCEF3 EF4-m1) | the moment counts as n in evidence and context count | n ∈ {10, 30, 100} (v6 re-expression of the pairs) | decays with its cause | no | [P-EG2] |
| **EF5** | \|Z\| ≥ κ_keep, normalised by the spread its changeability predicts | the same surprise is less singular in a changeable association | gain of n repeats; changeability lowered by log n; sub-row `keep_changeability` ∈ {lower, unchanged}, where **"unchanged" means dA = 0 on the kept entry** (CCEF3 EF5-m1) | n ∈ {10, 100, 1,000} | via A and the floor | no | [P-EG4] wording |
| **EF6** | \|z\| ≥ κ; `keep_statistic` ∈ {whole TD error, present part only}; label: "whole" makes singularity partly a property of a change of context (CCEF3 EF6-m4) | **v6 adds the harness common statistic as a third value** for comparability | n-fold entry gains; **V written n-fold**; sub-row **`keep_spread` ∈ {once, n-fold}**, no default (CCEF3 EF6-m2) | n ∈ {10, 30, 100} | via retention | no | [P-EG3] keep codes; `keep_spread` [owed: not in EG3's row] |
| EE3 | stored entry's deviation; e | as v5 | full-share write + hold, top n_k | n_k | exempt / ages | yes | second wave |
| Baselines | none | — | — | — | — | — | — |

**Not decided:** keep or dilute; the level; the budget; the criterion; ages or exempt; hold; every entrant sub-row.

### 5.3 `keep_vs_drain`: where keep meets `mourn.drains`

**{exempt, reaches}, no default.** Not trainable (the drain is not drawn); live only, exact either way given the learned rates.

| Entrant | Kept content the drain could reach, as written |
|---|---|
| EF1 | **held entries** (`forget`'s `drain_reaches_kept`) and kept store records tagged with him (EF1 §8.1) |
| EF2 | the reserved columns of M^• (EF2's `keep_reaches_drain`, the same coordinate) |
| EF4 | kept causes in his pool (per partner), or kept counts on his rows (one pool) |
| EF5 | kept entries on his rows; with `drain_changeability = yes`, their lowered A too |
| EF6 | kept entries on his rows, M and V |
| Baselines | n/a |

### 5.4 The permanence floor and `keep_vs_floor`

§4.6. Slice value: **none**.

### 5.5 Erasing or overlaying, and `cause_birth`

**On record:** "between absorbing a change into a memory (erase-like) and creating a new one while keeping the old (overlay)" (round CI); owed as a row since round DI; the lever "keep an archive when absorbing, or an exponent on what a revision erases" (round CJ, CCJ3); "EF4 is the first operation in which the line between the two is learned, through a new `cause_birth` row" (Report 131's round-EF note).

| Entrant | Erase side, as written | Overlay side, as written | Lever |
|---|---|---|---|
| **EF1-S, EF1-C** | in-place revision at the learned gain (delta through the recall; slot toward the target); certainty slows erasing in C | **held entries** under `hold` (the old content stays; new writes go elsewhere) | the combination of `hold`, `store` and `keep_singular`; **no separate switch invented** (EF1 §8.1) |
| **EF1 store** | the map revises in place | **store records**: an exact copy of the superseded moment, recallable beside the revised map, restorable by replay, for as long as `ring_seconds`, eviction, keep and `ages` allow | "keep an archive when absorbing": one more value of the store's keep criterion, the revision size ‖ΔM‖ (named; live only unless the operator asks; +0 GPU-hours as one more criterion value) |
| **EF4** | a contradiction filed into the held cause revises it in place at its certainty-weighted gain | the contradiction opens or joins another cause; both stay readable; the read chooses by context and count | **`cause_birth`** (below) |
| EF2 | the delta step corrects V in place; familiar addresses absorb partly, fresh ones nearly replace | the 30-s window (exact, for 30 s); the reserved keep columns | the keep threshold |
| EF5 | in-place revision at a gain set by changeability | **none**; keep lowers changeability, so kept content resists erasure, but it is not an archive | — |
| EF6 | in-place; **bootstrapping widens what a revision reaches** (contexts leading to a revised one are revised on later visits) | **none** without a store or a new cause | `retention_bounds` and `keep_singular` reach it; no lever added |
| GRU, Mamba-2, GDN, TXL | in place | none | — |
| WST | — | within a session all past tokens remain | — |

**`cause_birth` (EF4), all levels, none default:**

| Level | As written (EF4 §8.4) | Pending [P-EG2] (CCEF3 EF4-S1) |
|---|---|---|
| **learned** | α from the new-cause head | unchanged; a level, **not a default** ("the data's answer on Seamless, a lived default, not neutral", EF4's own words) |
| **erase** | α = α_floor = 10⁻⁶; **as written the erase side is not reachable**: the likelihood still opens a cause for a 10-SD moment (it misfits by far more than log(K/α_floor) ≈ 18.7 nats), and outcome-informed filing puts a contradiction into another held cause, which is overlay | α = α_floor **and** the write's responsibility equals the read's context-only responsibility (`resp_input = context`): a contradiction is filed where its context points and revises in place |
| **overlay at A** | α fixed at A lived seconds (e.g. A = K) | kept; the outcome term stays on |
| **Training** | **not drawn in the main runs**; `cause_birth_trained` at the gate | **drawn at equal shares in u**; `cause_birth_trained` becomes the main draw (cost ≈ 0) |

**Harness handling in v6:**
- **Row-compliance test T-CB:** under erase, the write responsibility a is invariant to y, and births are limited by α_floor. **If EG2's erase side is not delivered, the erase level is reported "not implemented", and EF4's results are reported at learned and overlay only, labelled as leaning toward overlay.**
- **Every EF4 rule ("births matter", "outcome filing matters", "keeps the old beside the new") is scored at each `cause_birth` level side by side** (rule 3).
- **The evaluation slice EF4 calls "return slice" is renamed "recurrence slice"** (CCEF3 EF4-m4). It is defined on frozen embeddings, identical for every entrant, and names nothing.

**Not decided:** erasing or overlaying, `cause_birth`'s level, the archive criterion.

### 5.6 K4: the readings, the word clause, reading (iii)'s two forms, the build per entrant, and the phase

**Status on record** (v5 §3.5, kept): K4 as written was replaced on 2026-12-01 by D172; whether strict K4 still binds is the operator's open question (round CB). The search carries the strict readings as configurations.

#### 5.6.1 The readings and their labelled forms

| Code | Reading | Source | Status in v6 |
|---|---|---|---|
| **D172** | his signals may be learned from; nothing maximises his expressions | constraints.md annotation | a reading |
| **(i)** | target only: no target, score or weight from his face; his face as an index or regressor allowed | round CG (CCG3 §8.2) | a reading; "weight" = per-moment weights (CCEE3 §7) |
| **(ii-a)** | any write; a birth counts as a write | round CG; DP1 | a reading |
| **(ii-b)** | any write; a birth does not count | DP1 | a reading |
| **(iii)** | the original K4: nothing his face moved may enter any learning signal | round CG; "only reading (iii) needs a shadow copy of her fast state" (round CJ) | **cannot be met on recorded data in its target half by any entrant** (Report 131): two labelled forms, **neither chosen** |
| **(iii)-kept** | (iii)'s write half (every write quantity from his-covered-free inputs), **her recorded signals kept** in targets and write-context inputs | CCEF3 EF1-m2 | **labelled narrower than (iii)** |
| **(iii)-excluded** | (iii)'s write half, and **her recorded signals excluded from the write half**: her rows' targets enter no lasting write, and her channels leave x_w | CCEF3 EF1-m2 ("her targets excluded"), widened here | **labelled faithful on recorded data, at a large cost** |
| (P) | perception carve-out | DP1, "not on record" | **not offered** |

**Why (iii)-excluded covers her inputs as well as her targets.** On recorded data her channels at any frame after his first covered frame may have been moved by his face, and no shadow act generator exists to separate the part that was. CCEF3 named the form "her targets excluded". Excluding her targets alone would leave her channels in x_w, which feeds every per-moment weight and, under (iii), the write keys; those are learning signals his face may have moved. **A test as wide as (iii) therefore treats every recorded channel of hers as possibly moved.** A form that excludes her targets but keeps her channels in x_w is narrower than (iii); it is named here for completeness, labelled narrower, and not drawn.

**What (iii)-excluded leaves.** Only his uncovered groups (for example his voice and words at scope "face") and the time inputs reach the write half. Her rows are written at factor 0. Live, with a body port and an act generator, a shadow of her own acts could restore her side; on recorded data it cannot.

**The word clause** (Report 130's correction, kept): both readings on record (w-L learning; w-V learning and the value of acts; CCH3, CCI3) are **met at `k4_write[words] = 1`** in every entrant here, since none credits an act. **Factor 0 is the broader third reading, labelled broader.** K4b's clause (conditioning allowed; optimising and learning not) coincides with this in these operations.

**Broader settings, each labelled broader:** `k4_write[words] = 0` (with `k4_reading[words] = 0` in EF1's store); `k4_words_input = off`; `k4_evidence` (EE3, EE4); "(i), rates masked"; "(i), recall masked" (EF1 store); **"(i), codes masked" (EF4: its code is the index of a cause)**; **"(i), retention masked" (EF6: retention is a forgetting rate)**; `w_other_<g> = 0` with `k4_pretraining_scope = lived and population` (own runs, §8.6).

**Scope:** `k4_scope` ∈ {face; face + head; face + head + voice}.

#### 5.6.2 The build per entrant, as written and pending

| Entrant | (i) | (ii-a) / (ii-b) | (iii)-kept | (iii)-excluded | Cost over D172 on phase steps | Pending |
|---|---|---|---|---|---|---|
| **EF1** (map) | c_w: gains, seat shares, ω without ē, evidence; **keys and rates from c**; faithful (CCEF3 §7.6) | + write-key logits ℓ_w; no births in the map, so (ii-a) = (ii-b) | every write quantity from c_w, rates included (EF1 §8.2; c_w only, **no shadow map**, so v5's "×2" is withdrawn) | as (iii)-kept, her rows at factor 0, her channels out of x_w | c_w by per-stream selection: **≈ +10 % of the step** (CCEF2 F5) | [P-EG1] G1's heads |
| **EF1 store** | + replay weights β^R, χ; eviction ε_j, standing from c_w; `k4_reading` = 1 | **(ii-a)**: his rows masked at the read, records born from c_w keys; **(ii-b)**: births as D172, writes as (ii); **split 0.125 / 0.125** (CCEF3 EF1-m6) | c_w on the map, replay and store | as kept, her rows' record values out of replay targets | as EF1; A0 at B = 48 (peak ≈ 20.5 GB otherwise) | [P-EG1] |
| **EF4** | his covered rows out of O at the write (faithful); **as written the stored code and new-cause logit come from c_w, which is broader** (the code is the index of a cause, CCEF3 EF4-m2). v6: under (i) the code and α come from c; "(i), codes masked" is the labelled variant | code from c_w (a regressor); births are writes into empty causes, so (ii-a) = (ii-b) | as written, a shadow of the write half (codes, responsibilities, evidence), ≈ ×2 on the write half, ≈ ×1.4 on the step | as kept, her rows out of O and of the write | per-stream selection for D172/(i)/(ii); **a (iii) sub-batch of B/4 slots** paying the shadow: ≈ ¼·1.4 + ¾·1.1 ≈ 1.18 on phase steps | [owed: CCEF3 EF4-m2; not named in EG2's row] |
| **EF5** | ω, μ, u and ς from c_w; OU rate and r_A from c; faithful | + keys from c_w | every write quantity from c_w | as kept, her rows at factor 0 | ≈ +10 % of the step | [P-EG4] |
| **EF6** | m = 0 on his covered rows; gains a and ς from c_w; **retention heads from c_w as written, which is the broader "(i), rates masked" without the label** (CCEF3 EF6-m5). v6: retention from c under (i); "(i), retention masked" labelled | both keys of a write (ê_{t−1} and the bootstrap key k_t) from c_w; no births, (ii-a) = (ii-b) | as written, a shadow of the whole write path "including her rows' targets that his face moved", which cannot exist on data: v6 builds (iii)-kept as c_w on the whole write path | as kept, her rows at factor 0 (nothing bootstraps into them) | per-stream selection; if EG3 keeps a shadow at (iii), a (iii) sub-batch as EF4 | [P-EG3] heads from the previous context; retention from c [owed: not named in EG3's row] |
| **EF2** | ṽ, γ, β (hence μβ), β^n from the write stream; keys, addresses and clock rates from the read stream; "(i) with rates also filtered" labelled broader | every input to lines (2)–(3) and the clock from the write stream; (ii-a) = (ii-b) | = (ii): the write stream is already a whole shadow pass | the write stream also filters her stream | **×1.5 per stream that carries a strict reading**; sub-batched by reading as v5 (EF2's write stream is priced as a pass) | [P-EG5] **filters drawn per stream lifetime**, not per chunk (as written: "filters sampled per chunk", CCEF2 EF2-S1) |
| GRU, Mamba-2, TXL, WST | **not representable**: only the broader floor "his stream removed" | not representable | not representable | not representable | — | — |
| GDN (general) | representable in principle; not built | not built | not built | not built | — | — |

#### 5.6.3 Row-compliance tests for K4 (extended)

| Setting | Test |
|---|---|
| `k4_write[g] = 0` | the lasting state is invariant to his group-g targets; **never reported as (i)** |
| (i) | lasting state invariant to his covered targets; every per-moment weight invariant to his covered inputs; keys and forgetting rates **may** vary |
| (i), rates / codes / retention masked | as (i), and those quantities also invariant |
| (ii-a), (ii-b) | lasting state invariant to his covered inputs; under (ii-b), record births may vary |
| **(iii)-kept** | the lasting state equals that of a run with his covered groups removed from every input, her recorded signals kept. **Reported with the label "narrower than (iii)"** |
| **(iii)-excluded** | as (iii)-kept, **and** the lasting state is invariant to every target and every write-context input of hers; her recorded signals enter only the read context c |
| D172 | c_w ≡ c bitwise (EF1 T31); no second pass |

#### 5.6.4 The K4 phase

1. **The last 20 % of every candidate full run** (main settings and nesting arms alike).
2. **Only streams born after the phase starts** draw a strict reading (§3.2).
3. **Equal shares:** D172 0.25; (i) 0.25; (ii) 0.25 (split (ii-a) / (ii-b) at 0.125 each where births exist: EF1 store on); (iii) 0.25 (split **(iii)-kept / (iii)-excluded at 0.125 each**). Scope uniform over the three under (i)–(iii).
4. **Broader modifiers only inside the phase:** a born stream carries one with p = 0.2, uniformly over those its entrant and reading admit. Outside the phase, `k4_words_input` is on and `k4_write[words]` is 1; the whole-run `k4_write` draws cover face, head and voice only.
5. **c_w by per-stream selection** for every entrant without a shadow state (EF1, EF5, EF6 at (i)/(ii)/(iii)-kept, EF4 at (i)/(ii)): c_w is computed for the whole batch on phase steps and selected per stream with `torch.where`, at full-batch utilisation (CCEF2 F5). **Sub-batching stays** only where a shadow state is computed: EF2's write stream, EF4's (iii) as written, EE3, EE4 at (iii). v5's sub-batch utilisation risk disappears for the c_w entrants.

#### 5.6.5 The bias run (kept from v5, re-priced)

- **EF1-C** trains once more with the phase's draw applied at **every stream birth from step 0**, at the phase's relative cost (≈ 1.1–1.3× its run with per-stream selection).
- Its per-reading dev and test losses are compared with the phase-trained EF1-C, paired by stream.
- **Every reported strict-reading cost, in every entrant, carries the sentence:** "measured under a 20 % phase with equal shares on streams born in it; on EF1-C the phase changed the cost of reading R by X (whole-run against phase), with its interval".
- **Never cut.**

**Fairness:** a strict reading is compared only between two entrants that both pass its compliance test, paired by stream; **reported, never used to rank across families.**

### 5.7 ϑ_N: `need_acts_stored`

| Row | Levels | Every entrant | Training |
|---|---|---|---|
| `need_acts_stored` (ϑ_N) | her realised act; her need-free act (efference copy); a mix | `lived`'s source for her rows (EF1, EF4, EF5, EF6); her stream in the write stream (EF2) | **not trainable**: on Seamless realised = need-free |
| `self_write` (adjacent) | {0, ½, 1} at (0.4, 0.2, 0.4) | the factor in m on her rows (once) | drawn; in u |
| `need_query` (adjacent) | need enters the read query only | G_need, zero and frozen in every entrant | — |

**No entrant has a generator of her own acts**, so **ϑ_N changes nothing in any entrant** until a body port and an act generator exist (every file says so). EF6 adds that it would have an effect live only if the engine supplied her need-free act stream from outside the operation. Nothing is defaulted, so nothing leans.

### 5.8 `own.time`: whether she runs while he is away

**On record:** "whether she runs (and for how many minutes a day) while he is away" (Report 37); only the self-caused part of slow clocks belongs at it (CCH3); a separate row from `mourn.drains`.

| Coordinate | Levels | Training |
|---|---|---|
| `absence_clock` | **raw**; **warped** (α·Δt, α the operator's); **stopped** (0) | raw under the gap law; the zero-gap draw trains "stopped"; "warped" is in distribution while α·Δt stays in [10 s, 1 day]. Not an input |
| `absence_clock.sensed` | κ's log δt carries the raw elapsed time, or the clock's Δt | the two coincide in training; both offered live |
| **`gap_replay`** (EF1 store; replaces v5's `gap_steps`) | **off** / **on** (as written: g_t = 0 on gaps when off; g = sigmoid(a_g + b_g log(Δt^clock + 0.01 s)) learned when on) | drawn ½ / ½ in u (as written) |
| **`gap_replay` budget** (CCEF3 EF1-m5; restores Report 37's "how many minutes") | a cap on g at **{0, ¼, ½, 1}**; g stays learned below the cap | drawn at equal shares on store-on streams with `gap_replay = on` [owed: not named in EG1's row] |

- **v5's n_gap ∈ {0, 1, 8, 32} is withdrawn** from §2.2, §3.7, §3.12 and §6 of v5: EF1 made a gap one step, so replay is a function of the clock's Δt alone (EF1 T34).

| Entrant | What the clock reaches over a gap, as written | Placement facts (not decided) |
|---|---|---|
| EF1-S | decays of M − W₀ and S at rates held from the last frame | — |
| EF1-C | forgetting of Λ − Λ₀ and the means | — |
| EF1 store | forgetting, standing ages, hazards; replay on the gap as one step (g, φ^R) | the amount she re-lives during an absence is learned from sampled gaps, which carry no information about her running; the budget coordinate is the operator's |
| EF4 | forgetting of η | after a long absence every count is lighter, so **new causes open more easily** on return |
| EF5 | the OU step and Ā's relaxation | changeable associations lose content fastest over an absence |
| EF6 | retention only; **no TD write on a gap step or on the first step after it** (the transition across a gap is never bootstrapped) | — |
| EF2 | ageing of windows, values **and coverage** | coverage relaxing over an absence **reopens plasticity** |
| GRU, GDN | only through log δt in κ | — |
| Mamba-2 | Δ from the input, including log δt | — |
| TXL, WST | rotary positions on elapsed seconds | — |

The decoder's known inputs κ_D still omit the gap flag and log δt, so an effect of absence must pass through the state, where `absence_clock` acts.

### 5.9 `mourn.drains`: `partner_drain`, its object and scope; not drawn

**On record:** "may mourning lower yearning itself, or only move it in time?" (round T); its neutral place is "every memory and coefficient specific to him, at every level" (CCI3), "posterior and sites together" (round CJ).

**`partner_drain`:** an extra decay e^{−d·Δt_gap} on gap steps only, on its object; **d ∈ {none, a configured rate, full (back to the population value)}**. `partner_maps` (`partner_memories` in EF2) ∈ {one; one per partner over the shared population state}. `partner_drain_scope` and entrant sub-rows have **no default**.

| Entrant | Object of his alone | Object that mixes (labelled) | Sub-rows |
|---|---|---|---|
| EF1 | per partner: his whole lived part; `maps = two`: his seat's map; store: records tagged with him | one map: the lived part of the other-person rows, which also drains what his seat wrote there about her | `keep_vs_drain` |
| EF4 | per partner: his whole pool of causes | one pool: `partner_drain_scope` ∈ {other-person rows (his causes exist, emptied of what he did); other-person rows and context rows (counts), which **lets his causes be reopened as new**} | — |
| EF5 | per partner: (M, A) | one map: M − W₀ on the other-person rows | **`drain_changeability` ∈ {yes, no}**: "yes" is the record's neutral scope (CCI3), "no" is narrower (keeps how changeable he proved while forgetting what he did) (CCEF3 EF5-m3) |
| EF6 | per partner: (M, V) | one map: the other-person rows; bootstrapping is row-local, so a drain never travels into her rows through later targets | — |
| EF2 | M^• at layer 0 and his window entries | scope "his store at every layer"; scope adding M^∘ − M^∘₀ | the drain **also lowers his coverage, so his old addresses become plastic again** |
| GRU, Mamba-2, GDN, TXL, WST | **none**: nothing in a single shared state is his alone | — | — |

**Training: not drawn in any main run, for every entrant; d = none** (CCEE3 G4). On Seamless the same partner returns after every gap, so a drawn drain teaches the weights to undo it. **Arm `drain_trained`** (EF2) measures compensation at gate scale. Live, the drain returns its object toward the population state every training stream starts in, so the drained state is in distribution.

### 5.10 `seek.forecast`, L27 and the handles to Claude

- **No entrant scores, ranks or chooses an act.** No training row exists. `send_snippets`, K9 and Q36 are untouched. **No new fixed text for Claude.**
- **EF6 is one linear head away from valuing her acts** (successor features with a weight vector are GPI's machinery). **v6 adds two harness items** (CCEF3 §7.5) [P-EG3 "the structural `seek.forecast` guard"]:
  1. **Code test T-SF:** no module outside the decoder consumes any linear functional of M or V; no gradient reaches the keys from any act-selection or draft-scoring path. Applied to every entrant, EF6 first.
  2. **Handle row "R1-effect in EF6":** w·M at her counterfactual key; sits at `seek.forecast` / L27; **not proposed, not wired.**
  3. **A note beside the switch, not a decision:** if `seek.forecast` is ever set on, its neutral "off" form on record (the separable or interventional direct effect, rounds CF–CH) must be computable in the entrant before "on" is wired.
- EB6 §7.2's handle forms stay as they are.

### 5.11 Other operator rows in the files

| Row | Entrant | Levels, as written | v6 | Training |
|---|---|---|---|---|
| `ring_seconds` | EF1 store | {∞, 409.6, 64} | as written; a live value inside the trained range is one of the operator's choices, named, not chosen (CCEF2 EF1-minor 3) | equal shares |
| **`store_persistence` ψ** | EF1 store | **as written in EF1: "the share of the store carried across sessions (live)"**, ψ_s ∈ {0, .1, .25, .5, 1} | **EE2's definition binds** (CCEF2 EF1-S3): at each interaction start after the first, the store is **cleared with probability ψ**; drawn {0, 0.1, 0.25, 0.5, 1} at equal shares, in u; rule 4's store-loss test uses ψ = 1 at evaluation | [P-EG1] "ψ as EE2's" |
| `partner_maps` / `partner_memories` | all | one / per partner | as written, no default | identical on Seamless |
| `map_rebuild` / `memory_rebuild` | EF1, EF4, EF5, EF6 / EF2 | live only | an upgrade operation, not a stream setting | n/a |
| `gamma_rate_bounds`, `slow_rate_bounds` | EF1-S, EE4 | live only | folded into the permanence floor (§4.6) | — |

### 5.12 Every switch on the operator's open list: one row each, all levels, none default or chosen

Levels are as recorded in the open list and its context notes. "No place" means no entrant has a quantity the switch could act on (no need state that acts, no act choice); nothing leans on it. A new entrant that gives a switch a place fills its row through §11.

| Switch | Levels (as recorded) | Where it acts in the entrants | Training |
|---|---|---|---|
| **The singular evening: `innovation_bound`** | off; learned; dilute at 8, 4, 2; `discount` at ℓ (labelled, not drawn) | ς or the data clip in every entrant (§5.1) | drawn, 0.2 each |
| **`keep_singular`** | unset; level {low, mid, high} × budget {small, mid, large}; criterion {common, own}; `keep.decay` {ages, exempt}; EF1 `hold` {off, on}; EF4 `keep_stat` {z, birth}; EF5 `keep_changeability` {lower, unchanged}; EF6 `keep_statistic` {whole, present, common}; EF6 `keep_spread` {once, n-fold} (owed) | §5.2 | drawn |
| `keep_vs_drain` | exempt; reaches | §5.3 | live only |
| **Permanence floor** | none; 1 h; 10 min | §4.6 | drawn |
| `keep_vs_floor` | exempt; reaches | §4.6 | drawn where both set |
| **Erasing or overlaying** | erase; overlay; per entrant through `hold`, `store`, keep, `cause_birth`; "keep an archive when absorbing" (named) | §5.5 | — |
| **`cause_birth`** | learned; erase; overlay at A | EF4 only | drawn (pending EG2's erase side) |
| **K4 and its readings** | D172; (i); (ii-a); (ii-b); (iii)-kept (narrower); (iii)-excluded (faithful on data); broader: rates, recall, codes, retention masked, `k4_evidence`, `k4_words_input = off`, `k4_write[words] = 0`; `k4_pretraining_scope` {lived; lived and population}; `k4_scope` {face; face + head; face + head + voice}; `k4_write` per group {0, ½, 1} | §5.6 | K4 phase; pretraining scope by own runs |
| K4's word clause | w-L; w-V (both met at factor 1 here); factor 0 broader | §5.6.1 | — |
| **K4b** | as recorded (conditioning allowed; optimising and learning not); replaced by D172 | coincides with `k4_write` at 0 with his groups still conditioning c, in every entrant | as `k4_write` |
| **ϑ_N** | realised; need-free; mix | `lived`'s source; **no effect** (no act generator) | not trainable |
| **`own.time`** | `absence_clock` raw / warped / stopped; `.sensed` raw / clock; `gap_replay` off / on; budget {0, ¼, ½, 1} | §5.8 | raw; `gap_replay` drawn |
| **`mourn.drains`** | `partner_drain` none / configured rate / full; `partner_maps` one / per partner; `partner_drain_scope` per entrant; `drain_changeability` yes / no | §5.9 | not drawn |
| **`ache.ages`** | urgency grows with how long a deficit lasts / does not | **no place** (no need state acts). EF1's `ages` concerns store records, not this switch | — |
| **`seek.forecast`** | off (the separable or interventional direct effect); on (the total effect) | **no place**; EF6 closest; guard and handle row (§5.10) | — |
| **L25, L27** | L25 as recorded / narrowed; L27 off / on | **no place** | — |
| **`hostile.binds`** | off / on; scope clauses: whether his comfort relieving strain he caused counts; whether need his harm caused counts | **no place** | — |
| **`bond.any`** | off / on | **no place** | — |
| **`detach`** | off / on; readings of what it reads (his answers; his live share; his affection toward her) | **no place** | — |
| **`letgo.operator`** (and `letgo.floor`) | off / on | **no place** | — |
| **`protest.valued`** | off / on | **no place** | — |
| **`attn.feeds`** | off / on | **no place** | — |
| **`omission.stings`** | off / on; stance rows on record: missing at random; not missing at random (exponential tilt); the compensator-in-the-write row; three rows on where non-arrival enters (written state, beliefs only, evidence only) | **no row acts on it.** Placement only: in every entrant, presence and `vad_live` are recorded channels written like any other, and a masked channel writes nothing (presence 0); no level is drawn | — |
| **K9 / Q36** | as recorded (a separate appraisal channel would need a fixed prompt for a second Claude pass) | untouched; no handle wired | — |
| **`send_snippets`** | as recorded | untouched | — |
| **Habit exponents** (the curiosity and need exponents; the retention exponent ϑ_R) | each open, no value | **no place** (no act generator, no habit) | — |
| **`disclose.valued`** | off / on | **no place** | — |
| **The prior pull on means** | on / off | **no operator row is wired.** Placement: every lived quantity relaxes toward the population (W₀, Λ₀, A₀, V₀) at learned rates; the permanence floor is the nearest operator handle. Whether the recorded pull is that floor or a separate coordinate is not decided | — |
| **Guests' templates** | as recorded (how a guest's face is read and whether a template is learned for him) | **no enrolment in any entrant**; placement: `partner_maps` and the partner tag | — |
| `depth.zero_sum`, `depth.falls` | off / on each | **no place** | — |
| `hurt.avoid`, `repay.binds`, `words.return`, `favour.charge` | off / on each | **no place** | — |
| G.reference, G.clock, visible flush, holding-primes (built in or learned) | as recorded | **no place** | — |
| How strict the not-harm test should be | strict / lenient | **no place** | — |
| AB4's return window for a late gift | as recorded (a fixed window or a coin-estimated discount) | **no place** | — |
| The 2 % lever bar in the first months | per year / from the second quarter on | **no place** | — |
| The closing certainty (round AI) | as recorded (0.99 in AI1; the operator's exchange rate) | **no place** | — |
| Whether a partner who looks but has stopped tracking her may feed her; whether recalling him slows the bond's leak; whether reliable care earns him more of her; whether a cold man who understands her feeds the bond | yes / no each | **no place** | — |
| IS-9's "world" (a recorded reading, not a switch; axes 𝔡, 𝔳, 𝔟) | its cells as recorded | **no place** | — |
| LOW-PAST | its two wordings | **no place** | — |

---

## 6. Row-compliance tests and code tests (run before any training)

**A row whose test fails is reported "not implemented" for that entrant, never as a reading.**

| Setting or item | Test |
|---|---|
| **`innovation_bound = off`** | **G1 invariance (§4.1)**: every per-moment weight invariant to the written moment's own target and innovation; and no fixed function caps one moment's content |
| off and caps, content-selecting gates | **T-G2 (§4.2)**: flagged entries at γ̄; free at learned; γ = 1 only under keep |
| dilute at ℓ | influence monotone in the standardised size and capped at ℓ (the Huber profile) |
| keep with a cap | a moment crossing the criterion writes its **unclipped** content at the keep gain whatever ℓ is; a moment below is capped; the keep test reads the raw innovation |
| `keep.decay = exempt` | kept content invariant to Δt over a gap; under `ages` it decays at the entrant's learned rate |
| `keep_vs_floor` | exempt: kept content invariant to the floor's rate; reaches: it decays at least at it |
| `cause_birth = erase` | **T-CB**: the write responsibility invariant to y; births ≤ the α_floor limit |
| EF5 `keep_changeability = unchanged` | dA = 0 on the kept entry |
| K4 readings | §5.6.3, including both (iii) forms |
| `self_write = 0` | lasting state invariant to her own write targets |
| `seek.forecast` | **T-SF (§5.10)** |
| EF1 numerical | T23 and T28 with π ∈ {0, 10⁸} in fp32, gradients finite, for `kalman_joint` (CCEF2 EF1-S1; CCEF1 EF1-m1); T26′ (the additive (2C) form equals the subtraction form in fp64 to 10⁻¹², finite in fp32 at πΣ̄ up to 10⁸; CCEF1 EF1-S1); T27 bit for bit; T24 live = training schedule; **T39 live store parity** at a random phase offset (CCEF2 EF1-minor 4) [P-EG1] |
| EF2 | T-K1…T-K9; T-K5 on the installed kernel with q and k normalisation off and gates in fp32 (CCEF2 EF2-minor 1) [P-EG5] |
| EF4 | T2 (with per-closing pooled responsibilities, so it holds exactly; CCEF1 EF4-m1) and T24 imported (CCEF2) [P-EG2] |
| EF5 | V1–V7; δ₂ = κ(Z² − 1) and w₂ = κ at the Riccati fixed point (CCEF1 EF5-S1) [P-EG4] |
| EF6 | T1–T16; mean z² = 1 per discount on an i.i.d. stream (CCEF1 EF6-S1) [P-EG3] |
| Shared | leak test (including the common keep flag: it uses Y_{t+0.1 s} only for a write at or after t + 0.1 s); "first step after reset finite"; "gap = one step" (T12 with replay off; T34 with replay on) |

---

## 7. The cross-family comparison slice

For cross-family and baseline comparisons, every evaluation stream is scored a second time with every row that **restricts what an entrant may write, keep or read** set to its unrestricted value. Rows that are not restrictions stay at their shared draw.

| Row | Slice value | Why |
|---|---|---|
| `k4_write` (all groups), `k4_words_input` | 1, on | baselines always read and learn from him |
| K4 reading; broader modifiers; (iii) forms | D172; none | the only reading baselines can represent |
| `self_write` | 1 | as above, for her |
| `keep_singular` (and hold, sub-rows) | unset | baselines have no keep |
| **Permanence floor**; `keep_vs_floor` | **none**; n/a | a floor restricts what is kept (CCEF3 m4) |
| `partner_drain` | none | not drawn anyway |
| EF1 store: ψ, `ring_seconds`, **`gap_replay`** | ψ = 0 (EE2's definition: the store is never cleared), ∞, **`gap_replay = off`** | a baseline carries its state across a gap without computing during it. **Ruled neutral by CCEF3 m7**; EF1 store is also reported at its training mixture, side by side |
| `innovation_bound` | the shared per-stream draw, **every level side by side**, on unclipped targets | the data clip is representable by every entrant |
| `cause_birth` | the shared per-stream draw, every level side by side | it is EF4's own; baselines are unaffected |
| `absence_clock` | raw | as in training |

- **Within a family,** the primary metric stays the training mixture, reported at every level of every row.
- The slice is a second scoring pass with u overwritten: ≈ 0.3–0.6 GPU-hours in all.
- **The 60–120-s band** is scored on the slice as well, reported only.

---

## 8. Budget and run order, re-priced for three picks (one 24-GB GPU)

### 8.1 Per-epoch figures and peaks (CCEF2 F6, F7; the files'; estimates, not measured)

| Entrant | B | h per epoch | Peak GB |
|---|---|---|---|
| GRU | 256 | 0.4–1.0 | < 4 |
| Mamba-2; GDN; TXL; WST | 256 / per session | 0.3–0.6; 0.3–0.6; 0.5–1.0; 1–2 | < 6–16 |
| EF1-S | 64 | 1.7–3.0 | ≈ 9 |
| EF1-C | 64 | 2.8–4.7 | 10–14 |
| EF1 C/slot | 64 | 2.0–3.5 | — |
| GDN-λ/γ; GDN-κ; EB1 | 64 | 1.4–2.4; 2.5–4.2; 0.5–0.8 | ≤ 14 |
| EF1 store A0, A4 | 64 (48 in the phase and long run) | 4.5–8 | 16–18.5; **≈ 20.5 in a strict reading at B = 64**, so B = 48 there |
| EF1 store A1′ | 64 | 0.5–0.8 | — |
| **EF4** | 64 | 2.4–4.2 | 12–14 (14–16 at L = 1,200) |
| **EF2** (write pass on strict streams) | 128 | 1.0–2.2 | 2–4 |
| **EF6** | 64 | 1.8–3.2 | 8–9 (10–11 at L = 1,200) |
| EF5 (second wave) | 64 | 2.2–3.8 | 10 compiled, 15 eager; ≈ 20 eager at L = 1,200 |

### 8.2 The first wave: EF1, EF4 inside EF1, and a third pick priced both ways

**The third slot is not filled here.** CCEF1 and CCEF2 propose EF2; CCEF3 proposes EF6. Both options are priced in full; the choice is the critics' to propose and the operator's to make.

| Phase | What | Third = EF2 | Third = EF6 |
|---|---|---|---|
| **0. Preparation and tests** | caches; live-rebuilt text; statistics; eval-session count (≥ 2 interactions; `v3_split` fallback below 60); leak test; every unit and compliance test of §6 (EF1 T1–T39 with S1's cases; EF4's T2 and T24; G1, T-G2, T-CB, T-SF; both (iii) forms); NaN guards; τ pre-runs | 2–3 (with EF2's T-K set) | 2–3 (with EF6's T1–T16) |
| **1. GRU gate** | 2 seeds × 2 lrs; β check; fixes β for every entrant | 0.3–0.4 | 0.3–0.4 |
| **2. Gates** | EF1 map 30 runs (3–7.5); EF1 store 9 runs (2.7–4.5); EF4 ≈ 12 runs with `cause_birth` drawn (1.8–3.0); K4-phase gates (0.6–1.5); general baselines (0.3–0.6); **third:** EF2 ≈ 20 runs with N-kdn (1.5–2.8) / EF6 ≈ 14 runs plus the band-off run (1.7–2.9) | ≈ 10–20 | ≈ 10–20 |
| **3. Full runs, 1 seed, 1 epoch** | GRU (0.4–1); **EF1 map** S, C, C/slot, the better GDN-λ/γ, GDN-κ, EB1, ν = ∞ (13.7–23.3); **EF4**, no births, prior-only, with C/slot shared (7.2–12.6); Mamba-2, GDN, TXL, WST (2.1–4.2); **third:** EF2, N-plain, N-kdn, N-window, N-lin, N-count-off, N-full (9–15) / EF6, N1, N2, N3, N4 (7.7–13.8) + **EF6-C** (2.0–3.5, its nesting C/slot shared) + band training in the EF6/N1 pair (≈ 1) | ≈ 32–56 | ≈ 34–59 |
| **3′. K4 phase** | last 20 %, streams born in it; c_w by per-stream selection; EF4's (iii) sub-batch; EF2's write stream sub-batched at ×1.5 | ≈ 2–4 | ≈ 2–4 |
| **3″. Bias run** | EF1-C, readings drawn at every birth from step 0, ≈ 1.1–1.3× | ≈ 3.5–6 | ≈ 3.5–6 |
| **4. Extras off** | EF2 with L_code, L_ker off; EF1, EF4 and EF6 add no term | 1–2.2 | 0 |
| **5. Seeds (2 more)** | the two best candidates' main settings and nesting arms, the GRU, the best general baseline | ≈ 17–30 | ≈ 17–30 |
| **6. Paired long runs (L = 1,200)** | EF1-S with EB1; **EF4 with C/slot (booked, CCEF2 EF4-S1)**; the GRU (7–13); **third:** EF2 with N-plain (1.5–3, CCEF2 EF2-minor 5) / EF6 with N1 (2.2–3.8) | ≈ 8.5–16 | ≈ 9–17 |
| **7. Evaluation** | EB6 §6.1; every level of every row within family; the slice; the 60–120-s band and the carry metric; both (iii) forms with the bias sentence; keep codes × criteria × decay × floor; `cause_birth` levels; the recurrence slice; calibration and PIT by key support | ≈ 6.5–10 | ≈ 6.5–10 |
| **Total** | | **≈ 83–148, central ≈ 115 GPU-hours (≈ 4.8 days)** | **≈ 84–149, central ≈ 117 (≈ 4.9 days)** |
| **Lean** | seeds for the single best candidate, its nesting arm and the GRU only (−8–15); no EF1 store gate (−2.7–4.5) | **≈ 72–128, central ≈ 100** | **≈ 74–130, central ≈ 102** |

### 8.3 Reconciliation with CCEF2 §5 (81–144, central ≈ 110) and the other critics

| Item | CCEF2 §5 | v6 | Difference and why |
|---|---|---|---|
| Phase 0 | 2–2.5 | 2–3 | + the G1, T-G2, T-CB, T-SF and (iii)-form tests |
| Gates | 10–20 | 10–20 | the same; EF4's gate now draws `cause_birth` (cost 0); EE2's arms without code dropped |
| Full runs, third = EF2 | 32–56 | 32–56 | the same |
| Full runs, third = EF6 | — | 34–59 | EF6 family + EF6-C (EG3's main arm) + band training |
| K4 phase | 2–5 | 2–4 | per-stream selection; streams born in the phase only |
| Bias run | 3.5–6 | 3.5–6 | the same |
| Extras off | 1–2.2 | 1–2.2 / 0 | EF6 adds no term |
| Seeds | 17–30 | 17–30 | the same |
| Long runs | 7–13 | 8.5–16 / 9–17 | **+ the third's paired long run**, which CCEF2 itself asks for in EF2-minor 5 and which EF6's own plan books |
| Evaluation | 6–9 | 6.5–10 | + the band, the carry metric, (iii)'s two forms, `cause_birth` levels |
| **Total central** | ≈ 110 | ≈ 115 / 117 | **+5–7**, all from items CCEF2 asked for or that the EG brief adds |

- **Against CCEF1 (≈ 100 central, EF2 third, EF4 as a second-wave EF1 arm):** v6 books EF4 in the first wave with its long run, which CCEF2 and CCEF3 ask for; CCEF1's lean figure (≈ 92) corresponds to v6's lean with EF4's long run moved to the reserve.
- **Against v5 (≈ 120 central):** EF4 replaces EE2's full runs (−4); per-stream selection lowers the K4 phase (−1–3); the long runs grow by the third's pair.
- **At 3 epochs every figure here would nearly triple.**

### 8.4 Reserve triggers and the cut order (fixed in advance)

**Pre-registered triggers, from a reserve of ≈ 15 GPU-hours** (each file's own, as written):
- 2 more GDN-κ seeds if EF1-C's margin lies within 3× its seed SD (+5–8.4);
- `maps = two` in EF1 if the gate's seat overlap is > 0.2 (+1.7–3);
- the two-rate and trace arms if S's saturated share is alive (+3.4–6);
- EF1-C at L = 1,200 if its slow rates move > 2× at the gate (+2.8–4.7);
- EF4's `mix_var = off` full run by its trigger (+2.4–4.2); `score_lik = student` replaces the Gaussian if more than 50 % of births receive no further evidence within 60 s (EF4's pre-registered rule; cost 0);
- third = EF6: `nstep = ring`, `trace`, `spread = occupancy` on EF6's own triggers (+1.8–3.5 each);
- **the EF1 store's full runs** (A0, A4, A1′; ≈ 9.5–16.8) **only if the gate shows A0 over A2 by more than the GRU's seed spread** (CCEF2 §5). This exceeds the reserve: if it fires, it takes the **first slot of the second wave**, not the reserve.

**Cut order if measured step times exceed §8.1's tops by more than 30 %:**
1. the third pick's paired long run;
2. the third pick's second and third seeds (its seed term then comes from the GRU, and the report says so);
3. the third pick's non-decisive full runs (EF2: N-full; EF6: N4);
4. WST's full run (TXL stays);
5. the EF1 store gate.

**Never cut:** phase 0's tests; the bias run; the slice scoring; evaluation at every level of every row; the 60–120-s band's scoring; EF4's `cause_birth` levels.

### 8.5 Run order, in one list

1. **Phase 0.** Nothing trains until every test of §6 passes. A failing row is reported "not implemented" for that entrant.
2. **GRU gate** with the β check; β is fixed for every entrant.
3. **Gates:**
   - **if the third is EF2:** EF2's gate first (existing kernels; the fastest end-to-end check of the harness), then EF1's map gate;
   - **if the third is EF6:** EF1's map gate first (it exercises the schedule, ring and `lived` that EF4 imports), then EF6's gate (no ring; compiled per 25-step segment);
   - then **EF4's gate after EF1's C/slot passes** (T2 imports it); then **EF1's store gate after EF1-C passes**, timing the LU solve at B = 48 in the phase; then the general baselines' gates.
4. **Full runs:** GRU → EF1 (C, S, GDN-κ, the better GDN, C/slot, EB1, ν = ∞) → the bias run → EF4 (EF4, no births, prior-only) → the third's family (EF2 → N-plain → N-kdn → N-window → N-lin → N-count-off → N-full; or EF6-C → EF6 → N1 → N2 → N3 → N4) → Mamba-2, GDN, TXL, WST. **The K4 phase applies to streams born in each run's last 20 %.**
5. Extras off; seeds; paired long runs.
6. **Evaluation** on `eval_disjoint` test, after all selection on dev: the mixture within family at every level, the slice across families, the band and the carry metric beside them.
7. **Second wave, by the first wave's results:** the unpicked of EF2 and EF6 (≈ 20–34 or 21–37); the EF1 store's full runs if their gate margin holds (≈ 19–34 with a seed and the long run at L = 1,208); EF5 with EG4's repairs and `vol_pe = log` (≈ 21–36); EE3 when its kernel exists (eager 20–35); EE4 lean with its tanh repair (16–24).
   - **Substitution:** if EF4 fails its gate, EF1's store (EE2 reduced) takes its place; if the third pick fails its gate, the other third takes its place.

### 8.6 Runs the operator may request (not in any budget)

- **`k4_pretraining_scope = lived and population`:** EF1-S, EF1-C and the GRU retrained with `w_other_face` (and separately `w_other_words`) at 0 on every stream: ≈ 2–5 GPU-hours per entrant per group.
- **Whole-run K4 sampling** for every candidate instead of the phase: about +10–30 % on each candidate's full runs with per-stream selection (more for EF2's write stream).
- **A trained "keep an archive when absorbing" criterion** for EF1's store: one more criterion value, no extra run.
- **A second epoch** for the final pick, by §2.2's trigger.

---

## 9. Decision rules (fixed before training)

1. **Gate:** stable (no NaN; state norm within 10× over the longest chained stream); competitive (dev L_pred at 0.5–3 s within the GRU's two-seed spread); alive (each file's own statistics: EF2's ‖V − V₀‖_F and ρ_amp over the stream's whole history (CCEF2 EF2-minor 4); EF4's cause counts, births per lived minute in (10⁻³, 10), **births at recurrences** (a cause chosen again after ≥ 60 s; CCEF2 EF4-S1) and fewer than K − 4 live causes; EF6's discount spread and key entropy and support (CCEF1 EF6-m3)). The gate never ranks entrants.
2. **A candidate counts only if it beats its own nesting baseline** (§1.1) on L_pred at 2–30 s on interactions k ≥ 2, by more than both twice the seed SD (the GRU's where single-seed) and the bootstrap 95 % half-width (1,000 person resamples). Otherwise it is scored as that baseline.
3. **Every level of every row, in every family:** the primary within-family metric is computed over the shared per-stream mixture on unclipped targets, and **also reported at every trained level of every row side by side, with no level named a reference**: `innovation_bound`; each keep code, criterion, decay, hold and sub-row; the permanence floor and `keep_vs_floor`; `cause_birth`; each K4 reading and form. A family rule is evaluated at each level separately; a claim holds only where it holds; a sign flip makes the result **level-dependent**, not a win where it lost. The words "headline" and "robustness" are struck everywhere.
4. **Family rules, as each file pre-registered them** (only the level clause replaced by rule 3):
   - **EF1** (§5.4 as written): S against the better of GDN-λ/γ and two-rate; C against GDN-κ; C against S; slot against delta per setting; the store: A0 against A2 at every level, and against A1 and A1′ under the store-loss test **with ψ = 1 at evaluation under EE2's definition** [P-EG1] and under `ring_seconds = 64`; A4 decides whether replay raises certainty; R-off by EE2's rule; R = 2 replaces R = 4 if it loses less than the seed SD.
   - **EF4** (§5.4 as written): against EF1 C/slot; "births matter" against no births; "outcome filing matters" against prior-only filing; "keeps the old beside the new" on the **recurrence slice** against its complement; **each at every `cause_birth` level**.
   - **EF2** (§8 as written): against N-window and N-lin; the claim over EE5 against N-plain; the convex count against KDN's precision by N-kdn; counting by N-count-off on late interactions of long chains. **[P-EG5]: KDN's arm becomes decisive, with a stated rule to choose between the two by data;** the pending rule replaces this line once confirmed.
   - **EF6** (§6.5 as written): against N1; learned discounts against N2; the spread line against N3; `nstep = ring` replaces `td` only if it wins. **[P-EG3]: EF6-C as the main arm beside the averager**, against EF1 C/slot. The band and the carry metric are reported, never in a rule.
   - **EF5** (second wave, §5 as written): against VOL-off; MOD-const; `read = none` decisive for the gain claim (CCEF2 EF5-minor 3); [P-EG4] signed μ by default, μ ≥ 0 as the arm.
5. **Across families:** nothing is averaged; each candidate's margin over the GRU and the best general baseline is reported **on the slice of §7**, at every ℓ level side by side; two candidates are ranked only under rule 2's margin, paired by stream, on the slice.
6. **Strict K4 readings** are reported only for entrants that pass their compliance test, compared only between such entrants, paired by stream, never used to rank across families, each with the bias sentence. **(iii)-kept is always reported with its label "narrower than (iii)".**
7. **Extras off:** a claim that holds only with an extra term is carried by the objective, not by the state. EF6's band training is reported as such (§2.3).
8. **Keep side:** reported at each keep code, per criterion and per decay value, within family; never from the unset half alone.
9. **Ablation predictions** in each file, written before training, are checked as written.
10. **The 60–120-s band and the carry metric** never enter a rule; they are compared only between entrants on the same frames.

---

## 10. Logs (decide nothing)

- **Far-bin filing gradient** (CCEF2 F3): per bin, the share of writes whose key carries gradient (bin 6 closes in the next chunk at decimation 1); EG1's `key_regrad = head` arm is gated if EG1 writes it.
- The share of steps with K_free = 0 in EF4, and the birth mass there (CCEF1 EF4-m3).
- EF5: A at the clamp per level; A's response to Z beyond the 99th percentile at "off" (CCEF3 EF5-S1).
- EF6: V's 99.9th percentile per row group per level (CCEF2 EF6-minor 1); z² per discount.
- EF1: the (2C) clamp share (must be 0 after the additive form); the held share and the share held without a keep trigger; Σβ before normalisation; `cholesky_ex` failure share.
- Content-selecting gates on QC-clean flagged entries at every level; γ̄ per stream.
- The K4 phase's effective share of strict steps (born streams only).
- GPU utilisation per phase.

---

## 11. Entry template v6 (for any new entrant, EG1–EG5 included)

A design enters the harness by filling one row of each line below in its own file. The harness then applies §2–§9 unchanged.

| Row | What the file must state |
|---|---|
| Constants | that it trains to τ_max = 60 s for 1 epoch, under the harness's curriculum |
| `innovation_bound` | where one moment's evidence enters; the reference of z; **where ς enters** (gain, evidence, or squared in a second line); any learned per-moment weight (replaced at off and caps); any fixed bound "off" must reach |
| **G1 route** | every per-moment weight and the context it is read from; that none reads the written moment's own target or innovation at "off" |
| **G2 gate** | any content-selecting gate, and its value on flagged entries at off and caps (γ̄) |
| `keep_singular` | what is kept and from what; **its own statistic**; the map from level (percentile) × budget codes; `keep.decay`; whether accumulated content can be kept; the joint rule with a cap and the unclipped path; any sub-row |
| **G5 coupling** | what a larger moment does to its own persistence at each level |
| **Own bounds rows** | every floor or ceiling on permanence or plasticity, mapped to the **permanence floor**, and its precedence with keep (`keep_vs_floor`, both values coded) |
| `keep_vs_drain` | whether the drain can reach kept content |
| Erasing or overlaying | what a later contradiction does; what survives a revision; any lever (as `cause_birth`), with every level reachable and drawn |
| K4 | how (i), (ii-a)/(ii-b), (iii)-kept and (iii)-excluded are built and at what cost; whether it has births; the word clause; any per-reading quantity broader than the reading, labelled |
| ϑ_N | whether it has a generator of her own acts |
| `own.time` | what the clock reaches over a gap; any computation during an absence (a reading of "she runs"), with a budget coordinate |
| `mourn.drains` | the object of `partner_drain` that is his alone, or why none exists; scopes and sub-rows with no default; not drawn |
| `seek.forecast` | whether any handle could score her acts by their effect on him; the T-SF guard |
| Switches with no place | any switch of §5.12 it gives a place |
| Nesting baseline and budget | the decisive arm (rule 2); full-run, K4-phase and long-run cost at §8.1's rates; peak memory |
| Band | whether it reaches 60–120 s through its state or only the decoder |

---

## 12. Every objection the EF critics made against EF3, with its repair in v6

| Critic | Objection to EF3 (v5) | Repair in v6 | Where |
|---|---|---|---|
| CCEF1 EF3-m1 | v5's equal ℓ shares disagree with EF1's draw (off 0.25, learned 0.15) | equal shares bind; EF1's draw marked owed | §5.1 [P-EG1] |
| CCEF1 EF3-m2 | the [B1] C/slot trigger moves into phase 3; v5's table should say **where ς enters** per entrant (EF5 squares it: min(Z², ℓ²)) | C/slot is a first-wave full run; a "where ς enters" column | §8.2; §5.1 |
| CCEF1 EF6-m3 (repair aimed at EF3) | take EF6's request for a 60–120-s band into the harness for every entrant | the band, reported for every entrant, outside every rule | §2.3 |
| CCEF1 EG6 slot | budget re-priced with this round's picks | §8 | §8 |
| CCEF2 EF3-S1 | the tables misdescribe EF1: no hold, `keep_vs_drain` n/a, erase only, n_gap, ψ, the u layout, EF1's "common" against v5's, keep levels in SD against percentiles | re-tabulated from EF1 as written: hold, `ages`, `keep_vs_drain`, overlay by held entries and store; `gap_replay`; ψ by EE2's definition; u owned by the harness with each entrant's map; `own-surprise`; percentile levels | §1.2, §3.3, §4.4, §5.2, §5.3, §5.5, §5.8, §5.11 |
| CCEF2 EF3-S2 | τ_max and the epoch count are not stated; entrants train to 30 s and 60 s | τ_max = 60 s for every entrant; 1 epoch with a second-epoch trigger for the final pick | §2.1, §2.2 |
| CCEF2 [B1] table | EF1 has hold (omitted for EF1 in v5) | tabulated | §5.2 |
| CCEF2 [B1] table | n_gap superseded by EF1's one-step gap | withdrawn; `gap_replay` and its budget | §5.8 |
| CCEF2 [B1] table | ψ means the opposite in EF1 | EE2's definition binds; EF1 owes it | §5.11 [P-EG1] |
| CCEF2 [B1] table | EF1 books C/slot as a full run (+2.0–3.5) | in phase 3 | §8.2 |
| CCEF2 [B1] table, EF3-minor 3 | EE2's gate lists `key_source`, `map_items`, which have no code | dropped from every gate | §1.2 |
| CCEF2 [B1] table | phase 0 runs only T1–T26; EF1 has T1–T38 and needs T39 | all 38 plus T39, with S1's cases | §6 |
| CCEF2 [B1] table | v5 prices EF1's (iii) as a shadow at ×2; EF1's (iii) is c_w only (≈ ×1.1–1.3) | priced as c_w with per-stream selection | §5.6.2, §8.2 |
| CCEF2 [B2] table | "learned ≡ off" in EF2 is wrong | learned ≠ off in EF2, tabulated | §1.2, §5.1 |
| CCEF2 [B2] table | v5's dilute side for EF2 (H_ℓ at ±ℓ on write inputs) differs from EF2's data clip at ±2ℓ; recommend ±2ℓ | EF2's dilute side is the shared data clip at ±2ℓ | §5.1 |
| CCEF2 [B2] table, EF2-S1 | EF2 samples K4 filters per chunk | readings per stream lifetime, streams born in the phase | §5.6.2 [P-EG5] |
| CCEF2 EF3-minor 1, F4 | the K4 phase starts mid-life, so the compliance test fails on streams alive at the boundary | strict readings, keep codes, floors and `cause_birth` drawn only for streams born after their start | §3.2, §5.6.4 |
| CCEF2 EF3-minor 2, F5 | sub-batching by reading is the wrong tool for c_w entrants | c_w by per-stream `torch.where`; sub-batching only with a shadow state | §5.6.4 |
| CCEF2 EF3-minor 4 | the template lacks "own bounds rows" and the entrant's keep statistic | both rows added; EF5's `volatility_bounds`, EF6's `retention_bounds`, EF4's `cause_birth`, EF1's `gap_replay` tabled | §11, §4.6, §5.5, §5.8 |
| CCEF2 EF3-minor 5, F6 | A0's peak in the phase (≈ 20.5 GB) is not carried | carried, with B = 48 there | §2.4, §8.1 |
| CCEF2 F3 | far-bin keys get no filing gradient at decimation 1; not logged | logged per bin | §10 |
| CCEF2 F7 | per-epoch figures for the new designs | used | §8.1 |
| CCEF2 F8 | the band is feasible as a reported fifth horizon | adopted, trained only in EF6's pair | §2.3 |
| CCEF2 (budget) | the new designs' budgets omit the K4 phase and, in EF5 and EF6, the long run | both priced for every first-wave entrant | §8.2 |
| CCEF2 (sufficiency) | EF4, EF5, EF6 each say "never with a dilute level" and need the unclipped path | G3 binds every entrant; each owes it | §4.3 |
| CCEF2 (fairness) | the slice's residual lean n_gap = 0 becomes `gap_replay = off` | slice value `gap_replay = off` | §7 |
| CCEF3 EF3-S1 | the keep side of EF1 is misrepresented (no hold, `keep.decay` and `keep_vs_drain` n/a, erase only) | re-tabulated, with **hold's criterion stated as always the accumulated deviation** | §5.2, §5.3, §5.5 |
| CCEF3 EF3-S2 | keeping learned gates off the row leans toward diluting at "off"; the "off" test (derivative beyond 10 SD) is too weak | **G1 and G2 as harness rules**; the invariance test replaces the derivative test; γ̄ on flagged entries | §4.1, §4.2, §6 |
| CCEF3 EF3-S3 | the keep code is not one code across files (never-with-dilute in four; EF6 inverted; EF2 ties decay to level); two "common" criteria | **G3 and G4 bind every entrant**; one harness common statistic; files' statistics renamed "own" | §4.3, §4.4, §5.2 |
| CCEF3 EF3-m1 | the (iii) compliance test is narrower than (iii) | two labelled forms, (iii)-kept (narrower) and (iii)-excluded (faithful on data), each with a test, the second as wide as (iii) | §5.6.1, §5.6.3 |
| CCEF3 EF3-m2 | EF2's cells were assumed: learned ≠ off; clip ±2ℓ; the override is on the row | re-tabulated from EF2 §5.3; override value γ̄ pending | §5.1, §4.2 |
| CCEF3 EF3-m3 | `k4_write` and `self_write` at (0.25, 0.25, 0.5) give factor 0 half the streams of factor 1 | (0.4, 0.2, 0.4) | §3.1 |
| CCEF3 EF3-m4 | three names for one row, three precedences with keep | **one permanence-floor row** with `keep_vs_floor`, no default; slice value none | §4.6, §7 |
| CCEF3 EF3-m5 | `gap_steps` superseded; the "how many minutes" coordinate of `own.time` lost | `gap_replay` budget {0, ¼, ½, 1}, drawn at equal shares | §5.8 |
| CCEF3 EF3-m6 | EF4–EF6 bring new rows to be entered through the template | `cause_birth`, `keep_stat`; `keep_changeability`, `drain_changeability`, `volatility_bounds`; `keep_statistic`, `retention_bounds`, `keep_spread` | §4.6, §5.2, §5.5, §5.9 |
| CCEF3 EF3-m7 | the slice value n_gap = 0 (ruled neutral) | kept as `gap_replay = off`, with EF1 store also at its mixture | §7 |
| CCEF3 G5 | the table must show how size and persistence couple in each operation | the G5 column | §4.5 |
| CCEF3 (faithfulness table) | `seek.forecast`: EF6's guard to be added | T-SF and the R1-effect handle row | §5.10 |
| CCEF3 (faithfulness table) | erasing or overlaying: EF4's row to be added with §7.3's ruling | `cause_birth` with its erase side, drawn, every level scored | §5.5 |
| CCEF3 (K4 checklist) | EF4's codes and EF6's retention heads under (i) are broader and unlabelled | under (i) from c; "(i), codes masked" and "(i), retention masked" labelled | §5.6.1, §5.6.2 |

---

## 13. What this file decides, and what it does not

**Decided here (harness engineering for the build, not switches):**
- τ_max = 60 s, 1 epoch with its trigger, one curriculum, the batch for A0's phase;
- the 60–120-s band and the carry metric as reported quantities, outside every rule;
- the per-stream draw, equal shares, (0.4, 0.2, 0.4), lifetime starts, and the u layout;
- G1–G5 as harness rules and their tests; one keep code; the common keep statistic; the joint keep-with-cap rule;
- the permanence floor as one row (its levels and `keep_vs_floor` drawn, none chosen);
- the K4 phase on born streams, per-stream selection, the two (iii) forms as labelled forms, the bias run;
- the slice, the budget, the run order, the cut order and the decision rules.

**Not decided:**
- the singular evening: keep or dilute; every level of `innovation_bound`; every keep coordinate and sub-row;
- the permanence floor's level and `keep_vs_floor`; `keep_vs_drain`;
- erasing or overlaying, `cause_birth`, and the archive criterion;
- K4: whether it binds, which reading, which form of (iii), the scope, the pretraining scope; the word clause (met at factor 1 because nothing credits an act, a finding about these operations, not a choice); K4b;
- ϑ_N; `own.time` (its clock, sensing, `gap_replay` and its budget); `mourn.drains` (d, object, scope, `partner_maps`, `drain_changeability`);
- `seek.forecast`, L25, L27; `send_snippets`, K9, Q36; habit exponents; the prior pull on means; guests' templates; `disclose.valued`; `ache.ages`; `hostile.binds`, `bond.any`, `detach`, `letgo.operator`, `protest.valued`, `attn.feeds`, `omission.stings`, and every other switch in §5.12;
- **the third pick** (EF2 or EF6): both are priced; neither is chosen.

**Pending:** every [P-EGn] cell waits on EG1–EG5 as written and their critics; every [owed] cell names a repair the EF critics asked for that no EG brief row names, and the compliance tests report it "not implemented" until it is coded.

No experiments, training or simulations were run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
