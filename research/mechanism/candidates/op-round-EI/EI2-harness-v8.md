# EI2: harness v8. Re-tabulated from EH1–EH5 as written, with EI1 pending, one arm rule, one settings input, the floor read live, the prior pull drawn, the overlay span reaching erase, every door to the forecast handle guarded, the sets re-priced, and an entry template for new fields

Designer EI2, round EI, 2026-12-21. Slot (op-round-EI/00-brief.md, EI2 row): **harness v8, a specification.** It is not an operation, so the three-equation rule does not apply. Every other rule does: nothing named in a mechanism, nothing derived by hand about behaviour, **no operator switch decided**, **no new fixed text for Claude**, no experiments, no final training set chosen.

**Read, in this order:** op-round-EI/00-brief.md; problem-core-operation.md (the 2026-12-21 decision last: the best 2–3 candidates trained on a home desktop with one 24-GB GPU); brief.md (the repository's; `research/mechanism/brief.md` does not exist, as CCEH3 and EH3 also note); report.md: the summary, the open list with every context note (Report 24 §7 through round EH), Report 133; critic-CCEH1, CCEH2 and CCEH3 in full; EH6 (harness v7) in full; EH1–EH5 as written (equations' where-lists, flags, operator rows, u maps, hold support, tests and their numbers, memory, gates, budgets, decision rules, configuration tables). For shapes only: training/data/README.md and training/data/loader.py.

**No data was opened. Nothing was trained, simulated or run.** One private arithmetic script (/tmp/claude-0/EI2/, not evidence) computed the floor's retention columns (§5.8) and the overlay's equal-fit odds (§6.4) from closed forms. Every GPU-hour figure is arithmetic from the files' and critics' stated per-epoch times; none is a measurement.

