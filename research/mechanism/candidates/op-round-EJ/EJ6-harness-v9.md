# EJ6: harness v9 and the plan for the home card. Budgets re-based on one 24-GB card in both columns, the cut trigger re-based, Rule A on its full grid, every EI cell filled from the files as written, EI1 and v8 reconciled, input validity a harness rule, every route to the forecast handle named

Designer EJ6, round EJ, 2026-12-21. Slot: row EJ6 of op-round-EJ/00-brief.md, **harness v9 and the plan for the home card, a specification.** It is not an operation, so the three-equation rule does not apply. Every other rule applies: nothing named in a mechanism, nothing derived by hand about behaviour, **no operator switch decided**, **no fixed text for Claude**, no experiments, **no final training set chosen** (it is the operator's: brief.md S0, Q16; CCEI3 ruling 2).

**Read, in this order:** op-round-EJ/00-brief.md; problem-core-operation.md (the 2026-12-21 decision last: the best 2–3 candidates trained on a home desktop with one 24-GB GPU); brief.md (repository root; `research/mechanism/brief.md` does not exist); report.md: the summary, the open list with every context note through round EI, Report 134; critic-CCEI1, CCEI2 and CCEI3 in full; EI2 (harness v8) in full; EI1, EI3, EI4, EI5 and EI6 as written (equations' where-lists, flags, rows, u maps, hold support, G-columns, tests, memory, gates, budgets, decision rules, switch rows). For shapes only: training/data/README.md and training/data/loader.py (NaN f0, the NaN voice block, zero `face_bs` without a face), and EB6 §2.3 for the contents of κ_t.

**No data was opened. Nothing was trained, simulated or run.** One private arithmetic script (scratchpad, not evidence) summed the blocks and sets of §12 and counted Rule A's evaluation passes. Every GPU-hour figure is arithmetic from the files' and critics' stated per-epoch times; none is a measurement. Published GPU memory bandwidths (§12.1) were checked against NVIDIA's own datasheets and product pages where these could be read; where a figure rests on a secondary source or on memory, it is labelled so.

**How this file tabulates.**
- **Every cell for EI1 and EI3–EI6 is taken from those files as written.** Where v8 assumed something and the EI file says otherwise, the file wins and v8 is corrected (CCEI2 S3's table, applied cell by cell in §15).
- **EJ1–EJ5 are being written in parallel.** Each change their brief rows name is marked **[P-EJ1]…[P-EJ5]**. A pending cell does not govern until the file is written and its critics confirm it. Until then the as-written cell governs. Where a v9 harness rule binds regardless, the cell says so.
- A repair an EI critic asked of a file that no EJ brief row names, and that this harness does not implement, is marked **[owed]** with the critic item. The row-compliance tests (§9) decide what is implemented, whatever a file says: a failing row is reported "not implemented" for that entrant, never as a reading.

---

## 0. What harness v9 changes from v8, in one list

1. **Every budget in two columns** (§12): data-centre class (A100-80G, the files' figures) and the 24-GB home card, with the hardware factor κ stated. **Assumption: κ = 1.6 central, 1.3–2.0, for a 4090- or 3090-class card** (CCEI2's ×1.3–2.0, argued from published bandwidths in §12.1). Lower-bandwidth 24-GB workstation cards fall outside that range and are stated separately. **Phase 0 measures κ̂ per run type on the actual card** (§12.2), and the plan is restated from κ̂ before the freeze.
2. **The cut trigger is re-based** (§12.7). It compares measured time against κ̂_type × the table, never against the data-centre table. It is **not evaluated before the first full run of the run order completes** (EI1's C/slot, which is never cut). Phase 0 and the gates can restate the calendar; they cannot cut.
3. **Rule A on its full grid of 175 cells** (§11.2): keep-set cells crossed with the joint (pull, floor) cell, never pooled. The replication fraction is halved on keep-set cells. The labelled 55-cell form, with a gate-scale floor-flip check, is **a rung of the cut order**, not the plan. **Seed counts per choice are tabled** (CCEI2 S2; CCEI1 EI2-m1; CCEI3 minor 3).
4. **Every [P-EI1] and [P-EI3…6] cell filled from the files as written** (§1, §3, §5, §6, §14), with EJ1–EJ5's briefed changes marked pending (CCEI2 S3; CCEI1 EI2-m2).
5. **EI1 and v8 reconciled** (§3.4): one sub-row encoding ({½, 1}, so 0 always means "not implemented"); EI1's `zf` signature and three scales; EI1's checkpoint rule read on reserved memory; one `hold_stat` fidelity measure and one decision rule; vol × td owned by the code base; delivered items marked delivered.
6. **The z_f normaliser is level-free** (§4): every present frame enters its sums at every level, keep code and hold value, so its scale no longer depends on the keep setting (CCEI3 minor 1; EI1 identity 16).
7. **κ_t's contents stated** (§3.5), with the hand-derived turn one-hots labelled (CCEI3 minor 4, ruling 12).
8. **The slice scored at (pull, floor) cells 1 and 2 side by side** (§10; CCEI3 minor 2).
9. **The routes to the forecast handle named per file:** R7 (EI3), R8 (EI4), R9.1–R9.5 (EI5's doors D1–D5), R10.1–R10.2 (EI6's depth head and its slow state with probes), each with a test (§6.9; CCEI2 K6).
10. **Input validity is a harness rule** (§2.5): one channel builder, NaN-free channels and per-channel validity before any filter, convolution or recurrence; `data.nan_free` (CCEI2 K3).
11. **What each entrant learns across gaps** is stated, with the gap-chunk gradient log and the long run as the decisive run for claims about content older than a minute (§2.6; CCEI2 K4).
12. **Memory on the home card** (§2.4): reserved memory, not allocated; two-level above 20 GiB reserved; B = 48 above 21.5 GiB; `expandable_segments`; fp64 bucket shapes pre-warmed (CCEI2 K2).
13. **u stays at 40 slots** (§3.3): `write_depth` carried in the `cause_birth` one-hot for the chain entrant; `drain_depth` live only; EI4's two pending rows in its own sub-rows (CCEI2 K5).
14. **New-field gates in the run order whatever the set** (EI3 hosted, EI4 stand-alone), each entering only after its pending repairs pass their named tests (§12.8; CCEI2 minor 3).
15. **The switch table** (§6.11) re-tabulated for EI1 and EI3–EI6, with EI1's §8 mappings of no-place switches withdrawn as realisations [P-EJ1] (CCEI3 ruling 1), `write_depth` and `drain_depth` as labelled sub-rows (ruling 10), and the three `detach` placements recorded as candidates (CCEI3 EI4-m5).
16. **An objection table** (§15) answering every objection the EI critics made against EI2, and a second table for the repairs addressed to other files that the harness binds.

Nothing here changes an entrant's equations.

---

## 1. Entrants

### 1.1 The list (as written; pending; nesting)

| Entrant | Code | As written | Pending | Its own nesting baseline (decisive) |
|---|---|---|---|---|
| **EI1-S** (S, S/slot) | `second = size` | EH1's lines identical; population until warm, +∞ sentinel (v4-4); segmented ring; two-level checkpointing for L = 1,200 | **[P-EJ1]** the stable two-rate step (CCEI1 EI1-S2; `s.long_gap`: fp32 NaN on a one-day gap otherwise) | better of GDN-λ/γ; two-rate; EB1 |
| **EI1-C** (delta) | `second = cert` | T26‴ leave-one-out guard, fixed shape (v4-1); `hold_stat` by fidelity (v4-11) | **[P-EJ1]** guard solves in four row slices (≈ 117 MB transient instead of ≈ 466 MB; CCEI2 EI1-m1); B^{(−j)} by exclusive prefix and suffix sums (CCEI1 EI1-m1) | GDN-κ; ν = ∞ |
| **EI1 C/slot** | `write_form = slot` | as EH1 | — | C (delta), under Rule A |
| **EI1 td-C/delta** | `second = cert`, `target = td`, `write_form = delta` | supported (v4 §2.6); hold by deviation through `hold.py` | — | EH4-C (td-C/slot) |
| **EI1 store** (A0, A4, A1′) | `store = on` | two-level 100/25 at L = 600 when single-level exceeds 20 GB; B = 48 in the K4 phase; peak ≈ 17.0–19.5 GB | **[P-EJ1]** reserved-memory rule with the B = 48 fallback (§2.4) | A2 ≡ EH1-C; A1, A1′; A4; R-off |
| **EH2** (cause) | `second = cause` | EI1 imports EH2's module; two-level; hold implemented (C31) | [owed: CCEH1 EH2-m3; CCEH3 EH2-m2's r_lo] | EE1-C/slot (C2); `cause_per = bin`; no births; prior-only |
| **EH3** (cause × td) | `second = cause`, `target = td` | **hosted and supported in EI1** (v4-10): `lik_temper = phi` main; frame-form z_f at q_{t−1}; `err_var(qbar)`; EH2's `birth_prior` and `resp_mask`; X5 at fixed a; read through A(τ) | **[P-EJ1]** label identity 18 "exact through A(τ), diagonal through L", or apply L inside for the top 8 causes (CCEI1 EI1-m2) | EH2 (`target = lived`) and EH4-C |
| **EH4-C** (td-C/slot) | `second = cert`, `target = td` | running normaliser (`zf_scale = running`); τ₁ ≤ 0.3 s gate; outlook keep form (v4-7, v4-8) | — | N1-C (EH1-C/slot at `target = lived`, on the band) |
| EH4-V | `second = spread`, `target = td` | as v8 | — | N1-V |
| **vol × td** (one module, owned by the code base) | `second = vol`, `target = td` | v4-9: X from π without φ^TD; the bracket clocked; floor on d̄²_g inside the standardisation | **[P-EJ1]** X from the clocked π; floor on the predictive variance; `clock = bracket` as a labelled arm under Rule A; `voltd.floor_unbiased` (CCEI1 EI1-S1) | EH4-V; VOL-off on td |
| **EH5-V** (vol, lived) | `second = vol` | `xr` in place, generation-stamped (v4-3); `vol_centre` at sg(ν) | — | VOL-off; MOD-const |
| **EH5-P** (two-tower) | EE5's code base | arms C, K, F; Rule A replaces its rule | — | N-plain; N-window; N-lin; N-count-off |
| **EI3** coupling state | **hosted**, `second = coupling`, `key = regressor`, `target = lived`, `rows = bins`; store, td, cause and vol refused | Γ [7, 130, 129] fp32, Σ [7, 129, 129] fp64; one Σ per bin; the whole state reset at `inp.reset \| cfg.new_partner` (its line 163); 0.70 M (1.02 M equal-parameter arm) | **[P-EJ1]** the slot in the code base's interface (TE2 against `slot_C` at J = 1). **[P-EJ2]** certainty per write group, per person as the lean arm; reset only at a life's birth, new partners through `partner_maps`; validity-weighted filters; the autocast boundary; `regressor = inverse` arm; the lattice with EH1-C as flags; `pull_form = rw` beside stabilised forgetting; the equal-parameter comparison restated | **EH1-C/slot at equal parameters** by `key = simplex`, `cov = diagonal` (identity 2; CCEI1's ruled comparator); the 0.70 M arm beside |
| **EI4** event model | **stand-alone** `ctfamily/` with the harness's iterator, decoder, VIB, trackers and `OperatorRows` | 17-KB state (c, c̄, ρ); 16 learned marks; continuous-time likelihood with next-event scoring; B = 128; 1.02 M | **[P-EJ3]** the interval-censored per-frame likelihood with the same closed-form compensator (`pp.discrete_exact`); the threshold as the rank of s/s̄ with a fixed window and overflow logs; at "off" the write gates see only ε̄ (TE14′); the non-arrival mark or "not representable" labels; the exposure (§6.7); the events as channels of EH1's map, hosted and scored at its bins (J2) | GRU with a discrete-time hazard head on frozen events (C3); N-H (Hawkes nesting); `events = frames`; EH1-S and EH4-C where their runs exist |
| **EI5** model of the other | **stand-alone** `family = inverse` | three slots (her, him, his expectation of her), K = 16 paired generators and inverses; no ring, no fp64; 0.79 M (1.06 M arm) | **[P-EJ4]** tempered responsibilities, clustering initialisation, dead-or-starved trigger, module count as an alive condition; ϖ normalised in the write, bounded slots, contraction log; `order = 2+` containing order 1 exactly; Principle 3 wording and `ctx_other = inverse` arm; `key = inverse` inside the code base | K = 1; order 1; `untied`; **EH1-S and EH1-C at equal parameters** |
| **EI6** chain | **hosted**, `second = chain`; store off as main (store on as its arm); chain × td reserved | U [m = 6, 910, 128]; matrix exponential per gap; momentum arm h ∈ ℝ⁸ with probes; two-level 50/7 | **[P-EJ1]** the slot, segment sizes as parameters, the fixed-cost exponential as a core primitive. **[P-EJ5]** momentum masked on gap steps and masked rows and centred on a running mean; bounded couplings (r_max); the floor nesting; the gap-chunk gradient log; `write_depth` and `drain_depth` labelled; probes labelled probes; H1 at every level; chain × td written and counted, or refused with the count | **EH1-S** (exact at m = 2); EH1-S at matched parameters; the Foster-positive diagonal map (same class) |
| GRU; Mamba-2; GDN; TXL; WST; floors | EB6 §5.3 | as v8 | — | GRU anchors the seed spread and β |

### 1.2 Supported combinations on the code base

| Setting | `second` | `target` | `rows` | As written in EI1 v4 | v9 |
|---|---|---|---|---|---|
| S, S/slot; C, C/slot | size; cert | lived | bins | supported | supported |
| store | size, cert | lived | bins | supported (T26‴) | supported; reserved-memory rule [P-EJ1] |
| cause (EH2) | cause | lived | bins | supported; hold implemented | supported |
| vol (EH5-V) | vol | lived | bins | supported; `xr` in place | supported |
| td-V; td-C/slot; td-C/delta | spread; cert | td | discounts | supported | supported |
| vol × td | vol | td | discounts | supported, one module owned here | supported; S1 repair [P-EJ1] |
| cause × td (EH3) | cause | td | discounts | supported | supported |
| **coupling (EI3)** | coupling | lived | bins | **not in v4's table** (CCEI2 EI1-m4) | **[P-EJ1]**; store, td, cause, vol refused (EI3 §7) |
| **chain (EI6)** | chain | lived | bins | **not in v4's table** | **[P-EJ1]**; chain × cert, × cause, × vol refused; chain × td reserved [P-EJ5] |
| **key = inverse** (EI5's join) | size or cert | lived | bins | not written | **[P-EJ4]** |
| **EI4's events as channels** (J2) | size or cert | lived | bins | not written | **[P-EJ3]** |
| **coupling with `regressor = inverse`** | coupling | lived | bins | not written | **[P-EJ2]** |
| cause × vol; cause or vol with the store; td with V and Λ together | — | — | — | refused | refused |

A combination not in this table raises at construction (EH1's test, kept).

### 1.3 Hold, `keep.decay = exempt` and `keep_vs_floor`, from the modules (the module governs; CCEH2 J5)

| Entrant | Hold | `keep.decay = exempt` | `keep_vs_floor` |
|---|---|---|---|
| EI1 S, C, C/slot, td-C/delta | implemented (deviation; C also certainty, `hold_stat`) | implemented | both values |
| EH2, EH3, EH4-C, EH4-V, EH5-V | implemented | implemented | both values |
| vol × td | **not implemented** (raises; the bit maps to 0) | implemented | both values |
| EH5-P | not implemented (reserved columns) | — | as v8 |
| **EI3** | **not implemented** (no addressable entry; EI3 §7.6) | **not implemented** (a moment's share of Γ is not separable) | **reaches only** |
| **EI4** | **implemented** (held units take no jump; under exempt, r̄ = 0 on them) | implemented | both values |
| **EI5** | **not implemented** (z and β distributed) | **not implemented** | **not implemented** (kept content reaches the floor) |
| **EI6** | **implemented** (held entries frozen at every level, e^{ΔtL} = I) | implemented | both values |
| Baselines | not representable | — | — |

Every "not implemented" cell maps to 0 in u and is reported so by `rows.u`, never as a reading.

---

## 2. Constants, the recipe frame, memory on the home card, input validity, and gaps

### 2.1–2.3 Kept from v8
τ_max = 60 s; loss horizons log-uniform on [0.1, 60] s; **primary metric L_pred at 2–30 s** on interactions k ≥ 2, on unclipped targets; **1 epoch** (1.0·10⁸ processed steps) per full run, with one pre-registered second-epoch trigger for the final pick's main arm. The 60–120-s band and `carry_metric` as v8 §2.3. EI4 reaches the band through its flow, extrapolated in τ (labelled); EI3, EI5 and EI6 through the decoder.

### 2.4 One recipe frame, reconciled, with memory read on the home card

| Item | Value for every entrant | Source |
|---|---|---|
| Chunk L | 600 steps, state carried and detached | — |
| Batch B | map entrants and EI3, EI5, EI6: 64; EI4: 128; EH5-P: 128; baselines: 256; A0 at 48 in its K4 phase and long run | files as written |
| **Checkpointing (EI1's rule, adopted)** | **every L = 1,200 run two-level** (outer 100, inner 10; EI6 outer 50, inner 7, its own segment sizes [P-EJ1]); at L = 600, two-level 100/25 when `mem.phase0` reports **reserved** memory above 20 GiB single-level; single-level every 25 otherwise | EI1 v4-3 (CCEI2 S3 row 1); reserved per K2 |
| **B = 48 fallback** | any run type whose two-level reserved peak exceeds **21.5 GiB** in `mem.phase0` runs at B = 48, labelled; its time is priced ×1.15 | CCEI2 K2 |
| Allocator | `PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True`; the four fp64 bucket shapes × the two segment lengths captured in phase 0 so their graphs and allocations exist before the first full run | CCEI2 K2, EI1-m5 |
| **Card headroom** | a 24-GB card offers ≈ 23–23.5 GiB to the process; a display on the same card takes ≈ 0.5–1.5 GiB more. **Runs are planned on a card with no display attached**; if the card also drives a display, `mem.phase0` runs with it attached and the thresholds above stay as stated (they read what is left) | CCEI2 K2 |
| Memory figures | Peak ≈ (live boundaries) × (state + current ring segment + tables) + (segment) × (activations) + L × (per-step outputs) + fixed, **allocated and reserved both logged** | v8; K2 |
| Determinism | `ring.segments`, `ckpt.two_level` and every bit-for-bit test run under `torch.use_deterministic_algorithms(True)`; training runs log a 10⁻⁶ relative tolerance check of the recompute against the forward at each 10 % checkpoint | CCEI2 EI1-m3 |
| Curriculum; gap law; optimiser | single interactions for the first 15 %, then chained sessions; Δt_gap = 0 with p = 0.1, else log-uniform on [10 s, 1 day], a gap one step; AdamW, lr ∈ {3·10⁻⁴, 10⁻³} at the gate, cosine, clip 1.0 | v8 |
| Precision | bf16 for MLPs only; **state arithmetic outside autocast** (fp32 states; fp64 where a file says so: EI1's guard and packed rows, EI3's Σ) | CCEI2 EI3-m3, made a harness rule |
| Per-stream rows | one compiled path; every per-stream row a tensor selected by `where`; no Python branch on a row | v8 (H4) |
| Host syncs | none inside compiled segments; device minima by `torch._assert_async` every 1,000 steps | delivered in EI1 (v4-5) |
| Birth logits | from the fp16-cast stored context | **delivered** (EI1 v4-2) |
| Ring records | carry no gradient to their producer (`ring.records_detached`) | CCEI1 EI1-m3 [P-EJ1] |

**Peaks after v9's rules** (the files' upper estimates, allocated; reserved is measured in phase 0):

| Run | Structure | Peak (GB, as written) | Margin on a 24-GB card |
|---|---|---|---|
| EI1-S | single, L = 600 | 11.0 | wide |
| EI1-C (store off / on) | single | 12.0–16.5 | wide / moderate |
| A0 (64, 600) | two-level 100/25 | 17.0–19.5 (+≈ 0.1 with the sliced guard instead of ≈ 0.47 transient) | **≈ 1.5–3 GiB reserved after fragmentation (CCEI2): the B = 48 fallback is likely to apply in the K4 phase, as already written** |
| EH2 | two-level | 14.7–16.7 | moderate |
| cause × td | single | 11.6–14.6 | wide |
| vol | single | 12.4 compiled, 17.4 eager | moderate (eager only in tests) |
| **EI3** | single at (64, 600) | 10–13 on the segmented ring (CCEI2; EI3 wrote 11–14) | wide |
| **EI4** | single, B = 128 | 5–8 (long 7–10) | wide |
| **EI5** | single | 4–7 (long 5–8) | wide |
| **EI6** (m = 6) | two-level 50/7 | 12–14 (single every 10: 19–21, not used) | wide under two-level only |

### 2.5 Input validity: one channel builder for every entrant (CCEI2 K3; a harness rule)

The loader (training/data/loader.py, read for shapes) returns:
- `voice[:, 0]` (f0 in semitones) **NaN in unvoiced frames**;
- the **whole `voice` block NaN** where the voice stream is missing;
- `face_bs` **zeros** where no face is present (`face_present` is the share of video frames with a face).

A single NaN in a linear recurrence persists for the rest of a life; a zero `face_bs` is not an observation of a neutral face.

**Rule.** `harness/channels.py: build_channels(frame) → (x, v)` is the only path from loader output to any entrant:
- x: the 65 live channels per person (`face_bs` 52, `head_deg` 3, `voice` 9, log(1 + `stt_word_emits`)), z-scored by the population statistics, **every NaN replaced by 0**;
- v ∈ [0, 1]^{65}: per-channel validity: f0 valid where voiced; the voice block valid where the stream exists; face channels valid by `face_present`; words always valid;
- **every filter, convolution, recurrence and write sees x only after this step**; validity enters as each file states (EI1's m; EI3's mask and, [P-EJ2], its validity-weighted filters: φ ← αφ + (1 − α)(v ⊙ Pū) with a separate validity integrator, or plain zero-fill, stated; EI4's convolution input; EI5's zero-fill with mask; EI6's m);
- **loss targets with v = 0 are masked** (never scored as zero).

**Tests:** `data.nan_free` (a synthetic stream with NaN f0 in half the frames and a missing voice block for 30 s: no NaN or infinity in any state, read or gradient after 10⁴ steps, per entrant); `data.validity_mask` (the loss mask equals v on targets; no target with v = 0 contributes). Phase 0 fails if either fails for any entrant in the set.

### 2.6 What each entrant learns across gaps (CCEI2 K4; a data fact that binds every entrant)

State is carried and detached across 60-s chunks; a gap is one step, so a gap inside a chunk passes gradient, but **only writes made in that chunk before the gap (≤ 60 s, ≈ 30 s on average) are credited for what survives it.** With interactions of about 3.7 minutes on average, roughly one chunk in four contains a gap step (CCEI2's arithmetic from the README's counts).

| Entrant | What crosses a gap | What training can teach about it | Label printed beside its persistence claims |
|---|---|---|---|
| EI1 (S, C, store, hosted) | every rate exact in Δt (S: [P-EJ1] the stable two-rate step); store records by age and standing | rates from in-chunk gaps; the store's `gap_replay` | "rates beyond a minute: initialisation, floor, and ≤ 60 s of pre-gap credit per gap" |
| EH3, EH4 | retention only; no TD write on or after a gap step | as EI1 | as EI1 |
| EI3 | the pull of (Γ, Σ) exact in Δt; the lag filters restart fresh | the rate head from in-chunk gaps | as EI1 |
| EI4 | the closed-form flow (exact for any Δt); r̄ initialised from 1/(10 s) to 1/(30 days) | the slow rates r̄ only from in-chunk gaps | **"slowest rates: initialisation, plus floor, plus ≤ 120 s of pre-gap credit"** (CCEI2 K4) |
| EI5 | A^{Δt}, (1 − r)^{Δt}; the first step after a gap reads log Δt and the gap bit | as above; how much decays is a learned function of the gap length | as EI1 |
| EI6 | consolidation into depth on the absence clock; deep levels 9 h to 1/(3 days) | deep levels and the clock from in-chunk gaps only; [P-EJ5] the momentum input masked on gap steps so a long absence lets h decay rather than reset | **"every level slower than one hour: initialisation plus floor row"** (CCEI2 EI6-m1) |

**Rules (engineering):**
- **the gap-chunk gradient log** for every entrant: per slow head (every rate head whose initial timescale exceeds 60 s), the share of its gradient norm from chunks containing a gap step, per 10 % checkpoint;
- **the L = 1,200 long run is the decisive run for any claim about content older than one minute**; such a claim is not made from an L = 600 run;
- the long run of EI4 and EI6 is never cut below half an epoch (§12.7).

---

## 3. How every row is drawn, given and timed

### 3.1–3.2 Kept from v8
One draw per stream from the data seed, shared by every entrant; equal shares wherever a row's levels are all trained; `self_write` and `k4_write` per group {0, ½, 1} at **(0.4, 0.2, 0.4)**. Strict K4 readings only for streams born in the K4 phase (the last 20 %); lifetime rows (keep codes, hold, the joint (pull, floor) cell, `keep_vs_floor`, `cause_birth` with the overlay value, EI6's `write_depth`) only for streams born after the curriculum.

### 3.3 One `OperatorRows` class, layout v9 (u ∈ ℝ⁴⁰, unchanged in width)

v8's layout is kept slot for slot. Changes are encodings, not slots:

| Slots | Row | Encoding v9 | Change from v8 |
|---|---|---|---|
| 1; 4; 1; 6; 3; 4 | `self_write`; `k4_write` ×4; `k4_words_input`; K4 reading one-hot; `k4_scope`; broader modifiers | as v8 | — |
| 3 | singular evening | 1/ℓ; learned bit; `discount` bit (0 in every budgeted run) | — |
| 8 | keep | keep on; level code {⅓, ⅔, 1}; budget code {⅓, ⅔, 1}; criterion bit; `keep.decay` bit; hold bit; **sub-row 1**; **sub-row 2** | **sub-row values {½, 1} (three-valued {⅓, ⅔, 1}); 0 always means "not implemented"** (EI1's encoding; CCEI2 EI1-m6) |
| 4 | floor and prior pull | floor-on bit; log-rate code {0, 0.380, 1}; `keep_vs_floor` bit; pull-off bit (1 only with floor-on 0) | — |
| 3 | `cause_birth` one-hot with value | learned; erase; overlay slot carries v = 0.5 + (log₁₀A_rel + 4)/8 ∈ [0.5, 1] (≡ EI1's ½ + ½ z_A with A_min = 10⁻⁴); diagnostic cell v = 0.25 | **for the chain entrant (EI6) the same three slots carry `write_depth`: learned ↔ learned, erase ↔ `all`, overlay ↔ `top` (value fixed at 1, unused)**, printed in its u map (CCEI2 K5); EI1's map adds the diagnostic value [P-EJ1] |
| 3 | store | `ring_seconds` code; ψ; `gap_replay` budget {0, ¼, ½, 1} | — |
| **40** | | | |

**The sub-row table v9 (one meaning per entrant; codes {½, 1} or {⅓, ⅔, 1}; 0 = not implemented).**

| Entrant | Sub-row 1 | Sub-row 2 |
|---|---|---|
| EI1-C (lived) | `hold_stat` {deviation ½, certainty 1}: an implementation sub-row decided by fidelity (§5.7), drawn ½ / ½ until then | 0 |
| EI1-S, store, C/slot | 0 | 0 |
| EH2 (cause, lived) | `keep_stat` {z ½, b̃ 1} (EI1's map; EH2's own statistic ν̃ is the "own" form at b̃) | 0 |
| EH3 (cause × td) | own form {b̃ ⅓, frame ⅔, outlook 1} (**outlook delivered**, EI1 v4-8) | 0 |
| td-V, td-C/slot, td-C/delta | own form {frame ½, outlook 1} | td-V: `keep_second` {once ½, n-fold 1}; td-C: 0 |
| vol × td | own form {frame ½, outlook 1} | `keep_changeability` {lower ½, unchanged 1} |
| EH5-V | 0 | `keep_changeability` {lower ½, unchanged 1} |
| EH5-P | 0 | 0 |
| **EI3** | 0 | 0 |
| **EI4** | **[P-EJ3] non-arrival mark {off ½, on 1}** (the written-state level of `omission.stings`, drawn ½ / ½ if EJ3 adds it; 0 and the labels "not representable in EI4" otherwise) | **[P-EJ3] exposure {censored at absence ½, all session time 1}** (a stance coordinate beside `omission.stings`, §6.7) |
| **EI5** | 0 | 0 |
| **EI6** | 0 (hold reads the visible deviation; EI6 §8.2) | 0 |

- **Never inputs:** `absence_clock` (acts through Δt); `partner_drain` and its sub-rows (`partner_drain_scope`, `drain_changeability`, `drain_precision`, EI5's `drain_expectation`, EI6's `drain_depth`) (not drawn; live only); ϑ_N (no effect); the loader's pair-level turn labels (`who`, `floor`, `silence_kind`, `bc_a`, `bc_b`) (`rows.no_named_inputs`).
- **Baselines** receive only 1/ℓ.

**Reconciliation per new entrant, as written → v9.**

| Entrant | As written | Missing against v9 | v9 action |
|---|---|---|---|
| EI1 | v7's 39 slots; sub-rows {½, 1}; overlay value ½ + ½ z_A | pull bit; diagnostic value 0.25 | map to v9; `rows.u` re-run [P-EJ1] |
| EI3 | v7's 39; hold, sub-rows, `cause_birth`, store: 0 | pull bit (pull off is drawable, a ≡ 1) | v9 map; the pull cell drawn (§5.9) |
| EI4 | v7's 39; "needs from v8: the pull bit, the exposure bit" | pull bit; exposure | pull bit as v8's 40th; exposure in its sub-row 2 [P-EJ3]; no new slot |
| EI5 | v7's 39 (§10.10) | pull bit (β only) | v9 map; pull cell drawn on β; z "not implemented" |
| EI6 | hosted, EH1's map + `write_depth` | `write_depth`'s slot | in the `cause_birth` one-hot (above); pull bit drawn (π_pull = 0) |

**Tests:** `rows.u` (U1 round trip of every code of every row for every entrant's map, including the overlay value, the diagnostic value and the chain's `write_depth`); U2 rows not implemented are zero and reported; U3 one u per stream equals across entrants on one data seed, bit for bit.

### 3.4 EI1 and v8, reconciled (CCEI2 S3; EI1-m6; CCEI3 EI1-m3, m4)

| Item | v8 | EI1 v4 | **v9 (governs)** |
|---|---|---|---|
| Sub-row codes | {0, 1} | {½, 1}; {⅓, ⅔, 1} | **EI1's**: 0 is reserved for "not implemented", which `rows.u` can test |
| `zf` signature | `zf(f_raw, rp_fast, s2_epi_fast, w_alea)` | `zf(f_raw, rp_fast, s2_epi, nrm, m, scale)` | **EI1's six-argument form** |
| `zf_scale` | η₁ω₁ or running | {running, tracker, model}, by calibration | **EI1's three scales**, decided by calibration: `running` kept if mean z_f² per person × channel group ∈ [0.8, 1.25] at "off"; else `tracker` if it passes, labelled; `model` reported only |
| z_f normaliser's sums | excluded held and kept frames | every present frame, every level (identity 16) | **EI1's (level-free)**, §4 |
| `err_var` | `per_hypothesis=True` | `qbar=None` (per hypothesis when given) | **EI1's**, `qbar` keyword; v8's name kept as an alias in the registry |
| Checkpoint threshold | two-level at L = 1,200 only above 20 GB | every L = 1,200 two-level; L = 600 two-level above 20 GB | **EI1's**, read on reserved memory |
| Store threshold | two-level or B = 48 above 22 GB | 20 GB → two-level 100/25; B = 48 in the K4 phase | **EI1's**, read on reserved; B = 48 above 21.5 GiB two-level |
| Peaks | EH1-S 11.7; C 12.7–17.2; A0 18.7–21.2 | S 11.0; C 12.0–16.5; A0 17.0–19.5 | **EI1's**, with the sliced guard [P-EJ1] and the reserved note |
| `hold_stat` fidelity measure | binary "traces to a kept moment" (int32 last-keep step) | decayed weight ratio F = P_keep / P_all per held entry | **EI1's ratio** (continuous; lower variance on the 8-stream logging sub-batch) |
| `hold_stat` decision rule | decided only if the paired interval excludes 0 at all three level codes; else both stay drawn | winner per keep code; null → `deviation`, labelled tie | **v8's rule on EI1's measure:** decided only if resolved at every level code in one direction; **level-dependent or null → both stay drawn ½ / ½**, every cell reported under both (decides nothing on no evidence; CCEI3 EI1-m3) |
| vol × td ownership | "owned by EH4, imported by EH1" | one module owned by the code base | **the code base** (EH4 is not deepened) |
| EH3's X5 and read variance | [owed] | delivered (v4-10, (3·x)) | **delivered**; identity 18 labelled per CCEI1 EI1-m2 [P-EJ1] |
| fp16 birth logits | [owed EH1-m1] | delivered (v4-2) | **delivered** |
| Hold for td-C/delta | — | deviation through `hold.py` | row added (§1.3) |
| Overlay diagnostic cell | v = 0.25 | absent | v8's; [P-EJ1] |
| Two-level segment sizes | 100/10; 100/25 | 100/10; 100/25; EI6 asks 50/7 | **parameters of the driver** [P-EJ1] |

### 3.5 κ_t's contents, stated (CCEI3 minor 4, ruling 12)

κ_t, the known inputs shared by the core and the decoder since EB6 §2.3, has **14 numbers**:
- `vad_live` of both people (2, continuous);
- `who_live`, a one-hot of (none, her, him, both) (4), from s_p(t) = 1[vad_live_p(t) ≥ 0.5];
- `floor_live`, a one-hot of (none yet, her, him) (3), the last sole speaker;
- log(1 + seconds since `floor_live` changed) (1);
- both people's face presence (2);
- the gap flag (1);
- log δt (1).

**Label, printed in the entry template and beside every entrant that reads κ_t:** "`who_live` and `floor_live` are hand-derived turn categories computed causally from live VAD; accepted as known inputs (CCEA3), not learned and not named situations in a mechanism; the offline `who`, `floor`, `silence_kind`, `bc_a`, `bc_b` are never read." EI4 reads κ_t's time features only (EI4 §5.1); EI3, EI5 and EI6 read κ_t in the decoder as EH1 does.

**Engineering arm, reported only:** `kappa_turn = vad_only` (the 8 one-hot and since-change numbers replaced by the 2 continuous `vad_live` values already present), one gate run on EI1-C and one evaluation cell; it shows how much the hand-derived categories carry and is never adopted by loss (≈ 0.2–0.4 GPU-h, in H).

---

## 4. Trackers and running normalisers (kept, with the normaliser made level-free)

v8 §4's `PercentileTracker` is kept: 128 log-spaced bins over [10⁻⁴, 10⁴], read before step t's samples are added, reset only at a stream's birth, **population until warm** (10/(1 − p) samples), the population table summed without gradient from the batch's own trackers at each 10 % checkpoint, the +∞ sentinel, and the label beside the keep row ("Before warm, 'rare' is measured against the Seamless training population…"). **Delivered in EI1** (v4-4). EI3, EI4, EI5 and EI6 use this class as written (EI4 TE13, EI5 §10.3, EI3 §7.6, EI6 §8.2).

**The z_f running normaliser, level-free (v9; CCEI3 minor 1).** v8 excluded held and kept frames from its sums, which made its scale depend on the keep code and so leaked the keep switch into every level's inputs. **v9 adopts EI1's form (identity 16):** ŵ_f = S_e/S_n, two exponentially decayed sums without gradient (decay e^{−Δt/1 h} per processed frame, not over gaps), **every present frame entering at every level, keep code and hold value**, read at t from the sums after t − 1, η₁ω₁ until S_n ≥ 100. Test `zf.level_free` (the sums are identical at every dilute level, keep code and hold value on one stream). The same applies to every other running normaliser: EI1's outlook scale and vol × td baseline d̄², EI4's s̄ (the mean of its event statistic), EI6's running centre of z̄ [P-EJ5]. **Rule:** no normaliser's sums depend on any operator row's value; `norm.level_free` checks each by name.

**Event thresholds (EI4) [P-EJ3]:** EI4's rate-fixing threshold ranks s/s̄ (scale near 1), not s, so the fixed-range histogram cannot saturate; the overflow share and the realised rate per mark per stream are logged; TE9 is extended to a drifting-scale synthetic stream (CCEI2 EI4-S2).

---

## 5. G1–G5, H1, the centre, hold, the floor and the prior pull

### 5.1 G1: at "off", no learned per-moment weight reads the written moment's own size

The test (kept): at off, autograd and a finite difference of every per-moment weight with respect to the written moment's own target and innovation are exactly 0 in fp64.

| Entrant | As written | Test | Rates that see the present moment (H1) |
|---|---|---|---|
| EI1 (S, C, store, hosted) | met; weights recomputed at closing from the fp16 birth context; "live exact; training O(lr/B)" reported | `g1.recompute` | forgetting heads read the bin-0 innovation |
| EH2, EH3, EH4, EH5 | as v8 | as v8 | as v8 |
| **EI3** | met: π from stored birth contexts; Σ never reads a target | TE5 | the rate a, decided at t − 1 from c_{t−1}, reads the previous bin-0 innovation |
| **EI4** | **as written, fails at "off" through the marks** (CCEI3 EI4-S2): the gates read which of the 16 marks fired, a coarse size of the moment; TE14 perturbs the statistic, not the features | TE14 (as written) | ρ̂ reads the 16 indicators |
| | **[P-EJ3]** the gates read only ε̄ (whether any event fired) and the state at "off" and at dilute levels; mark identities go to the candidate head only | **TE14′** (perturbs the moment's features) | — |
| **EI5** | met: every per-moment weight and rate from contexts up to t − 1; q reads the moment as an address, labelled | TI4 | rate heads read it one step late |
| **EI6** | met: β, the depth b and G_β h_{t−1} decided before the moment | TE9 | coupling, leak and clock heads read c_t; h couples size to later plasticity (stated) |

**Rule (kept from v8, now binding on the new fields):** every G5 column that says "neutral at off" adds "rates read the present innovation; the coupling is learned and logged; it is bounded at dilute levels by the ±2ℓ input clip and unbounded at off". **The rate-response log runs at every level, per entrant.** EI3 and EI6 as written log it at "off" only (CCEI3 EI3-m2, EI6-m5); the harness runs it at every level for them [owed: CCEI3 EI3-m2 (not in EJ2's row); P-EJ5 for EI6]. EI6's coupling from h to later gains is logged beside H1 (CCEI3 EI6-m4). `rate_input = masked` is a gate arm reported per level, never adopted.

### 5.2–5.4 G2–G4 (kept)

| Entrant | Content-selecting gate | Value at off |
|---|---|---|
| EI1 store | replay drift weight d₁ | 1/(ν_d + 1) on flagged records |
| EH5-P | γ̄ on key-flagged entries | as v8 |
| **EI5** | the responsibilities q | the ordinary likelihood gate, no cap (labelled an address) |
| EI3, EI4, EI6, EH2–EH5-V | none | — |

One keep rule with a cap (G3); one keep code, `keep.decay` and hold their own bits (G4); budgets per file: EI1 (n, n_k, N_keep) = (10, 1, 16), (30, 4, 64), (100, 16, 256); EI3, EI4, EI6 n ∈ {10, 30, 100}, n_k ∈ {1, 4, 16}; EI5 EH1's codes per row group.

### 5.5 G5: size and persistence, at every level (re-tabulated for the new fields)

| Entrant | off | learned | dilute at ℓ | keep | Rates (H1) |
|---|---|---|---|---|---|
| EI1-S, C, EH2–EH5 | as v8 §5.5 | | | | |
| **EI3** | a larger innovation moves Γ proportionally and lasts exactly as long as anything written then (persistence is a, decided at t − 1); Σ shrinks by the same amount whatever its size; **a larger excursion of the regressor is high-leverage** (moves Γ more and shrinks Σ more in its direction): the regression's law, not a learned weight | Student-t weight on z̄² multiplies π: an extreme moment counts less in mean and certainty | H_ℓ caps each row's influence at ℓ predictive SDs | n·π with the raw target; ages at a | a reads the previous innovation |
| **EI4** | fires at most once per mark (weight 1); content size moves z and z̄, so c̄ moves further and lasts at r̄; **mark route:** a larger change crosses rarer marks; as written the gates read which (fails G1; [P-EJ3] repairs) | Student-t on z_s² shrinks content | content scaled by ℓ·rsqrt(max(z_s², ℓ²)) | gates 1 − (1 − i)^n on c and c̄, unclipped | ρ̂ reads the indicators |
| **EI5** | moves z through κẼϖε and β through ηqε̂, linearly; larger lasts proportionally; sharpens q (an index); [P-EJ4] the write's step bounded by normalised ϖ and |Z| ≤ 4 (an engineering bound; G5 then reads "bounded by the slot bound at every level", printed) | Student-t | Huber cap per channel, never driven to zero | raw target, n-fold gains | rate heads one step late |
| **EI6** | the full increment lands at depth b; past τ the excess yields into level 2 and lasts longer: **larger lasts longer** (the yield; CCEI3 EI6-m3) | = off | influence capped at ℓ, so the yield's excess is capped | gain 1 − (1 − β)^n, raw target, at the drawn depth; fades on the chain's power-law-like kernel | coupling, leak, clock heads read c_t; h's later coupling logged |
| Baselines | no separate write | = off | data clip only | none | — |

**Printed beside the row (kept):** "dilute at ℓ" bounds **a frame** in TD entrants and **a moment's lived minute of evidence** in lived-bin entrants; in EI4 it bounds **an event's content**; in EI3 **a bin's pooled innovation per row**; in EI5 **a channel's residual in each slot write**; in EI6 **a moment's increment before the yield**.

### 5.6 The centre column (one `vol_centre`, kept)
v8 §5.6 is kept; `vol_centre(level, sg(ν), form)` with 64 Gauss–Hermite nodes and ν ≥ 1, **delivered in EI1** (v4-9). log1p is a labelled arm beside the dilute cells only. EI6's momentum line uses log(1 + z̄²) − c_ℓ: **its centre must come from `vol_centre`'s log1p form at the drawn level** [P-EJ5]; at "off" and "learned" the log1p form is EI6's own line (not a dilute-only arm), so the label reads "EI6's momentum statistic, centred per level by `vol_centre`; not the singular-evening's dilute arm". EI3, EI4 and EI5 write no squared statistic into state: no centre.

### 5.7 Hold and `hold_stat` by fidelity (reconciled, §3.4)
v8's layout is kept (own bit; drawn ½ where keep is set and the module implements hold; never coupled to `keep.decay`; label "broader than singular: a fixed tail share"). **`hold_stat` (EI1-C only):** an implementation sub-row, never an operator row, never in Rule A, never by loss. **Measure: EI1's F = mean over held entries of P_keep/P_all** (decayed as the entry's own retention decays), on evaluation streams and the 8-stream logging sub-batch. **Decision (fixed now):** after the first wave's full runs, on dev, the value with the higher F is kept only if the paired bootstrap interval of the difference (streams resampled, 1,000 resamples, simultaneous over the three level codes) excludes zero in the same direction at all three; **otherwise both stay drawn ½ / ½ and every cell is reported under both.** EI6 offers the deep-level mass as a further candidate statistic for this measurement; not proposed.

### 5.8 The permanence floor (levels kept; rows for the new fields)

Levels {none, 1 per week, 1 per day, 1 per hour}, none a default, drawn inside the joint (pull, floor) row at 0.2 each; v8's half-life, one-gap, training-life, one-month and one-year columns are kept unchanged (re-derived by CCEI1 and CCEI2), with the label "These levels span the **training** gap law… A slower level is indistinguishable from none in training and is identified only live." **No level is added or chosen.**

| Entrant | Rates the floor bounds (as written) | `keep_vs_floor` |
|---|---|---|
| EI1 and hosted | as v8 (S r_γ ≥ r_min; C, td, cause r ≥ r_min; vol floor_𝒜; store n/a) | both |
| **EI3** | the pull rate on Γ and Σ (a ≤ e^{−r_minΔt}; Σ relaxes at a², half-life half the mean's) | reaches only |
| **EI4** | r̄ ≥ r_min on every unit; δ ≥ r̄ bounds everything | both |
| **EI5** | each slot dimension's decay (A ≤ e^{−0.1 s·r_min} per 100 ms) and her manner's relaxation | not implemented (reaches) |
| **EI6** | the uniform leak, which by its identity I3 bounds every level whatever the couplings | both |

**Placement fact beside the row for EI6 (its §8.3):** any non-zero floor cuts the chain's long tail, so the chain's comparison with EH1-S is printed per floor level and never pooled (already Rule A's rule).

**"Floor none" means no lower bound on any rate** (`floor.none_reaches_zero`); EH2's r_lo remains [owed: CCEH3 EH2-m2]. EI4's b_min = 10⁻⁴ s⁻¹ is a bound on the base intensity, not on a retention rate, and is outside the row (stated).

### 5.9 The prior pull on means: the joint (pull, floor) row (kept), with the new fields' maps

Five defined cells, drawn at 0.2 each on streams born after the curriculum, scored at every rule; "pull off with floor > 0" not defined, not drawn (CCEI3 ruling 3: neutral).

| Entrant | The pull as built | Pull off | Drawable? |
|---|---|---|---|
| EI1 (all settings) | `pull_means` code path (v4-12) | retention of every lived mean toward its population value ≡ 1; second states keep their rates | yes |
| EH5-P | needs the pull for its non-expansion bound | **not implemented**, with the plain label | no |
| **EI3** | Γ → Γ₀, Σ → Σ₀ at a | a ≡ 1 on Γ (a random-walk coefficient); Σ still relaxes, bounded by max(Σ_{t−1}, Σ₀) | **yes** |
| **EI4** | c̄ → c₀ at r̄ | r̄ ≡ 0 exactly; c̄ a convex combination of bounded candidates | **yes** |
| **EI5** | β → 0 at r; z → Z^∞(c) by its own dynamics | **on β only**; on z **"not implemented"** with the plain label | partly (β) |
| **EI6** | the leaks ℓ_k and s_p toward W₀ | π_pull = 0: an exact line attractor per association (I4), with the range guard \|U\| ≤ 10⁴ logged when hit | **yes** |
| Baselines | — | not representable | no |

**Label, kept for every "not implemented" cell:** "Pull off is outside every trained form of this entrant; choosing it live needs a training run; its cost is unscored here." CCEI3 ruling 4: in EI3, EI4 and EI6 "off" is trainable by their parametrisations; H4's label stands for them until one is trained.

**Compliance:** `pull.off_means_fixed` and `pull.undefined_cell_raises` (kept), run per entrant including EI3, EI4, EI6 and EI5 on β.

---

## 6. The configuration table, re-tabulated

### 6.1 The singular evening, dilute side: `innovation_bound`

Levels, one draw per stream, 0.2 each: off; learned; dilute at 8, 4, 2. Data side: no clip at off and learned; ±2ℓ on inputs, write targets and loss targets at dilute levels. "Off" replaces every learned weight.

| Entrant | Reference of the statistic | Where ς enters | Centre |
|---|---|---|---|
| EI1 and hosted settings | as v8 §6.1 (EH4/EH3 z_f frame form with the running normaliser, delivered) | as v8 | `vol_centre` where squared |
| **EI3** | e_r/√(ω_r(π⁻¹ + x̃ᵀΣ̄x̃)), the row's predictive scale; row-pooled z̄² | learned: π; dilute: H_ℓ per row | none |
| **EI4** | z_s² = s/s̄ of the event | content (candidate) only | none |
| **EI5** | the slot's standardised residual per channel | ρ_ℓ in the write, the manner and the index q | none |
| **EI6** | z̄ per row (EH1's) | the increment (and h's input) | `vol_centre`, log1p form, for h [P-EJ5] |

### 6.2 The keep side: `keep_singular`

One keep code per stream (born after the curriculum): unset at p = 0.5; else level × budget uniform; criterion ½ / ½ (common: the harness's z̄²; own: each file's statistic); `keep.decay` ½ / ½ (where exempt is implemented); hold ½ (where implemented); sub-rows per §3.3.

| Entrant | Own criterion | What is kept | Not implemented |
|---|---|---|---|
| EI1 and hosted | as v8 §6.2; outlook form delivered | as v8 | — |
| **EI3** | \|z̄\| per bin; tracker per stream × bin group (1–3, 4–5, 6–7) | n·π with raw target, ages at a | hold; exempt; sub-rows. **Label (CCEI3 EI3-m4):** "keep cells other than `keep.decay = ages` are not comparable in EI3" |
| **EI4** | z_s² among events, per seat; label "singular means a change far larger than this person's changes of that kind" | gates 1 − (1 − i)^n on c and c̄, unclipped | — |
| **EI5** | the slot's standardised responsibility-weighted residual, max over channels, per slot × group (12 groups) | raw target, n-fold gains | hold; exempt; sub-rows |
| **EI6** | EH1's \|z_raw\| (common or own) | gain of n repeats at the drawn depth; power-law-like fade | — |

**Not decided:** keep or dilute; level; budget; criterion; ages or exempt; hold; every sub-row that is an operator coordinate.

### 6.3 `keep_vs_drain` (kept): {exempt, reaches}, live only, no default. EI3 and EI5: no kept object (no place).

### 6.4 Erasing or overlaying; `cause_birth`; `write_depth` (a labelled sub-row)

| Entrant | Erase side | Overlay side | Lever |
|---|---|---|---|
| EI1 S, C; store | as v8 | held entries; store records | hold, store, keep |
| EH2, EH3 | `cause_birth = erase` | overlay at A_rel, scale-free | **`cause_birth`** (v8's span [10⁻⁴, 1], four scoring points, the diagnostic cell, kept) |
| EH4, EH5-V, EH5-P | as v8 | as v8 | as v8 |
| **EI3** | in place at the Kalman gain (slower where Σ is small) | **not representable** (labelled) | — |
| **EI4** | every jump revises (c, c̄) in place | **not representable**; hold is protection, not two versions | — |
| **EI5** | z and β revised in place; filing under another module keeps no old content (**not** overlay, labelled) | not representable | — |
| **EI6** | `write_depth = all`: the increment lands at every depth | `write_depth = top`: old content kept at depth and blended back in time | **`write_depth`** ∈ {top, all, learned}, drawn at equal shares, **a labelled sub-row of erasing or overlaying, not a new operator question** (CCEI3 ruling 10) |

**Label for `write_depth`, printed in the row and in EI6's u map:** "sub-row of erasing or overlaying; `top` approximates overlay (blend and return, not kept apart); `all` is erase at every depth; `learned` is the birth-context head's depth; none is a default." **Diagnostic, reported beside the row, never a level:** EI6's recovery share (the share of content returning from depth within 1 min, 10 min and 1 h after a revision) at each code, so that "overlaid then returned" and "erased" are scored apart. **Rule A:** `write_depth` is a non-pooled cell dimension for EI6 (× 3; §11.2).

### 6.5 K4: readings, word clause, (iii)'s two forms

**Readings, phase, shares, the bias run, fairness: kept from v8 §6.5.** The word clause is met at `k4_write[words] = 1` in every entrant (EI1, EI3, EI4, EI5, EI6 each state it), since none credits an act; factor 0, `k4_words_input = off` and `w_other_words = 0` are the broader third reading, labelled.

| Entrant | (i) | (ii) | (iii) | Labelled broader | Cost over D172 on phase steps |
|---|---|---|---|---|---|
| EI1 and hosted | as v8 | as v8 | as v8 | as v8 | as v8 |
| **EI3** | m = 0 on his covered rows; π from c_w; rates from c; his covered channels still enter the regressor (conditioning) | (ii-a) = (ii-b) (no births): every write uses x_w (his covered groups zeroed before P) and c_w | kept: every write quantity from c_w and x_w; excluded: also m = 0 on her rows and her block out of x_w | rates masked under (i) | ≈ +10 % (a second regressor and context pass) |
| **EI4** | his event indicators that gate the jump from the write copy; candidates and rates from the full copy | also the candidates' content | every write quantity from the write copy; her targets kept / excluded | ρ̂ from the write copy | small (a write copy of features) |
| **EI5** | W1 his covered groups as write target 0; weights from c_w | W2 the index without his covered groups | rates from c_w; excluded: her channels out of the write half; β frozen | rates, codes, recall masked | ≈ +3–4 % of a run (no shadow; the state is its own shadow) |
| **EI6** | gains β, depth b, h_w's input from c_w and h_w; rates read c | + keys from c_w | every write quantity and the clock from c_w and h_w | as v8 | as EI1 |
| GRU, Mamba-2, TXL, WST | not representable | — | — | — | — |

**Which of his streams may reach which quantity (the new fields' question):** EI3, which may write the coupling (table); EI4, which may form marks that write her state (his loss targets always full); **EI5, which may reach the inverse write (W1), the index (W2) and the heads (W3); none reaches her generator, her inverse's parameters or her manner under any reading (TI6, TI7); W5/W6 are closed by Principle 3's definition, not by K4 (CCEI3 EI5-m2, labelled so)**; EI6, the gains and the depth. A reading whose compliance test fails is reported "not implemented", never as a reading.

### 6.6 ϑ_N: `need_acts_stored`
Levels: her realised act; her need-free act; a mix. **No effect in any entrant** (EI1, EI3, EI4, EI5, EI6 each state it; CCEI3 ruling 9). Placement fact: **EI5's generator G is the first object an act generator could be built on**; if her render were driven from it with a need input, ϑ_N would bite at the source of `self_write`. Nothing wires it.

### 6.7 `own.time`; EI4's exposure

| Coordinate | Levels | Training |
|---|---|---|
| `absence_clock` | raw; warped (α·Δt, α the operator's); stopped | raw under the gap law; zero gaps train "stopped"; not an input |
| `absence_clock.sensed` | raw elapsed time, or the clock's Δt | coincide in training |
| `gap_replay` budget (EI1 store) | {0, ¼, ½, 1}, 0 ≡ off | equal shares on store-on streams; EI3, EI4, EI5, EI6 (store off): no place |

**What the clock reaches (as written):** EI1 decays and replay as one step; EH3, EH4 retention only; EH5-V the OU step and `xr`; **EI3** the pull of (Γ, Σ) exactly, the lag filters restart; **EI4** the closed-form flow (exact for any value; nothing else is computed during an absence); **EI5** A^{Δt} and (1 − r)^{Δt}, read by the next step through log Δt; **EI6** consolidation into depth continues on the clock (placement fact: on which clock what she holds deepens during absence is this switch's ground).

**EI4's exposure (two parts, kept apart):**
- **What counts as "absent" for censoring** (a gap step, the interaction's end, or a stated minimum absence such as ≥ 2 s without face and voice, rather than every short face dropout): **engineering, decided by calibration** (time-rescaled KS, discrete form, on dev), never by loss (CCEI2 EI4-m2, K5) [P-EJ3].
- **Whether a present person's stretch without change, or an absent stretch, counts as exposure for non-arrival** (censored at absence = "missing at random", or all session time): **a stance coordinate beside `omission.stings`** (CCEI3 EI4-S1; the record's stance rows), drawn ½ / ½ in EI4's sub-row 2 if EJ3 implements both, scored at both, **never decided by calibration or loss**; calibration is reported at both. If EJ3, as briefed, decides "the exposure" by calibration, the harness reads that as deciding the first part only; a file that settles the stance coordinate by calibration is reported leaning, and the repair is the drawn sub-row.

### 6.8 `mourn.drains`: `partner_drain`, its object, scope and sub-rows; `partner_maps`

`partner_drain`: extra decay e^{−dΔt_gap} on gap steps of its object; d ∈ {none, a configured rate, full}. **Not drawn in any main run.**

| Entrant | His alone (per partner) | Mixed (one map or state; labelled) | Sub-rows (each labelled a scope sub-row of `mourn.drains`, no default) |
|---|---|---|---|
| EI1, EH2–EH5 | as v8 §6.8 | as v8 | `keep_vs_drain`; `partner_drain_scope`; `drain_changeability`; `drain_precision` (object per arm) |
| **EI3** | under per-partner states, the whole (Γ, Σ) toward (Γ₀, Σ₀) | under one state: scope {whole state; his rows and his regressor block}, the partial drain written in EI3 §7.15 | — |
| **EI4** | (c, c̄) under per-partner states | **mixed** under one state | `keep_vs_drain` for held units |
| **EI5** | (z^•, z^⋄) toward the population start; β is hers and never drained | — | **`drain_expectation`** {yes (⋄ drains with him: the neutral scope, since ⋄ is his), no (narrower)} |
| **EI6** | his rows under per-partner maps | under one map his rows hold what his seat wrote about her; h is mixed (drains reach it whole or not at all) | **`drain_depth`** {all (neutral), top (narrower: back-flow from depth undoes it)} (CCEI3 ruling 10) |

**EI3's reset (CCEI3 EI3-S1, ruling 5).** As written, EI3 resets its whole state at `inp.reset | cfg.new_partner(inp)`, which decides `partner_maps` and `mourn.drains` by code. **[P-EJ2]:** reset only at a life's birth; new partners through the `partner_maps` row. Until EJ2 lands and its `partner_maps` compliance test passes, **EI3's `mourn.drains` and `partner_maps` cells read "decided by code in the file as written; not a reading"**, and no EI3 result is reported against either switch.

**`partner_maps`** (one / per partner): **"a lived-law configuration, not only the drain's scope"** (kept). **Open fact (not a switch):** v8 says it is identical on Seamless; EI3's `new_partner` reset implies that the harness's chained lives can change partner within a life. If the iterator's chained sessions do change partner, `partner_maps` can be drawn at equal shares in training; if not, the label "identical on Seamless, no training contrast" stands. The iterator's behaviour is checked in phase 0 (`iter.partner_changes`, a count, not data access beyond the iterator's own metadata in the run).

### 6.9 `seek.forecast`, L27, and every route to the forecast handle

**No entrant scores, ranks or chooses an act.** No training row. `send_snippets`, K9, Q36 untouched. **No fixed text for Claude.**

| # | Route | Where it exists (as written) | Test (§9) |
|---|---|---|---|
| R1 | external input method (any public method taking an external key, query, context, code, observation or act and returning a forecast, read or posterior) | every entrant | `guard.no_external_input` |
| R2 | state consumers outside the decoder and logs | every entrant (incl. coupling coefficients, intensities, inverse outputs, slots, h) | `guard.consumers` |
| R3 | gradient from an act path into keys, codes, α, discounts, W₀, rates or the state | every entrant; **EI6's probes v, a are the only parameters trained by a non-harness loss, detached, listed in the registry** (CCEI2 EI6-m5) | `guard.probe_grad_zero` |
| R4 | counterfactual key (w·M at her counterfactual key); **EI6: also the hidden levels ϖᵀUk at that key** | EH4, EI1 td/td-C, EH3, EI6 | `guard.no_counterfactual_key` (extended to ϖ) |
| R5 | counterfactual code in a cause posterior | EH2, EH3 | `guard.no_counterfactual_code` |
| R6 | altered-input passes (her channels altered, not removed) | every entrant | `guard.no_altered_passes` |
| **R7** | **EI3:** (a) the read at a substituted her-block x^∘ through Γ^• on his rows; (b) the logged direction quantity (identity 5); **[P-EJ2]** (c) under `regressor = inverse`, the inverse reading at a candidate frame of hers | EI3 | `guard.coupling` (TE7: no function exposes Γ, Σ, a read at a substituted regressor, or the direction quantity to any act path; the direction quantity only in logs) |
| **R8** | **EI4:** his intensities λ^•(s) after a counterfactual event of hers injected into line (1); **also the response-curve log**, which must be computed from realised events only, never by injection (CCEI3 EI4-m3); **[P-EJ3]** under the J2 join, EH1's map at a counterfactual event channel | EI4 | `guard.no_injected_event` (TE12: line (1) private; the jump never evaluated at a mark she did not make) and `log.realised_only` |
| **R9.1** | EI5 D1: line (3) at a counterfactual z^∘ | EI5 | TI8a |
| **R9.2** | EI5 D2, **the second-order door:** a counterfactual frame of hers → z^⋄'s write → c^• → his forecast | EI5 | TI8b |
| **R9.3** | EI5 D3: **a planning loop through her own generator**, G_k(z′) fed back as a frame of hers into D2 | EI5 | TI8c (runtime taint check: no tensor derived from G's output enters x^• or slot ⋄'s source) |
| **R9.4** | EI5 D4: autograd of his forecast with respect to her frames, slots or manner (live) | EI5 | TI8d (live under `no_grad`, inputs not requiring gradient, asserted) |
| **R9.5** | EI5 D5: responsibilities at a counterfactual module for her | EI5; **[P-EJ4]** the same doors on EH1 under `key = inverse` | TI8a; `guard.key_inverse` on the host |
| **R10.1** | EI6: **the depth head at a counterfactual context** ("how long would this last if she did X": a route to valuing acts by persistence) | EI6 | `guard.chain_heads` (TE10: signature and compiled-graph trace) |
| **R10.2** | EI6: **h and the probes v, a at counterfactual inputs** ("would her world become more predictable": a route to a predictability-seeking value) | EI6 | `guard.chain_heads`; probes detached, written only to logs |

- **A route an entrant's file does not list is a compliance failure, not an absence** (kept).
- **Every guard carries one label:** "encodes no act path; broader than off; not the record's direct-effect form." The record's "off" is the separable or interventional direct effect (rounds CF–CH); no entrant computes it yet. **EI5's note** (that the separable effect would be a cut on one input, z^⋄) is **labelled "unverified against the record (rounds CF–CH)"** until checked (CCEI3 EI5-m4).
- **Handle rows (not proposed, not wired), each at `seek.forecast` / L27:** R1-effect in td (EH4, EI1 td); in cause × td (EH3); **in coupling (EI3): Γ^•_{his rows} at her counterfactual summaries; in EI4: his intensity after her counterfactual event; in EI5: his forecast through z^⋄ at her counterfactual frame.** Before "on" is ever wired, the record's "off" form must be computable in that entrant (a note beside the switch, not a decision).

### 6.10 Other rows in the files

| Row | Entrant | Levels | Training |
|---|---|---|---|
| `ring_seconds`; `store_persistence` ψ | EI1 store | as v8 | equal shares |
| `partner_maps` | all | one / per partner; a lived-law configuration | §6.8's open fact |
| `map_rebuild` | all | live only | n/a |
| `interval_span` | EH5-V | engineering arm under Rule A | — |

### 6.11 Every switch on the operator's open list: one row each, all levels, none labelled default or chosen

Levels are as recorded in the open list and its context notes. **"No place" means no entrant has a quantity the switch could act on; nothing leans on it.** A placement is a fact about where a switch could act, never a realisation. **EI1's §8 mappings of no-place switches onto existing rows** (hostile.binds → K4 readings; bond.any → a K4 factor; detach → `key_detach`; letgo.operator → `keep.decay` and the floor; L25/L27 → the dilute level and keep code; protest.valued → the word clause; attn.feeds → rate-input rows; omission.stings → the gap replay budget; ache.ages and habit exponents → `keep.decay`) **are withdrawn as realisations: this table is the source of truth, and EI1's list is restored to "no place" [P-EJ1]** (CCEI3 EI1 serious, ruling 1). Any such text may survive only in an engineering appendix headed "candidate placements, not realisations; each awaits its switch".

| Switch | Levels (as recorded) | Where it acts (EI1, EH2–EH5 as written) | New fields (EI3–EI6 as written; pending) | Training |
|---|---|---|---|---|
| **The singular evening: `innovation_bound`** | off; learned; dilute at 8, 4, 2; `discount` at ℓ (labelled, not drawn) | ς or the clip in every entrant (§6.1) | EI3 π and H_ℓ; EI4 content; EI5 ρ_ℓ; EI6 increment and h | drawn, 0.2 each |
| **`keep_singular`** | unset; level {low, mid, high} × budget {small, mid, large}; criterion {common, own}; `keep.decay` {ages, exempt}; hold {off, on}; sub-row 1 and sub-row 2 per §3.3 | §6.2, §5.7 | §6.2 (hold and exempt not implemented in EI3, EI5) | drawn |
| The keep criterion (a column of the singular evening) | common; own (per entrant) | §6.2 | §6.2 | ½ / ½ |
| `keep_vs_drain` | exempt; reaches | §6.3 | EI4, EI6 held units; EI3, EI5 no kept object | live only |
| **Any permanence floor** | none; 1 per week; 1 per day; 1 per hour (with half-life, one-month, one-year columns) | §5.8 | §5.8 | drawn in the joint row, 0.2 each |
| `keep_vs_floor` | exempt; reaches | §5.8 | EI3 reaches only; EI5 not implemented | drawn where both set |
| **The prior pull on means** | on; off | §5.9; not implemented in EH5-P | **drawable in EI3, EI4, EI6; EI5 on β only** | drawn as cell 1, 0.2 |
| **Erasing or overlaying** | erase; overlay; per entrant through hold, store, keep, `cause_birth`, `write_depth`; "keep an archive when absorbing" (named) | §6.4 | EI3, EI4, EI5 erase only (labelled); EI6 by `write_depth` | — |
| ↳ **`write_depth`** (a labelled sub-row of erasing or overlaying, EI6 only) | top (approximates overlay: blend and return); all (erase at every depth); learned | — | EI6 [P-EJ5 labels] | drawn, ⅓ each, lifetime |
| **`cause_birth`** | learned; erase (a construction); overlay at A_rel (scale-free; scored at 10⁻³, 1/16, ¼, 1); the diagnostic cell reported beside, never a level | EH2, EH3 | no place in EI3–EI6 | 0.3 / 0.3 / 0.3 + 0.1 diagnostic |
| **K4 and its readings** | D172; (i); (ii-a); (ii-b); (iii)-kept (narrower); (iii)-excluded (faithful on data); (iii) targets-only (not drawn); broader: rates, recall, codes, retention masked; `k4_evidence`; `k4_words_input = off`; `k4_write[words] = 0`; `k4_pretraining_scope` {lived; lived and population}; `k4_scope` {face; face + head; face + head + voice}; `k4_write` per group {0, ½, 1} | §6.5 | §6.5 (EI5: which may reach the inverse) | K4 phase; bias run |
| K4's word clause | w-L; w-V (both met at factor 1); factor 0 broader | every entrant | every entrant | — |
| **K4b** | as recorded (conditioning allowed; optimising and learning not); replaced by D172 | coincides with `k4_write` at 0 with his groups still conditioning c | as `k4_write` (EI3 his channels in the regressor under (i): conditioning) | as `k4_write` |
| **ϑ_N** | realised; need-free; mix | no effect | no effect; EI5's G the first possible site (placement) | not trainable |
| **`own.time`** | `absence_clock` raw / warped / stopped; `.sensed` raw / clock; `gap_replay` budget {0, ¼, ½, 1} | §6.7 | §6.7 | raw; budget drawn |
| **`mourn.drains`** | `partner_drain` none / configured rate / full; scopes per entrant | §6.8 | §6.8; EI3's reset decides it by code until [P-EJ2] | not drawn |
| ↳ **`drain_depth`** (a labelled scope sub-row of `mourn.drains`, EI6 only) | all (neutral); top (narrower) | — | EI6 | live only |
| ↳ `drain_expectation` (a labelled scope sub-row, EI5 only) | yes (neutral); no (narrower) | — | EI5 | live only |
| **`partner_maps`** | one; per partner | a lived-law configuration (§6.8) | EI3 per-partner states [P-EJ2]; EI5 (z^•, z^⋄) per partner; EI4, EI6 as EI1 | §6.8's open fact |
| **`ache.ages`** | urgency grows with how long a deficit lasts / does not | **no place** (no need state acts) | **no place**; placement fact only: in EI6 kept but unheld content ages on the chain's kernel, and h integrates error history | — |
| **`seek.forecast`** | off (the separable or interventional direct effect); on (the total effect) | **no place**; R1–R6 guarded | **no place**; R7–R10 guarded | — |
| **L25, L27** | L25 as recorded / narrowed; L27 off / on | **no place**; handle rows at L27 (§6.9) | **no place**; EI5's ⋄ sits near L27 (placement only) | — |
| **`hostile.binds`** | off / on; scope clauses (his comfort relieving strain he caused; need his harm caused; raw or regret form) | **no place** | **no place** | — |
| **`bond.any`** | off / on | **no place** | **no place** | — |
| **`detach`** | off / on; readings of what it reads (his answers; his live share; his affection toward her) | **no place** | **no place. Three candidate placements recorded, none chosen** (CCEI3 EI4-m5): EI3's her → him block with its certainty (near "his answers"); v8's placeholder (near "his answers"); EI4 none | — |
| **`letgo.operator`** (and `letgo.floor`) | off / on | **no place** | **no place** | — |
| **`protest.valued`** | off / on | **no place** | **no place** | — |
| **`attn.feeds`** | off / on | **no place** | **no place** | — |
| **`omission.stings`** | off / on; stance rows: missing at random; not missing at random (exponential tilt); the compensator-in-the-write row; non-arrival entering written state / beliefs only / evidence only | no row acts on it | **EI4 gives it its first place:** evidence (−Λ in the likelihood) and beliefs (log Λ in the read); the written-state levels **not representable as written** (CCEI3 EI4-S1, ruling 6); **[P-EJ3]** a learned non-arrival mark drawn ½ / ½ (sub-row 1) or the labels "not representable in EI4"; the exposure stance in sub-row 2 (§6.7). EI3, EI5, EI6: no place | EI4 sub-rows [P-EJ3] |
| **`disclose.valued`** | off / on | **no place** | **no place** | — |
| **K9 / Q36** | as recorded | untouched | untouched | — |
| **`send_snippets`** | as recorded | untouched | untouched | — |
| **Habit exponents** (curiosity and need exponents; retention exponent ϑ_R) | each open, no value | **no place** (no act generator) | **no place** | — |
| **Guests' templates** | as recorded | no enrolment; placement `partner_maps` and the partner tag | **no place**; placement only: in EI5 a guest would get his own (z^•, z^⋄) read through her generator | — |
| `depth.zero_sum`, `depth.falls` | off / on each | **no place** | **no place** | — |
| `hurt.avoid`, `repay.binds`, `words.return`, `favour.charge` | off / on each | **no place** | **no place** | — |
| G.reference, G.clock, visible flush, holding-primes (built in or learned) | as recorded | **no place** | **no place** | — |
| How strict the not-harm test should be | strict / lenient | **no place** | **no place** | — |
| AB4's return window for a late gift | a fixed window / a coin-estimated discount | **no place** | **no place** | — |
| The 2 % lever bar in the first months | per year / from the second quarter on | **no place** | **no place** | — |
| The closing certainty (round AI) | as recorded | **no place** | **no place** | — |
| A partner who looks but has stopped tracking her may feed her; recalling him slows the bond's leak; reliable care earns him more of her; a cold man who understands her feeds the bond | yes / no each | **no place** | **no place** | — |
| IS-9's "world" (a recorded reading, not a switch) | its cells as recorded | **no place** | **no place** | — |
| LOW-PAST | its two wordings | **no place** | **no place** | — |
| Whether a first experiment is allowed (round AL) | the operator's | the 2026-12-21 decision names the home desktop; this harness is what would run | — | — |
| **The final training set** (a recorded decision point, not a switch; S0, Q16) | the sets of §12.4, full or lean, with or without the store tier and any new field | priced, none chosen | priced, none chosen | — |

`play.his_response` (round AM) was noted and not asked; it has no row. EI6's valence-like and arousal-like readings are **probes, not a valence**, and are never called her valence downstream (CCEI3 ruling 11).

---

## 7. One TD interface: three shared functions (reconciled to EI1)

**Binding (v9 = EI1 v4-6):**

```python
# harness/td.py — imported by every TD entrant; one object each (td.same_object)
def td_evidence(m, g, vs, om, v_boot, clock='fresh', boot_noise='off'):   # -> π only
def err_var(Sig_bar, kp, kb, g, om, setting, qbar=None):                   # predicted Var(δ); per hypothesis when qbar given
def zf(f_raw, rp_fast, s2_epi, nrm, m, scale):                             # -> z_f²; scale ∈ {running, tracker, model}
```

- `td_clock = step` reported, not offered; `boot_noise = pi` a gate arm under Rule A.
- **The z_f form, its reference row and its scale are decided by calibration, never by loss:** mean z_f² per person × channel group in [0.8, 1.25] at "off"; **τ₁ ≤ 0.3 s at the end of the gate as an alive condition**, with the [Δt_min, 0.3 s] box applied if it fails (an engineering bound, labelled). Delivered in EI1.
- **vol × td [P-EJ1]:** X from `td_evidence`'s clocked π; Z = (y − M̄)/√max(ŝ^A/(1 − κ), d̄²_g) (the floor on the predictive variance, not the noise); the separate φ^TD on the bracket becomes the labelled arm `clock = bracket` under Rule A; `voltd.floor_unbiased` (stationary row with the floor binding, κ ∈ {0.1, 0.5, 0.9}: mean bracket 0 ± 0.02c_ℓ) and `voltd.bracket` at γ ∈ {0.9, 0.999} (CCEI1 EI1-S1). Until EJ1 lands, vol × td's changeability results are reported "floor-biased on slow rows (CCEI1 EI1-S1); not a reading of changeability".
- The ceiling and the TD-certainty label: kept.

---

## 8. The cause × td entrant (EH3): delivered in EI1

v8 §8's pending items are delivered by EI1 v4-10 as written (CCEI2 S3): `lik_temper = phi` main arm; frame-form z_f at q_{t−1} with the running normaliser; `err_var` per hypothesis; EH2's `birth_prior` and `resp_mask` (relative floor); X5 stated at fixed a with the responsibility-Jacobian log and the `lik_grad = sg_state` gate arm; the read variance through A(τ) (`causetd.read_tau`); TX27 as `causetd.temper`; line (1·x) private (R5). **Remaining [P-EJ1]:** identity 18 "exact through A(τ), diagonal through L", or L applied inside for the top 8 causes (CCEI1 EI1-m2). Hold: implemented. Budget: P5 (§12.3). Memory: 11.6–14.6 GB single, long ≈ 12–15.

---

## 9. Row-compliance and code tests (phase 0; nothing trains until all pass)

**A row whose test fails is reported "not implemented" for that entrant, never as a reading.**

### 9.1 The test-name registry v9 (harness-owned; files import by name)

v8's registry and EI1's §2.7 table are merged; where they named one content twice, **EI1's name governs and v8's is an alias** (`td.errvar.calib` → `td.errvar`; `td.zf.switching` → `zf.switch`; `td.zf.ar1` → `zf.ar1`; `td.nest.n1c` → `tdC.nest_slot`; `td.vol.bracket` → `voltd.bracket`; `td.vol.riccati` → `voltd.offline`; `td.keyroute` → `keyroute.jvp`; `td.compiled_eq_eager` → `compiled.eager`; `mem.long_run` → `mem.phase0`). New or rebound in v9:

| Name | Content | Owner / alias |
|---|---|---|
| **`perf.card_timing`** | per run type, one compiled 1,000-step segment at its B, L and checkpoint structure (and its K4-phase variant), after 10 minutes of sustained load (so consumer-card clocks have settled), median of three 200-step windows; gives κ̂_type (§12.2) | new (CCEI2 K1) |
| **`perf.fp64_latency`** | the small batched fp64 solves (EI1's guard slices, packed rows; EI3's Σ step) timed alone at B ∈ {48, 64} | new (CCEI2 K1) |
| `mem.phase0` | one L = 1,200 chunk in the K4 phase per run type; **`max_memory_reserved` and `max_memory_allocated`**; sets two-level (> 20 GiB reserved single-level) and B = 48 (> 21.5 GiB two-level) | EI1; K2 |
| `mem.buckets_captured` | the four fp64 bucket shapes × two segment lengths captured before the first full run | EI1-m5 |
| **`data.nan_free`; `data.validity_mask`** | §2.5 | new (K3) |
| `norm.level_free`; `zf.level_free` | §4 | EI1; v9 extends to every normaliser |
| **`s.long_gap`** | fp32, Δt ∈ {1 h, 1 day}, ρ of both signs, against an mpmath reference; finite gradients | [P-EJ1] (CCEI1 EI1-S2) |
| **`voltd.floor_unbiased`** | §7 | [P-EJ1] |
| `ring.records_detached` | no ring record requires gradient; one forward–backward per chunk of a stream | [P-EJ1] (CCEI1 EI1-m3) |
| `det.bitwise` | `ring.segments`, `ckpt.two_level` under deterministic algorithms | CCEI2 EI1-m3 |
| `cert.loo_guard_sliced` | the guard in four row slices equals the unsliced guard bit for bit | [P-EJ1] |
| **`coupling.*`** | EI3 TE1–TE10 (TE2 `coupling.nest_slotC`, TE5 `g1.coupling`, TE7 `guard.coupling`, TE8 `k4.coupling`); **[P-EJ2]** certainty per write group against per-row Kalman under masks; reset only at birth (`coupling.reset_birth`) | EI3 |
| **`ct.*`** | EI4 TE1–TE14 (TE12 `guard.no_injected_event`, TE14 `g1.ct`); **[P-EJ3]** `pp.discrete_exact` (against a brute-force Bernoulli simulation of the frame record), TE9 on a drifting scale, **TE14′** (perturbs the moment's features at "off") | EI4 |
| **`inv.*`** | EI5 TI1–TI16 (TI1 `inv.order_nest`, TI4 `g1.inv`, TI5 `k4.inv`, TI6–TI7 `inv.self_only`, TI8a–d `guard.inv_doors`); **[P-EJ4]** `inv.order2plus_contains_1`, effective module count ≥ 2 as an alive condition, contraction log, slot bound | EI5 |
| **`chain.*`** | EI6 TE1–TE14 (TE1 `chain.nest_S` at m = 2, TE9 `g1.chain`, TE10 `guard.chain_heads`, TE12–TE13 the exponential); **[P-EJ5]** the fixed-cost exponential at a one-day gap; the masked, centred momentum input on gap steps | EI6 |
| `guard.*` | R1–R10 (§6.9) | v8 + v9 |
| `log.realised_only` | EI4's response curves computed from realised events only | v9 |
| `iter.partner_changes` | whether chained lives change partner (§6.8) | v9 |
| `rows.*` | U1–U3 for every entrant incl. EI3–EI6; `rows.no_named_inputs` | v8 |

### 9.2 Per entrant

| Group | Tests |
|---|---|
| Harness | `trk.*`, `rows.*`, `centre.*`, `hold.*`, `floor.*`, `pull.*`, `td.*`, `guard.*`, `data.*`, `norm.*`, `carry.reset_pass`, `mem.phase0`, `perf.*`, `det.bitwise`, `iter.partner_changes`, T-W |
| EI1 | §2.7 of EI1 by name; [P-EJ1] items above |
| EH2; EH3; EH4; EH5-V; EH5-P | as v8 (EH3 through `causetd.*` in EI1) |
| EI3 | `coupling.*` |
| EI4 | `ct.*` |
| EI5 | `inv.*` |
| EI6 | `chain.*` |
| Shared | leak test; "first step after reset finite"; "gap = one step" |

---

## 10. The cross-family comparison slice (v8's, now at two (pull, floor) cells)

Every evaluation stream is scored a second time with every restricting row at its unrestricted value (v8 §10's list, kept), **at (pull, floor) cell 1 (pull off, floor none) and cell 2 (pull on, floor none) side by side** (CCEI3 minor 2). The two cells are matched at floor none, so this costs one more evaluation pass of the slice (≈ 0.3–0.6 GPU-h data-centre class, priced in E), not a training run. **Neither cell is the slice's reference; nothing in the choice is a default of either switch.** Baselines and entrants that cannot represent pull off (EH5-P; EI5 on z) report cell 1 "not representable" there. The band is scored on the slice, reported only.

---

## 11. Decision rules (fixed before training)

### 11.1 Rules 1–10 (kept from v8, amended)
1. **Gate:** stable, competitive, alive by each file's statistics, plus: **`data.nan_free` and `data.validity_mask` passed**; the tracker population share logged; the J > 2 denominator's minimum above 10⁻¹²; mean z_f² per person × channel group in [0.8, 1.25] and τ₁ ≤ 0.3 s for TD entrants; **EI5 [P-EJ4]: effective module count ≥ 2 per slot and no slot at its bound for more than 1 % of steps; EI4 [P-EJ3]: realised event rate per mark within the bank ± one tracker bin; EI6 [P-EJ5]: no exponential step beyond its fixed cost.** The gate never ranks entrants.
2. **A candidate counts only if it beats its own nesting baseline** (§1.1) on L_pred at 2–30 s on k ≥ 2, by more than both twice the seed SD and the bootstrap 95 % half-width. **EI3** against EH1-C/slot at equal parameters with the 0.70 M arm beside (a win that vanishes at 0.70 M is reported as width); **EI4** by its rule 1 (within one seed SD of the best ≈ 1 M baseline, and frozen-event timing NLL beating GRU + hazard by more than the seed spread); **EI5** against EH1-S and EH1-C at equal parameters, her rows and his rows separately; **EI6** against EH1-S, matched-parameter EH1-S and the Foster-positive map.
3. Every level of every row side by side, no level a reference (kept).
4. Family rules as each file pre-registered them, with every arm choice by Rule A (kept, with EI3 §8, EI4 §8.6, EI5 §5.1, EI6 §7 added).
5–10. Kept from v8 (across families nothing averaged; strict K4 readings only between compliant entrants; extras off; keep side at every keep code; ablation predictions as written; the band and carry enter no rule but a file's own).

### 11.2 Rule A: the only rule for any arm choice by data

Applies to every architecture arm a file chooses by comparison, and only to those; **it decides no switch.**

**In Rule A (as written):** EI1 slot against delta, R-off, R = 2, `za_floor`, `clock = bracket` [P-EJ1]; EH2's, EH3's, EH4's, EH5-V's, EH5-P's arms (v8's list); **EI3** `cov` {full, diagonal}, `lag_basis` {real, rotating}, `cov_per` {bin, bin × person} ([P-EJ2]: person becomes main; the choice becomes person against write group, if EJ2 writes both); **EI4** `jump`, `rho_state`, bank; **EI5** α_s, `inverse` {learned, bayes}, `order` {2 (or 2+ [P-EJ4]), 1}, K {16, 1}, `read_mix`; **EI6** m {4, 6, 8}, readout {top, sum, learned}, coupling {free, reciprocal}, momentum {off, on}, `mom_bias`.

**Not in Rule A (decided by fidelity or calibration, never by loss, or reported only):** `hold_stat` (§5.7); the z_f form, reference and scale (§7); the outlook keep form; log1p; `record_ctx`, `rate_input`; `td_clock = step`; **EI3's `aux_coupling` (a fidelity item, reported, never adopted; CCEI3 EI3-m3 — one statement)**; EI4's `mark_grad`, `pp_starts`, and the absence definition for censoring (calibration, §6.7); EI5's `inverse_grad = both` and `untied` (fidelity to Principle 3, reported); EI5's `ctx_other = inverse` [P-EJ4] (**Principle 3's strong form is the arm; neither is a default; reported beside the share of his influence passing through the generator path, never adopted by loss** — CCEI3 EI5-S1); EI6's probes, line-attractor score and recovery share (logs); `kappa_turn` (§3.5).

**The steps (v8's, with the grid and fractions changed).**
1. **Eligibility** as each file states.
2. **Cells, pre-registered before the full runs — the full grid:**
   - **𝒞₀ = innovation level (5) × [keep unset × (pull, floor) cell (5)  ∪  keep set × budget (3) × criterion (2) × (pull, floor) cell (5)] = 5 × (5 + 30) = 175 cells**, never pooled over the (pull, floor) cell, the floor level or the keep criterion (CCEI2 S2 (a); CCEI1 EI2-m1);
   - extended by an entrant's own operator dimension where its file names one: cause entrants × `cause_birth` {learned, erase, overlay at 10⁻³, 1/16, ¼, 1} (× 6, at gate scale for EH2's arms); EH4 × hold {off, on} (× 2); **EI6 × `write_depth` (× 3)**; **EI4 × exposure (× 2) if drawn [P-EJ3]**; EI3: none (keep cells other than "ages" labelled "not comparable in EI3"); EI5: none;
   - pooled inside a cell by the shared draw: keep level code, `keep.decay`, hold (except where a file adds it), sub-rows that are implementation (`hold_stat`), store codes. Strict-K4 streams are outside Rule A cells (D172 only);
   - entrants that cannot represent pull off report cell-1 cells "not representable" and are scored on the other 140.
3. **Evaluation by replication** on a pre-registered fraction of the `eval_disjoint` dev chains with k ≥ 2, the same chains for every cell, arm and seed (paired): **map and hosted entrants and EI3, EI5: f = ⅛ on the 25 keep-unset cells, 1/16 on the 150 keep-set cells; EH5-P and EI4 (full pass ≤ 0.04 GPU-h): ¼ and ⅛; EI6's `write_depth`-split cells: halved again (1/16 and 1/32).** Gate-scale choices use the gate's own evaluation, cells partitioned by the shared draw, labelled "gate scale".
4. **MDD per cell** from the gate's paired per-stream variance; a cell whose MDD exceeds step 6's global margin is "underpowered" (scored, unable to flip). At 175 cells most keep-set cells will be underpowered; that is reported beforehand, and their role is to stop a pooled cell hiding a flip, not to find one.
5. **A sign flip counts only if significant:** simultaneous max-|t| bootstrap intervals over the powered cells of that comparison (2,000 resamples), at α/k.
6. **Global margin:** better by more than max(2 × the across-seed SD at the pooled df, the bootstrap 95 % half-width), with **3 seeds per arm**, and no powered cell with a significant flip.
7. **Comparison order:** EH5-P's (F against K, then C against each surviving KDN arm); others: k = arms − 1 in the file's order.
8. **Outcomes:** winner; level-dependent (every arm kept and reported per cell); null at every powered cell → the labelled engineering tie-break:

| Choice | Tie-break on a null (engineering, labelled) |
|---|---|
| EH5-P stage 1; stage 2; EI1 slot/delta; EH3; EH2; EH4; EH5-V | as v8 |
| **EI1 `za_floor`; `clock = bracket`** | `running`; the clocked-X form without the bracket clock [P-EJ1] |
| **EI3 `cov`** | **diagonal** (the simpler arm; EI3's claim 2 then fails, reported so) |
| EI3 `lag_basis`; `cov_per` | real; the main arm as EJ2 writes it [P-EJ2] |
| **EI4 `jump`, `rho_state`, bank** | the file's first-listed values |
| **EI5 `order`** | **order 1** (the simpler, as EI5 states) |
| EI5 K; `inverse`; α_s; `read_mix` | K = 1 labelled "one inverse"; learned; the file's first-listed; sum |
| **EI6** | EI6's order of simplicity: S < m = 4 < 6 < 8; `sum` < `top` < `learned`; momentum off < on; `mom_bias` off < on; `free` and `reciprocal` both reported |
| any other | the file's first-listed value, labelled |

9. Secondary rule (EH5-P's stage-2 null): kept.
10. **Label-permutation check** (no training cost): 200 permutations within the gate runs; the false-positive rate printed beside each result.
11. **Seeds the rule needs are booked and never cut** (table below).

**Seeds per choice (CCEI2 S2's table, completed).**

| Choice | Seeds booked (as written) | Run as | v9 |
|---|---|---|---|
| EI1 slot against delta | 3 each (C in P1; C/slot in P2) | full scale | never cut |
| EH5-P C, K, F | 3 each | full scale | never cut |
| EI3 `cov` (full against diagonal) | 3 each (EI3 §8) | full scale | never cut |
| EI5 `order` (2 against 1) | 3 each (main and order 1, two more each) | full scale | never cut |
| **EI6 momentum (off against on)** | **3 off, 2 on as written** | one seed short of step 6 | **the third momentum seed booked in N6** (+3.6–7.4 data-centre class, priced in §12.3); if N6 is taken lean, momentum is decided at gate scale, labelled [P-EJ5] |
| EI4 `jump`, `rho_state`, bank | gate only (main ×3 at full scale) | gate scale | labelled tie-break |
| EH2's arms (up to 9), EH3's filing arms, EH4's arms, EI5's `inverse`, K, α_s, `read_mix`, EI6's readout × coupling and m | none | gate scale | labelled tie-break, MDDs stated |

**Familywise error, stated (v8's, kept).** Per comparison ≤ α/k over powered cells; per arm-choice family ≤ α = 0.05; across families not controlled jointly, the number F of families listed at the freeze (set A: EI1 slot/delta, `za_floor`, `clock`; EH2's up to 9; EH4's up to 5; a set with EI3 adds 3–4; with EI5 adds 5; with EI6 adds 4), expected false flips ≤ 0.05·F, the permutation check's rate beside each. **Per-cell 95 % intervals over 175 cells would give 1 − 0.975¹⁷⁵ ≈ 99 %** false flips somewhere; that is why only simultaneous intervals over powered cells are used.

**The 55-cell form, kept as a cut rung (§12.7 step 5).** 𝒞₀ at 55 cells (keep-set cells pooled over the (pull, floor) cell) is used only if the cut order reaches it, then **labelled "keep-set cells pool the (pull, floor) cell; split reported"**, with a **pre-registered gate-scale check**: each pooled keep-set cell is re-scored per (pull, floor) cell on the gate runs, and any significant opposite flip there is reported beside the pooled result (CCEI2 S2 (b); CCEI3 minor 3). Cost of the grid, data-centre class: EI1 slot/delta 3.0–8.3 GPU-h at 175 against 1.7–4.5 at 55; EH5-P 5.1–11.3 against 2.8–6.2.

---

## 12. Budget, the home card, run order and the cut rule

**No final set is chosen here.** The EI critics proposed: CCEI1 — EI1 with EH2 inside, EI3 lean, EH5's precision family (≈ 163); CCEI2 — EI1's map family, EH2 inside, EH4's C pair, EH3 as a conditional arm, EI3's and EI4's gates (≈ 169); CCEI3 — EH1 (C and S) with EH2 inside, EH4-C hosted, EI6's chain hosted (EH5-P in the second wave if the chain is not taken). Every pick is priced alone, every set is summed, both hardware columns are given, and the choice is the operator's.

### 12.1 The hardware factor κ: assumption, argument, and what phase 0 measures

**Published memory bandwidths (24-GB cards against the data-centre reference):**

| Card | Memory | Bandwidth | Ratio to A100-80G SXM | Source |
|---|---|---|---|---|
| A100-80G (SXM / PCIe) | 80 GB HBM2e | 2,039 / 1,935 GB/s | 1 | NVIDIA A100 datasheet and product page |
| RTX 4090 | 24 GB GDDR6X, 384-bit | ≈ 1,008 GB/s | 2.0 | NVIDIA product page (24 GB, GDDR6X, 384-bit); 1,008 GB/s from the 21-Gbps memory clock, as published secondary spec tables give it |
| RTX 3090 | 24 GB GDDR6X, 384-bit | ≈ 936 GB/s | 2.2 | from memory, labelled |
| RTX A5000 | 24 GB GDDR6 | 768 GB/s | 2.7 | NVIDIA RTX A5000 datasheet |
| RTX 4500 Ada | 24 GB GDDR6, 192-bit | 432 GB/s | 4.7 | NVIDIA RTX 4500 Ada datasheet |
| L4 | 24 GB GDDR6 | ≈ 300 GB/s | 6.8 | from memory, labelled |

FP64 on these consumer and workstation parts runs at about 1/64 of their FP32 rate (Ada and Ampere consumer dies; secondary sources), against 9.7 TFLOPS FP64 on the A100 (datasheet).

**Argument (an estimate, not evidence).** These entrants are ≈ 1 M parameters, recurrent, stepped once per frame. Their step time has three parts:
- **state traffic,** which scales with bandwidth (EI1's map ≈ 60 MB per step at B = 64; EI6's chain ≈ 179 MB; EI3's Σ ≈ 60 MB fp64);
- **kernel launches and small-kernel latency,** roughly equal on both classes (a consumer card's higher clocks partly offset its lack of HBM);
- **MLP arithmetic in bf16,** where a 4090's tensor throughput is comparable to an A100's.

If the bandwidth-bound share is 30–100 % of step time, a 4090-class card costs 1 + (2.0 − 1) × (0.3…1.0) ≈ **1.3–2.0×** the data-centre hours, matching CCEI2's estimate and an earlier repository note (an RTX 4090 at about 1.5× an A100's hours, is-v2-round-A/A1). FP64 is small in FLOPs everywhere (EI1's guard ≈ 0.15 M multiply-adds per frame averaged; EI3's Σ ≈ 0.5 M), minutes per epoch even at 1/64 rate; **the latency of small batched fp64 solves is the part to time** (`perf.fp64_latency`).

**Assumption used in every table below: κ = 1.6 central, range 1.3–2.0, for an RTX 4090- or 3090-class card.** For a lower-bandwidth 24-GB workstation card the same argument gives ≈ 1.5–2.7 (A5000), 2.1–4.7 (RTX 4500 Ada) or more (L4); those are outside the planning range and the plan is restated from phase 0 before the freeze.

**What phase 0 measures (`perf.card_timing`, `perf.fp64_latency`):**
- for each run type (GRU; Mamba-2; GDN; TXL; WST; EI1-S; EI1-C store off; C/slot; A0 at its B; EH2 two-level; EH3; EH4-C and N1-C; EH4-V; vol × td; EH5-V; EH5-P C, K, F; EI3; EI4 with its second backward; EI5; EI6 at m = 6 two-level; the long-run structures), one compiled 1,000-step segment at its B, L and checkpoint structure, **after ten minutes of sustained load** (consumer cards boost, then settle under heat), median of three 200-step windows, excluding compilation;
- **κ̂_type = measured hours per epoch ÷ the table's central hours per epoch for that type.** There is no A100 to compare against; κ̂_type therefore absorbs both the hardware factor and the table's own estimation error, which is what the calendar needs;
- every block is restated as Σ (table hours per run type × κ̂_type); the card plan, in hours and days, is printed to the run log and reported to the operator **before the pre-registration freeze**. Nothing is cut by phase 0.
- **Cost:** ≈ 0.3–0.6 GPU-h, inside H.

**Days.** One card runs serially. Days = hours ÷ 24 at continuous running; if the card is shared with other use, the operator's own duty cycle divides it further (not assumed).

### 12.2 Per-epoch figures and peaks (the files'; data-centre class; estimates)

| Entrant | B | h per epoch (data-centre) | h per epoch (home, κ = 1.3 / 1.6 / 2.0) | Peak GB |
|---|---|---|---|---|
| GRU; Mamba-2; GDN; TXL; WST | 256 | 0.4–1.0; 0.3–0.6; 0.3–0.6; 0.5–1.0; 1–2 | ×κ | < 4–16 |
| EI1-S | 64 | 1.8–3.1 | 2.3–6.2 | 11.0 |
| EI1-C | 64 | 3.0–5.1 | 3.9–10.2 | 12.0–16.5 |
| C/slot | 64 | 2.1–3.6 | 2.7–7.2 | 11.0–14.0 |
| A0, A4 | 64 (48) | 4.8–8.6 (+15 % at B = 48) | 6.2–17.2 | 17.0–19.5 two-level |
| EH2 | 64 | 2.7–4.8 | 3.5–9.6 | 14.7–16.7 |
| EH3 | 64 | 2.2–3.9 | 2.9–7.8 | 11.6–14.6 |
| EH4-C; N1-C | 64 | 2.0–3.5; 2.1–3.6 | 2.6–7.2 | 9.6–13.0 |
| EH5-V | 64 | 2.4–4.4 | 3.1–8.8 | 12.4 |
| EH5-P C, K; F | 128 | 1.0–2.2; 1.1–2.6 | 1.3–5.2 | 2–4 |
| **EI3** | 64 | 2.6–4.6 | 3.4–9.2 | 10–13 |
| **EI4** | 128 | 1.0–2.0 as written; **1.2–2.5 with the second backward re-priced** (CCEI2 EI4-m1) | 1.6–5.0 | 5–8 |
| **EI5** | 64 | 1.5–3.0 (×1.4 for `inverse = bayes`) | 2.0–6.0 | 4–7 |
| **EI6** (m = 6) | 64 | 3.6–7.4; **+10–20 % for the fixed-cost exponential** (CCEI2 EI6-S1) | 5.1–17.8 | 12–14 two-level |

### 12.3 Blocks (GPU-hours, low–high (central); data-centre class, then home card at κ = 1.3 / 1.6 / 2.0 on the central)

**H: harness items in every set** — v8's 10.1–19.9 plus `perf.card_timing` and `perf.fp64_latency` (0.3–0.6, of which ≈ 0.3 was in v8's phase 0 as LU timing), `data.*`, `s.long_gap`, `voltd.*`, `det.bitwise`, the sliced-guard test and the `kappa_turn` gate run: **10.4–20.5 (15.4); home 20 / 25 / 31.**

**E: evaluation** (every level of every row, the slice at cells 1 and 2, the band, carry, the recurrence slice, the permutation check, Rule A's replicated cells on the 175-cell grid):

| Set contains | Components | Data-centre | Home (central ×1.3 / 1.6 / 2.0) |
|---|---|---|---|
| P1, P2, P3 (E₃) | v8's E₃ (8.0–14.0) + the 175 grid's extra passes for EI1 slot/delta (+1.3–3.8) + the slice's cell 1 (+0.3–0.6) | **9.6–18.4 (14.0)** | 18 / 22 / 28 |
| P1, P2, P4 (E_B) | v8's E_B (11.2–20.7) + 1.3–3.8 + EH5-P's 175 passes (+2.3–5.0) + 0.3–0.6 | **15.1–30.1 (22.6)** | 29 / 36 / 45 |
| P1, P2, P3 or P3 lean, P4 (E₄) | v8's E₄ (11.8–21.7) + the same | **15.7–31.1 (23.4)** | 30 / 37 / 47 |
| + P5 | EH3's evaluation incl. the 2 × 2 square | +0.5–1.0 | +1 |
| *55-cell rung (for comparison)* | E₃ at 55 cells | 8.4–14.7 (11.6) | 15 / 19 / 23 |

**First-wave blocks (v8's, with EI1's P1 as written):**

| Block | Data-centre | Central | Home central (κ 1.3 / 1.6 / 2.0) | Lean (data-centre; central) |
|---|---|---|---|---|
| **P1** EI1, map family, store gated (EI1's P1″) | 38.0–69.5 | 53.8 | 70 / 86 / 108 | 35.2–64.7; 50.0 |
| **P2** EH2 inside EI1, C/slot seeds booked | 30.6–54.8 | 42.7 | 56 / 68 / 85 | 27.9–50.0; 39.0 |
| **P3** EH4's C pair, hosted | 16.2–29.6 | 22.9 | 30 / 37 / 46 | 5.5–9.9; 7.7 |
| **P4** EH5-P | 26.0–54.4 | 40.2 | 52 / 64 / 80 | 16.5–34.9; 25.7 |
| **P5** EH3 as an arm (+2.0–3.5 if P3 is not in the set) | 9.8–18.3 | 14.1 | 18 / 22 / 28 | 5.2–10.3; 7.8 |
| **S** the store tier (conditional on its gate) | 22.5–41.0 | 31.8 | 41 / 51 / 64 | — |

**New-field gates (run in every set; §12.8):**

| Gate | Data-centre | Central | Home central |
|---|---|---|---|
| **g3:** EI3 hosted gate (2.5–4.5) + its phase-0 tests (0.3–0.5) | 2.8–5.0 | 3.9 | 5 / 6 / 8 |
| **g4:** EI4 stand-alone gate (1.4–2.8) + its phase-0 tests (0.3–0.5) | 1.7–3.3 | 2.5 | 3 / 4 / 5 |
| *optional:* EI5 gate (3–5 + 0.3–0.6); EI6 gate (4.6–10.0 + 0.4–0.6) | 3.3–5.6; 5.0–10.6 | 4.5; 7.8 | 7; 12 (at 1.6) |

**New-field blocks as full or lean picks (from the files as written, re-priced by the critics, with Rule A's 175-cell passes and the pending changes priced as stated; each includes its own gate, so g3 is not added again when N3 is in a set):**

| Block | As written | Additions priced here | **Data-centre** | Central | Home central (1.3 / 1.6 / 2.0) | Days at 1.6 |
|---|---|---|---|---|---|---|
| **N3** EI3 hosted (full: main ×3, diagonal ×3, static, long run) | 23–42 (32) | Rule A `cov` cells at 175 (+3.0–8.3); [P-EJ2] write-group certainty main (+≈ 5 % time), `regressor = inverse` gate arm (+1.5–3.0 together) | **27.5–53.3** | 40.4 | 53 / 65 / 81 | 2.7 |
| N3 lean (main ×3, diagonal ×1, static; `cov` at gate scale) | 16–27 (21) | [P-EJ2] gate arms (+1–2) | 17.0–29.0 | 23.0 | 30 / 37 / 46 | 1.5 |
| **N4** EI4 stand-alone | 10.5–20.9 (16); CCEI2 13–26 (19.5) | [P-EJ3] J2 hosted arm (gate + one hosted full run, +3.5–6); the interval-censored likelihood ≈ 0 | **16.5–32.0** | 24.2 | 32 / 39 / 48 | 1.6 |
| N4 lean (no seeds) | — | as above, seeds removed | 11.5–21.0 | 16.2 | 21 / 26 / 32 | 1.1 |
| **N5** EI5 stand-alone | 23–43 (33) | Rule A `order` at 175 (+2.3–5.3); [P-EJ4] `order = 2+` and `ctx_other = inverse` arms and the `key = inverse` hosted run (+5–10) | **30.3–58.3** | 44.3 | 58 / 71 / 89 | 3.0 |
| N5 lean (order 2+ and order 1 at 3 seeds; other arms at gate scale) | — | — | 20.0–38.0 | 29.0 | 38 / 46 / 58 | 1.9 |
| **N6** EI6 hosted | 33–66 (47); CCEI2 40–80 (59) with the exponential and the third momentum seed | Rule A momentum at 175 × `write_depth` (+5.6–18.0) | **45.6–98.0** | 71.8 | 93 / 115 / 144 | 4.8 |
| N6 lean (EI6's lean ×1.1–1.2 for the exponential) | 20–40 (29) | momentum at gate scale, labelled | 22.0–48.0 | 35.0 | 46 / 56 / 70 | 2.3 |

### 12.4 The sets, priced in both columns (none chosen)

Every set includes H, its E, and the two new-field gates g3 and g4 (§12.8), except that g3 is inside N3 where N3 is in the set.

| Set | Blocks | Data-centre (low–high) | Central | Days (data-centre) | **Home central at κ = 1.3 / 1.6 / 2.0** | Home span (low ×1.3 – high ×2.0) | **Days on the home card (1.3 / 1.6 / 2.0)** |
|---|---|---|---|---|---|---|---|
| **A** EI1 + EH2 + EH4-C pair | H + E₃ + P1 + P2 + P3 + g3 + g4 | 109.3–201.1 | 155.2 | 6.5 | 202 / 248 / 310 | 142–402 | 8.4 / **10.3** / 12.9 |
| A-lean | leans of P1, P2, P3 | 93.1–171.8 | 132.5 | 5.5 | 172 / 212 / 265 | 121–344 | 7.2 / **8.8** / 11.0 |
| **A+** A + EH3 arm (= CCEI2's first wave with its gates) | A + P5 + 0.5–1.0 | 119.6–220.4 | 170.0 | 7.1 | 221 / 272 / 340 | 155–441 | 9.2 / **11.3** / 14.2 |
| A+-lean | | 98.8–183.1 | 140.9 | 5.9 | 183 / 226 / 282 | 128–366 | 7.6 / **9.4** / 11.7 |
| **B** EI1 + EH2 + EH5-P | H + E_B + P1 + P2 + P4 + g3 + g4 | 124.6–237.6 | 181.1 | 7.5 | 235 / 290 / 362 | 162–475 | 9.8 / **12.1** / 15.1 |
| B-lean | | 109.6–208.5 | 159.1 | 6.6 | 207 / 254 / 318 | 142–417 | 8.6 / **10.6** / 13.3 |
| **C** EI1 + EH2 + EH5-P + EH4-C lean | H + E₄ + P1 + P2 + P4 + P3lean + g3 + g4 | 130.7–248.5 | 189.6 | 7.9 | 246 / 303 / 379 | 170–497 | 10.3 / **12.6** / 15.8 |
| C-lean | | 115.7–219.4 | 167.6 | 7.0 | 218 / 268 / 335 | 150–439 | 9.1 / **11.2** / 14.0 |
| **D** all four, EH4-C full | H + E₄ + P1 + P2 + P3 + P4 + g3 + g4 | 141.4–268.2 | 204.8 | 8.5 | 266 / 328 / 410 | 184–536 | 11.1 / **13.7** / 17.1 |
| **CCEI1's set** EI1 + EH2 + EI3 lean + EH5-P lean | H + E_B + P1 + P2 + N3lean + P4lean + g4 | 129.3–242.1 | 185.7 | 7.7 | 241 / 297 / 371 | 168–484 | 10.1 / **12.4** / 15.5 |
| **CCEI3's set** EI1 (C, S) + EH2 + EH4-C + EI6 chain | H + E₃ + P1 + P2 + P3 + N6 + g3 + g4 | 154.9–299.1 | 227.0 | 9.5 | 295 / 363 / 454 | 201–598 | 12.3 / **15.1** / 18.9 |
| CCEI3's set, leans (EI6 lean) | | 115.1–219.8 | 167.5 | 7.0 | 218 / 268 / 335 | 150–440 | 9.1 / **11.2** / 14.0 |
| **Adders** | | | | | | | |
| + the store tier | + S | +22.5–41.0 | +31.8 | +1.3 | +41 / 51 / 64 | | +1.7 / **2.1** / 2.7 |
| + EH3 arm to B, C or D | + P5 + 0.5–1.0 | +10.3–19.3 | +14.8 | +0.6 | +19 / 24 / 30 | | +0.8 / **1.0** / 1.2 |
| + EI3 full / lean (replacing g3) | + N3 − g3 / + N3lean − g3 | +24.7–48.3 / +14.2–24.0 | +36.5 / +19.1 | | +47 / 58 / 73; +25 / 31 / 38 | | **2.4 / 1.3** at 1.6 |
| + EI4 full / lean (replacing g4) | | +14.8–28.7 / +9.8–17.7 | +21.8 / +13.8 | | +28 / 35 / 44; +18 / 22 / 28 | | **1.5 / 0.9** |
| + EI5 full / lean | + N5 / + N5lean | +30.3–58.3 / +20.0–38.0 | +44.3 / +29.0 | | +58 / 71 / 89; +38 / 46 / 58 | | **3.0 / 1.9** |
| + EI6 full / lean | + N6 / + N6lean | +45.6–98.0 / +22.0–48.0 | +71.8 / +35.0 | | +93 / 115 / 144; +46 / 56 / 70 | | **4.8 / 2.3** |
| Any set at the 55-cell rung instead of 175 | E at 55 | −1.2–3.7 (−2.4); −3.6–8.8 with EH5-P | | | −3 / −4 / −5 | | ≈ −0.2 |

**Reading the table.** At the assumed κ = 1.6, the critics' three proposals cost about 11.3 (CCEI2), 12.4 (CCEI1) and 15.1 (CCEI3) days on the home card, against 7.1, 7.7 and 9.5 in data-centre days. The store tier adds about two days if its gate fires. The spans are wide (A+ 6.5–18.4 days) because the per-epoch figures are estimates and κ is not yet measured; phase 0 narrows both at once (§12.1).

### 12.5 Reconciliation with the record

| Source | Its figure | v9's matching set | Difference and why |
|---|---|---|---|
| v8 (EI2) | A 144.8; A+ 159.6; B 167.1; C 175.6; D 190.8 | A 155.2; A+ 170.0; B 181.1; C 189.6; D 204.8 | **+10.4 to +14.0:** the two new-field gates (+4.5–8.3, 6.4); the 175-cell grid (+1.3–3.8 for EI1; +2.3–5.0 more where EH5-P is in); the slice's second cell (+0.3–0.6); H's card timing and new tests (+0.3–0.6); P1 from EI1 as written (+0.6) |
| **CCEI2 §5** | first wave ≈ 169 central (118–220); home ≈ 220–338 (9–14 days) | A+ 170.0 (119.6–220.4); home central 221 / 272 / 340 | **matches** (CCEI2 used the same blocks and gates); v9's home span low ×1.3 – high ×2.0 is 155–441, wider than CCEI2's central × (1.3…2.0), which v9 also prints |
| CCEI1 | ≈ 163 (116–212) with H 15.6 and E 8.6 | CCEI1's set 185.7 | v9 prices EH5-P at P4 lean (25.7, CCEI1's 23) with Rule A's 175-cell passes and EG5's base evaluation in E_B (CCEI1's E 8.6 had none), EI3 lean with its pending arms (23.0 against 21), and EI4's gate |
| CCEI3 | (no total) | 227.0 | — |
| EI1 alone | first wave 111–200 (155); P1″ 38.0–69.5 (54) | P1 53.8 | P1 identical; EI1's first wave lacks Rule A's replicated cells and the gates |
| EI3 / EI4 / EI5 / EI6 alone | 32 / 16 / 33 / 47 | N3 40.4 / N4 24.2 / N5 44.3 / N6 71.8 | Rule A's 175 passes; critic re-pricing (EI4's second backward; EI6's exponential and third seed); pending arms of EJ2–EJ5 |

### 12.6 Reserve triggers (each file's own; a reserve of ≈ 15 GPU-h data-centre class, **≈ 24 at κ = 1.6**)
v8's list is kept (GDN-κ seeds; `maps = two`; the two-rate and trace arms; EI1-C at L = 1,200; EH2's `mix_var = off`; `score_lik = student`; `lik_grad = sg_state`; EH4's V pair; `nstep = ring`), plus: EI6's third momentum seed if N6 is taken lean and momentum's gate margin exceeds the GRU's seed spread (+3.6–7.4); EI5's `inverse = bayes` full run if it beats `learned` at the gate by more than the GRU's seed spread (+2.1–4.2). **The reserve is stated in both columns and restated from κ̂ in phase 0.** The store tier exceeds the reserve; if its gate fires it takes the first slot of the second wave.

### 12.7 The cut rule: trigger re-based, order fixed to the last step (engineering)

**The trigger (v9).** v8's trigger ("measured step times exceed §12.1's tops by more than 30 %") fires by construction on any 24-GB card (CCEI2 S1). v9 replaces it:
- **Before the first full run, nothing is cut.** Phase 0's κ̂_type restates every block and the calendar (§12.1); the operator sees the restated plan before the freeze; the gates run as planned.
- **Armed after the first full run of the run order completes** (EI1's C/slot, step 9a of §12.8; it is in every set and never cut, so waiting costs nothing).
- **It fires if either holds, checked after each completed full run:**
  - **T1 (timing):** the measured time per epoch of a completed run type exceeds **1.3 × κ̂_type × the table's top** for that type (phase 0 under-predicted a full run by more than 30 %);
  - **T2 (calendar):** spent hours + the remaining runs' hours (each at its measured rate where a run of that type has completed, else at κ̂_type × the table's central) exceed the **budget**: the operator's stated budget for the wave in days or GPU-hours, if he gives one; otherwise the chosen set's restated card-plan high figure.
- When it fires, the cut order below is applied one step at a time until T2 no longer holds, re-checked after each step. Every step taken is logged with the projection that triggered it. Like any plan, it is reported to the operator and open to his override; it asks him nothing (CCEH3 m2, CCEI3 ruling 2).

**Cut order (by run type, not by pick, through step 8; step 9 a pre-registered rule):**
1. **Non-decisive full runs to gate scale:** EH5-P's N-full, N-count-off and the L = 1 matched run; EH2's prior-only; EI3's static run; EI4's `events = frames` (its N-H and GRU-plus-hazard comparators stay); EI5's `inverse_grad = both` (diagnostic).
2. **Baseline extras:** the GRU's long run; WST's full run (TXL stays).
3. **EH5-P's extras-off run** to gate scale.
4. **Seeds no rule needs:** EI1's better-GDN seeds (to trigger); EH5-P's N-plain seeds.
5. **Rule A's grid from 175 to the labelled 55-cell form,** with the gate-scale floor-flip check (§11.2).
6. **Rule A's replication fraction halves once,** MDDs recomputed and stated.
7. **Paired long runs to half an epoch** (EI1-S with EB1; EH2 with `cause_per = bin`; EH5-P's; EI3's), **except EI4's and EI6's long runs, which stay at half an epoch at least** (§2.6: decisive for claims older than a minute).
8. **Lean forms, block by block,** in the order of step 9's ranking (the lowest-ranked block first): new-field blocks first among equals (N6 → N6 lean; N5 → N5 lean; N3 → N3 lean; N4 → N4 lean), then P3 → P3 lean; P5 → P5 lean; P4 → P4 lean; P1 → P1 lean (P2 lean is reached at step 1).
9. **If the set still exceeds the budget, one pick moves to the second wave, by this rule:** the pick with the **fewest first-wave picks among the three critics of the latest completed critique round at the pre-registration freeze**; ties to the pick with the larger central cost; further ties to the pick later in the run order. **EI1 is never moved** (every hosted pick runs on it). Labelled "engineering". *On round EI's critiques, for illustration only (EJ's critics will supersede them):* EH2 has three first-wave picks, EH4-C two (CCEI2, CCEI3), and EH5-P, EI3, EH3 and EI6 one each; among the ones, by central cost, EI6 (71.8) moves before EI5 (not picked: zero, so first of all if in the set), EH5-P (40.2), EI3 (40.4 full; 23.0 lean) and EH3 (14.1). A pick with zero first-wave picks (EI4, EI5 on EI's critiques) moves before any pick with one.

**Never cut:** phase 0 (with κ̂ timing); the bias run; every-level evaluation (one pass per run); the slice at both cells; the band's scoring and the carry re-passes; EH2's `cause_per = bin`; every `cause_birth` level, the four overlay points and the diagnostic cell; every cell of the joint (pull, floor) row; every `write_depth` code; **the seeds Rule A needs** (EH5-P's C, K, F; EI1's C and C/slot; EI3's main and diagonal; EI5's order 2 and 1; EI6's momentum off and on where booked); EH4-C's band-off gate run; the fidelity log; **the two new-field gates** (g3, g4); the gap-chunk gradient log.

### 12.8 Run order, in one list (engineering, fixed)

1. **Phase 0.** Nothing trains until every test of §9 passes for every entrant in the set and for the two gated new fields: `data.*`, `perf.card_timing` and `perf.fp64_latency` (κ̂_type), `mem.phase0` on reserved memory, `mem.buckets_captured`, `det.bitwise`, T26‴ and its sliced form, `s.long_gap` and `voltd.floor_unbiased` [P-EJ1], `zf.*`, `norm.level_free`, `centre.*`, `trk.*`, `rows.*` against v9, `pull.*`, `guard.*` R1–R10, `iter.partner_changes`, T-E9 and F's timing. **Output: the card plan restated in both columns; nothing cut.**
2. **GRU gate** (fixes β; two seeds for the borrowed SD of gate-scale choices).
3. **EH5-P's gate** if P4 is in the set.
4. **EI1's map gate**, then the **hosted smokes**: cause, vol, td-V, td-C slot and delta, vol × td, cause × td, **coupling and chain** [P-EJ1], **`key = inverse`** [P-EJ4] and **EI4's event channels** [P-EJ3] once written.
5. **After C/slot passes:** EH2's gate and EH4's C-pair gate; **after both pass:** EH3's gate if P5 is in the set.
6. **EI1's store gate after EI1-C passes,** timing the LU and the buckets.
7. **General baselines' gates; the new-field gates, whatever the set** (CCEI2 minor 3):
   - **EI3's hosted gate** (after step 4; prerequisites: the `coupling` slot [P-EJ1] and certainty per write group with reset at birth [P-EJ2], each with its named test passed);
   - **EI4's stand-alone gate** (after step 2; prerequisites: the interval-censored likelihood with `pp.discrete_exact`, the s/s̄ rank with TE9 on a drifting scale, and TE14′ [P-EJ3]);
   - **EI5's and EI6's gates only if they are in the set** (EI5 after its tempering, initialisation, trigger, normalised ϖ and slot bound [P-EJ4]; EI6 after its fixed-cost exponential and masked momentum [P-EJ5]);
   - **a gate whose prerequisites have not passed does not run;** it is reported "not run: repair pending", and its field takes no second-wave slot until it has run.
8. **Pre-registration freeze:** Rule A's 175 cells, f, stream counts and MDDs; κ̂_type; the budget for T2; the fidelity rule (one measure); the cut rule's critic counts; written to the run log before any full run.
9. **Full runs:** (a) **EI1's C/slot** (the first full run; the cut trigger is armed when it completes) → GRU → EI1 (C, S, GDN-κ, the better GDN, EB1, ν = ∞) → the bias run → EH2 (EH2, `cause_per = bin`, no births, prior-only) → EH4's pair → EH3 → EH5-P → **new-field blocks in the set: EI3 (shares EI1-C's equal-parameter runs) → EI6 (EI1-S is its nesting) → EI4 → EI5** → Mamba-2, GDN, TXL, WST. The K4 phase applies to streams born in each run's last 20 %. *Why this order:* decisive and nesting runs before extras, hosted fields after the runs they nest in, stand-alone fields after hosted ones (their baselines are the shared GRU and EI1 runs), so a budget that binds late cuts what §12.7 cuts first.
10. Seeds (Rule A's first), then long runs (two-level); Rule A's choices; the `hold_stat` fidelity decision.
11. **Evaluation** on `eval_disjoint` test after all selection on dev.
12. **Second wave, by the first wave's results** (engineering order; each slot priced in §12.3): the store tier if its gate margin held; **EI3, then EI4, if their gates passed** (CCEI2 §5); any first-wave-eligible pick not in the set (EH5-P; EH4-C pair; EH3); EI5 after its repairs and a gate with effective module count ≥ 2; EH5-V; EI6 after its repairs; EH4's V pair and EH4-A by trigger. **Substitution (fixed):** v8's (EH2 fails → EH5-P; EH4's pair fails → EH5-P; EH5-P fails → EH4's pair at full form), plus: a new-field block in the set whose gate fails is replaced by the next second-wave slot whose gate passed, in the order above; if two substitutions compete for one slot, the one earlier in this list wins.

---

## 13. Logs (decide nothing)

v8's logs are kept. Added in v9:
- **κ̂_type per run type;** measured hours per epoch against the table; `max_memory_reserved` and allocated per run type; recompiles; the B = 48 fallback where taken; sustained clock (consumer cards).
- **Validity:** share of frames with v = 0 per channel group and person; NaN counts before the channel builder (must be the only place NaN appears).
- **The gap-chunk gradient share** per slow head, per entrant, per 10 % checkpoint (§2.6).
- **Rate-response at every level** for EI3 and EI6 as for every entrant; EI6's h → later-gain coupling beside H1.
- EI3: Σ's minimum eigenvalue (fp64); calibration (mean z² per person × group) on masked-heavy frames; the direction quantity against surrogates.
- EI4: realised event rate per mark and seat; the overflow share of the event tracker; KS per type (discrete form); the coincident-event share per frame; the second backward's time.
- EI5: module usage and effective count per slot; ‖ΔZ‖ and the sampled local contraction; share of slots at their bound; the generator path's NLL share against D_θ; ⋄'s gradient norm.
- EI6: the exponential's squarings per step; chain eigenvalues; recovery share per `write_depth` code; range-guard hits in the pull-off cell; probes (labelled probes).
- `kappa_turn = vad_only` against the full κ_t (reported only).
- The joint (pull, floor) row's realised shares; `write_depth`'s shares; EI4's sub-row shares [P-EJ3].

---

## 14. Entry template v9, with the new fields' rows filled

### 14.1 What a file must state (v8's rows, kept), plus three rows

v8 §14.1's rows are kept (placement; constants; objective with **no term that rewards his expressions**; data with no turn labels read; u map; `innovation_bound`; G1 route; G2; `keep_singular`; hold; G5; floor; prior pull; `keep_vs_drain` and `mourn.drains`; erasing or overlaying; K4 with which of his streams may reach which quantity; ϑ_N; `own.time`; every route to the forecast handle; `omission.stings`; TD targets; arm choices; switches with a new place; nesting baseline; budget; memory; band and carry; tests; logs). Added:
- **Input validity:** where `build_channels`' x and v enter; `data.nan_free` passed.
- **Across gaps:** what crosses a gap, what training can teach about it, and its label (§2.6).
- **Both hardware columns:** the per-epoch time at B in data-centre class and the expected κ for its run type, with the parts of its step that are bandwidth-bound named.

### 14.2 The new fields' rows, as written, with the pending changes

| Row | **EI3** coupling | **EI4** events | **EI5** model of the other | **EI6** chain |
|---|---|---|---|---|
| Placement | hosted, `second = coupling`, `key = regressor`; ring field x at birth; store, td, cause, vol refused [slot P-EJ1] | stand-alone `ctfamily/`, reusing the code base's `layout`, `lived`, `levels`, `OperatorRows`; [P-EJ3] also hosted as EH1 channels | stand-alone `family = inverse`; [P-EJ4] also `key = inverse` in EH1 | hosted, `second = chain`; chain × td reserved [P-EJ5] |
| Objective beyond the harness's | none (one likelihood); `aux_coupling` reported only | + λ_PP·L_PP, the point-process likelihood of learned marks ([P-EJ3] interval-censored per frame); wording "one core; two-term objective" (CCEI3 EI4-m4) | the pairing term on her frames; one likelihood | none; probes on detached h (logs) |
| No term rewards his expressions | yes | yes (his targets only as prediction) | yes | yes |
| Input validity | ū presence-masked as written; **[P-EJ2] validity-weighted filters** | **the convolution's input must come from `build_channels`** (as written "presence-masked" only) | zero-fill with mask (as written) | EH1's m |
| Across gaps | pull exact in Δt; filters restart | flow exact; slow rates labelled | A^{Δt}; log Δt read next step | consolidation on the clock; deep levels labelled; [P-EJ5] masked momentum |
| u map | §3.3; hold, sub-rows, `cause_birth`, store: 0 | §3.3; sub-rows 1–2 [P-EJ3]; `cause_birth`, store, `gap_replay`: 0 | §3.3; hold, exempt, sub-rows, `keep_vs_floor`, `cause_birth`, store: 0 | EH1's map; `write_depth` in the `cause_birth` one-hot |
| G1 | met (TE5) | **fails as written through the marks** → [P-EJ3] TE14′ | met (TI4) | met (TE9) |
| H1 log | "off" only as written → every level [owed CCEI3 EI3-m2] | at every level | at every level | "off" only as written → every level [P-EJ5] |
| Keep / hold | own \|z̄\|; hold and exempt not implemented | own z_s²; hold implemented | own residual; hold, exempt not implemented | own \|z_raw\|; hold implemented |
| G5 | §5.5 (regressor leverage printed) | §5.5 | §5.5 ([P-EJ4] the slot bound) | §5.5 (the yield) |
| Floor | pull rate on Γ, Σ; reaches only | r̄ ≥ r_min; both | A and r; not implemented | uniform leak; both |
| Pull off | a ≡ 1, drawable | r̄ ≡ 0, drawable | β only; z not implemented | π_pull = 0, drawable, range guard |
| Erase / overlay | erase only (labelled) | erase only | erase only (q filing not overlay) | `write_depth`, a labelled sub-row |
| K4 | §6.5; which streams write the coupling | §6.5; which form marks | §6.5; which reach the inverse write, index, heads; W5/W6 by Principle 3 | §6.5 |
| `mourn.drains` / `partner_maps` | **decided by code as written** (reset at `new_partner`) → [P-EJ2] reset at birth | mixed under one state; his alone per partner | (z^•, z^⋄); `drain_expectation` | his rows; h mixed; `drain_depth` |
| `own.time` | §6.7 | §6.7 | §6.7 | §6.7 |
| `omission.stings` | no place | first place (evidence, beliefs); written state [P-EJ3]; exposure stance | no place (a masked channel writes nothing) | no place |
| Routes to the handle | R7 (a, b; c [P-EJ2]) | R8 | R9.1–R9.5 | R4 extended, R10.1, R10.2 |
| Switches with a new place | `detach` candidate placement | `omission.stings`; `own.time` | ϑ_N (placement), guests' templates (placement), L27 (near) | `ache.ages` (placement), the floor, the pull, erase/overlay |
| Nesting baseline | EH1-C/slot at equal parameters; 0.70 M arm | GRU + hazard; N-H; `events = frames` | K = 1; order 1; `untied`; EH1-S, EH1-C | EH1-S (m = 2); matched S; Foster-positive |
| Arms under Rule A | `cov`, `lag_basis`, `cov_per` | `jump`, `rho_state`, bank | α_s, `inverse`, `order`, K, `read_mix` | m, readout, coupling, momentum, `mom_bias` |
| Budget (data-centre; home at 1.6) | 23–42 (32) as written; N3 40.4 → 65 | 10.5–20.9 (16) as written; N4 24.2 → 39 | 23–43 (33) as written; N5 44.3 → 71 | 33–66 (47) as written; N6 71.8 → 115 |
| Memory | 10–13 GB | 5–8 GB | 4–7 GB | 12–14 GB two-level |
| Tests | `coupling.*` | `ct.*` | `inv.*` | `chain.*` |

### 14.3 Pricing a further entrant (kept formula, both columns)
Hosted with its nesting baseline booked elsewhere: ≈ e·(0.06g + 1.07 + 2 + 0.63) + 0.5–1.5 + Rule A's passes at 175 cells; stand-alone: ≈ e·(0.06g + 2·1.07 + 4 + 1.25) + 0.5–1.5 + the same; **home card: × κ̂ for its run type** (× 1.6 until phase 0). The files' own figures govern where stated.

---

## 15. Every objection the EI critics made against EI2, with its repair in v9

| Critic | Objection to EI2 (v8) | Repair in v9 | Where |
|---|---|---|---|
| **CCEI2 S1** (K1) | every budget is in A100-class hours, priced for "one 24-GB GPU"; ×1.3–2.0 on the home card; the cut trigger fires by construction; "days at the centre" wrong | every block and set in both columns, κ = 1.6 (1.3–2.0) stated and argued from published bandwidths; κ̂_type measured per run type in phase 0 (`perf.card_timing`, `perf.fp64_latency`), the plan restated before the freeze; trigger re-based on κ̂ and armed only after the first full run; days on the home card per set | §12.1–§12.4, §12.7 |
| **CCEI2 S2** | Rule A's 55 cells pool keep-set cells over the (pull, floor) cell, against its own rule; full grid 175; EI6 adds `write_depth`; seed counts per choice | the full 175-cell grid, f halved on keep-set cells (and again on EI6's `write_depth`-split cells); the 55-cell form only as a labelled cut rung with the gate-scale floor-flip check; the seeds-per-choice table, with EI6's third momentum seed booked in N6 (or momentum at gate scale, labelled) | §11.2, §12.3, §12.7 step 5 |
| **CCEI2 S3** | [P-EI1] and [P-EI3…6] cells written before those files; cells differ | re-tabulated cell by cell from the files (rows below) | §1, §3, §5, §6, §14 |
| ↳ S3 §2.4 two-level threshold | EI1: every L = 1,200 run two-level | EI1's rule, on reserved memory | §2.4 |
| ↳ S3 store threshold | EI1: 20 GB → 100/25; B = 48 in K4 | EI1's, reserved; B = 48 above 21.5 GiB | §2.4, §3.4 |
| ↳ S3 peaks | EI1's segmented figures | EI1's figures; sliced guard; reserved note | §2.4, §12.2 |
| ↳ S3 `zf` signature and scales | EI1's six arguments; {running, tracker, model} | EI1's | §3.4, §7 |
| ↳ S3 sub-row encoding | {½, 1} against {0, 1} | {½, 1}; 0 = not implemented | §3.3, §3.4 |
| ↳ S3 `hold_stat`: two measures, two rules | one each | EI1's ratio; v8's decision rule (both stay drawn unless resolved at every level code) | §3.4, §5.7 |
| ↳ S3 EH3 read variance and X5 | delivered by EI1 | marked delivered; identity 18's label [P-EJ1] | §8 |
| ↳ S3 fp16 birth logits | delivered | marked delivered | §2.4 |
| ↳ S3 vol × td ownership | EI1 owns it | the code base owns it | §1.1, §3.4 |
| ↳ S3 hold for td-C/delta | row missing | added | §1.3 |
| ↳ S3 EI3, EI4, EI5, EI6 rows | fill from files | filled (placement, nesting, budget, memory, u, pull, doors) | §1.1, §5.9, §6.9, §14.2 |
| ↳ S3 §14.2 doors (K6) | one row per file-named door | R7, R8, R9.1–R9.5, R10.1–R10.2, R4 extended, each with a test | §6.9 |
| ↳ S3 floor/pull | EI3 a ≡ 1; EI4 r̄ ≡ 0; EI5 β only; EI6 π_pull = 0 | filled; EI3, EI4, EI6 draw the five-cell row; EI5 on β | §5.9 |
| ↳ S3 pricing formula | the files' own figures govern | yes; formula a fallback, both columns | §12.3, §14.3 |
| CCEI2 minor 1 (K5) | `write_depth`, `drain_depth`, exposure need places without new slots | `write_depth` in the `cause_birth` one-hot for the chain; `drain_depth` live only; exposure split into a calibration part (absence definition) and a stance coordinate beside `omission.stings` in EI4's sub-row 2; u stays at 40 | §3.3, §6.7 |
| CCEI2 minor 2 (K3) | input validity belongs in the recipe frame | `build_channels`, `data.nan_free`, `data.validity_mask`; a phase-0 failure for any entrant | §2.5 |
| CCEI2 minor 3 | no place for new-field gates before the freeze | EI3's hosted and EI4's stand-alone gates in step 7 whatever the set, each after its prerequisites pass; never cut | §12.8, §12.7 |
| CCEI2 minor 4 | the reserve is in A100-class hours | stated in both columns, restated from κ̂ | §12.6 |
| CCEI2 K2 | read reserved memory; card headroom | reserved-memory thresholds; B = 48 fallback; `expandable_segments`; buckets captured; no display planned on the card | §2.4 |
| CCEI2 K4 | persistence beyond a chunk learned only from gaps in the same chunk | per-entrant table; gap-chunk gradient log; L = 1,200 decisive; labels | §2.6, §13 |
| CCEI2 K6 | doors in the new fields exceed v8's placeholders | named per file with tests | §6.9 |
| **CCEI1 EI2-m1** | Rule A's grid pools the floor inside keep-set cells | 175 cells (or the labelled exception, only as a cut rung) | §11.2 |
| **CCEI1 EI2-m2** | pending rows to carry: EI1-S1, S2; EI3-S1; EI4-S1 | `voltd.floor_unbiased`, `s.long_gap` [P-EJ1]; certainty per write group [P-EJ2]; `pp.discrete_exact` [P-EJ3], each in the registry and the gate prerequisites | §1.1, §7, §9.1, §12.8 |
| **CCEI3 minor 1** | the z_f normaliser excludes held and kept frames, so its scale depends on the keep code | EI1's level-free form; every normaliser checked by `norm.level_free` | §4 |
| **CCEI3 minor 2** | the slice at cell 2 only leans toward pull on | cells 1 and 2 side by side; neither a reference | §10 |
| **CCEI3 minor 3** | "never pooled" contradicted by the 55-cell grid | the 175 grid; the 55 form labelled where used | §11.2 |
| **CCEI3 minor 4** | κ_t's contents never stated | stated (14 numbers) with the label; `kappa_turn = vad_only` reported | §3.5 |
| CCEI3 ruling 2 | the final set is genuinely the operator's; the cut order engineering | kept: priced, none chosen; cut order fixed to the last step | §12 |
| CCEI3 ruling 3, 4 | joint row neutral; pull off trainable in EI3, EI4, EI6 | kept; per-entrant map | §5.9 |
| CCEI3 ruling 10 | `write_depth`, `drain_depth` sub-rows, not new questions | labelled sub-rows in §6.4, §6.8, §6.11 | §6 |
| CCEI3 EI4-m5 | record the three `detach` placements as candidates | recorded, none chosen | §6.11 |

### 15.1 Repairs the EI critics addressed to other files that the harness binds or tests

| Critic item | Addressed to | v9 |
|---|---|---|
| CCEI1 EI1-S1; S2 | EI1 | tests and labels; gate prerequisites; results labelled until landed [P-EJ1] (§7, §9.1) |
| CCEI1 EI1-m1–m3 | EI1 | `cert.loo_guard_sliced`; identity 18's label; `ring.records_detached` [P-EJ1] |
| CCEI2 EI1 minors 1–6 | EI1 | sliced guard, reserved rule, determinism, slots, buckets, one encoding (§2.4, §3.4) |
| CCEI3 EI1 serious; m2–m4 | EI1 | no-place list restored as source of truth here (§6.11); G labels per CCEF3 [P-EJ1]; `hold_stat` deferred to §5.7; diagnostic cell (§3.4) |
| CCEI1 EI3-S1; CCEI2 EI3 m1–m4; CCEI3 EI3-S1, m2–m4 | EI3 | write-group certainty, reset at birth, validity filters, autocast boundary [P-EJ2]; H1 at every level [owed, run by the harness]; `aux_coupling` outside Rule A; keep label (§6.2, §6.8, §11.2) |
| CCEI2 EI4 S1, S2, m1–m5; CCEI3 EI4 S1, S2, m3–m5 | EI4 | gate prerequisites; re-priced second backward; smooth ε̄ [owed: CCEI2 EI4-m3]; exposure split; realised-only response log; wording (§6.7, §6.9, §12.3, §12.8, §14.2) |
| CCEI2 EI5 S1, S2, m1–m4; CCEI1 EI5-S1; CCEI3 EI5-S1, m2–m4 | EI5 | alive conditions in the gate; `ctx_other = inverse` outside Rule A; W5/W6 label; the separable-effect note labelled unverified (§6.5, §6.9, §11) |
| CCEI2 EI6 S1, m1–m5; CCEI1 EI6-S1; CCEI3 EI6 m1–m5 | EI6 | fixed-cost exponential in the gate; third momentum seed; `write_depth` in u; segment sizes; probes in the registry; H1 at every level; the yield in G5; data line to 65 channels [P-EJ5] (§3.3, §5.5, §11.2, §12.3) |

---

## 16. What this file decides, and what it does not

**Decided here (harness engineering for the build, not switches):**
- the channel builder and its tests; the reserved-memory rules, the B = 48 fallback and the allocator setting; determinism of bit-for-bit tests; the gap-chunk log and the long run's role;
- the u layout v9 (40 slots; {½, 1} sub-row codes; `write_depth` in the chain's `cause_birth` slots; EI4's sub-rows if implemented); the EI1–v8 reconciliation; the level-free normaliser; κ_t's statement and its reported arm;
- the routes to the forecast handle and their tests;
- Rule A's 175-cell grid, its fractions, its seeds-per-choice table, its tie-breaks, and the 55-cell form as a cut rung;
- the hardware factor's assumption (κ = 1.6, 1.3–2.0) and how phase 0 measures it; the blocks, the priced sets in both columns, the reserve, **the re-based cut trigger and the cut order to its last step**, the run order with the new-field gates, and the substitutions.

**Not decided:**
- **the final training set** (any set of §12.4, full or lean, with or without the store tier, EH3's arm, or any new field) — the operator's (S0, Q16);
- the singular evening: keep or dilute, every level, every keep coordinate, hold and sub-row that is an operator coordinate; the keep criterion;
- the permanence floor's level and `keep_vs_floor`; `keep_vs_drain`; **the prior pull on means**;
- erasing or overlaying, `cause_birth`'s level and overlay value, `write_depth`, the archive criterion;
- K4: whether it binds, which reading, which form of (iii), the scope, the pretraining scope, the word clause, K4b;
- ϑ_N; `own.time`; `mourn.drains` (d, object, scopes, `drain_depth`, `drain_expectation`, `drain_changeability`, `drain_precision`); `partner_maps`;
- `omission.stings` and its stance rows, including EI4's exposure stance and non-arrival mark;
- `seek.forecast`, L25, L27; `send_snippets`, K9, Q36; the habit exponents; guests' templates; `disclose.valued`; `ache.ages`; `hostile.binds`, `bond.any`, `detach` (three candidate placements, none chosen), `letgo.operator`, `protest.valued`, `attn.feeds`, and every other row of §6.11.

**Pending:** every [P-EJ1]…[P-EJ5] cell waits on that file as written and its critics; until then the as-written cell governs, and where the as-written cell decides a switch by code (EI3's partner reset) or fails a principle test (EI4's G1 through the marks), no result is reported against that switch or level. **Open, not a switch:** whether the iterator's chained lives change partner (`iter.partner_changes`), which decides whether `partner_maps` can be drawn in training; the card itself (its class sets κ, and outside the 4090/3090 class the plan is restated from phase 0); whether EJ3 splits EI4's exposure into the calibration part and the stance coordinate as v9 asks.

No experiments, training or simulations were run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