**How this file tabulates.**
- **Every entrant cell is taken from EH1–EH5 as written.** Where v7 assumed something and the EH file says otherwise, the file wins and v7 is corrected (CCEH2 EH6-S1's table, applied cell by cell).
- **EI1 (code base v4) is written in parallel.** Each change its brief row names is marked **[P-EI1]**. A pending cell does not govern until EI1 is written and its critics confirm it; until then the as-written cell governs, and where a v8 harness rule binds anyway, the cell says so.
- **EI3–EI6 (new fields) are written in parallel.** They enter through the template (§14); their rows are placeholders marked **[P-EI3]…[P-EI6]**.
- A repair an EH critic asked of a file that neither EI1's brief row nor this harness implements is marked **[owed]**, with the critic item. The row-compliance tests (§9) decide what is implemented, whatever a file says: a failing row is reported "not implemented" for that entrant, never as a reading.

---

## 0. What harness v8 changes from v7, in one list

1. **Re-tabulated from EH1–EH5 as written** (§1, §3, §5, §6, §8), with EI1 pending and EI3–EI6 as placeholders. Every stale v7 cell in CCEH2's EH6-S1 table is corrected (§15).
2. **Rule A is the only rule for any arm choice** (§11.2). EH5's two-stage rule is folded in as Rule A's comparison order and cell list; its pooled branch becomes Rule A's global margin; the winner's-curse repair (CCEH1 EH5-m2) is in. **The familywise error is stated** (per comparison, per family, across families). **Cells are never pooled over floor levels or keep criteria** (CCEH3 EH5-S1). Quantities that define what a switch means (`hold_stat`, the z_f form and scale, log1p) are taken out of Rule A and decided by fidelity or calibration, never by loss (CCEH3 S2, ruling 9).
3. **One settings input u ∈ ℝ⁴⁰** (§3.3): v7's 39 slots, the overlay level carried in the overlay slot's value (no slot added for it; CCEH2 J4), one sub-row table per entrant (CCEH2 J4, CCEH3 cells 1–4), and **one new slot: the prior-pull bit**.
4. **The prior pull on means is drawn** (§5.9): a joint (pull, floor) row with five defined cells at equal shares, scored at every rule; an entrant whose stability needs the pull reports pull-off "not implemented"; the plain label stands for those entrants (CCEH3 S1 = H4).
5. **The permanence floor is read live** (§5.8): half-life, one-month and one-year columns per level, and the label "spans the training gap law" (CCEH3 m1 = H5). No level is added or chosen.
6. **The overlay span reaches erase** (§6.4): A_rel log-uniform on [10⁻⁴, 1], four scoring points {10⁻³, 1/16, 1/4, 1} with their equal-fit odds printed, and the diagnostic cell "outcome filing at erase's α" (overlay at A_rel = 10⁻⁶), drawn at a small share and reported beside the row, never a level (CCEH3 EH2-S1).
7. **The guard covers every door to the forecast handle** (§6.9): six named routes, each with its test, per entrant; the cause posterior at a counterfactual code (EH3's second door) included; new entrants must list theirs (CCEH3 EH3-m1).
8. **Trackers:** population until warm is binding on every entrant, the population table is summed from the batch's own trackers at each 10 % checkpoint (no extra pass), the cold sentinel is +∞, never nan (CCEH2 J2, S2); one sentence beside the keep row says what "rare" means before warm (CCEH3 m3).
9. **One TD interface as three shared functions and one test-name registry** (§7, §9.1): `td_evidence` (π only), `err_var` (with `per_hypothesis`), `zf` (EH4's frame form), and a name → content table that every file imports by name (CCEH2 J3; CCEH1 EH6-m2). T-TD3 is rebound to the frame form, and an AR(1) case is added.
10. **The centre column** uses one `vol_centre`, 64 nodes, ν ≥ 1, evaluated at sg(ν); log1p only at dilute levels and only as a labelled arm, never replacing the dilute level's form (CCEH1 EH6-m1; CCEH2 J6; CCEH3 ruling 10).
11. **Checkpointing by boundary term** (§2.4, §12.1): every memory figure states its boundary term; two-level checkpointing for long runs of map entrants, decided by the phase-0 memory test, not by a guess (CCEH2 J1).
12. **Budget re-priced from the files** (§12): blocks P1–P5 (EH1, EH2, EH4's C pair, EH5-P, EH3's arm), the store tier, the harness block and evaluation, every set priced full and lean, **no set chosen**; reconciled with CCEH2's 137/157/165/180 and v7.
13. **The cut order is engineering, fixed here to the last step** (§12.6), including which pick drops if one must: a pre-registered rule, not a question for the operator (CCEH3 m2). The C/slot seeds are never cut (CCEH2 minor 4, made stronger).
14. **The entry template v8** (§14) for entrants on EH1's code base or standing alone as families, with placeholder rows for EI3–EI6 and a pricing formula.
15. **An objection table** (§15) answering every objection CCEH1, CCEH2 and CCEH3 made against EH6, and a second table for the repairs they addressed to other files that the harness binds.

Nothing here changes an entrant's equations.

---

## 1. Entrants

### 1.1 The list (as written, pending, nesting)

| Entrant | Code | As written (EH files) | Pending [P-EI1] (EI1's brief row) | Its own nesting baseline (decisive) |
|---|---|---|---|---|
| **EH1-S** (S, S/slot) | `second = size` | EG1's lines identical; `record_ctx = birth_c` default (keys and weight logits recomputed at closing from the stored birth context, T49′); trackers as state, **cold start, inactive until warm (nan sentinel)**; u mapped to v6's 39 slots (T45) | population-until-warm (J2); per-segment buckets, no host sync (J7); two-level checkpointing for long runs with the boundary term stated and a phase-0 memory test (J1) | better of GDN-λ/γ; two-rate; EB1 |
| **EH1-C** (delta) | `second = cert` | B formed in fp64 from fp64 inputs (T26″); additive (2C); per-row J_eff in four padded buckets (T27′, T56); LU timing plan; `hold_stat` drawn ½ / ½ as an operator sub-row | **the leave-one-out form solved directly where Σ̄_j q_j > 0.99, T26‴** (CCEH1 EH1-S1); `hold_stat` decided by fidelity, not an operator row and not by loss (§5.7) | GDN-κ; ν = ∞ |
| **EH1 C/slot** | `write_form = slot` | per-slot forms; corner of EH2 (C2) and of EH3 (TX21/TX22) | — | C (delta), under Rule A (§11.2) |
| **EH1 td-C/delta** (new join, CCEH1 J1) | `second = cert`, `target = td`, `write_form = delta` | not supported as written | **supported** [P-EI1]; interface smoke only in phase 0; not a pick | EH4-C (at `write_form = slot`) |
| **EH1 store** (EE2 reduced) | `store = on` | fp64 packed rows; T27′, T39; A0 at B = 48 in its K4 phase and long run; +2–4 GPU-h fp64 contingency; store records keep logits only (far-bin weight heads still cut there, logged) | T26‴ applies to its J > 2 rows; A0 at L = 600 under two-level or B = 48 if the phase-0 memory test exceeds 22 GB (CCEH2 EH1-S1) | **A2 ≡ EH1-C** (T27); A1, A1′; A4; R-off |
| **EH1 hold** | hold bit, S and C | by accumulated deviation over **unheld** entries (T54); in C also by certainty gained (T55) | `hold_stat` by fidelity (§5.7) | — |
| **EH2** (cause) | inside EH1 as `second = cause` | fp32 log-posterior table; residual-first likelihood (C26); C2 exact by table bypass; likelihood tempered by w_i (C27); **overlay scale-free α = A_rel(sg N + 1), A_rel ∈ [1/16, 1], scored at 1/16, 1/4, 1** (C28); hold implemented, own bit (C31); two-level checkpointing (C34); in-place c_w ring proposed (C33); **u ∈ ℝ⁴⁰ (z_A owed a slot)** | — (EI1 imports EH2's module behind the interface) | **EE1-C/slot (C2)**; `cause_per = bin`; no births; prior-only filing |
| **EH3** (cause × td; new join of round EH) | `second = cause`, `target = td`, `rows = discounts` | three lines, one cause per moment by construction; TX1–TX26; **`lik_temper = none` as main arm**; z_f **per row at q̄_t** (TX17′); **2-slot `cause_birth`** (learned = all-zero); absolute α_floor at erase; [F1]–[F4] interface assumptions | **hosted as a setting with `lik_temper = phi` as main arm** (CCEH1 EH3-S1); **frame-form z_f at q_{t−1}** with EH4's scale and the running normaliser (CCEH2 EH3-S1); `err_var(per_hypothesis = True)`; EH2's `birth_prior` and `resp_mask` imported (relative floor) | **EH2** (`target = lived`) and **EH4-C** (one cause per slot); EE1-C/slot through either |
| **EH4-C** (main arm) | `second = cert`, `target = td` | EG3's lines identical; **frame-form z_f** (f against the fastest row's outlook at k_{t−1}, the same on all seven rows; TT31, TT38, TT39); `td_evidence` and `err_var` as functions (π only); `boot_noise = pi` a gate arm; B(τ) at a lower envelope; key-route diagnostic (TT32); band in the C pair; hold C and V; (0.4, 0.2, 0.4); TT numbering of its own | **running normaliser for z_f's aleatoric scale and τ₁ ≤ 0.3 s as a gate condition** (CCEH1 EH4-S1, CCEH2 EH4-S1); an **outlook keep form** beside the frame form (CCEH3 EH4-S1); one vol × td module (CCEH1 EH1-m3) | **N1-C** (EH1-C/slot at `target = lived`, trained on the band) |
| EH4-V (averager) | `second = spread`, `target = td` | band by trigger only; seeds by trigger | — | N1-V |
| EH4-A (vol × td) | `second = vol`, `target = td` | [(ς̃Z)² − c_ℓ]; c_ℓ by 32 points, differentiable; hold "not implemented" (TT35) | **one vol × td module, evidence clock at every level, `vol_centre` at sg(ν), 64 points** | EH4-V; VOL-off on td |
| **EH5-V** (vol, lived) | inside EH1 as `second = vol` | c_ℓ by 64 points, differentiable in ν, ν ≥ 1; log1p "replaces" the squared form at dilute levels by rule V5; τ from both seats through a key-only ring `xr` (4,096 × 128 fp64); birth contexts c and c_w on every record; hold own bit (V17); 15 rule cells | **`xr` written in place with a generation counter, fp32 masses rebased per chunk; c_w only in the K4 phase** (CCEH2 EH5-S1); `vol_centre` at sg(ν) | **VOL-off**; MOD-const |
| **EH5-P** (two-tower family) | EE5's code base | arms C (count), K (KDN, mean-field), **F (`kdn_fwd`, moment-matched)**; corrected gains μβ/n*; γ̄ on key-flagged entries only; probe capped at 10⁶; **its own two-stage rule (20 cells, Bonferroni, pooled branch)**; seeds of C, K, F booked never cut; c = 39 wide; `fwd_scan` an untested sequential kernel | — (Rule A here replaces its rule; c widens to 42, §3.3; T-E9 and F's timing in phase 0) | **N-plain**; N-window; N-lin; N-count-off; arm against arm |
| EE3, EE4 | second wave | as v6 | — | as v6 |
| **GRU** | EB6 §5.3 | 1 layer, 512 | — | anchors the seed spread and β |
| **Mamba-2; GDN; TXL; WST** | EB6 §5.3 | as v6 | — | — |
| Floors | EB6 §5.3 | his stream removed; shifted 30 s; interactions reset | — | — |
| **EI3** coupling state | [P-EI3] | not written | — | **EH1 joint map at equal parameters** (the brief's slot); else as its file states |
| **EI4** event model | [P-EI4] | not written | — | EH1 and EH4's discounted futures (the brief's slot) |
| **EI5** internal model of the other | [P-EI5] | not written | — | as its file states (EH1 at equal parameters is the harness's default ask) |
| **EI6** persistence across timescales | [P-EI6] | not written | — | **EH1-S** (the brief's nesting against EH1's size setting); SSMs as the same class |

### 1.2 Supported combinations on EH1's code base

| Setting | `second` | `target` | `rows` | As written in EH1 | v8 |
|---|---|---|---|---|---|
| S, S/slot; C, C/slot | size; cert | lived | bins | supported | supported |
| store | size, cert | lived | bins | supported | supported; T26‴ [P-EI1] |
| cause (EH2) | cause | lived | bins | supported; **hold "not implemented"** | supported; **hold implemented** (EH2 C31 governs; CCEH2 J5, CCEH3 m3) |
| vol (EH5-V) | vol | lived | bins | supported | supported; `xr` in place [P-EI1] |
| td-V | spread | td | discounts | supported | supported |
| td-C | cert | td | discounts | supported through one `td_evidence` | supported through §7's three functions [P-EI1] |
| td-C/delta | cert (delta) | td | discounts | not listed | **supported** [P-EI1] |
| vol × td (EH4-A) | vol | td | discounts | supported; EH1's where-list | **one module, owned by EH4, imported by EH1** [P-EI1] (CCEH1 EH1-m3) |
| cause × td (EH3) | cause | td | discounts | reserved, raises until EH3 lands | **supported once TX1–TX27 pass** [P-EI1]; store refused |
| cause × vol; cause or vol with the store; EH5-P's count inside EH1; td with V and Λ together | — | — | — | refused (four assignments) | refused |

A combination not in this table raises at construction (EH1's test, kept).

### 1.3 Hold support, from the modules (CCEH2 J5: the module governs)

| Setting | Hold as written | v8 |
|---|---|---|
| EH1 S, C (delta, slot) | own bit; deviation; C also certainty (`hold_stat`) | implemented |
| EH2 cause | own bit on future rows; context rows never held (C31) | **implemented** (EH1's table follows) |
| EH3 cause × td | own bit; tracker over unheld entries | implemented |
| EH4-C, EH4-V | own bit (TT35) | implemented |
| EH4-A, EH1 vol × td | raises at construction (TT35); EH1 lists "deviation" | **not implemented** until EH4-A implements it; the bit maps to 0 (EH1's row corrected) |
| EH5-V | own bit (V17) | implemented |
| EH5-P | n/a (reserved columns) | not implemented, mapped to 0 (T-U1) |
| Baselines | — | not representable |
| EI3–EI6 | [P-EI3]…[P-EI6] | through §14 |

---

## 2. Constants for every entrant

### 2.1–2.2 Kept
- **τ_max = 60 s**; loss horizons log-uniform on [0.1, 60] s; **primary metric L_pred at 2–30 s** on interactions k ≥ 2, scored on unclipped targets over the shared per-stream mixture. All five EH files state it.
- **1 epoch** (1.0·10⁸ processed steps) per full run; one pre-registered trigger for a second epoch for the final pick's main arm only.

### 2.3 The 60–120-s band and the carry metric (kept; EH4 §8 hands both to the harness)
- **Band:** a fifth horizon τ ∈ U[60, 120] s on frames with ≥ 120 s left, scored for every entrant, outside the primary metric and every rule except EH4's rule 4 within the C pair. **Trained by default in EH4's C pair and in EH3** (discount entrants); the V pair by trigger. Every other discount entrant's band is labelled "extrapolated in τ". N1-C trained on the band cannot share EH1's C/slot run.
- **Carry:** `carry_metric` as EH4 §8.2 specifies it (reset at the gap to `birth_state()` against carried, first 120 s of interaction k ≥ 2, per gap decade, at τ = 30 s and in the band). Trackers are not reset. Requires `birth_state()` and a pure step in every entrant (test `carry.reset_pass`).

### 2.4 One recipe frame

| Item | Value for every entrant | As written, where different |
|---|---|---|
| Chunk L | 600 steps, state carried and detached | — |
| Batch B | map entrants 64; EH5-P 128; baselines 256 | EH1 A0 at B = 48 in its K4 phase and long run |
| **Checkpointing** | every 25 steps at L = 600; **at L = 1,200: two-level (outer 100, inner 10) for every map entrant whose phase-0 memory test exceeds 20 GB single-level, single-level every 10 otherwise** (CCEH2 J1). The test runs one L = 1,200 chunk in the K4 phase at the entrant's B with `torch.cuda.max_memory_allocated` logged. **The rule is engineering and is fixed before the test**; the budget prices the high end at two-level (+25 % time on those runs) | EH1: every 10 single-level (25–29 GB with versioned contexts); EH2: two-level (C34); EH3, EH4: every 10 (stated to fit); EH5-V: every 10 (does not fit as written) |
| **Memory figures** | every file's table states Peak ≈ (live boundaries) × (state + current ring block + tables) + (segment) × (activations) + L × (per-step outputs) + fixed (EH2's model, generalised by CCEH2 J1) | EH1, EH5-V count the ring once [P-EI1] |
| Curriculum | single interactions for the first 15 % of steps, then chained sessions | — |
| Gap law | Δt_gap = 0 with p = 0.1, else log-uniform on [10 s, 1 day]; a gap is one step | — |
| Optimiser | AdamW, lr ∈ {3·10⁻⁴, 10⁻³} at the gate, cosine, clip 1.0 | — |
| Per-stream rows in code | one compiled path; every per-stream row is a tensor selected by `where`; no Python branch on a per-stream row (H4) | delivered in EH1–EH5 |
| **Host syncs in compiled segments** | none: buckets fixed per segment from the precomputed schedule; device-side minima asserted every 1,000 steps or with `torch._assert_async` (CCEH2 J7) | EH1 `cert_write` asserts and branches per step [P-EI1] |
| **Records' birth logits** | computed from the **fp16-cast** stored context, so stored and recomputed logits are one function of the same numbers (CCEH1 EH1-m1) | [owed: EH1-m1; not in EI1's brief row; tested by `g1.regrad_bitwise`, §9] |

---

## 3. How every row is drawn, given and timed

### 3.1 One draw per stream from the data seed (kept)
Each stream draws every operator row once, at birth, from its data seed, shared by every entrant. Equal shares wherever a row's levels are all trained settings with no default. **`self_write` and `k4_write` per group: {0, ½, 1} at (0.4, 0.2, 0.4)**, in every EH file as written.

### 3.2 Lifetime settings start only with a stream's life (kept)
- Strict K4 readings: only for streams born after the K4 phase starts (the last 20 % of each run).
- Keep codes, hold, the joint (pull, floor) cell, `keep_vs_floor`, `cause_birth` (with the overlay level): only for streams born after the curriculum, for the stream's lifetime.
- The bias run draws its readings at every birth from step 0.

### 3.3 One `OperatorRows` class, layout v8 (u ∈ ℝ⁴⁰)

`harness/rows.py` holds the dataclass, the per-stream draw from the data seed, the encoding to u, the decoding back, and the registry of each entrant's map (`EntrantMap`: code → parameter, rows implemented). Each entrant imports it and keeps only its code-to-parameter map. One layout means one network shape for every entrant.

| Slots | Row | Encoding | Change from v7 |
|---|---|---|---|
| 1 | `self_write` | {0, ½, 1} | — |
| 4 | `k4_write` face, head, voice, words | {0, ½, 1} each | — |
| 1 | `k4_words_input` | bit | — |
| 6 | K4 reading, one-hot | D172, (i), (ii-a), (ii-b), (iii)-kept, (iii)-excluded | — |
| 3 | `k4_scope`, one-hot | face; face + head; face + head + voice | — |
| 4 | broader modifiers | rates masked under (i) (retention masked in td); recall masked under (i); codes masked under (i) (cause); `k4_evidence` | — |
| 3 | singular evening | 1/ℓ (0 at off and learned); the learned bit; the `discount` bit (0 in every budgeted run) | — |
| 8 | keep | keep on; level code {⅓, ⅔, 1}; budget code {⅓, ⅔, 1}; criterion bit (common / own); `keep.decay` bit; hold bit; **sub-row 1**; **sub-row 2** (table below) | meanings per entrant fixed in one table |
| 4 | permanence floor and prior pull | floor-on bit; log-rate code ln(r_min/r_week)/ln(r_hour/r_week) ∈ {0, 0.380, 1}; `keep_vs_floor` bit; **pull-off bit** (1 only with floor-on 0; §5.9) | **+1 slot** |
| 3 | `cause_birth`, one-hot with value | learned ∈ {0, 1}; erase ∈ {0, 1}; **overlay slot carries the level: v = 0.5 + (log₁₀A_rel + 4)/8 ∈ [0.5, 1] for A_rel ∈ [10⁻⁴, 1]; v = 0.25 for the diagnostic cell (A_rel = 10⁻⁶, §6.4)**; 0 when not overlay | z_A carried in the slot's value (CCEH2 J4); EH2's ℝ⁴⁰ and its 40th slot withdrawn |
| 3 | store | `ring_seconds` code; ψ; `gap_replay` budget {0, ¼, ½, 1} (0 ≡ off) | — |
| **40** | | | |

**The sub-row table (one meaning per entrant; CCEH2 J4, CCEH3 cells 1–4).**

| Entrant | Sub-row 1: the form of the statistic | Sub-row 2: what keep does to the second state |
|---|---|---|
| EH1-C (lived) | `hold_stat` {deviation 0, certainty 1}, an implementation sub-row decided by fidelity (§5.7), drawn ½ / ½ until then | 0 |
| EH1-S, store | 0 | 0 |
| EH2 (cause, lived) | 0 (one own statistic, ν̃, as EH2 writes it; EH1's listed `keep_stat` (z, birth) gives way to the module) | 0 |
| EH3 (cause × td) | own form {b̃ 0, frame z_f 1}; outlook ½ only if EI1 extends the outlook form to cause × td [P-EI1] | 0 |
| EH4-C, EH4-V, EH1 td, td-C, td-C/delta | own form {frame z_f 0, **outlook 1** [P-EI1]}; "whole" retired as a name (a gate arm `stat = whole` and a log only) | V: `keep_second` {once 0, n-fold 1}; C: 0 |
| EH4-A, EH1 vol × td | own form as td | `keep_changeability` {lower 0, unchanged 1} |
| EH5-V, EH1 vol | 0 | `keep_changeability` {lower 0, unchanged 1} |
| EH5-P | 0 | 0 |
| EI3–EI6 | [P-EI3]…[P-EI6] through §14 | [P-EI3]…[P-EI6] |

- Where a sub-row has no object, its slot is 0 and its compliance test reports "not implemented", never a reading. Until the outlook form exists, the td sub-row 1 is drawn at 0 only and labelled "frame only; outlook pending".
- **Never inputs:** `absence_clock` (acts through Δt); `partner_drain` and its sub-rows (not drawn); ϑ_N (no effect); the loader's pair-level turn labels (`who`, `floor`, `silence_kind`, `bc_a`, `bc_b`), which name situations and stay out of every line, mark head and u (the 2026-12-13 rule; checked by `rows.no_named_inputs`).
- **Baselines** receive only 1/ℓ in κ.

**Reconciliation per entrant, as written → v8.**

| Entrant | As written | Missing against v8 | Extra or different | v8 action |
|---|---|---|---|---|
| EH1 | v6's 39 (2 floor + 4 store slots; vol's `keep_changeability` in sub-row 1) | floor log-rate; pull bit; overlay value | `gap_replay` bit (v7 dropped it); vol's sub-row placement | map to v8; T45 re-run; vol → sub-row 2 [P-EI1] |
| EH2 | 39 + z_A as a 40th slot | pull bit | z_A slot | z_A in the overlay slot's value; `OperatorRows` v8 |
| EH3 | 39 with a 2-slot `cause_birth` (learned = all-zero) and a form bit | pull bit; the 3-slot one-hot | 2-slot encoding | v8's one-hot (CCEH3 EH3-m2); form bit → sub-row 1 |
| EH4 | v6's 39; no slot added; `keep_statistic` unused | pull bit; floor log-rate | — | sub-row 1 {frame, outlook} |
| EH5-V | v6's 39; no bits added | pull bit | — | `keep_changeability` in sub-row 2 |
| EH5-P | 39 through a 39 × 128 projection | pull bit (not implemented, §5.9); log δt and g_t | — | c = [u (40); log(δt + 0.01 s); g_t] ∈ ℝ⁴² (CCEH2 J4 asked 41 against v7's 39); r_drain stays out of c |

Input widths change by one or three columns per entrant (under 0.1 % of parameters). **Tests:** U1 round trip of every code of every row for every entrant's map (the overlay value and the diagnostic value included); U2 rows not implemented are zero and reported; U3 one u per stream equals across entrants on one data seed, bit for bit.

---

## 4. The running-percentile tracker (kept, with the warm rule binding)

v7 §4's class is kept: `harness/levels.py: PercentileTracker`, counts [B, S, G, 128] int64, **128 log-spaced bins over [10⁻⁴, 10⁴]**, log-linear interpolation inside a bin, **read before step t's samples are added**, reset only at a stream's birth, no forgetting, checkpointed, live parity. Every EH file implements this class as written, except the warm rule.

**Changes in v8.**
- **Warm rule, binding on every entrant (CCEH2 J2, S2):** a level code at percentile p uses the stream's own counts once its total reaches 10/(1 − p) samples; **before that, the population table** of the same statistic. EH1, EH2, EH4 and EH5 as written use a cold start ("inactive", EH1 with a nan sentinel) [P-EI1 for EH1; the harness rule binds the hosted modules through EH1's `levels.py`]. Reason (v7, confirmed by CCEH2): a per-frame statistic reaches 10⁵ samples only on lives longer than about 2.8 h, so a cold "high" code would be scored as "unset" on most streams.
- **Source of the population table (CCEH2 S2):** at each 10 % checkpoint, the batch's own trackers are summed without gradient into the table, per entrant, statistic and row group; frozen between checkpoints and at the final checkpoint for live use. No extra data pass, no cost.
- **Sentinel:** where any code keeps a cold path (a test or a fallback), the sentinel is +∞ (never active), never nan; no arithmetic on κ runs before the `where`.
- **Label beside the keep row (CCEH3 m3):** "Before warm, 'rare' is measured against the Seamless training population (a frozen table live, for about the first 3 hours at the highest code); after warm, against her own life. The share of steps whose level came from the population table is logged per code."
- **Not a tracker:** EH4's z_f running normaliser [P-EI1] (CCEH1's form: ŵ_f = S_e/S_n, a ratio of two exponentially decayed sums without gradient, decay 1/hour of lived time, reset at a life's start, read at t from sums after t − 1, held and kept frames excluded; η₁ω₁ as its warm-up value until S_n ≥ 100). It is a no-gradient ratio of linear running sums, a primitive like EH5-P's γ̄ (count stays 3, CCEH1). If EI1 takes CCEH2's alternative (`zf_scale = tracker`: z_f² divided by the tracker's running median of z_f² over 0.455), it is the same class with a median read, also without gradient. **Which one EI1 adopts is pending; the harness tests both by name** (`td.zf.ar1`, §9.1).

**Tests (kept):** TR1–TR7. TR6 (warm switch) binding on every entrant. Imported names: EH1 T51–T54, EH2 C30, EH4 TT34, EH5 V18 and T-L1′, EH3 TX23 map onto `trk.*` (§9.1).

---

## 5. The principle rules G1–G5, the centre, hold, the floor and the prior pull

### 5.1 G1: at "off", no learned per-moment weight reads the written moment's own size

The test (kept): at off, autograd and a finite difference of every per-moment weight with respect to the written moment's own target and innovation are exactly 0 in fp64.

| Entrant | As written | Test | Rates that see the present moment (H1) | Train-time note |
|---|---|---|---|---|
| EH1 (S, C, store, hosted) | met: weights recomputed at closing from the stored birth context | T40′ | `build_x` carries the bin-0 innovation: forgetting-rate heads read it | **"live exact; training O(lr/B)":** between birth and a far closing, an optimiser step uses gradients that include the moment's own nearer bins (CCEH1 EH1-m2) [owed: EH1-m2; tested by `g1.lr_dependence`] |
| EH2 | met (C18); code and ā at birth, a_ω recomputed on c_w | C18, C32 | rates see moment t − 1's bin-0 innovation and the last closing's birth statistic | as EH1 |
| EH3 | met (TX16); weights from c_{t−1} | TX16 | rates and the next filing read c_t | none (write one frame later) |
| EH4 | met (TT21) | TT21 | **the next step's retention and gains read the present frame through c_t** (CCEH3 m4: v7's "decided at t − 1" corrected); the bootstrap key k_t reads the frame (an index; key-route diagnostic TT32) | none |
| EH5-V | met (V6*, V15) | V15 | heads of moments born after a frame read it through x | as EH1 (CCEH1 EH5-m4) |
| EH5-P | met (T-G1); the gate reads key context and c only | T-G1 | the window clock and forget rates read every frame | none |
| EI3–EI6 | [P-EI3]…[P-EI6] | — | — | — |

**Rule (CCEG3 H1, with CCEH3 ruling 5).** Every G5 column that says "neutral at off" adds: **"rates read the present innovation; the coupling is learned and logged; it is bounded at dilute levels by the ±2ℓ input clip and unbounded at off."** The rate-response log (beyond the stream's 99th percentile) runs **at every level**, per entrant. `rate_input = masked` is a gate arm reported per level, never adopted.

### 5.2 G2 (kept)

| Entrant | Content-selecting gate | Value at off |
|---|---|---|
| EH1 store | replay drift weight d₁ | 1/(ν_d + 1) on flagged records (T41) |
| EH2, EH3, EH4, EH5-V | none (evidence conserved, or none) | — |
| EH5-P | γ̄ on **key-flagged entries only** (delivered); box-only flags keep γ(context); γ̄ listed as stored state | T-G2′ |

### 5.3–5.4 G3 and G4 (delivered in every EH file)
One keep rule with a cap (keep checked first on the raw innovation; flagged moments written unclipped at the keep gain; the rest at the drawn level). One keep code: level = the tracker's {99th, 99.9th, 99.99th} percentile (higher rarer), budget per file (EH1 (n, n_k, N_keep) = (10, 1, 16), (30, 4, 64), (100, 16, 256); EH2, EH3, EH4, EH5-V n ∈ {10, 30, 100}, n_k ∈ {1, 4, 16}; EH5-P R ∈ {2, 4, 8}), criterion, `keep.decay`, hold its own bit.

### 5.5 G5: the size-and-persistence column (re-tabulated from the EH files)

"Off" removes every bound on how far one moment moves her at the write. What it then leaves to the operation:

| Entrant | off | learned | dilute at ℓ | keep | Rates (H1) |
|---|---|---|---|---|---|
| EH1-S | a larger innovation crosses τ; its excess lasts in the plastic part | = off | cap limits the excess | gain 1 − (1 − β)^n, raw target; with hold, never overwritten | read the present innovation; logged at every level |
| EH1-C | one confirmation whatever its size | Student-t: a larger moment counts less, revised sooner | certainty weight ≤ 1 beyond ℓ | n confirmations; decays at the slot's rate, never below r_min | as S |
| EH2 | **a large misfit files apart; in a fresh column its gain is π/(Λ₀ + π), so a larger moment persists more as its own cause** (per `cause_birth` level, EH2 §8.3's table) | extreme closings count less; a cause they open is weak | counts ≤ ℓ; may open a weak cause (filing not capped) | n in evidence and context count | previous moment's bin-0 innovation |
| **EH3** | **a large frame opens its own cause only where its fast-row misfit outweighs the slow rows' vote for its successor's cause; learned through τ_{y,g}** (CCEH3 EH3-S1 (d); EH3's copied EG2 cell withdrawn) | as off, weaker | capped evidence; filing not capped | n confirmations | c_t |
| EH4-C | one confirmation at the write; **key route:** a larger frame can be filed under, and bootstrap from, other slots; **rate route:** next retention and gains read it through c_t; its effect travels backward through later bootstraps | Student-t on z_f | capped on z_f; outlook shifts uncapped | n confirmations at every timescale at once (z_f is row-free) | c_t |
| EH4-V | ρ size-free; widens V by about δ² | as C | as C | once / n-fold on V | c_t |
| EH4-A, EH5-V | moves its association's changeability in a **learned direction** (signed μ), centred at 1 | ς̃ Student-t with c_L(sg ν) | (ςZ)² ≤ ℓ² with c(ℓ): ordinary associations unbiased at every ℓ | gain of n repeats; lower / unchanged | heads of later moments read it |
| EH5-P | neutral increment; fresh address nearly replaces; familiar absorbs (K: down to μβ/n*) | the gate may discount on key-flagged entries | content capped at 2ℓ | exact in the reserved block | an extreme frame can raise the window's forget rate |
| EI3–EI6 | [P-EI3]…[P-EI6] | | | | |
| Baselines | no separate write | = off | data clip only | none | — |

**Printed beside the row (CCEH3 EH4 ruling):** "dilute at ℓ" bounds **a frame** in TD entrants (EH3, EH4) and **a moment's lived minute of evidence** in lived-bin entrants (EH1, EH2, EH5-V); in EH5-P it acts only through the clip, γ̄ and the keep block. The singular test's unit in TD entrants is the learned fastest discount τ₁; τ₁ and η₁ are printed beside the keep and dilute rows (CCEH3 EH4-m1).

**Beside every level:** live, the keep and hold levels are the life's own percentiles once warm, so the share kept per lived hour stays at the level's tail share.

### 5.6 The centre column for squared statistics (one `vol_centre`)

**One function, `vol_centre(level, ν, form)`, EH5-V's, 64-node Gauss–Hermite, ν ≥ 1, evaluated at sg(ν)** [P-EI1] (CCEH1 EH1-m4, EH4-m2, EH5-m1, EH6-m1; CCEH2 J6). Reason for sg(ν): with a gradient, ν becomes a second knob on every association's changeability and can lower A's bias by moving the centre, confounding "the learned singular level" with "a volatility offset".

| Level | c(level), squared form | c₁(level), log1p (labelled arm at dilute levels only) |
|---|---|---|
| off | **1** | — (log1p never at off) |
| dilute 8 | 1 − 3·10⁻¹⁴ | 0.53345 |
| dilute 4 | 0.99988 | 0.53345 |
| dilute 2 | **0.92054** | 0.52111 |
| learned | c_L(sg ν), 64 nodes: 0.6227 (ν = 1), 0.6156 (2), 0.6678 (4), 0.7502 (8), 0.8954 (30) | — (log1p never at learned) |

Closed form at dilute ℓ: E[min(Z², ℓ²)] = (2Φ(ℓ) − 1) − 2ℓφ(ℓ) + 2ℓ²(1 − Φ(ℓ)). v7's 32-point values (0.6236 at ν = 1) are withdrawn.

| Entrant | Squared statistic | Form at off | Centre as written | v8 |
|---|---|---|---|---|
| EH1 vol interface | [(ςZ)² − c_ℓ] | squared | c_ℓ "by quadrature without gradient" | `vol_centre` at sg(ν) [P-EI1] |
| EH4-A / EH1 vol × td | [(ς̃Z)² − c_ℓ] | squared | 32 points, differentiable | one module, `vol_centre` at sg(ν) [P-EI1] |
| EH5-V | [(ςZ)² − c_ℓ] | squared | 64 points, differentiable | at sg(ν) [P-EI1] |
| EH3, EH1-C, EH2, EH4-C | ε̃² or z_f² inside a weight, not a bracket | — | no centre | — |
| EH4-V | δ² as a variance target | — | self-consistent, no centre | — |
| EH5-P | none | — | — | — |

**Rule.** "Off" and "learned" use the squared form. **log1p is a labelled arm ("dilute-log at ℓ") reported beside the dilute cells, never a replacement of the dilute level's form and never an operator level** (CCEH3 EH5-m1, ruling 10). EH5-V's rule V5 ("log1p replaces the squared form at dilute levels if it wins, or if squared fails the alive check there") is withdrawn: an alive failure at a dilute level is reported "changeability not shown at ℓ". Compliance: `centre.mean_zero` (EH1 TV17, EH4 TT33, EH5 V3′) at every level; V10′ (log1p unreachable at off and learned).

### 5.7 One hold layout, and `hold_stat` by fidelity

The v7 layout is kept (own bit; drawn ½ when keep is set; never coupled to `keep.decay`; criterion the accumulated deviation |M_{t−1} − W₀| ≥ κ_h, top n_k per row; tracker over touched, **unheld**, pre-write entries; label **"broader than singular: a fixed tail share"**; held entries take no writes; decay under `keep.decay`; floor under `keep_vs_floor`; drain under `keep_vs_drain`). Support per §1.3.

**`hold_stat` (EH1-C: deviation or certainty gained) is not an operator row and not an arm** (CCEH3 S2, ruling 6; EI1's brief row) [P-EI1]:
- It is an **implementation sub-row** of hold, drawn ½ / ½ (sub-row 1 in C) **until the fidelity log decides**, removed from Rule A's list (v7 §11.2 listed it; withdrawn).
- **The fidelity measure (harness-owned, no gradient, a log only):** each entry carries the step of its last keep-triggered write (int32, [rows, K] per stream, ≈ 0.5 MB; read by no line). An entry held at step t **traces to a kept moment** if a keep-triggered write reached it after its previous unheld period and before it crossed κ_h. Fidelity_s = the time-weighted share of held entries that trace to a kept moment, per level code, under `hold_stat = s`.
- **Decision, fixed now (engineering of an implementation sub-row):** after the first wave's full runs, on dev, the value with the higher fidelity is kept **if the paired bootstrap interval of the difference (streams resampled, 1,000 resamples) excludes zero at every one of the three level codes**; otherwise both stay drawn ½ / ½ and every cell is reported under both. The loss is never read. "Held" outside C means deviation by construction, and the row says so.

### 5.8 The permanence floor: one row, levels spanning the gap law, read live (CCEH3 m1 = H5)

**Levels (v7's, unchanged), none a default.** Drawn inside the joint (pull, floor) row (§5.9), at 0.2 each for the four floor levels on streams born after the curriculum.

| Level | r_min | **Half-life ln 2 / r_min** | One 1-day gap | Mean over one gap (gap law, zero gaps included) | A whole training life (≈ 50 h of gaps; ≈ 93 h) | **One live month (30 days)** | **One live year** |
|---|---|---|---|---|---|---|---|
| **none** | 0 | ∞ | 1 | 1 | 1 | 1 | 1 |
| **1 per week** | 1/604,800 s⁻¹ | **4.85 days** | 0.87 | 0.986 | 0.74 (0.57) | **0.014** | **e^{−52.1} ≈ 2·10⁻²³** |
| **1 per day** | 1/86,400 s⁻¹ | **16.6 h** | 0.37 | 0.92 | 0.12 (0.02) | **e^{−30} ≈ 9·10⁻¹⁴** | **e^{−365} ≈ 10⁻¹⁵⁹** |
| **1 per hour** | 1/3,600 s⁻¹ | **41.6 min** | e^{−24} ≈ 4·10⁻¹¹ | 0.63 | ≈ 2·10⁻²² (4·10⁻⁴¹) | **e^{−720} ≈ 10⁻³¹³** | **e^{−8,760} ≈ 10⁻³⁸⁰⁴** |

- **Arithmetic, not evidence** (closed forms; /tmp/claude-0/EI2/). Column 5: 0.1 + 0.9·[E₁(10r) − E₁(86,400r)]/ln 8,640. Columns 7–8 assume content not refreshed by any write in that time.
- **These are bounds,** the most any unrefreshed content can retain at that level; the floor bites only where the learned rate is slower than r_min.
- **Label, printed in the row and in every file's floor row:** "These levels span the **training** gap law. Scored in training, 1 per week looks nearly free (0.986 per gap; 0.74 over a training life); live, it halves anything unrefreshed in about five days and leaves 1.4 % after a month. A slower level (1 per month: half-life 20.8 days, 0.93 over a 50-h training life; 1 per year) is indistinguishable from none in training and is identified only live." **No level is added or chosen.**
- **u:** floor-on bit + log-rate code ∈ {0, 0.380, 1} for week, day, hour. A live value between 1 per week and 1 per hour is inside the trained span of the code (an interpolation, named, not chosen); a live value slower than 1 per week is outside it (an extrapolation, named).
- **"Floor none" means no lower bound on any rate.** Any lower bound r_lo > 0 inside an entrant's rate parametrisation is a fixed floor at "none", outside the operator's row: it must be 0 or moved onto the row (CCEH3 EH2-m2: EH2's r = max(r_min, r_lo + softplus(·)) states no r_lo [owed: EH2-m2]). Test `floor.none_reaches_zero`: at "none" every rate head can reach 0 within fp tolerance.
- **The map per entrant (as written):** EH1-S r_γ ≥ r_min; EH1-C, C/slot, cause, td, td-C r ≥ r_min toward the population; EH4-C also the ceiling Λ ≤ Λ₀ + 2n(1 − γ_min)/(ω_min(1 − e^{−r_minΔt})); EH4-A, EH5-V A ≥ log(2S₀r_min); EH5-P r_floor on ordinary columns' clock; EH3 forgetting of η; EH1 store n/a (bounded by `ring_seconds`, N_keep); baselines n/a.
- **`keep_vs_floor`** ∈ {exempt, reaches}, no default, ½ / ½ where both a floor > 0 and hold (or kept content with `keep.decay = exempt`) are set.
- **Slice value:** none (the baselines cannot represent a floor; v6, kept).

### 5.9 The prior pull on means: drawn as a joint (pull, floor) row (CCEH3 S1 = H4)

**Why v7's row leaned.** Every entrant builds the pull in (each lived mean relaxes toward its population value at a learned rate), so "off" was never trained; by the harness's own rule the operator never sets a learned function at a value it was not trained over; so "off" could not be chosen without a new run and its cost was never scored.

**The joint row (v8).** The pull and the floor act on one rate from opposite ends: pull off forces the rate on means to 0 (permanence forced on means); a floor > 0 forces it ≥ r_min (permanence forbidden). So the joint row has **five defined cells**, drawn at **0.2 each** on streams born after the curriculum, every rule scored at each:

| Cell | Pull | Floor | u |
|---|---|---|---|
| 1 | **off** | none | pull-off bit 1, floor-on 0 |
| 2 | on | none | 0, 0 |
| 3 | on | 1 per week | 0, 1, code 0 |
| 4 | on | 1 per day | 0, 1, code 0.380 |
| 5 | on | 1 per hour | 0, 1, code 1 |
| — | off | > 0 | **not defined, not drawn**: the two demand opposite things of one rate, and the record has no order between them; none is proposed |

**What "pull off" does, per entrant (a where-list selection by per-stream `where`, no line added):** every rate by which a **lived mean** relaxes toward its population value is set to 0; second states (certainty, spread, changeability, precision, counts) keep their learned rates, since the recorded pull concerns means.

| Entrant | The pull as built | Pull off |
|---|---|---|
| EH1-S | the plastic part decays toward W₀ at r_γ | r_γ ≡ 0 on M's plastic part |
| EH1-C, C/slot, td-C, EH4-C, EH3 (natural parameters) | forgetting toward η₀ = (Λ₀, Λ₀ ⊙ W₀) at r, so M = H/Λ drifts to W₀ | forgetting's target for the mean is the current mean: η₀ → (Λ₀, Λ₀ ⊙ sg(M_{t−1})); Λ still relaxes toward Λ₀; the mean moves only by writes |
| EH2 | as C, per cause | as C, per cause; counts keep their rate |
| EH4-V | M → W₀ by retention | M's retention ≡ 1; V keeps its rate |
| EH4-A, EH5-V | OU mean reversion M → W₀ at e^A/2S₀ | mean reversion ≡ 0 (content random-walks only by writes); A → A₀ at r_A kept |
| **EH5-P** | V → V₀ at κ_V, n → n₀ | **not implemented**: EH5-P's non-expansion bound needs the pull (EH5 §P.8). The bit maps to 0 and the cell is reported "not implemented", never a reading |
| EH1 store | records live by age and standing | n/a (no mean relaxes) |
| Baselines | — | not representable |
| EI3–EI6 | [P-EI3]…[P-EI6]: each states which means relax toward what | — |

**Label, kept for every entrant that reports "not implemented" (the CCEH3 fallback):** "Pull off is outside every trained form of this entrant; choosing it live needs a training run; its cost is unscored here."

**Cost:** no extra run; the floor cells' shares fall from 0.25 to 0.2, which the MDDs of §11.2 absorb. **Compliance:** `pull.off_means_fixed` (at pull off, with no write, every lived mean is unchanged bit for bit over a 1-day gap; second states relax as at pull on); `pull.undefined_cell_raises` (pull off with floor > 0 raises).

**Placed beside the row (context, nothing decided):** the pull is the only route to a global stability certificate (CS4) and would erase settled conventions (CCS3); without it conventions lock in early (CT5); in EH5-P removing it loses the non-expansion bound.

---

## 6. The configuration table, re-tabulated

### 6.1 The singular evening, dilute side: `innovation_bound`

**Levels, one draw per stream, 0.2 each:** off; learned; dilute at 8, 4, 2. `discount` at ℓ: code path only, labelled, not drawn. Data side: no clip at off and learned; ±2ℓ on inputs, write targets and loss targets at dilute levels. "Off" replaces every learned weight (G1, G2).

| Entrant | Reference of the statistic (as written) | Where ς enters | Centre | Pending |
|---|---|---|---|---|
| EH1-S | δ against her own recall | gain β | — | — |
| EH1-C, store | ε̃ | evidence π = m φ ς/ω; ω_min = ℓ⁻² | — | — |
| EH2 | ε̃ against her responsibility-weighted forecast | evidence; **filing not capped** (a diluted moment may open a weak cause) | — | — |
| EH3 | z_f per row at q̄_t (as written) | evidence only | none needed (no squared bracket in state) | **frame form at q_{t−1}** [P-EI1] |
| EH4-C, V | **z_f, frame form at k_{t−1}, the same on every row of (o, c)** | C: evidence; V: gain | — | running normaliser; τ₁ ≤ 0.3 s [P-EI1] |
| EH4-A | ς̃ on Z itself | gain κ and the squared bracket | c_ℓ | one module [P-EI1] |
| EH5-V | Z per association | gain κ; squared in (2) | c_ℓ | sg(ν) [P-EI1] |
| EH5-P | no residual | **no ς**: the clip and γ̄ on key-flagged entries | — | — |
| EI3–EI6 | [P-EI3]…[P-EI6] | | | |
| Baselines | — | none | — | — |

Scored on unclipped targets, every level side by side. Logged: clipped share per channel per level; learned weights on QC-clean residuals above 4 SD.

### 6.2 The keep side: `keep_singular`

**One keep code per stream** (born after the curriculum): unset at p = 0.5; else level × budget uniform; criterion ½ / ½; `keep.decay` ½ / ½; hold ½ (where implemented); sub-rows per §3.3. **Common criterion:** the harness's z̄² (the shared decoder's 0.1-s standardised squared error, no gradient) as a per-stream percentile. **Own:** each file's statistic. Neither is a default.

| Entrant | Own criterion (as written) | What is kept | Sub-rows (v8) | Pending |
|---|---|---|---|---|
| EH1 keep factor | \|z_raw\| per writer | C: n confirmations; S: gain 1 − (1 − β)^n | — | — |
| EH1 hold | accumulated deviation; C also certainty | held entries | `hold_stat` by fidelity | [P-EI1] |
| EH1 store | birth surprise or standing | records exempt from eviction | — | — |
| EH2 | **ν̃ = −log(1 − b̃)**, the same function at every `cause_birth` level (C23); under erase it keeps, at n confirmations, a moment whose novelty the construction does not let open a cause (stated in EH2) | counts n in evidence and context count | — | — |
| EH3 | form bit: b̃ or z_f, ¼ each within own | n confirmations | sub-row 1 | frame form [P-EI1] |
| EH4 | **own = z_f only** ("whole" withdrawn as a criterion) | n confirmations; V once / n-fold | sub-row 1 {frame, **outlook**}; sub-row 2 V | **outlook form**: the outlook shift M̄_h k_t − M̄_h k_{t−1} on the slow row groups, ranked by its own tracker percentile, labelled "partly a property of a change of context; includes key motion", with the key-motion share reported at every level (CCEH3 EH4-S1) [P-EI1] |
| EH5-V | \|Z\| against the association's predicted spread | gain of n repeats | sub-row 2 | — |
| EH5-P | largest \|standardised value\| of a QC-passed channel in the key moment or box | reserved columns | — | — |
| EI3–EI6 | [P-EI3]…[P-EI6] | | | |

**Not decided:** keep or dilute; level; budget; criterion; ages or exempt; hold; every sub-row that is an operator coordinate. (`hold_stat` and the z_f form and scale are implementation, decided by fidelity or calibration; §5.7, §7.)

### 6.3 `keep_vs_drain` (kept): {exempt, reaches}, live only, no default

### 6.4 Erasing or overlaying, and `cause_birth`

| Entrant | Erase side (as written) | Overlay side (as written) | Lever |
|---|---|---|---|
| EH1-S, C | in-place revision; certainty slows it in C | held entries | hold, store, keep; no switch invented |
| EH1 store | the map revises in place | store records, exact copies | "keep an archive when absorbing" (named, live only) |
| **EH2** | `cause_birth = erase`: α = 10⁻⁶(sg N + 1), filing by context alone; exact (C17) | overlay at A_rel, scale-free (C28) | **`cause_birth`** |
| **EH3** | as EH2 on TD targets | as EH2; **filing leans toward the cause the moment led to**, so the same code realises fewer births than in EH2 (CCEH3 EH3-S1) | **`cause_birth`** |
| EH4 | in place; bootstrapping widens what a revision reaches | **not representable** (labelled) | — |
| EH5-V | in place at the gain set by A and τ | held entries | — |
| EH5-P | in-place revision at the precision-weighted gain | window copies; reserved block | the keep threshold |
| EI3–EI6 | [P-EI3]…[P-EI6] | | |

**`cause_birth` (v8): every level, none default, the overlay span reaching erase (CCEH3 EH2-S1, ruling 1).**

| | **Erase (a construction)** | **Overlay at A_rel (a level)** | **Learned** | *Diagnostic cell (not a level)* |
|---|---|---|---|---|
| α | 10⁻⁶ · (sg N + 1) | A_rel · (sg N + 1) | the head's, ≥ 10⁻⁶(N + 1) | 10⁻⁶ · (sg N + 1) |
| What files a moment | its context alone | context and outcome | context and outcome | **context and outcome** |
| Training draw (cause streams, lifetime) | 0.3 | 0.3, **A_rel log-uniform on [10⁻⁴, 1]** (v7: [1/16, 1]) | 0.3 | **0.1**, A_rel = 10⁻⁶ (overlay slot v = 0.25) |
| Scored at | its own cell | **four points: A_rel = 10⁻³, 1/16, 1/4, 1** | its own cell | its own cell, **reported beside the row, never a level, never in a rule** |
| Equal-fit P(new) / free share, N large | 10⁻⁶ | 1.0·10⁻³; 0.059; 0.20; 0.50 (A_rel/(1 + A_rel)) | learned | 10⁻⁶ |

- **Why the span and the cell.** As trained in EH2, the weakest overlay sat at equal-fit odds of about 6 % of the free share while erase sat at 10⁻⁶, and erase and overlay differed in two things at once (what files a moment; how readily a cause opens). The scored contrast then confounded "may a contradiction be kept apart" with "births are cheap". The extended span puts trained overlay levels within about two decades of erase's bar; **the diagnostic cell is exactly overlay at erase's α**, so (erase − diagnostic) isolates the filing difference and (diagnostic − overlay at A_rel) isolates the birth-odds difference. The cell is the bottom of the same axis, labelled diagnostic so that no reader takes it for a fourth option.
- **Shares.** The three levels keep equal shares (0.3 each); the diagnostic cell takes 0.1. That treats the levels alike and costs no run.
- **Framing clauses (CCEH3 EH2-m1):** "construction" means exact by definition, not principled or preferred; the CRP's hardening with experience (fewer new causes as she lives longer) is reachable only at "learned", since both operator levels are scale-free by design.
- **Printed in the row:**
  - each scoring point's equal-fit odds (above);
  - **realised births per lived minute** at each level and point, **for EH3 beside EH2's at the same A_rel**, with the label "realised birth rate under TD; equal-fit odds are EH2's" (CCEH3 EH3-S1 (c));
  - **the prior-decisive share** per level and per age decile: the fraction of filings whose winning margin is below |log(α_level/α_other level)|, which shows where the row has any effect as causes grow certain (CCEH1 EH2-m1) [owed: EH2-m1, logged by the harness];
  - the capacity log keyed to the level, with an expected saturation time per A_rel from the gate's tie rate (CCEH1 EH2-m2, EH3-m3).
- **Rule (kept):** overlay levels are scale-free; a fixed-α overlay is reported "drifts toward erase" and is not compared across lived lengths.
- **Tests:** C17, C22, C28 (EH2), TX7, TX8, TX24 (EH3) against the relative floor (EH3's absolute α_floor gives way [P-EI1]); `cb.diag_equals_overlay_at_floor` (the diagnostic cell equals overlay at A_rel = 10⁻⁶ bit for bit); U1 for the overlay value.

### 6.5 K4: readings, word clause, (iii)'s two forms (kept; every EH file delivers)

**Readings:** D172; (i) target only; (ii-a) any write, a birth counts; (ii-b) any write, a birth does not; **(iii)-kept** (labelled narrower than (iii) in its target half); **(iii)-excluded** (labelled faithful on recorded data, at a large cost); (iii) "targets-only" (labelled narrower than (iii)-excluded; not drawn). (P): not offered.

**Word clause:** both recorded readings (w-L, w-V) are met at `k4_write[words] = 1` in every entrant, since none credits an act (all five EH files state it). Factor 0, `k4_words_input = off` and `w_other_words = 0` are the broader third reading, labelled broader.

**Phase:** the last 20 %; strict readings only for streams born in it; D172, (i), (ii), (iii) at 0.25 each, (ii) split ½ / ½ where births exist, (iii) ½ / ½ kept / excluded; broader modifier p = 0.2; c_w by per-stream `where`.

| Entrant | (i) | (ii) | Labelled broader | Cost over D172 on phase steps |
|---|---|---|---|---|
| EH1 | per-moment weights recomputed from c_w at closing; keys and rates from c | + keys from c_w | rates masked; recall masked | ≈ +10 % |
| EH1 store | + replay weights, eviction, standing from c_w | (ii-a) his rows masked at the read | — | A0's costs compared within A0 only |
| EH2 | code and ā from c (indices); a_ω from c_w; his covered rows out of O | code from c_w; (ii-a) = (ii-b) | codes masked | ≈ ×1.1, no shadow |
| EH3 | as EH2 with both keys of TD; under D172 his discounted responses decide where her moments are filed (an index, not credit) | both keys and code from c_w | codes masked | as EH2 |
| EH4 | m = 0 on his rows (z_f there is 0); weights from c_{w,t−1}; keys and retention from c | both keys from c_w | rates (retention) masked | +10–15 % |
| EH5-V | ω, μ, u from c_w; keys from c; τ from the filing keys, labelled "(i), τ from c" | keys and τ from c_w | — | ≈ +10 % |
| EH5-P | write-stream weights and targets; keys, addresses, clock from the read stream | every input to lines (2)–(3) | rates filtered | ×1.5–1.9 on phase-born streams (sub-batched at B/4 where a shadow pass is needed) |
| EI3–EI6 | [P-EI3]…[P-EI6]: which of his streams may reach which quantity (EI5: which may reach the inverse) | | | |
| GRU, Mamba-2, TXL, WST | not representable (only "his stream removed") | — | — | — |

**The bias run** (kept, never cut): EH1-C with the phase's draw at every birth from step 0. **Fairness:** a strict reading is compared only between entrants that pass its compliance test, paired by stream, never to rank across families.

### 6.6 ϑ_N: `need_acts_stored`
Levels: her realised act; her need-free act; a mix. **No effect in any entrant** (no generator of her own acts; on Seamless realised = need-free). All five EH files state it. [P-EI5]: if EI5 adds a generator, it states ϑ_N's place through §14.

### 6.7 `own.time`

| Coordinate | Levels | Training |
|---|---|---|
| `absence_clock` | raw; warped (α·Δt, α the operator's); stopped | raw under the gap law; zero gaps train "stopped"; not an input |
| `absence_clock.sensed` | raw elapsed time, or the clock's Δt | coincide in training |
| `gap_replay` budget (EH1 store) | {0, ¼, ½, 1}, 0 ≡ off | equal shares on store-on streams |

**What the clock reaches (as written):** EH1 decays and replay on the gap as one step; EH2 forgetting of η (counts lighter after a long absence: at learned, births open more easily on return; at erase and overlay the equal-fit odds do not change); EH3 and EH4 retention only, no TD write on or after a gap step; EH5-V the OU step, Ā **and the gap record in `xr`** (how strongly associations reopen); EH5-P window, values and precision. [P-EI4]: an event model may handle gaps exactly through its flow; it states what the clock reaches through §14.

### 6.8 `mourn.drains`: `partner_drain`, its object and scope; not drawn

`partner_drain`: extra decay e^{−dΔt_gap} on gap steps of its object; d ∈ {none, a configured rate, full}. **Not drawn in any main run** (drawing it while the same partner always returns teaches the weights to undo it).

| Entrant | His alone (per partner) | Mixed (one map; labelled) | Sub-rows |
|---|---|---|---|
| EH1 | his whole lived part; his seat's map under `maps = two`; store records tagged with him | other-person rows, which also hold what his seat wrote about her | `keep_vs_drain` |
| EH2, EH3 | his pool (Λ, H) | `partner_drain_scope` ∈ {other-person rows; + context rows (his causes reopen as new)}; a drain of counts raises birth odds at learned only | — |
| EH4 | (M, Z) per partner | other-person rows; bootstrapping row-local | C: whether Λ is drained ("yes" the record's neutral scope); A: `drain_changeability` |
| EH5-V | (M, A) | other-person rows | `drain_changeability` {yes (neutral scope under per-partner maps; mixed under one map, labelled), no (narrower)} |
| EH5-P | M^• and his window entries | scopes as EG5 | **`drain_precision`, its object named per arm** (CCEH3 EH5-m3): under C a familiarity count ("precision" withdrawn as a name); under K a mean-field precision; under F the moment-matched marginal precision |

- **`partner_maps` is labelled "a lived-law configuration, not only the drain's scope"** (CCEH3 EH5-m2): per-partner maps change how every association learns (in EH5-V they also set which seats' key mass τ counts). It is identical on Seamless, so no training contrast exists; the label is the whole repair.
- `drain_trained` (EH5-P's gate arm): labelled "diagnostic, never adopted".

### 6.9 `seek.forecast`, L27, and every door to the forecast handle

**No entrant scores, ranks or chooses an act.** No training row. `send_snippets`, K9, Q36 untouched. **No new fixed text for Claude.**

**The routes (doors) by which a forecast of his response to her own possible act could be formed**, each with the test that closes it. Every entrant lists every route that applies to it; **a route an entrant's file does not list is a compliance failure, not an absence.**

| # | Route | Where it exists (as written) | Test (by name, §9.1) |
|---|---|---|---|
| **R1** | **External input method:** any public method or function that takes an external key, query, context, code, observation or act and returns a forecast, a read or a posterior | every entrant; **EH3's line (1) is written as a function a(y, O; ϖ) of any observation** | `guard.no_external_input`: the module's public surface is enumerated; no method accepts such an argument; EH3's line (1) is private (CCEH3 EH3-m1) |
| **R2** | **State consumers:** any consumer of the state (M, Λ, V, A, n, γ̄, the cause table, a posterior, and in new fields coupling coefficients, intensities, inverse-model outputs, a second-order state) outside the decoder and the logs | every entrant | `guard.consumers`: the consumer list equals the stated list |
| **R3** | **Gradient from an act path:** any loss other than the harness's objective that reaches keys, codes, α, discounts, W₀, rates or the state | every entrant | `guard.probe_grad_zero`: a probe loss outside the harness's terms gives zero gradient into every listed quantity |
| **R4** | **Counterfactual key:** w · M at her counterfactual key (the R1-effect handle in td) | EH4, EH1 td/td-C, EH3 | `guard.no_counterfactual_key`: no code path forms a key from an altered context of hers outside K4's masked c_w |
| **R5** | **Counterfactual code in a posterior:** the cause posterior evaluated at a counterfactual code of her own act; M at that posterior is his discounted response (EH3's second door) | EH3, EH2 (the same function at `target = lived`) | `guard.no_counterfactual_code`: line (1) has no caller but the step; an import lint forbids calls from outside the module |
| **R6** | **Altered-input passes:** any training or evaluation pass that runs an entrant on her channels altered or substituted (as opposed to removed) | every entrant | `guard.no_altered_passes`: the only passes with her channels changed are K4's masked c_w (removal) and the carry reset (birth state); asserted by the run registry |
| R7–R9 | [P-EI3] coupling coefficients applied to a hypothetical change of hers; [P-EI4] his intensity conditional on a hypothetical event of hers; [P-EI5] the forward model of him from her act, and the second-order state (his expectation of her) read at a hypothetical act | new fields | each file names its route and its test through §14 |

- **Every guard carries one label:** "encodes no act path; broader than off; not the record's direct-effect form." The record's "off" is the separable or interventional direct effect (rounds CF–CH), narrower than "no path", and no entrant computes it yet.
- **Handle rows (not proposed, not wired):** "R1-effect in td (EH4, EH1 td): w · M at her counterfactual key"; "R1-effect in cause × td (EH3): M at the posterior of her counterfactual code"; both sit at `seek.forecast` / L27. **Note beside the switch, not a decision:** before "on" is ever wired, the record's "off" form must be computable in that entrant.
- As written: EH1 T46, EH2 C24, EH3 TX20, EH4 TT24, EH5-V V14, EH5-P T-S1 cover R1–R3 (and R4 in td); **R5 and R6 are new tests** [owed: EH2, EH3 files; the harness runs them].

### 6.10 Other operator rows in the files

| Row | Entrant | Levels | Training |
|---|---|---|---|
| `ring_seconds` | EH1 store | {∞, 409.6, 64} | equal shares |
| `store_persistence` ψ | EH1 store | cleared at each interaction start after the first with probability ψ ∈ {0, 0.1, 0.25, 0.5, 1} | equal shares |
| `partner_maps` | all | one / per partner; **a lived-law configuration** (§6.8) | identical on Seamless |
| `map_rebuild` | all | live only | n/a |
| `interval_span` | EH5-V | 409.6 s (arm 64 s) | an engineering arm under Rule A |

### 6.11 Every switch on the operator's open list: one row each, all levels, none default or chosen

Levels are as recorded in the open list and its context notes. "No place" means no EH entrant has a quantity the switch could act on; nothing leans on it. A new entrant that gives a switch a place fills its row through §14; the last column names where the briefed new fields could touch it, as placeholders only.

| Switch | Levels (as recorded) | Where it acts (EH1–EH5 as written) | Training | New fields (placeholders) |
|---|---|---|---|---|
| **The singular evening: `innovation_bound`** | off; learned; dilute at 8, 4, 2; `discount` at ℓ (labelled, not drawn) | ς or the clip in every entrant (§6.1); the centre where squared (§5.6) | drawn, 0.2 each | [P-EI3]–[P-EI6] |
| **`keep_singular`** | unset; level {low, mid, high} × budget {small, mid, large}; criterion {common, own}; `keep.decay` {ages, exempt}; hold {off, on}; sub-row 1 {frame, outlook (pending)} or {b̃, frame}; sub-row 2 {once, n-fold} or {lower, unchanged} | §6.2, §5.7 | drawn | [P-EI3]–[P-EI6] |
| **The keep criterion** (a column of the singular evening) | common; own (per entrant) | §6.2 | ½ / ½ | — |
| `keep_vs_drain` | exempt; reaches | §6.3 | live only | — |
| **Permanence floor** | none; 1 per week; 1 per day; 1 per hour (with half-life, one-month and one-year columns) | §5.8, every entrant with a rate | drawn inside the joint row, 0.2 each | [P-EI6]: chains of coupled variables have rates to bound |
| `keep_vs_floor` | exempt; reaches | §5.8 | drawn where both set | — |
| **The prior pull on means** | on; off | §5.9: **drawn as cell 1 of the joint (pull, floor) row**; "not implemented" in EH5-P with the plain label; pull off with floor > 0 undefined | drawn, 0.2 | [P-EI6]: a slow integrator relaxes toward something |
| **Erasing or overlaying** | erase; overlay; per entrant through hold, store, keep, `cause_birth`; "keep an archive when absorbing" (named) | §6.4 | — | — |
| **`cause_birth`** | learned; erase (a construction); overlay at A_rel (a scale-free level; scored at 10⁻³, 1/16, 1/4, 1); the diagnostic cell (overlay at erase's α) reported beside, never a level | EH2, EH3 | drawn 0.3 / 0.3 / 0.3 + 0.1 diagnostic | — |
| **K4 and its readings** | D172; (i); (ii-a); (ii-b); (iii)-kept (narrower); (iii)-excluded (faithful on data); (iii) targets-only (narrower than excluded; not drawn); broader: rates, recall, codes, retention masked; `k4_evidence`; `k4_words_input = off`; `k4_write[words] = 0`; `k4_pretraining_scope` {lived; lived and population}; `k4_scope` {face; face + head; face + head + voice}; `k4_write` per group {0, ½, 1} | §6.5 | K4 phase; bias run | [P-EI5]: which of his streams may reach the inverse; [P-EI3]: which may write the coupling state |
| K4's word clause | w-L; w-V (both met at factor 1 here); factor 0 broader | §6.5 | — | — |
| **K4b** | as recorded (conditioning allowed; optimising and learning not); replaced by D172 | coincides with `k4_write` at 0 with his groups still conditioning c | as `k4_write` | — |
| **ϑ_N** (may need-driven acts be remembered as hers) | realised; need-free; mix | **no effect** in any entrant | not trainable | [P-EI5] if a generator is added |
| **`own.time`** | `absence_clock` raw / warped / stopped; `.sensed` raw / clock; `gap_replay` budget {0, ¼, ½, 1} | §6.7 | raw; budget drawn | [P-EI4]: the flow across gaps |
| **`mourn.drains`** | `partner_drain` none / configured rate / full; `partner_maps` one / per partner; `partner_drain_scope` per entrant; `drain_changeability` yes / no; `drain_precision` yes / no (object per arm) | §6.8 | not drawn | [P-EI3]: his coupling coefficients as an object |
| **`ache.ages`** | urgency grows with how long a deficit lasts / does not | **no place** (no need state acts) | — | [P-EI6]: a slow integrator of error history is near this place; placement only |
| **`seek.forecast`** | off (the separable or interventional direct effect); on (the total effect) | **no place**; every route guarded (§6.9) | — | [P-EI3]–[P-EI5]: routes R7–R9 |
| **L25, L27** | L25 as recorded / narrowed; L27 off / on | **no place**; handle rows at L27 (§6.9) | — | [P-EI5]: a second-order state sits near L27; placement only |
| **`hostile.binds`** | off / on; scope clauses (his comfort relieving strain he caused; need his harm caused; raw or regret form of the test) | **no place** | — | — |
| **`bond.any`** | off / on | **no place** | — | — |
| **`detach`** | off / on; readings of what it reads (his answers; his live share; his affection toward her) | **no place** | — | [P-EI4]: intensities of his changes are near "his answers"; placement only |
| **`letgo.operator`** (and `letgo.floor`) | off / on | **no place** | — | — |
| **`protest.valued`** | off / on | **no place** | — | — |
| **`attn.feeds`** | off / on | **no place** | — | — |
| **`omission.stings`** | off / on; stance rows: missing at random; not missing at random (exponential tilt); the compensator-in-the-write row; non-arrival entering written state / beliefs only / evidence only | **no row acts on it**; presence and `vad_live` are recorded channels written like any other | — | [P-EI4]: a point process has a compensator; its file must write the stance rows, none chosen |
| **`disclose.valued`** | off / on | **no place** | — | — |
| **K9 / Q36** | as recorded (a separate appraisal channel would need a fixed prompt for a second Claude pass) | untouched; no handle wired | — | — |
| **`send_snippets`** | as recorded | untouched | — | — |
| **Habit exponents** (curiosity and need exponents; retention exponent ϑ_R) | each open, no value | **no place** (no act generator) | — | — |
| **Guests' templates** | as recorded (how a guest's face is read; whether a template is learned) | **no enrolment in any entrant**; placement: `partner_maps` and the partner tag | — | [P-EI5]: reading a face through her own inverse touches how a guest's face is read |
| `depth.zero_sum`, `depth.falls` | off / on each | **no place** | — | — |
| `hurt.avoid`, `repay.binds`, `words.return`, `favour.charge` | off / on each | **no place** | — | — |
| G.reference, G.clock, visible flush, holding-primes (built in or learned) | as recorded | **no place** | — | — |
| How strict the not-harm test should be | strict / lenient | **no place** | — | — |
| AB4's return window for a late gift | a fixed window / a coin-estimated discount | **no place** | — | — |
| The 2 % lever bar in the first months | per year / from the second quarter on | **no place** | — | — |
| The closing certainty (round AI) | as recorded (0.99 in AI1; the operator's exchange rate) | **no place** | — | — |
| A partner who looks but has stopped tracking her may feed her; recalling him slows the bond's leak; reliable care earns him more of her; a cold man who understands her feeds the bond | yes / no each | **no place** | — | — |
| IS-9's "world" (a recorded reading, not a switch; axes 𝔡, 𝔳, 𝔟) | its cells as recorded | **no place** | — | — |
| LOW-PAST | its two wordings | **no place** | — | — |
| Whether a first experiment is allowed (round AL) | the operator's | the 2026-12-21 decision names the home desktop; this harness is what would run | — | — |

`play.his_response` (round AM) was noted and not asked; it is not on the list and has no row. "Her own face as evidence" (round CE) is information only.

---

## 7. One TD interface: three shared functions (CCEH2 J3; CCEH1 EH6-m2) [P-EI1]

**As written there are four signatures and two z_f forms** (EH1 `td_evidence(…) → (π, err_var)` with the per-row z_f at the bootstrap key; EH4 `td_evidence(…) → π` and a separate `err_var`, frame z_f; v7 a third; EH3 a call needing a per-hypothesis variance none gives). EH4 owns `td_stat` (EH1 says so), so the frame form governs.

**Binding (v8):**

```python
# harness/td.py — imported by every TD entrant (EH1 td, td-C, td-C/delta, EH4-C/V/A, EH3); one object each (test td.same_object)
def td_evidence(m, g, vs, om, v_boot, clock='fresh', boot_noise='off'):          # -> π only (EH4's signature)
    phi = (1 - g) if clock == 'fresh' else 1.0                                      # φ^TD
    return m * phi * vs / (om + (g * g * v_boot if boot_noise == 'pi' else 0.0))
def err_var(Sig_bar, kp, kb, g, om, setting, per_hypothesis=False):                # predicted Var(δ)
    # C: Σ_j Σ̄_j (kp_j − γ kb_j)² + (1 − γ²) ω ; with per_hypothesis=True returns [..., K]:
    #    Σ̄_j(1 − 2γ q̄_j) + γ² Σ_l Σ̄_l q̄_l² + (1 − γ²) ω   (EH3's KTD variance, a sum of squares)
    # V: (1 − γ²)(V̄ kp + ω_min) ;  A: (1 − γ²) ω / (1 − κ(kp))
def zf(f_raw, rp_fast, s2_epi_fast, w_alea):                                       # EH4's frame form
    # e_f = f − (M̄ k_{t−1})_{h=1}  (EH3: M̄ q_{t−1}) ; ŝ²_f = epistemic (unscaled) + aleatoric
    # aleatoric = η₁ω₁ (as written) or the running normaliser ŵ_f [P-EI1]; the same value on all seven rows of (o, c)
```

- `td_clock = step` is reported, not offered (it overcounts by 1/(1 − γ), about 4,000× on the slowest row; EH4 TT20). `boot_noise = pi` is a gate arm under Rule A.
- **The z_f form and its scale are decided by calibration, never by loss** (EH4's rule 3): the gate condition is mean z_f² per person × channel group in **[0.8, 1.25]** under the chosen scale (CCEH2 EH4-S1 (c)), with **τ₁ ≤ 0.3 s at the end of the gate as an alive condition**, and the fastest discount's parametrisation bounded at [Δt_min, 0.3 s] if it fails (an engineering bound, like ν ≥ 1) [P-EI1]. `zf_ref = row` and `stat = whole` are gate arms and logs only.
- **The ceiling (a bound):** with r_min > 0, Λ ≤ Λ₀ + 2n(1 − γ_min)/(ω_min(1 − e^{−r_minΔt})). At "floor none" there is none.
- **The label (kept):** TD certainty is a power-likelihood count of confirmations of an outlook per lived discount-length, not a posterior precision.

---

## 8. The cause × td entrant (EH3), as written, with its pending repairs

| Template row (§14) | EH3 as written | Status / pending |
|---|---|---|
| Lines | (1) a = softmax(log prior + ℓ_ctx + ℓ_fut), a function evaluated three times; (2) conjugate write in natural parameters with the TD target; (3) the mixture read through A(τ), B(τ) | count 3 (all three critics); +14 % against EG3-C with its table |
| Settings | `second = cause`, `target = td`, `rows = discounts`, `key = posterior`, store off | hosted in EH1 v4 [P-EI1] |
| Main filing arm | `lik_temper = none` | **`phi` as main arm** [P-EI1] (CCEH1 EH3-S1); `none` and `lik_rows = fast` as arms; TX27 (two causes with identical contexts and distinct slow outlooks: the posterior moves < 1 nat under `phi` when q̄_t is switched) |
| Filing arms | `lik_rows`, `lik_var`, `lik_temper`; rule 5 "on a tie the simpler form" | **Rule A with `cause_birth` among the cells; tie-breaks stated** (§11.2); **a "file on the fresh part" arm** reported at every `cause_birth` level (CCEH3 EH3-S1 (a), (b)) |
| z_f | per row at q̄_t; TX17′ asserts mean 1 on switching causes (fails with different means, tests nothing with equal ones) | frame form at q_{t−1}, ŝ²_f with epistemic and between-cause parts unscaled (CCEH1 EH3-m2), TX17′ against 1 + pΔμ² [P-EI1] |
| [F2] variance | needs [·, K] | `err_var(per_hypothesis = True)` (§7) |
| [F4] `cause_birth` | absolute α_floor; 2-slot encoding | EH2's `birth_prior`, `resp_mask` (relative floor); v8's one-hot |
| Read variance | B(τ)[Σq_jM_j² − (Mq)²] | [owed: CCEH1 EH3-m1: σ² = (L⊙L)B(τ)[Λ̃⁻¹q] + Σ_j q_j(LA(τ)(M_j − Mq))², one contraction, no assignment; not in EI1's brief row] |
| Jacobian claim X5 | non-negative one-step Jacobian | restated "at fixed a"; responsibility-Jacobian norm and clip share logged; gate arm `lik_grad = sg_state` reported if the clip share exceeds 5 % (CCEH2 EH3-m2) [owed] |
| Hold | own bit | implemented |
| G5 | EG2's cell copied | rewritten (§5.5) |
| Doors | TX20 | R1–R6 (§6.9); R5 its second door |
| Logs | entropy, filing apart, capacity | + self-filing share (filed into argmax q̄_t) per level; cause run lengths; realised births beside EH2's (§6.4) |
| Nesting | EH2 corner (TX22), EH4-C corner (TX21); the 2 × 2 square on the recurrence slice | its rules 1 and 3 need its corners' seeds; under a lean P3, EH4-C's seed SD is borrowed from EH3's own, labelled (CCEH2 EH3-m4) |
| Budget | 10–18.5, central 14; lean 5.5–10.5 (8); +2.0–3.5 if the EH4-C pair is not booked | re-priced as P5 (§12.2) |
| Memory | 10–13 GB (L = 600); 12–15 GB (L = 1,200 every 10) | CCEH2: ≈ 17–18 GB at L = 1,200 every 10; fits; the phase-0 test decides (§2.4) |

---

## 9. Row-compliance and code tests (phase 0; nothing trains until all pass)

**A row whose test fails is reported "not implemented" for that entrant, never as a reading.**

### 9.1 One test-name registry (harness-owned; files import by name, never by number)

The EH files' numbers collide (EH1's TTn = EG3's Tn for n = 17…30, with TT30 the rate test and TT32 "same function object"; EH4's TT20 = rate, TT23 = Riccati, TT24 = guard, TT30 = compiled = eager, TT32 = key route; v7's T-TD1–T-TD5). **v8 fixes one name per content; every number below is an alias, kept only for traceability.** EI1 writes its tests against these names [P-EI1].

| Name | Content | Aliases as written |
|---|---|---|
| `td.rate` | one-hot constant key, i.i.d. features, `fresh`: Λ − Λ₀ grows by 1/ω per lived τ_h; `pi` below it while v > 0; `step` overcounts by 1/(1 − γ) | EH1 TT30, TT32 (part); EH4 TT20; EH3 TX11; v7 T-TD1 |
| `td.same_object` | `td_evidence`, `err_var`, `zf` are one object in every importer | EH1 TT32 |
| `td.errvar.calib` | err_var per setting against brute Var(δ) in fp64; `per_hypothesis` against EH3's closed form | EH1 TT17; EH4 TT17; EH3 TX6; v7 T-TD2 |
| `td.zf.switching` | frame form: mean z_f² = 1 + pΔμ² on a two-state Markov key with state-dependent means, the same on every discount; old statistic and `zf_ref = row` reported | EH4 TT31; EH1 TT31 (per-row form, withdrawn); EH3 TX17′ (withdrawn form); v7 T-TD3 (rebound) |
| **`td.zf.ar1`** (new) | AR(1) features (φ ∈ {0.5, 0.9}) with a switching mean: mean z_f² = 1 ± 0.02 per discount after warm-up under the chosen scale; η₁ω₁'s value reported beside it | CCEH1 TT31′ |
| `td.zf.scale` | ŝ²_f = err_var₁(k, k)/(1 − γ₁)² (epistemic unscaled) | EH4 TT39 |
| `td.zf.rowlocal` | his frame never changes ς on her rows, and the reverse | EH4 TT38 |
| `td.nest.n1c` | N1-C = EH1-C/slot bit for bit | EH1 TT21; EH4 TT19; v7 T-TD4 |
| `td.vol.bracket` | vol × td: mean (ς̃Z)² − c_ℓ = 0 at every level, incl. the switching-key case | EH1 TT33; EH4 TT33; v7 T-TD5 |
| `td.vol.riccati` | δ₂ = κ(Z² − c), w₂ = κ at the Riccati fixed point; `vol_line = off` gives A ≡ A₀ | EH1 TT22; EH4 TT23 |
| `td.keyroute` | key-route diagnostic zero under `key_detach`; JVPs equal finite differences | EH4 TT32 |
| `td.compiled_eq_eager` | 25-step segment with a gap, a reset and every row draw | EH1 TT29; EH4 TT30; EH3 TX15 |
| `guard.*` (R1–R6) | §6.9 | EH1 T46, TT23; EH2 C24; EH3 TX20; EH4 TT24; EH5 V14, T-S1 |
| `trk.*` | TR1–TR7 (accuracy, reset at birth only, checkpoint, live parity, leak, **warm switch**, hold's population) | v7 TR1–TR7; EH1 T51–T54; EH2 C30; EH4 TT34; EH5 V18, T-L1′; EH3 TX23 |
| `hold.*` | own bit independent of `keep.decay`; no writes; `keep_vs_floor` both values; tracker excludes held | v7 T-H1–T-H4; EH1 T54, T55; EH2 C31; EH4 TT35; EH5 V17 |
| `rows.*` | U1–U3; `rows.no_named_inputs` | v7 U1–U3; EH1 T45; EH3 TX24; EH4 TT36; EH5 V19, T-U1 |
| `floor.*` | retention ≥ r_min at each level; `floor.none_reaches_zero`; `keep_vs_floor` both values | EH4 TT37; EH1 T47 |
| `pull.*` | `pull.off_means_fixed`; `pull.undefined_cell_raises` | new |
| `cb.*` | C17, C22, C28; TX7, TX8; `cb.diag_equals_overlay_at_floor` | EH2; EH3 |
| `centre.mean_zero`; `centre.quadrature` | bracket mean 0 at every level; 64 nodes against adaptive quadrature to 2·10⁻⁵, ν ∈ [1, 10³], at sg(ν) | EH1 TV17; EH4 TT33; EH5 V3′, V16 |
| `g1.*` | G1 invariance at off (T40′, C18, TX16, TT21, V15, T-G1); `g1.regrad_bitwise` (recomputed logits equal stored at unchanged parameters, from the fp16-cast context); `g1.lr_dependence` (logit change across one optimiser step, own loss terms masked vs unmasked, reported) | EH1 T40′, T49′; EH2 C32; EH5 V15 |
| `num.*` | T26″ and **T26‴** (two dominant writers with fractional, nearly parallel keys beside a held slot, πΣ̄ ∈ {10⁶, 10⁸}, against a 50-digit reference, tolerance 10⁻⁸) [P-EI1]; C26 (direct likelihood to 10⁻² nats); C8′/TX10 (200-nat gap); T28″ | EH1, EH2, EH3 |
| `mem.long_run` | one L = 1,200 chunk in the K4 phase at the entrant's B; peak logged; decides two-level (§2.4) | new (CCEH2 J1) [P-EI1] |
| `perf.*` | LU timing at B ∈ {48, 64}; per-segment buckets with no host sync (`torch._assert_async`); **T-E9 and F's 1,000-step timing, run in phase 0 whatever the set** (CCEH2 EH5-m1) | EH1 §5.2; EH5 T-E9 |
| `carry.reset_pass` | the reset re-pass equals a fresh stream from the gap | EH4 TT28; EH3 (implied) |
| `k4.*` | per reading, both (iii) forms, per-stream `where` equals sub-batched | v6 §5.6.3; C11; TX19; TT27 |

### 9.2 Per entrant (as written, plus v8)

| Group | Tests |
|---|---|
| Harness | `trk.*`, `rows.*`, `centre.*`, `hold.*`, `floor.*`, `pull.*`, `td.*`, `guard.*`, `carry.reset_pass`, `mem.long_run`, `perf.*`, T-W (mixed strict readings in one batch equal sub-batched runs; no per-stream Python branch) |
| EH1 | T1–T56 as written (with T26′, T26″, T27′, T28″, T40′, T49′, T51–T56), TC1–TC10, TV1–TV17, TT1–TT33 renamed by §9.1; **T26‴** [P-EI1] |
| EH2 | C1–C35 |
| EH3 | TX1–TX26, **TX27** [P-EI1]; TX17′ rebound to `td.zf.switching` |
| EH4 | TT1–TT40 renamed by §9.1; `td.zf.ar1` |
| EH5-V | V1–V19 (V3′, V8′, V9′, V10′, V11′, V15–V19) |
| EH5-P | T-E (incl. T-E5′, T-E7, T-E8, T-E9), T-K, T-G1, T-G2′, T-L1, T-L1′, T-L2, T-N1, T-R1, T-A1′, T-S1, T-U1 |
| EI3–EI6 | [P-EI3]…[P-EI6]: the template's test rows (§14) |
| Shared | leak test (including the common keep flag); "first step after reset finite"; "gap = one step" |

---

## 10. The cross-family comparison slice (kept, with v8's rows)

Every evaluation stream is scored a second time with every restricting row at its unrestricted value: `k4_write` 1, `k4_words_input` on; D172 and no modifiers; `self_write` 1; keep unset (hold off, sub-rows 0); **permanence floor none with pull on** (cell 2; the slice is defined at a value every baseline can represent and nothing in that choice is a default of the switch); `partner_drain` none; store ψ = 0, `ring_seconds` ∞, `gap_replay` 0; `innovation_bound` at the shared draw, every level side by side, unclipped targets; `cause_birth` at the shared draw, every level and overlay point side by side (none a headline); `absence_clock` raw. ≈ 0.3–0.6 GPU-hours in all. The band is scored on the slice, reported only.

---

## 11. Decision rules (fixed before training)

### 11.1 Rules 1–10 (v7, kept, amended)
1. **Gate:** stable, competitive, alive (each file's own statistics), plus: tracker population-share logged per code (no longer a pass/fail condition, since population-until-warm is the rule); the J > 2 denominator's minimum above 10⁻¹² with no clamp; **mean z_f² per person × channel group in [0.8, 1.25] and τ₁ ≤ 0.3 s** for TD entrants [P-EI1]; LU failure share 0 or logged. The gate never ranks entrants.
2. **A candidate counts only if it beats its own nesting baseline** (§1.1) on L_pred at 2–30 s on k ≥ 2, by more than both twice the seed SD and the bootstrap 95 % half-width (1,000 person resamples). Otherwise it is scored as that baseline. **EH2's margin uses C/slot's own three seeds** (booked in P2, never cut).
3. **Every level of every row, side by side, no level a reference.** A cell shows a sign flip only if significant in the sense of §11.2 step 5; an opposite sign that is not significant is reported "not resolved at that level". The words "headline" and "robustness" are struck.
4. **Family rules, as each file pre-registered them**, with the level clause replaced by rule 3 and **every arm choice made by Rule A** (§11.2): EH1 §5.5 (slot against delta; R-off; R = 2; the store A0 against A2, A1, A1′ at ψ = 1 and `ring_seconds = 64`; `record_ctx` and `rate_input` reported, never adopted); EH2 §5.4 (against EE1-C/slot; one belief per moment against `cause_per = bin` at L = 600 and at bins 5–6 from the L = 1,200 pair; births; outcome filing; keeps the old beside the new; **each at every `cause_birth` level and overlay point**); EH3 §5.4 rules 1–4, 6 (rule 5 replaced by Rule A); EH4 §12.4 (EH4-C against N1-C; C against V when V runs; N2-C, N3-C, N4 **at gate scale in the first wave, labelled "gate scale"** (CCEH2 EH4-m3); reach); EH5-V §V.8 (V1–V4, V6, V7 under Rule A; **V5 withdrawn**, §5.6); EH5-P §P.4 (**replaced by Rule A**, §11.2).
5. **Across families:** nothing averaged; margins over the GRU and the best general baseline on the slice, every level side by side; two candidates ranked only under rule 2's margin, paired by stream.
6. **Strict K4 readings:** only for compliant entrants, paired by stream, never to rank across families, each with the bias sentence; (iii)-kept always with "narrower than (iii)"; A0's within A0 only.
7. Extras off: a claim that holds only with an extra term is carried by the objective. Band training is reported as such.
8. Keep side: reported at each keep code, criterion, decay, hold and sub-row value; never from the unset half alone.
9. Ablation predictions, written before training, are checked as written.
10. The band and the carry metric enter no rule except a file's own reach or secondary rule that names them.

### 11.2 Rule A: the only rule for any arm choice by data

**Applies to every architecture arm a file chooses by comparison**, and only to those. It changes the statistics of an engineering choice; **it decides no switch.**

**In Rule A (as written in the files):** EH1 slot against delta, R-off, R = 2 (store tier); EH2 `closing`, `lik_temper`, `ctx_at`, `mix_var`, `read_noise`, `score_lik` (by its glitch trigger), `ctx_rows`, `maps`, `lik_grad` (by its clip trigger); EH3 `lik_rows`, `lik_var`, `lik_temper`, the fresh-part filing arm, `read_form` (corner), `maps`; EH4 C against V, `boot_noise`, `var_read`, `nstep`, `write_form = delta` (V), `target_net`; EH5-V `interval_span`, `tau_seats`, `vol_weight`, `mod_sign`, `obs_interval` (V7), μ against MOD-const (V2); EH5-P `precision_write` {count, kdn, kdn_fwd}, `gain_form`, `kdn_mu`, `kdn_noise`, `gate_box`, `delta_norm`; any arm a later file adds.

**Not in Rule A (decided by fidelity or calibration, never by loss), because each defines what a switch's coordinate means:** `hold_stat` (§5.7); the z_f form, its reference row and its scale (§7); the outlook keep form [P-EI1]; log1p (a labelled arm beside the dilute cells, never replacing, §5.6); `record_ctx`, `rate_input` (reported only); `td_clock = step` (not offered).

**The steps.**
1. **Eligibility,** as each file states (gate passed; alive; EH5-P's amplification measures ‖V − V₀‖_F ≤ 10× its 10-min value and ρ_amp ≤ 3; F's kernel timed in phase 0). If one arm fails, the other is chosen; if all fail, the file's fallback order.
2. **Cells, pre-registered before the full runs.** The harness grid is
   - **𝒞₀ = innovation level (5) × [keep unset × joint (pull, floor) cell (5)  ∪  keep set × budget (3) × criterion (2)] = 5 × 11 = 55 cells**;
   - **never pooled over floor levels (or the pull cell) or keep criteria** (CCEH3 EH5-S1);
   - extended by an entrant's own dimension where its file names one: cause entrants × `cause_birth` {learned, erase, overlay at 10⁻³, 1/16, 1/4, 1} (× 6); EH4 × hold {off, on} in C and V (× 2);
   - **pooled inside a cell by the shared draw (stated in the pre-registration):** keep level code, `keep.decay`, hold (except where a file adds it), sub-rows, store codes. Strict-K4 streams are outside Rule A cells (D172 only).
3. **Evaluation design, fixed now.** Full-run choices: each cell is evaluated **by replication** on a pre-registered random fraction f of the `eval_disjoint` dev chains with k ≥ 2, the same chains for every cell, arm and seed (paired). **f = ¼ for families whose full evaluation pass costs ≤ 0.04 GPU-h (EH5-P); f = ⅛ otherwise (map entrants).** Gate-scale choices: the gate's own evaluation, cells partitioned by the shared draw (no replication), labelled "gate scale".
4. **Minimum detectable difference per cell,** computed from the gate before any full run: MDD_c = (q_FW + t_{0.8,df})·SE_c, where **SE_c comes from the gate's paired per-stream variance in that cell** (not from a two-run learning-rate spread, CCEH2 EH5-S2), q_FW is step 5's simultaneous critical value, and df is the pooled seed df of the family. **A cell whose MDD exceeds step 6's global margin is "underpowered":** scored and reported, unable to produce a flip.
5. **A sign flip counts only if significant:** the cell's interval excludes zero on the opposite side, using **simultaneous max-|t| bootstrap intervals over the powered cells of that comparison** (streams resampled, seeds pooled, 2,000 resamples), at level α/k, where k is the number of comparisons pre-registered in the family (below). No normal quantile is used (CCEH2 EH5-S2: with df = 8, the one-sided t quantile at 8.3·10⁻⁴ is about 4.3, not the normal 3.1).
6. **Global margin:** an arm wins if its mean over the shared per-stream mixture is better by more than max(2 × the across-seed SD at the pooled df, the bootstrap 95 % half-width over interactions), with **3 seeds per arm**, **and no powered cell shows a significant flip.** This is EH5's "pooled winner" branch, now the one pooled test for every file. With three or more arms, the best mean wins only if this holds against every other eligible arm.
7. **Comparison order (EH5-P, folded in):** stage 1 F against K; stage 2 C against **each** KDN arm that stage 1 did not eliminate by a winner outcome, and C wins only if it beats each (CCEH1 EH5-m2: no winner's curse from choosing a representative on the same chains). So k ≤ 3 for EH5-P. Other files: k = the number of arms minus one, in the file's stated order.
8. **Outcomes, fixed now:**
   - **winner:** step 6 holds;
   - **level-dependent:** at least one powered cell shows a significant flip of each sign: **every arm involved is kept and reported per cell**; no tie-break hands one arm the cells where it lost;
   - **null at every powered cell** (no global margin, no significant cell): **the file's labelled engineering tie-break**, with the achieved MDDs stated:

| Choice | Tie-break on a null (engineering, labelled) |
|---|---|
| EH5-P stage 1 (F against K) | F if eligible (self-consistent in the forward-KL sense); else K, labelled "mean-field" |
| EH5-P stage 2 (C against KDN) | the KDN arm that survived stage 1 (labelled engineering) |
| EH1 slot against delta | slot (one per-slot form, no joint solve), labelled "cheaper" |
| EH3 `lik_temper` | `phi` (one observation model for filing and writing) [P-EI1] |
| EH3 `lik_rows`; `lik_var` | `all`; `ktd` (the forms the lines are written in) |
| EH2 `lik_temper`; `ctx_at`; `closing` | `w`; `first`; `pool` (as written) |
| EH4 `boot_noise` | `off` (EH4's form) |
| EH4 C against V | both kept (EH4's own rule 2) |
| EH5-V engineering arms | the file's first-listed value |
| any other | the file's first-listed value, labelled |

9. **Secondary rule** (EH5-P's stage-2 null: the long runs, k ≥ 4 and carry after gaps ≥ 10 min): same steps on its own metric, **borrowing the main runs' seed SD**.
10. **Label-permutation check** (no training cost): the whole rule re-run on 200 pre-registered permutations of arm labels within the gate runs; the share returning "level-dependent" or "winner" is reported beside the real result as the rule's false-positive rate.
11. **Seeds the rule needs are booked and never cut** (§12.6): EH5-P's C, K and F; EH1's C and C/slot (three each).

**Familywise error, stated.**
- **Per comparison:** with max-|t| simultaneous intervals at level α/k over the C_p powered cells, P(at least one false significant opposite flip | no true opposite effect in any cell) ≤ α/k, asymptotically in the number of streams (bootstrap); per-cell 95 % intervals would give 1 − 0.975^C_p (≈ 64 % at 40 cells; ≈ 75 % at 55).
- **Per arm-choice family** (one file's choice among its arms, k comparisons): ≤ α = 0.05 by Bonferroni over k.
- **Across families:** not controlled jointly. The number of families F in a set is listed in the pre-registration (set A: EH1 slot/delta, EH2's gate-scale arms (up to 9), EH4's (up to 5); set D adds EH5-P's and EH5-V's none in the first wave); the expected number of false flips across the harness is ≤ 0.05·F, and the permutation check's rate is printed beside each.
- **Power:** at the MDD a powered cell is detected with probability 0.8; gate-scale choices are usually underpowered in most cells and then fall to their tie-break, which the report says beforehand (CCEH2 EH5-S2: EH5-P's stage 1 is likely null, since F ≡ K on one-hot keys).

---

## 12. Budget and run order, re-priced from the files (one 24-GB GPU)

**No final set is chosen here.** The EH critics proposed: CCEH1 — EH1, EH2 inside EH1, EH5-P (three arms), EH4's C pair as a cheap shared arm (≈ 132, C-lean); CCEH2 — EH1 store gated, EH2 inside EH1, EH4's C pair, EH3 booked as an arm once its corners pass (≈ 151; ≈ 138 without EH3); CCEH3 — EH1, EH2 inside EH1, EH4-C; EH5-P first in the second wave. Every pick is priced alone (full and lean), every combination is summed, and the choice is the operator's.

### 12.1 Per-epoch figures and peaks (the files'; estimates, not measured), with the boundary term

| Entrant | B | h per epoch | Peak GB at L = 600 | Peak GB at L = 1,200 |
|---|---|---|---|---|
| GRU; Mamba-2; GDN; TXL; WST | 256 | 0.4–1.0; 0.3–0.6; 0.3–0.6; 0.5–1.0; 1–2 | < 4–16 | — |
| EH1-S | 64 | 1.8–3.1 | ≈ 9.3 as written; **≈ 11.7 with the ring term counted at 24 boundaries** (CCEH2 J1) | **≈ 25–27 every 10 single-level**; **two-level ≈ 12–15** (22 live boundaries × ≈ 0.16 GB) |
| EH1-C | 64 | 3.0–5.1 | 10.3–14.8 as written; **12.7–17.2 counted** (14.6–19.6 in the K4 phase) | two-level |
| EH1 C/slot | 64 | 2.1–3.6 | 9.3–12.3 as written; ≈ 11.7–14.7 counted | two-level |
| EH1 store A0, A4 | 64 (48 in phase and long run) | 4.8–8.6 | **18.7–21.2 counted** (EH1: "under 19") → two-level or B = 48, by `mem.long_run` | A0 (48, 1,208): two-level |
| EH1 A1′ | 64 | 0.5–0.8 | — | — |
| **EH2** | 64 | **2.7–4.8** | 13.3–15.8 (14.3–17.8 in phase) | **two-level 10.5–12.1 (11.5–14.1 in phase)**; single every 10: 22.9–25.5, over 24 |
| **EH3** | 64 | **2.2–3.9** (+3 % band) | 10–13 | 12–15 (EH3) / ≈ 17–18 (CCEH2) every 10; fits |
| **EH4-C; N1-C** (band) | 64 | **2.0–3.5; 2.1–3.6** | 8.5–10 | 11–13 every 10 (EH4); `mem.long_run` decides |
| EH4-V; N1-V | 64 | 1.85–3.2; 1.45–2.4 | 8–9 | — |
| EH4-A | 64 | 2.0–3.6 | 9–11 | — |
| **EH5-V** | 64 | 2.4–4.4 | 11.5 compiled as written; **≈ 18 with `xr` versioned (+6.5 GB)**; ≈ 11–12 after in-place `xr` [P-EI1] | ≈ 32 as written; ≈ 13–15 after the repair and two-level |
| **EH5-P** C, K; F | 128 | **1.0–2.2; 1.1–2.6** | 2–4 | small |
| EI3–EI6 | — | [P-EI3]…[P-EI6] | stated with the boundary term (§14) | — |

### 12.2 Blocks (GPU-hours; low–high, central = midpoint)

**H: harness items in every set**

| Item | GPU-h |
|---|---|
| Phase 0: every test of §9 by name (incl. T26‴, TX27, `td.zf.ar1`, `mem.long_run` per long-run entrant, LU timing at B = 48 and 64, T-E9 and F's timing, `pull.*`, `guard.*` R1–R6) | 2.3–3.5 |
| GRU gate (β, two seeds) | 0.3–0.4 |
| General baseline gates | 0.3–0.6 |
| K4-phase gates for entrants that do not book their own (EH1 books three in P1) | 0.2–0.5 |
| GRU full; Mamba-2, GDN, TXL, WST full | 0.4–1; 2.1–4.2 |
| **Bias run** (EH1-C, readings at every birth; never cut) | 3.3–6.7 |
| GRU seeds (2 more); GRU long run | 0.8–2; 0.4–1 |
| **H total** | **10.1–19.9, central ≈ 15.0** |

**E: evaluation** (every level of every row, the slice, the band, the carry re-passes, the recurrence slice, the permutation check, Rule A's replicated cells):

| Set contains | Components | GPU-h |
|---|---|---|
| P1, P2, P3 (E₃) | v7's E₃ (6–9) + **Rule A cells for EH1 slot/delta** (6 runs × 55 cells × ⅛ of a full pass at 0.04–0.11 h ≈ 1.7–4.5) + overlay's fourth point and the diagnostic cell (0.3–0.5) | **8.0–14.0 (11.0)** |
| P1, P2, P4 (E_B) | E₃ − EH4's pair (0.6–1.0) + EG5/EH5-P base evaluation (1–1.5) + **Rule A for EH5-P** (12 runs × 55 cells × ¼ of a full pass at 0.017–0.0375 h ≈ 2.8–6.2) | **11.2–20.7 (16.0)** |
| P1, P2, P3 (or P3 lean), P4 (E₄) | E₃ + 1–1.5 + 2.8–6.2 | **11.8–21.7 (16.8)** |
| + P5 | + EH3's evaluation incl. the 2 × 2 square | +0.5–1.0 |

**P1: EH1, map family, store gated** (EH1 §5.3–5.4 as written; phase 0, bias run and evaluation moved to H and E)

| Item | GPU-h |
|---|---|
| Gate: 34 map runs, 9 store runs, 3 K4 gate runs, hosted smokes (incl. td-C/delta and cause × td [P-EI1]) | 7.1–15.4 |
| Full, 1 seed: S, C, C/slot, the better GDN-λ/γ, GDN-κ, EB1, ν = ∞ | 14.5–24.9 |
| K4 phase inside the runs | 0.8–2.4 |
| Seeds (2 more): S, C, the better GDN | 12.5–21.5 |
| Long runs: S and EB1 at L = 1,200 (single-level low, two-level high, +25 %) | 2.3–5.0 |
| T26‴ guard (a few extra solves on store-tier rows; CCEH1 EH6-m3) | ≈ 0 |
| **P1** | **37.2–69.2, central ≈ 53.2** |
| P1 lean: the better-GDN seeds by trigger only (−2.8–4.8) | 34.4–64.4, central ≈ 49.4 |

**P2: EH2 inside EH1** (EH2 §5.3 as written; C/slot shared with P1; its seeds booked here)

| Item | GPU-h |
|---|---|
| Gate ≈ 17 runs (+ the learned-share-½ run by trigger) | 2.8–5.0 |
| Full, 1 seed: EH2; `cause_per = bin`; no births; prior-only | 10.8–19.2 |
| K4 phase | 0.6–1.7 |
| Seeds (2 more): EH2 | 5.4–9.6 |
| **Seeds (2 more): C/slot** (EH2's nesting baseline and Rule A's slot/delta; CCEH2 EH2-S1) | 4.2–7.3 |
| Long pair at L = 1,200, two-level: EH2 and `cause_per = bin` (2 × 1.25 × 2.7–4.8) | 6.8–12.0 |
| **P2** | **30.6–54.8, central ≈ 42.7** |
| P2 lean: prior-only at gate scale only (−2.7–4.8); **C/slot seeds kept** (never cut) | 27.9–50.0, central ≈ 38.9 |

**P3: EH4's C pair, hosted in EH1**

| Item | GPU-h |
|---|---|
| Gate: EH4-C and N1-C at 2 lrs, band-off run, `boot_noise = pi`, `zf_ref = row`, `stat = whole`, the scale arm(s) [P-EI1] | 0.8–1.4 |
| N2-C, N3-C, N4 at gate scale (CCEH2 EH4-m3) | 0.4–0.8 |
| Full, 1 seed: EH4-C (band) 2.0–3.5; N1-C (band; not shared with C/slot) 2.1–3.6 | 4.1–7.1 |
| K4 phase | 0.2–0.6 |
| Seeds (2 more): EH4-C and N1-C | 8.2–14.2 |
| Paired long runs (half epoch at L = 1,200; single-level low, two-level high) | 2.5–5.5 |
| **P3 full** | **16.2–29.6, central ≈ 22.9** |
| **P3 lean** (gate incl. N2–N4 at gate scale + one-seed pair + K4 phase; seed term from the GRU, claims labelled provisional) | **5.5–9.9, central ≈ 7.7** |

**P4: EH5-P** (EH5 §P.7 as written; evaluation moved to E)

| Item | GPU-h |
|---|---|
| Gate: 31 runs | 2.2–3.7 |
| Full, 1 seed: C, K, F, N-plain, N-window, N-lin, N-count-off; N-full | 9.1–18.8 |
| Seeds (2 more): **C, K, F** (never cut), N-plain | 8.2–18.4 |
| Long runs, L = 1,200: C, K, F, N-plain | 2.9–6.0 |
| Extras off; L = 1 matched | 1.8–3.9 |
| K4 phase (sub-batched where a shadow pass is needed) | 1.8–3.6 |
| **P4** | **26.0–54.4, central ≈ 40.2** |
| P4 lean (gate; C, K, F, N-plain, N-window, N-lin at 1 seed; 2 more seeds for C, K, F; K4 phase) | 16.5–34.9, central ≈ 25.7 |

**P5: EH3 as an arm of EH1** (needs P2's EH2 and P1's C/slot as corners; P3's pair for its rule 1)

| Item | GPU-h |
|---|---|
| Gate ≈ 11 runs + the fresh-part filing arm + `lik_temper` both ways (+ the learned-share-½ run by trigger) | 1.7–3.4 |
| Full, 1 seed: EH3 with the band, K4 phase inside | 2.4–4.4 |
| Seeds (2 more) | 4.6–8.0 |
| Long run, half epoch at L = 1,200 (single low, two-level high) | 1.1–2.5 |
| `lik_temper = phi` as main arm (a definition) | 0 |
| **P5** | **9.8–18.3, central ≈ 14.0** |
| P5 lean (no seeds; claims provisional) | 5.2–10.3, central ≈ 7.7 |
| If P3 is not in the set: one EH4-C run with the band, its seed SD borrowed from EH3's, labelled | +2.0–3.5 |

**S: the store tier** (conditional on its gate for every set: A0 beats A2 at the gate by more than the GRU's seed spread): A0, A4, A1′ full with the phase at B = 48, one more A0 seed, A0's long run at (48, 1,208) two-level, +2–4 fp64 contingency: **+22.5–41.0, central ≈ 31.8.**

**Second wave (priced, not booked):** EH5-V after its memory repair 34–63 (47; lean 29–54); EH4's V pair and EH4-A by trigger (+0–17); EE3 when its kernel exists; EE4 lean; any P-block not in the chosen first-wave set; EI3–EI6 (§14.3).

### 12.3 The sets, priced (none chosen)

| Set | Blocks | GPU-h (low–high) | Central | Days at the centre |
|---|---|---|---|---|
| **A** EH1 + EH2 + EH4-C pair | H + E₃ + P1 + P2 + P3 | 102.1–187.5 | **≈ 144.8** | ≈ 6.0 |
| A-lean | H + E₃ + P1lean + P2lean + P3lean | 85.9–158.2 | ≈ 122.1 | ≈ 5.1 |
| **A+** A + EH3 arm (CCEH2's first wave) | A + P5 + 0.5–1.0 | 112.4–206.8 | **≈ 159.6** | ≈ 6.7 |
| A+-lean | A-lean + P5lean + 0.5–1.0 | 91.6–169.5 | ≈ 130.6 | ≈ 5.4 |
| **B** EH1 + EH2 + EH5-P | H + E_B + P1 + P2 + P4 | 115.1–219.0 | **≈ 167.1** | ≈ 7.0 |
| B-lean | H + E_B + P1lean + P2lean + P4lean | 100.1–189.9 | ≈ 145.0 | ≈ 6.0 |
| **C** EH1 + EH2 + EH5-P + EH4-C lean (CCEH1's set) | H + E₄ + P1 + P2 + P4 + P3lean | 121.2–229.9 | **≈ 175.6** | ≈ 7.3 |
| C-lean | H + E₄ + P1lean + P2lean + P4lean + P3lean | 106.2–200.8 | ≈ 153.5 | ≈ 6.4 |
| **D** all four, EH4-C full | H + E₄ + P1 + P2 + P3 + P4 | 131.9–249.6 | **≈ 190.8** | ≈ 7.9 |
| B, C or D + EH3 arm | + P5 + 0.5–1.0 | +10.3–19.3 | +≈ 14.8 | +≈ 0.6 |
| Any set + the store tier | + S | +22.5–41.0 | +≈ 31.8 | +≈ 1.3 |

### 12.4 Reconciliation with the record

| Source | Central | v8's matching set | Difference and why |
|---|---|---|---|
| EH6 (v7) | A 132; B 150; C 158; D 172 | A 145; B 167; C 176; D 191 | v7 priced the EG files before EH1–EH5 landed (CCEH2 EH6-S3) and booked no Rule A replication |
| **CCEH2 §2.6** | **A 137; B 157; C 165; D 180** | A 145 (+8); B 167 (+10); C 176 (+11); D 191 (+11) | **E +3 to +9:** Rule A's replicated cells for EH1's slot/delta (≈ +3) and, where EH5-P is in, 55 cells instead of EH5's 20 (CCEH3 EH5-S1: no pooling over floor or criterion) plus EG5's base evaluation (≈ +4–5); **P1 +1.2, P2 +1.7, P3 +0.9:** two-level time on long runs priced at the high end (CCEH2 J1), the τ₁/scale gate arm, the T26‴ guard (≈ 0). CCEH2's E (6.5–10) did not include Rule A's cell passes for EH1 |
| CCEH2's own first wave (EH1, EH2, EH4-C, EH3 arm) | ≈ 151 (lean ≈ 121; ≈ 138 without EH3) | A+ ≈ 160 (lean ≈ 131); A ≈ 145 | same causes as above (+8–10) |
| CCEH1 | C-lean ≈ 132 (93–171) | C-lean ≈ 154 | CCEH1 quoted v7's C-lean; v8 adds EH1–EH5 as written and Rule A's cells |
| EH1 alone | ≈ 61 first wave | P1 + its share of H and E | consistent (EH1's 43–79 includes its phase 0, bias run and evaluation) |
| EH2 alone (inside EH1) | ≈ 38 | P2 ≈ 42.7 | + C/slot seeds (4.2–7.3), long pair at ×1.25; − phase 0 and evaluation (in H, E); CCEH2's ≈ 45 includes its evaluation |
| EH3 alone | ≈ 14 | P5 ≈ 14.0 | consistent; evaluation in E |
| EH4 alone | ≈ 39; hosted minimum 4.5–8 | P3 ≈ 22.9; P3 lean ≈ 7.7 | P3 is the C pair only |
| EH5-P alone | ≈ 43 | P4 ≈ 40.2 + its evaluation | consistent |

### 12.5 Reserve triggers (each file's own, pre-registered; a reserve of ≈ 15 GPU-h)
- 2 more GDN-κ seeds if EH1-C's margin lies within 3× its seed SD (+5–8.4);
- `maps = two` in EH1 if the gate's seat overlap > 0.2 (+1.7–3);
- the two-rate and trace arms if S's saturated share is alive (+3.4–6);
- EH1-C at L = 1,200 if its slow rates move > 2× at the gate (+2.8–4.7);
- EH2's `mix_var = off` full run by its trigger (+2.7–4.8); `score_lik = student` by its glitch trigger (cost 0); `lik_grad = sg_state` gate arm if the clip share exceeds 5 % (≈ 0.2);
- EH4's V pair on the band if EH4-V passes rule 1 (+1.7–2.7); `nstep = ring` full if it beats EH4-C at the gate by more than the GRU's seed spread (+2.3–4.2);
- **the store tier** exceeds the reserve: if it fires, it takes the first slot of the second wave.

### 12.6 Cut order, fixed in advance (engineering; if measured step times exceed §12.1's tops by more than 30 %, or a budget binds)

The order is **by run type, not by pick**, through step 7; step 8 is a pre-registered rule, so nothing is handed to the operator (CCEH3 m2). Like any plan, it is reported to him and open to his override; it asks him nothing.

1. **Non-decisive full runs to gate scale:** EH5-P's N-full, N-count-off and the L = 1 matched run; EH2's prior-only.
2. **Baseline extras:** the GRU's long run; WST's full run (TXL stays).
3. **EH5-P's extras-off run** to gate scale.
4. **Seeds no rule needs:** EH1's better-GDN seeds (to trigger); EH5-P's N-plain seeds.
5. **Rule A's replication fraction halves once** (f → f/2), with the MDDs recomputed and stated.
6. **Paired long runs to half an epoch** (EH1-S with EB1; EH2 with `cause_per = bin`; EH5-P's; EH4's and EH3's already half). EH5-P's secondary rule then reports a stage-2 null as null.
7. **Lean forms, block by block,** in the order of step 8's ranking (the lowest-ranked block first): P3 → P3 lean; P5 → P5 lean; P4 → P4 lean; P1 → P1 lean (P2 lean is already reached at step 1).
8. **If the set still exceeds the budget, one pick moves to the second wave, by this rule:** the pick with the **fewest first-wave picks among the three critics of the latest completed critique round at the pre-registration freeze**; ties go to the pick with the larger central cost; further ties to the pick later in the run order (§12.7). EH1 is never moved (every pick runs on it). Labelled "engineering". *On round EH's critiques, for illustration only (EI's critics will supersede them):* EH2 and EH4-C have three first-wave picks each, EH5-P one (CCEH1), EH3 one (CCEH2, conditional); EH5-P (40.2) would move before EH3 (14.0).

**Never cut:** phase 0; the bias run; every-level evaluation (single pass per run); the slice; the band's scoring and the carry re-passes; EH2's `cause_per = bin` run; every `cause_birth` level, the four overlay points and the diagnostic cell; every cell of the joint (pull, floor) row; **the seeds Rule A needs** (EH5-P's C, K and F; **EH1's C and C/slot**, which are also EH2's nesting baseline: CCEH2 minor 4, made stronger); EH4-C's band-off gate run; the fidelity log.

### 12.7 Run order, in one list (engineering, fixed)
1. **Phase 0.** Nothing trains until every test of §9 passes (including T26‴, C2, C8′, `td.rate`, `td.zf.switching`, `td.zf.ar1`, `centre.*`, `trk.*` with the warm switch, `rows.*` against v8, `pull.*`, `guard.*` R1–R6, `mem.long_run`, the LU timing, T-E9 and F's timing).
2. **GRU gate** (fixes β; two seeds for the borrowed SD of gate-scale choices).
3. **EH5-P's gate** if P4 is in the set (an independent code base: checks the harness end to end early).
4. **EH1's map gate**, then the **hosted smokes** (cause, vol, td, td-C, td-C/delta, vol × td, cause × td) [P-EI1].
5. **After C/slot passes:** EH2's gate and EH4's C-pair gate (C2 and `td.nest.n1c` import it). **After both pass:** EH3's gate (its corners), if P5 is in the set.
6. **EH1's store gate after EH1-C passes**, timing the LU and the per-segment buckets.
7. General baselines' gates; new-field gates (stand-alone after step 2, hosted after step 4), if in the set.
8. **Pre-registration freeze:** Rule A's cells, f, stream counts and MDDs; the fidelity rule's thresholds; the cut rule's critic counts; written to the run log before any full run.
9. **Full runs:** GRU → EH1 (C/slot, C, S, GDN-κ, the better GDN, EB1, ν = ∞) → the bias run → EH2 (EH2, `cause_per = bin`, no births, prior-only) → EH4's pair (EH4-C, N1-C) → EH3 → EH5-P (C, K, F, N-plain, N-window, N-lin, N-count-off, N-full) → Mamba-2, GDN, TXL, WST. The K4 phase applies to streams born in each run's last 20 %. (Skip blocks not in the chosen set.) *Why this order:* decisive and nesting runs before extras, so a budget that binds late cuts what §12.6 cuts first; EH1's C/slot first because three blocks import it.
10. Seeds (Rule A's first), then long runs (two-level where `mem.long_run` requires it); Rule A's choices; the `hold_stat` fidelity decision.
11. **Evaluation** on `eval_disjoint` test after all selection on dev.
12. **Second wave, by the first wave's results:** the store tier if its gate margin held; any first-wave-eligible pick not in the set; EH5-V after its memory repair; EH4's V pair and EH4-A by trigger; EE3; EE4 lean; EI3–EI6 entrants. **Substitution (fixed):** if EH2 fails its gate, EH5-P takes its slot; if EH4's C pair fails, EH5-P takes its slot; if EH5-P is in the set and fails, EH4's C pair at full form takes its slot; if two substitutions compete for one slot, the one earlier in this list wins.

---

## 13. Logs (decide nothing)
- Far-bin gradient per bin: keys and weight heads (L = 600 against L = 1,200); the per-bin share of encoder gradient (EH5-V).
- Trackers: population-table share per level code; overflow share; κ_k and κ_h per row group and level.
- Hold: held share; share held without a keep trigger; **fidelity per `hold_stat` and level code** (§5.7).
- **Rate response to the moment's statistic beyond p99 at every level, per entrant** (H1, CCEH3 ruling 5).
- EH1: the (2C) denominator's minimum; LU, `chol_active`, first-order and **leave-one-out-guard** shares; c_w against c per reading.
- EH2 and EH3: births per lived minute per `cause_birth` level and overlay point over the long run, **EH3 beside EH2's at the same A_rel**; the prior-decisive share per level and age decile; capacity and saturation; refiling TV per bin (EH2); **self-filing share and cause run lengths** (EH3); responsibility-Jacobian norm and clip share; α-head gradient per level.
- EH4 and EH3: τ₁, η₁; mean z_f² per person × channel group under each scale; the outlook-shift share of δ; key-route diagnostic numbers; **key-motion share of the outlook keep form** [P-EI1].
- EH4-A and EH5-V: mean bracket per key-support bin and level against c(level); A at the clamp; μ's sign where Σκ² ≥ 100.
- EH5-P: γ̄ per stream; key-flagged against box-only-flagged; Â_h for C, K, F with the convergence flag.
- The K4 phase's effective strict share; A0's separately.
- The joint (pull, floor) row's realised shares; the diagnostic cell's share.
- GPU utilisation per phase; recompiles; `max_memory_allocated` per run type.

---

## 14. Entry template v8 (for any new entrant, hosted or stand-alone)

### 14.1 What a file must state (one row each)

A design enters by filling every row in its own file. The harness then applies §2–§13 unchanged. A row left empty is reported "not implemented" for that entrant.

| Row | What the file must state |
|---|---|
| **Placement** | hosted on EH1's code base (which `second`, `target`, `rows`, `key`; the interface methods it implements; the supported-combination row it adds; what it refuses) **or** a stand-alone family (its own `core`, with the harness's iterator, decoder, VIB, objective, trackers and `OperatorRows`) |
| Constants | τ_max = 60 s; 1 epoch; the curriculum; the gap law; checkpointing per §2.4 |
| **Objective** | the harness's prediction objective (L_pred over both people's features at the loss horizons, the VIB and the decoder), plus any term of its own as a loss; **no term rewards his expressions**: any target that is his feature enters only as a prediction loss symmetric with hers, never as a reward, a maximisation or a score of her outputs by his predicted response (EI brief, carried) |
| Data | Seamless train split through `training/data/loader.py` (both people at 100 ms; native streams only if the file says which and why); **no mark or input head reads the loader's pair-level turn labels** (`who`, `floor`, `silence_kind`, `bc_a`, `bc_b`), which name situations |
| **u map** | its map from `OperatorRows`' 40 slots to its parameters; its sub-row 1 and sub-row 2 meanings (§3.3); the rows it does not implement (zeros) |
| `innovation_bound` | where one moment's evidence enters; the reference of the statistic; where ς enters; any squared statistic and its centre through `vol_centre`; the form at off (bound-free) |
| **G1 route** | every per-moment weight and the context it is read from; which rates see the present moment; any train-time O(lr) dependence |
| G2 gate | any content-selecting gate and its value at off |
| `keep_singular` | what is kept and from what; its own statistic; its tracker instance (statistic, row groups, sample population); level × budget map; `keep.decay`; sub-rows |
| Hold | own bit implemented, or "not implemented" |
| G5 | what a larger moment does to its own persistence at each level, including rate and key (or index) routes |
| **Permanence floor** | the rates it bounds; the map from the log-rate code; both `keep_vs_floor` values coded; any r_lo (must be 0 or on the row) |
| **Prior pull** | which lived means relax toward what, at what learned rates; **what "pull off" does** (the rate on means ≡ 0, second states unchanged), or "not implemented" with the reason and the plain label |
| `keep_vs_drain`; `mourn.drains` | the object of his alone, or why none; scopes; not drawn |
| Erasing or overlaying | what a later contradiction does; any lever, every level reachable and drawn; overlay levels scale-free; erase labelled a construction where it is one |
| K4 | (i), (ii-a)/(ii-b), both (iii) forms and their costs; **which of his streams may reach which quantity under each reading** (for an inverse model: which may reach the inverse); word clause at factor 1; broader settings labelled; per-stream `where` |
| ϑ_N | whether it has a generator of her own acts |
| `own.time` | what the clock reaches; any computation during an absence and its budget; how a day-long gap is handled |
| **`seek.forecast` routes** | R1–R6 (§6.9) each with its test, **and every route its own state opens** (a coupling coefficient at a hypothetical change of hers; an intensity conditional on a hypothetical event of hers; a forward model of him from her act; a second-order state at a hypothetical act), each closed by a named test; the guard's label |
| `omission.stings` | if it has a compensator or a non-arrival term, the stance rows written beside the switch, none chosen |
| TD targets | `td_evidence`, `err_var`, `zf` imported by name; `td.*` passed |
| **Arm choices** | which arms Rule A decides; its own cell dimension, if any; its labelled tie-break per choice; which choices define a switch's meaning and are decided by fidelity or calibration instead |
| Switches with a new place | any row of §6.11 it gives a place, with every level and none chosen |
| **Nesting baseline** | the decisive arm (the brief's, where it names one) and whether its seeds are booked elsewhere |
| **Budget** | per-epoch time e at B; gate runs; full runs; K4-phase share; seeds; long runs; evaluation (§14.3's formula), central and range |
| **Memory** | Peak ≈ (live boundaries) × (state + current ring block + tables) + (segment) × (activations) + L × (per-step outputs) + fixed, at L = 600 and L = 1,200, in the K4 phase; its `mem.long_run` |
| Band and carry | whether it reaches 60–120 s through its state, the decoder, or by extrapolation in τ; its `birth_state()` for the carry reset |
| Tests | its own, named into §9.1's registry (no bare numbers), with the harness's `trk.*`, `rows.*`, `guard.*`, `pull.*`, `floor.*`, `carry.reset_pass`, `k4.*`, `g1.*` |
| Logs | what it adds to §13 |

### 14.2 Placeholder rows for round EI's new fields

| Row | **EI3** coupling state [P-EI3] | **EI4** event model [P-EI4] | **EI5** model of the other [P-EI5] | **EI6** persistence [P-EI6] |
|---|---|---|---|---|
| Placement | hosted or stand-alone: [P-EI3] | [P-EI4] | [P-EI5] | [P-EI6] |
| Nesting baseline (the brief's) | EH1's joint map at equal parameters | EH1 and EH4's discounted futures | [P-EI5] | EH1's size setting (S); SSMs as the same class |
| Objective beyond the harness's | [P-EI3] | point-process likelihood of both people's learned marks (no named events) | [P-EI5] (second-order state from his responses to her behaviour as loader features) | [P-EI6] |
| K4 | which of his streams may write the coupling state | which of his streams may form marks | **which of his streams may reach the inverse** | [P-EI6] |
| Doors to the handle | R7: coupling at a hypothetical change of hers | R8: his intensity given a hypothetical event of hers | R9: forward model of him from her act; second-order state at a hypothetical act | R2 (state consumers) |
| Floor / pull | [P-EI3] | [P-EI4] | [P-EI5] | **chains of coupled variables or a slow integrator: which rates the floor bounds and what "pull off" sets** |
| Switches near which it may sit (placement only) | `mourn.drains` (his coefficients), K4 | `own.time` (gaps), `omission.stings` (compensator), `detach` | K4, ϑ_N, L27, guests' templates | `ache.ages`, the floor, the prior pull |
| u map, sub-rows, tests, budget, memory | [P-EI3] | [P-EI4] | [P-EI5] | [P-EI6] |

### 14.3 Pricing a new entrant (a formula; GPU-hours)

With e the entrant's per-epoch time at its B, g its gate runs, and the harness's ratios (a gate run ≈ 0.06 e; K4 phase ≈ +7 % of full runs; long runs half an epoch at ×1.25 two-level):
- **Hosted, nesting baseline booked elsewhere** (for example EH1-S or C/slot): ≈ e·(0.06 g + 1.07 + 2 + 0.63) + 0.5–1.5 evaluation. At g = 10 and e = 2–4 h: **≈ 10–19, central ≈ 15**; lean (no seeds) ≈ 6–11.
- **Stand-alone, its own baseline also trained with seeds:** ≈ e·(0.06 g + 2·1.07 + 4 + 1.25) + 0.5–1.5. At g = 10, e = 2–4 h: **≈ 17–34, central ≈ 26**; lean ≈ 9–18.
- Plus its phase-0 tests (≈ 0.1–0.3) in H.
These are placeholders until each file states e, g and its baseline; whether any new entrant enters a set is not decided here.

---

## 15. Every objection the EH critics made against EH6, with its repair in v8

| Critic | Objection to EH6 (v7) | Repair in v8 | Where |
|---|---|---|---|
| CCEH1 EH6-m1 | the centre column gives the learned level by 32 points, "differentiable in ν", disagreeing with EH5's 64 points and EH1's "without gradient" | one `vol_centre`, EH5's 64 nodes, ν ≥ 1, at **sg(ν)**; v7's 32-point values withdrawn | §5.6 |
| CCEH1 EH6-m2 | T-TD3 states CCEG1's per-row z_f, which EH4 showed keeps a context bias | rebound to EH4's frame form (`td.zf.switching`); `td.zf.ar1` added | §7, §9.1 |
| CCEH1 EH6-m3 | Rule A and EH5 P.4 are two rules; §12 does not price EH1-S1's guard or EH3-S1's main-arm change | Rule A the only rule, EH5's cells and order folded in; the guard (≈ 0) and `lik_temper = phi` (0) priced as lines | §11.2, §12.2 |
| **CCEH2 EH6-S1** | the pending column was written before EH1–EH5 landed; cells differ (trackers conflict; EG2's peak stale; EG2 hold delivered; EG2 u 40; z_f wrong form; `keep_statistic` stale; EG3 shares delivered; EG3 hold delivered; `td_evidence` and TT namespace conflicts; log1p wording; EG4 `xr` memory; EG4 budget stale; EG5 two rules; EG5 c width; EG5 owed items delivered; H4/H5 delivered; cause × td's z_f open) | **re-tabulated from EH1–EH5 as written, cell by cell:** warm rule binding (§4); EH2's two-level peaks (§12.1); EH2 hold implemented (§1.3); z_A in the overlay slot value (§3.3); frame form (§6.1, §7); sub-row 1 {frame, outlook} (§3.3); (0.4, 0.2, 0.4) everywhere (§3.1); EH4 hold in C, V, A not implemented (§1.3); three functions and a name registry (§7, §9.1); log1p dilute-only labelled arm (§5.6); `xr` in place [P-EI1] with memory stated (§12.1); EH5-V second wave 34–63 (§12.2); one Rule A (§11.2); c ∈ ℝ⁴² (§3.3); delivered items read "as written" (§1.1); EH3's z_f pending (§8) | §1, §3–§9, §11, §12 |
| **CCEH2 EH6-S2** | every EH file implements another warm rule; "re-measured at every 10 % checkpoint" names no data pass | population-until-warm binding on every entrant; table summed from the batch's own trackers at each 10 % checkpoint (no pass); +∞ sentinel; TR6 binding | §4 |
| **CCEH2 EH6-S3** | the budget is low against the files as written (sets ≈ 137/157/165/180); §12.1's EG2 peak is the single-level form over 24 GB | **re-priced block by block from EH1–EH5** (A ≈ 145, B ≈ 167, C ≈ 176, D ≈ 191; leans 122–154; A+ with EH3 ≈ 160), reconciled with CCEH2 line by line; §12.1 states boundary terms; EH2 two-level 10.5–14.1 GB | §12.1–§12.4 |
| CCEH2 EH6-minor 1 | log1p "at learned or dilute" | dilute only, and only as a labelled arm, never replacing | §5.6 |
| CCEH2 EH6-minor 2 | Rule A against EH5's rule | Rule A governs, with EH5's cells, extended, and its stage order | §11.2 |
| CCEH2 EH6-minor 3 | sub-row 1 has no `hold_stat`; z_A has no slot | the per-entrant sub-row table (`hold_stat` in C's sub-row 1, decided by fidelity); z_A carried in the overlay slot's value | §3.3, §5.7 |
| CCEH2 EH6-minor 4 | cut item 2 ("the second extra C/slot seed") weakens the nesting baseline EH2's rule and EH3's rule 3 use | **C/slot's seeds are never cut** (Rule A's slot/delta needs them as well as EH2's margin) | §12.6 |
| CCEH2 J2 (owned by EH6) | two warm rules | EH6's rule binds everywhere | §4 |
| CCEH2 J3 (owned by EH6) | one numbering table, test name → content | the registry; files import by name | §9.1 |
| CCEH2 J4 | the u layout does not meet in four places | 40 slots, z_A in a slot value, sub-row table, EH3 on the 3-slot one-hot, EH1's T45 re-run, EH5-P at 42 | §3.3 |
| CCEH2 J5 | hold support differs between code base and modules | the module governs; one table | §1.3 |
| CCEH2 J6 | c_ℓ three ways; v7 should say dilute only | `vol_centre`; dilute only | §5.6 |
| CCEH2 J1 (memory rule for the harness) | "every 10" is the wrong repair for the map family | two-level by `mem.long_run`; boundary terms in every memory figure | §2.4, §12.1 |
| CCEH2 (sufficient?) | EH3 enters through §8 once J3 and EH3-S1 are applied | §8 tabulates EH3 as written with both pending [P-EI1] | §8 |
| **CCEH3 EH6-S1 = H4** | the prior pull's "off" is untrained, so by the harness's own rule it cannot be chosen and its cost is never scored | **the joint (pull, floor) row, five cells drawn at 0.2 each, scored at every rule**; per-entrant pull-off map; "not implemented" with the plain label where stability needs the pull (EH5-P) | §5.9, §3.3 |
| **CCEH3 EH6-S2** | `hold_stat` chosen by Rule A lets the loss decide what "held" means | removed from Rule A; drawn ½ / ½ as an implementation sub-row until a pre-registered fidelity rule decides; never by loss, never a question | §5.7, §11.2 |
| CCEH3 EH6-m1 = H5 | the floor's 1/week label leans: "a whole life" is a training life | half-life, one-month and one-year columns; the label "spans the training gap law; slower levels identified only live"; no level added | §5.8 |
| CCEH3 EH6-m2 | the cut order's last step hands a pick to the operator, adding a question the record does not have | a pre-registered engineering rule (fewest first-wave critic picks; ties to the costlier; then later in run order), reported, overridable, asking nothing | §12.6 |
| CCEH3 EH6-m3 | population-until-warm makes early "rare" relative to the population | one sentence beside the keep row; the share logged | §4 |
| CCEH3 EH6-m4 | G5 says EG3-C's rates are "decided at t − 1" | corrected: the next step's retention and gains read the present frame through c_t | §5.1, §5.5 |
| CCEH3 EH6-m5 | nothing to repair in `keep_vs_floor`, `cause_birth`, K4, ϑ_N, `own.time`, `mourn.drains`, `seek.forecast` rows | kept | §6 |
| CCEH3 cell 1 | sub-row 1 should read {frame, outlook}, with EH3's {b̃, z_f} placed here | done; outlook pending [P-EI1] | §3.3 |
| CCEH3 cell 2 | `hold_stat` listed as an arm while EH1 draws it as an operator sub-row | an implementation sub-row by fidelity | §5.7 |
| CCEH3 cell 3 | EH2's z_A has no slot | in the overlay slot's value | §3.3 |
| CCEH3 cell 4 | EH3's two-slot `cause_birth` must map to the one-hot | mapped | §3.3 |
| CCEH3 cell 5 | the G5 td rates cell | corrected | §5.5 |

### 15.1 Repairs the EH critics addressed to other files that the harness binds or owns

| Critic item | Addressed to | v8 |
|---|---|---|
| CCEH3 EH2-S1, ruling 1 | EH2 (and EH3) | overlay span to 10⁻⁴; four scoring points with odds; the diagnostic cell (§6.4) |
| CCEH3 EH2-m1 | EH2 | framing clauses in the row (§6.4) |
| CCEH3 EH2-m2 | EH2 | "floor none" means r_lo = 0; `floor.none_reaches_zero` [owed: EH2's r_lo] (§5.8) |
| CCEH1 EH2-m1, m2; EH3-m3 | EH2, EH3 | prior-decisive share; capacity and saturation logs (§6.4, §13) |
| CCEH1 EH2-m3 | EH2 | [owed: EH2: per-row terms as differences against the argmax cause]; C26 still binds |
| CCEH2 EH2-S1 | EH2 | C/slot's two seeds booked in P2, never cut; long pair at ×1.25 (§12.2) |
| CCEH2 EH2-minor 4; EH3-m2 | EH2, EH3 | responsibility-Jacobian log; `lik_grad = sg_state` by trigger (§8, §12.5) |
| CCEH3 EH3-S1, ruling 3 | EH3 | filing arms in Rule A with `cause_birth` cells; the fresh-part filing arm; realised births beside EH2's; G5 cell rewritten (§5.5, §6.4, §8, §11.2) |
| CCEH3 EH3-m1, ruling 4 | EH3 | R5 (line (1) private) and the handle row naming both doors (§6.9) |
| CCEH3 EH3-m3 | EH3 | form bit in sub-row 1; Rule A's simultaneous intervals (§3.3, §11.2) |
| CCEH1 EH3-m1 | EH3 | [owed] read variance through A(τ) (§8) |
| CCEH2 EH3-m4 | EH3 | rules per set; borrowed seed SD under P3 lean, labelled (§8, §12.2) |
| CCEH2 EH4-m3 | EH4 | N2-C, N3-C, N4 at gate scale in P3; rule 3 labelled "gate scale" (§11.1, §12.2) |
| CCEH3 EH4 ruling 7, m1 | EH4 | "bounds a frame" printed; τ₁, η₁ beside the rows (§5.5) |
| CCEH3 EH5-S1, ruling 11 | EH5 | floor (with the pull cell) and criterion as cell dimensions in Rule A (§11.2) |
| CCEH3 EH5-m1, ruling 10 | EH5 | log1p a labelled arm, never replacing; V5 withdrawn (§5.6) |
| CCEH3 EH5-m2 | EH5 | `partner_maps` labelled a lived-law configuration (§6.8) |
| CCEH3 EH5-m3 | EH5 | `drain_precision`'s object per arm (§6.8) |
| CCEH2 EH5-S2; CCEH1 EH5-m2, m3 | EH5 | Rule A only; t-quantiles or max-|t|; SE from paired per-stream variance; stage 2 against each KDN arm (§11.2) |
| CCEH2 EH5-m1 | EH5 | T-E9 and F's timing in phase 0 whatever the set (§9.1, §12.7) |
| CCEH3 ruling 5 (H1) | all | rate-response log at every level; the G5 sentence "bounded at dilute levels, unbounded at off" (§5.1) |
| CCEH1 EH1-m1, m2; EH5-m4 | EH1, EH5 | fp16-cast birth logits; "live exact; training O(lr/B)" with `g1.lr_dependence` [owed where EI1's row does not name them] (§2.4, §5.1) |
| CCEH2 J7 | EH1 | no host sync in compiled segments (§2.4) [P-EI1] |

---

## 16. What this file decides, and what it does not

**Decided here (harness engineering for the build, not switches):**
- the tracker warm rule and its table's source; the u layout v8 (40 slots, z_A in a slot value, the sub-row table, the pull bit); per-stream `where`; the checkpointing rule by measured memory; no host syncs;
- `vol_centre` as the one centre; log1p's place as a labelled arm; the three TD functions and the test-name registry;
- the hold layout; the fidelity measure and its decision rule for `hold_stat` (an implementation sub-row);
- **how the prior pull is represented** (a drawn cell, scored), not its value; **the floor's live columns**, not a level; **the overlay's trained span, scoring points and the diagnostic cell**, not a level;
- the routes to the forecast handle and their tests;
- Rule A as the only arm rule, its cells, its evaluation design, its tie-breaks, and its stated error rates;
- the blocks, the priced sets, the reserve triggers, **the cut order to its last step**, the run order and the substitutions.

**Not decided:**
- **the final set of picks** (A, A+, B, C or D, lean or full, with or without EH3's arm or the store tier, or any EI entrant);
- the singular evening: keep or dilute; every level of `innovation_bound`; every keep coordinate, hold and sub-row that is an operator coordinate;
- the permanence floor's level and `keep_vs_floor`; `keep_vs_drain`; **the prior pull on means**;
- erasing or overlaying, `cause_birth`'s level and overlay value, and the archive criterion;
- K4: whether it binds, which reading, which form of (iii), the scope, the pretraining scope; the word clause (met at factor 1 because nothing credits an act, a finding about these operations, not a choice); K4b;
- ϑ_N; `own.time` (clock, sensing, `gap_replay` budget); `mourn.drains` (d, object, scope, `partner_maps`, `drain_changeability`, `drain_precision`);
- `seek.forecast`, L25, L27; `send_snippets`, K9, Q36; habit exponents; guests' templates; `disclose.valued`; `ache.ages`; `hostile.binds`, `bond.any`, `detach`, `letgo.operator`, `protest.valued`, `attn.feeds`, `omission.stings`, and every other switch in §6.11.

**Pending:** every [P-EI1] cell waits on EI1 as written and its critics; every [P-EI3]…[P-EI6] row waits on those files and enters through §14; every [owed] cell names a repair an EH critic asked of a file that no EI brief row names, and the compliance tests report it "not implemented" until it is coded.

No experiments, training or simulations were run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
