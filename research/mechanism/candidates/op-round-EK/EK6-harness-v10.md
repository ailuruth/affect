# EK6: harness v10 and a decision-ready table. Runs re-priced, Rule A's list completed with the non-arrival dimension, a pre-registered K4 flip check, one owner per hosted line, every new route a registry row, one fidelity rule for Principle-3 arms, κ̂ timed on the real data path, and the three critics' first sets priced side by side

Designer EK6, round EK, 2026-12-21. Slot: row EK6 of op-round-EK/00-brief.md, **harness v10 and a decision-ready table, a specification.** It is not an operation, so the three-equation rule does not apply. Every other rule applies: nothing named in a mechanism, nothing about behaviour derived by hand, **no operator switch decided**, **no fixed text for Claude**, no experiments, **no final training set chosen** (it is the operator's: brief.md S0, Q16; CCEI3 ruling 2, kept by CCEJ3), and **no ranking of the sets offered as a recommendation**.

**Read, in this order:** op-round-EK/00-brief.md; problem-core-operation.md (the 2026-12-21 decision last: the best 2–3 candidates trained on a home desktop with one 24-GB GPU); brief.md (repository root); report.md: the summary, the open list with every context note through round EJ, Report 135; critic-CCEJ1, CCEJ2 and CCEJ3 in full; EJ6 (harness v9) in full; EJ1–EJ5 as written (where-lists, flags, rows, u maps, tests, memory, gates, budgets, Rule A arms, routes, switch rows). For shapes only, as v9 read them: training/data/README.md and training/data/loader.py.

**No data was opened. Nothing was trained, simulated or run.** One private arithmetic script in the scratchpad summed the blocks and sets of §1 and §11; it is not evidence. Every GPU-hour figure is arithmetic on the files' and critics' stated per-epoch times; none is a measurement. Bandwidth figures and their sources are v9's (§12.1 there), unchanged; the "from memory" labels on two of them stand.

**How this file tabulates.**
- **Every EJ1–EJ5 cell is taken from those files as written.** Where v9 assumed something and an EJ file says otherwise, the file wins, cell by cell (§2, §15).
- **EK1–EK5 are being written in parallel.** Each change their brief rows name is marked **[P-EK1]…[P-EK5]**. A pending cell does not govern until its file is written and its critics confirm it; until then the EJ cell as written governs. Where a v10 harness rule binds whatever a file says, the cell says so.
- A repair an EJ critic asked of a file that no EK brief row names, and that this harness does not implement itself, is marked **[owed]** with the critic item.
- **The row-compliance tests (§9) decide what is implemented,** whatever a file says: a failing row is reported "not implemented" for that entrant, never as a reading.

---

## 0. What harness v10 changes from v9, in one list

1. **A decision-ready table (§1):** the three EJ critics' proposed first sets (CCEJ1, CCEJ2, CCEJ3), each priced twice: as its critic summed it, and on v10's blocks; both hardware columns; days on the home card at κ = 1.3 / 1.6 / 2.0; the full span; what each set trains, gates and leaves to the second wave; which operator rows each set can score. **None is ranked or chosen.**
2. **Runs re-priced per CCEJ2** (§11.3): coupling 40.4 → 56 (lean 23), events 24.2 → 45 (standalone 20.5 + hosted 24.5), model of the other 44.3 → 70 (42 + join 28), chain 71.8 → 82 (lean 35), all data-centre central. Code base P1 from EJ1 as written (55.2) plus the gap-blind arm.
3. **Rule A's list completed** (§10.1): EJ2's `pull_form`, `key` and [P-EK2] `writers`; EJ4's `psi_q`, `key`, `key_inv` and the order chain 1 → 1+ → 2+ [P-EK4]; EJ5's `gap_rates` (with `leak_only` reported, never adopted [P-EK5]); EJ3's `writer_times`. The **`nonarrival` dimension (× 3)** replaces v9's exposure (× 2) on every events entrant, f halved. The base grid stays 175; each entrant's total is stated (§10.2).
4. **A pre-registered K4 flip check** (§10.4), at no training cost: every arm Rule A chooses is re-scored under every recorded K4 reading, D172 included as one reading among six, never as a reference. A significant reversal under any reading makes the choice "reading-dependent: both kept". **It chooses no K4 reading.**
5. **One owner per hosted line** (§2.2): coupling's lines are EJ2's (ten groups main, per person lean); the chain's lines and momentum line are EJ5's; event channels EJ3's; the shared reading R EJ4's form; `expm_fixed` the code base's, in EJ5's increment form. Five-group `group5` test-only.
6. **Registry rows for the routes this round opened** (§7): R7-i (EJ2), R8′ and R8-h (EJ3), D6–D9 (EJ4, as R9.6–R9.9), R-χ5 (EJ5, as R10.3), each with its test and the one label; pending routes of the EK joins named.
7. **One fidelity rule for every Principle-3 arm** (§8): EJ2's `regressor`, EJ4's `ctx_other`, the join's χ. The strong form is the arm that realises the decided Principle; the weak form is reported beside it with its price; **loss never adopts or demotes either** (CCEJ3 ruling 6).
8. **The normaliser and centre rule reworded** (§4): no normaliser's scale depends on the keep code, hold or any level; a centre of a level-capped statistic is computed on that level's own capped input, never across levels (CCEJ3 ruling 11).
9. **κ̂ timed on the real data iterator in phase 0** (§11.1), with the session cache warm, the GPU-busy share reported, and both fp64 paths live (CCEJ2 K7); T1 of the cut trigger compares like with like (§12.1).
10. **`iter.partner_changes` folded into the `partner_maps` row** (§6.3): drawn ½ / ½ where implemented, with one u slot, if chained lives change partner, otherwise "identical on Seamless as the harness builds lives; no training contrast; live only".
11. **Memory and precision rows corrected** (§3.1–§3.2): coupling's ten-group main arm needs the packed-Σ custom backward and runs at B = 48 on the home card; the display guard lowers the B = 48 threshold to 21.0 GiB when a display process is found; the precision rule names both fp64 paths (EJ2's Σ at ≈ 4.7 M fp64 MACs per frame main, ≈ 1 M lean; `expm_fixed`'s gap path) and the slow-decay fallback [P-EK1].
12. **Encodings reconciled to the code base** (§3.3): the `zf` signature (four positional arguments, three keywords); the chain's `write_depth` overlay value 1; the non-arrival row in v9's two nested sub-rows (mark {½, 1}; clock {½, 1} only under "on"); u stays at 40 slots unless `partner_maps` is drawn (§6.3).
13. **The gap data fact binds every entrant** (§3.4): gap lengths are synthetic, so every Δt-shaped carry quantity is labelled "shape set by construction; only the carry is scored", and a **gap-blind arm** (`gap_carry = blind`) is booked in P1 and at gate scale in every new field (CCEJ2 K1).
14. **The switch table** (§6) re-tabulated: `omission.stings` worded as CCEJ3 asks (no row; written by construction through feature innovations; not separable), `nonarrival` scoped to his mark [P-EK3], hold as protection (not overlay), `write_depth` labelled per `readout`, the box's bite beside the singular evening, `gap_rates` a labelled arm beside `own.time`'s second ground.
15. **The cut order and run order fixed to the last step for the new blocks** (§12, §13), with the κ̂_coupling swap of CCEJ2 placed as a cut step (never before the first full run), and the strong and weak arms of a Principle-3 pair cut together.
16. **An objection table** (§15) answering every objection the EJ critics made against EJ6, and a second table for repairs to other files that the harness binds or tests.

Nothing here changes an entrant's equations.

---

## 1. The decision-ready table: the three critics' first sets, priced side by side (none chosen)

**What this table is.** Each EJ critic proposed a first set for the home desktop (CCEJ1 §"For the home desktop", CCEJ2 §5, CCEJ3 §6). Each is priced twice: as the critic summed it, and on v10's blocks (§11.3), which carry CCEJ2's re-pricing, EJ1's P1 v5, the gap-blind arm, the events field's two gates and the K4 flip check. **The order of the rows is the critics' numbering, not a ranking.** Which set is trained is the operator's decision.

**Columns.** *Data-centre* = A100-80G-class GPU-hours (the files' convention). *Home* = one 24-GB RTX 3090/4090-class card: data-centre × κ, with κ = 1.3 / 1.6 / 2.0 on the central figure (v9 §12.1's argument; phase 0 replaces κ by κ̂ per run type). *Span* = data-centre low × 1.3 to data-centre high × 2.0. *Days* = home hours ÷ 24 at continuous running on one card; any other use of the card divides further (not assumed).

### 1.1 The sets

| | **CCEJ1's set** | **CCEJ2's set** | **CCEJ3's set** |
|---|---|---|---|
| **What the critic named** | EJ1's map family on v5 with EH2 inside; EJ2 lean, hosted; EJ3's stand-alone gate (and J2's hosted gate if priced there) | EJ6's A+ (map family, EH2, EH4-C pair, EH3 arm); EJ2 lean, hosted (`cov_per = person`); EJ3 hosted J2 (`events = channels`, `mark_grad_every = 4`) | EJ1 (C and S) with EH2 inside; EJ4's `key = inverse` hosted, both rows (χ = 1; χ = 0 with `ctx_other = inverse`); EJ5's chain lean; gates for EJ2 lean and EJ3 hosted |
| **v10 blocks** | H + E₃′ + P1 + P2 + N3-lean + g4 + flip | H + E₃′ + P1 + P2 + P3 + P5 + N3-lean + N4h + g4s + flip ×2 | H + E₃′ + P1 + P2 + N5k + N6-lean + g3 + g4 + flip ×2 |
| **The critic's own figure (data-centre central; home at 1.6; days)** | 151.4 (107.3–195.5); 242; 8.2 / 10.1 / 12.6 days | ≈ 218 (217.5); ≈ 350 (283–436); ≈ 14.6 days | ≈ 170; ≈ 270–280; ≈ 11–12 days |
| **v10, data-centre (low–high, central)** | **116.2–212.0 (163.7)** | **158.0–287.4 (222.1)** | **144.1–270.3 (207.8)**; with EJ5's lean at its own 27: 140.1–258.3 (199.8) |
| Data-centre days (central) | 6.8 | 9.3 | 8.7 (8.3) |
| **Home central at κ = 1.3 / 1.6 / 2.0 (GPU-h)** | **213 / 262 / 327** | **289 / 355 / 444** | **270 / 332 / 416** (260 / 320 / 400) |
| Home span (low × 1.3 – high × 2.0) | 151–424 | 205–575 | 187–541 (182–517) |
| **Days on the home card at κ = 1.3 / 1.6 / 2.0** | **8.9 / 10.9 / 13.6** | **12.0 / 14.8 / 18.5** | **11.3 / 13.9 / 17.3** (10.8 / 13.3 / 16.6) |
| Days on the home card, full span | 6.3–17.7 | 8.5–24.0 | 7.8–22.5 (7.6–21.5) |
| With type-specific κ (coupling lean 1.6; chain 1.75, EJ5 §7) | unchanged | unchanged | +5 GPU-h, +0.2 day |
| **Trained to full runs in the first wave** | S, C, C/slot, store gated; EH2; coupling lean (person ×3, inverse ×1, static ×1) | as CCEJ1's, plus EH4-C pair, EH3, events hosted (C with channels ×3) | S, C, C/slot, store gated; EH2; `key = inverse` (χ = 1 ×3; χ = 0 + `ctx_other = inverse` ×1; EH1-C at equal parameters); chain lean (main, Foster-positive, matched S, long run) |
| **Gated only (every set runs these gates, §13)** | events stand-alone and hosted (g4) | events stand-alone (g4s) | coupling (g3); events stand-alone and hosted (g4) |
| Principle 3's strong form in the first wave | coupling `regressor = inverse`, 1 seed | coupling `regressor = inverse`, 1 seed | `key = inverse` at χ = 0 with `ctx_other = inverse`, 1 seed |
| Operator rows drawn and scored beyond the shared ones (singular evening, keep, floor and pull, K4, `cause_birth`) | `partner_maps` in the coupling, only if `iter.partner_changes` > 0 | `nonarrival` (hosted levels, × 3); `partner_maps` as CCEJ1 | `write_depth` (× 3, per `readout` [P-EK5]) |
| Not trained in the first wave (second-wave slots, §13 step 12) | EH4-C pair, EH3, events, model of the other, chain | model of the other, chain | EH4-C pair, EH3, coupling, events |
| **Difference v10 − critic, data-centre central, and why** | **+12.3:** H +0.8 (new tests, κ̂ on the real iterator); E +1.5 (K4 flip check, blind-arm passes); P1 +4.9 (EJ1's v5 additions +1.4, gap-blind arm +3.5); g4 +4.85 (EJ3's stand-alone gate re-priced +0.9; hosted gate +3.95); flip on N3 +0.2 | **+4.6:** H +0.8; E +1.5; P1 +4.9; **−3.9 (the critic's sum counted g3 inside A+ and again inside EJ2 lean)**; g4s re-priced +0.9; flip +0.4 | **+29.8 to +37.8 against ≈ 170:** the critic's swap took EH4-C's full pair (22.9) out of a base that held its lean form (7.7), so on the critic's own blocks the set as named is ≈ 188.5; v10 then adds H +0.8, E +1.5, P1 +3.7, g4 +4.85, flip +0.4 (→ 199.8 at EJ5's 27), and CCEJ2's lean chain price 35 adds 8.0 more (→ 207.8) |

**Reading the table (facts, no ranking).**
- At κ = 1.6 the three sets cost about **10.9, 14.8 and 13.9 days** on the home card (13.3 for CCEJ3's with EJ5's own lean figure). The spans overlap widely, because per-epoch figures are estimates and κ is not yet measured; phase 0 narrows both at once (§11.1).
- CCEJ2's set differs from the others mainly by the TD pair and EH3 (P3 + P5 = 37.7 data-centre central) and by putting a second new field (events) into the first wave; CCEJ3's by putting Principle 3's strong form at EH1's price (N5k) and the chain (N6-lean) in place of the coupling.
- Each set's figure includes the new-field gates v10 runs whatever the set (§13 step 7), so a field not in a set still has a measured gate before the second wave.

### 1.2 Adders and substitutes (each priced alone; data-centre central; home at 1.6; days at 1.6)

| Change to any set | Data-centre (low–high, central) | Home central at 1.6 | Days at 1.6 |
|---|---|---|---|
| + the store tier, if its gate fires (S) | +22.5–41.0 (31.8) | +51 | +2.1 |
| + EH3 arm (P5 with its evaluation) | +10.3–19.3 (14.8) | +24 | +1.0 |
| + EH4-C pair (P3) / lean | +16.2–29.6 (22.9) / +5.5–9.9 (7.7) | +37 / +12 | +1.5 / +0.5 |
| + EH5-P (P4) / lean (with E_B in place of E₃: +8.6 central) | +26.0–54.4 (40.2) / +16.5–34.9 (25.7) | +64 / +41 | +2.7 / +1.7 |
| Coupling: lean (N3-lean) in place of its gate / full (N3) in place of its gate | +14.2–25.0 (19.1) / +37.2–66.0 (52.1) | +31 / +83 (more where the main arm's runs meet κ 1.5–2.5 and B = 48; restated from κ̂) | +1.3 / +3.5 |
| Events: hosted (N4h) / stand-alone (N4s) / both (N4), each replacing its gate | +15.2–26.2 (20.55) / +11.4–22.9 (17.1) / +26.6–49.1 (37.65) | +33 / +27 / +60 | +1.4 / +1.1 / +2.5 |
| Model of the other: join (N5k) / join lean / stand-alone (N5s) / both (N5) | +20.0–35.0 (28.0) / +12.0–21.0 (17.0) / +29.0–56.0 (42.0) / +49.0–91.0 (70.0) | +45 / +27 / +67 / +112 | +1.9 / +1.1 / +2.8 / +4.7 |
| Chain: lean (N6-lean; EJ5's own figure 18–36 (27)) / full (N6) | +22.0–48.0 (35.0) / +51.6–110.0 (82.0) | +56 (κ_chain 1.75: +61) / +131 (+144) | +2.3 / +5.5 |
| Pending EK changes and new-field gap-blind gate arms, not in any figure above (§11.4) | CCEJ1's +1.9–7.1; CCEJ2's +2.2–7.7; CCEJ3's +2.5–7.0 | +3–12 | ≤ 0.5 |

### 1.3 v9's sets re-based on v10's blocks (for continuity; none chosen)

| Set | Blocks | Data-centre (low–high, central) | Home central 1.3 / 1.6 / 2.0 | Days 1.3 / 1.6 / 2.0 |
|---|---|---|---|---|
| A | H + E₃′ + P1 + P2 + P3 + g3 + g4 | 118.1–216.3 (167.2) | 217 / 268 / 334 | 9.1 / 11.2 / 13.9 |
| A+ | A + P5 | 128.4–235.6 (182.1) | 237 / 291 / 364 | 9.9 / 12.1 / 15.2 |
| B | H + E_B′ + P1 + P2 + P4 + g3 + g4 | 133.4–252.8 (193.2) | 251 / 309 / 386 | 10.5 / 12.9 / 16.1 |
| C | H + E₄′ + P1 + P2 + P4 + P3-lean + g3 + g4 | 139.5–263.7 (201.7) | 262 / 323 / 403 | 10.9 / 13.4 / 16.8 |
| D | H + E₄′ + P1 + P2 + P3 + P4 + g3 + g4 | 150.2–283.4 (216.8) | 282 / 347 / 434 | 11.7 / 14.5 / 18.1 |

Against v9 (A 155.2, A+ 170.0, B 181.1, C 189.6, D 204.8) each set rises by 12.0–12.1: H +0.8, E +1.5, P1 +4.9, the events gates +4.85.

### 1.4 What the table does not settle
- **The card.** Outside the 3090/4090 class (an A5000 at ≈ 1.5–2.7; an RTX 4500 Ada at ≈ 2.1–4.7; an L4 higher, v9 §12.1) every home figure is restated from phase 0 before the freeze.
- **The duty cycle** of the card if it also serves other work.
- **The budget for T2** (§12.1): the operator's own figure if he gives one, otherwise the chosen set's restated high.
- **Pending EK changes** (§11.4), priced as deltas and added at the freeze once the EK files and their critics confirm them.

---

## 2. Entrants as written, with what is pending

### 2.1 The list

| Entrant | Code | As written (EJ file) | Pending (EK brief rows) | Nesting baseline (decisive) |
|---|---|---|---|---|
| **v5 map, S** | `second = size` | EJ1: stable two-rate step (identity 22, χ via φ₁); `s.long_gap` | **[P-EK1]** double-`where` χ and autograd at the tie (CCEJ1 EJ1-m1); `num.slow_decay_semigroup` with an fp64 or compensated fallback (m2) | better GDN; two-rate; EB1 |
| **v5 map, C; C/slot; store** | `second = cert` | EJ1: leave-one-out guard from prefix and suffix sums in 8 slices (≈ 0.23 GB each); reserved-memory rule; A0 16.0–18.3 GiB allocated, 16.8–21.1 reserved | **[P-EK1]** peaks in both columns; gap-blind arm hosted | GDN-κ; ν = ∞; C/slot against C by Rule A |
| **vol × td** | `second = vol`, `target = td` | EJ1: X from the clocked π; floor on the predictive variance at the row group's baseline d̄²_g | **[P-EK1]** per-row floor d̄²_r (CCEJ1 EJ1-S1), `voltd.floor_heterogeneous`. **Until it lands, changeability results on td rows are labelled "floor-biased on quiet rows (CCEJ1 EJ1-S1); not a reading of changeability".** | EH4-V; VOL-off on td |
| EH2, EH3, EH4-C, EH4-V, EH5-V, EH5-P | as v9 | as v9 §1.1 (EH3 delivered in EI1; identity 18 labelled) | — | as v9 |
| **Coupling (EJ2), hosted** | `second = coupling`, `key ∈ {regressor, simplex}` | EJ2: Σ per write group, **ten groups** (person × face, head, f0, other voice, words, AND rule inside a class), per person the lean arm with a calibration eligibility condition; reset only at a life's birth; `partner_maps` stash; validity-weighted filter F_α; `regressor = inverse` arm; J1 lattice; `pull_form` {sf, rw}. EJ1 v5 hosts five groups and calls per person "the lean main arm" | **[P-EK1]** host EJ2's lines as written with ten groups, packed-Σ custom backward (`coupling.saved_bytes`); **[P-EK2]** `writers = each`; order-free J1 at every level; the shared reading R; J-a (coupling of change timing) written and counted; inverse temperature at F̄; stash at host boundaries; `partner_maps` drawn only if lives change partner; rw's windup labelled; the fidelity rule without loss demotion | **EH1-C/slot at equal parameters, J = 2** (v5's booked runs); EH1-C; GRU, Mamba-2 at 1.02 M; 0.70 M width arm |
| **Events (EJ3), stand-alone** | `ctfamily/` | EJ3: interval-censored per-frame cloglog likelihood; ζ = s/s̄ on a fixed ruler; gates see four any-bits; `nonarrival` drawn ½ / ¼ / ¼ (off; on, present clock; on, session clock); `pp_exposure` by calibration; requests u slot 41 | **[P-EK3]** each ∅ frame a censored boundary (`pp.nonarrival_restart`); dropout frames neutral (`pp.dropout_neutral`); his mark only in the row, hers a reported arm; missing-at-random on the belief side labelled; one frozen head for both timing likelihoods; re-priced | GRU + cloglog hazard on frozen events; N-H; `events = frames`; EH1-S, EH1-C |
| **Events hosted (J2)** | `events = channels` in v5 | EJ3: 8 event rows per person (P = 1,022); target y = −log(1 − n/N)/Δ; L_EV in place of the NLL on event rows; marks in x; `writer_times = events` arm; hosted non-arrival levels "written" and "beliefs and evidence" | **[P-EK3]** share target n/N (CCEJ1 EJ3-m2) and the log-rate target (CCEJ2), `host.ev_share_unbiased`; hosted levels relabelled (feature rows still write non-arrival); **[P-EK1]** hosted behind the interface with `host.marks_causal` | EH1-C (C_ev = 0, bit for bit); EH1-C + per-bin rate head |
| **Model of the other (EJ4), stand-alone** | `family = inverse` | EJ4: tempered responsibilities (ψ ∈ [1, ψ̄_s]), K-means start, function-preserving re-seed, N_eff ≥ 2 alive condition, normalised precision, slot box b = 4, `order = 2+` ⊇ 1, `ctx_other` {raw, inverse} with no default | **[P-EK4]** `order = 1+` at equal parameters (`order.nest_1plus`); ψ ≤ F̄_t; the unclipped Jacobian log; the box's bite beside the singular-evening row; re-priced peak | K = 1; order 1; `untied`; EH1-S and EH1-C at equal parameters |
| **`key = inverse` join (EJ4 in EH1)** | `key = inverse` in v5 | EJ4 §12: χ = 1 reproduces EH1's key; χ = 0 + `ctx_other = inverse` the strong form; +0.25 M | **[P-EK4]** the shared reading R with EK2; κ_t under `inverse` keeping her own expressions; per-slot route shares; **[P-EK1]** behind the interface | EH1-C at equal parameters (context width ≈ 808) |
| **Chain (EJ5), hosted** | `second = chain` | EJ5: increment-form `expm_fixed` (F ← 2F + F²), r_max = 10, s = ⌈log₂(10 r_max Δt)⌉; momentum masked on gap steps and masked rows, centred per level; `gap_rates` {context, static}; `write_depth` {top, all, learned}; chain × td written | **[P-EK5]** share-normalised momentum (`mom.mask_scale`); one `expm_fixed` shared with v6 and a fused doubling-kernel plan; `gap_rates` three-valued with `leak_only`; `write_depth` scored and labelled per `readout`; `chaintd.passive` log; the gap-chunk log read against the synthetic gap law; **[P-EK1]** one r_max (CCEJ2 K2 proposes 20 with EJ5's s rule) | EH1-S (exact at m = 2, every floor level by `floor_scope = plastic`); matched EH1-S; Foster-positive diagonal map |
| GRU; Mamba-2; GDN; TXL; WST | baselines | v9 | — | GRU anchors the seed spread |

### 2.2 One owner per hosted line (CCEJ1 EJ6-m1, EJ1-m3; CCEJ2 K4, K5)

**Rule (binding):** where a hosted setting's lines are written in two files, **the owning file governs**, and the host's lines must equal the owner's bit for bit under a named test. A host that differs is reported "not the owner's setting" and its results are not reported under the owner's name.

| Hosted object | Owner (governs) | Host | v10 cell | Bit-for-bit test |
|---|---|---|---|---|
| Coupling lines (1)–(3), `group` | **EJ2 → EK2** | v5 → v6 | `cov_per` ∈ {group (ten validity-class groups), person}; **ten groups the main arm, per person the lean arm** (EJ2); EJ1's five-group form becomes `group5`, a test path only; `bin` for `coupling.ei3` only | `coupling.ej2` [P-EK1]; `coupling.lattice_reduces` |
| The shared reading R (EJ2's `regressor = inverse`, EJ4's `key = inverse`) | **EJ4's form** (normalised precision, ψ/2F̄ tempering, untempered prior; CCEJ1 J-b) → EK4, imported by EK2 | v6 | one function at one d, one pairing term L_pair on her frames, one trained (G, Ẽ, ϖ, π) when both arms run in a programme | `reading.shared` [P-EK2, P-EK4] |
| Chain lines (1)–(3) and the momentum line (2) | **EJ5 → EK5** | v5 → v6 | EJ5's line (2) masks and centres both halves (v5's (2·ch) centred only the magnitude half) | `chain.ej5` [P-EK1] |
| `expm_fixed` | **the code base v6** (a core primitive), **in EJ5's increment form** (CCEJ1 m2, CCEJ2 K2) | every setting | one primitive, one r_max, one s rule; fp32 on frames, fp64 on gap steps; checkpointed; the off-diagonal clamp after each doubling | `expm.fixed` against fp64 `scipy.linalg.expm`; `expm.deep_leak` |
| Event channels (J2), their target and score | **EJ3 → EK3** | v5 → v6 | 8 rows per person; target and score as EK3 writes them | `host.ev_rows` |
| vol × td, td, td-C, cause × td | the code base (EH4 and EH3 not deepened) | — | as v9 §1.1 | `nest.ei1`, `voltd.*`, `causetd.*` |
| EH2's module | EH2 (imported by the code base) | v5 | as v9 | as v9 |
| The harness's td functions (`td_evidence`, `err_var`, `zf`) | **the harness** (one object, `td.same_object`); signatures follow the code base (§3.3) | every TD entrant | §3.3 | `zf.signature` |

### 2.3 Supported combinations (v9 §1.2, updated)

| Setting | `second` | `target` | `rows` | v10 |
|---|---|---|---|---|
| S, C, store, cause, vol, td family, vol × td, cause × td | as v9 | | | supported (EJ1) |
| coupling | coupling | lived | bins | supported (EJ1 v5 as written, five groups); **ten groups [P-EK1]**; store, td, cause, vol, chain refused |
| chain | chain | lived | bins | supported (EJ1); chain × cert, × cause, × vol, × coupling refused (four assignments each); chain with store on as an arm |
| chain × td | chain | td | discounts | written (EJ5, 296 tokens); conditional full run only (EJ5 §7) |
| `events = channels` (J2) | size or cert | lived | bins | written (EJ3); hosted [P-EK1] |
| `key = inverse` | size or cert | lived | bins | written (EJ4); hosted [P-EK1] |
| coupling with `regressor = inverse` | coupling | lived | bins | written (EJ2) |
| **coupling of change timing (J-a)** | coupling | lived | bins (+ event rows) | **[P-EK2]**, three lines by CCEJ1's count (≈ 380 tokens restored) |
| **`events = channels` + `key = inverse`** | size or cert | lived | bins | **[P-EK3]** (CCEJ3 §5.1): under `ctx_other = inverse`, his present marks computed from his inverse reading or left out of x |
| coupling × chain; chain × td with momentum; a carried inverse state inside EH1 or EJ2; coupling × td | — | — | — | refused (four assignments) |

A combination not in this table raises at construction (kept).

### 2.4 Hold, `keep.decay = exempt`, `keep_vs_floor` (v9 §1.3, re-tabulated)

| Entrant | Hold | Exempt | `keep_vs_floor` |
|---|---|---|---|
| v5 map S, C, td family, EH2–EH5-V | implemented | implemented | both |
| vol × td | not implemented (maps to 0) | implemented | both |
| Coupling (EJ2) | not implemented | not implemented (a moment's share of Γ is not separable); **keep cells other than `ages` labelled "not comparable in EJ2"** | reaches only |
| Events (EJ3) | implemented (held units take no jump; r̄ = 0 under exempt) | implemented | both |
| Model of the other (EJ4) | not implemented | not implemented | not implemented (reaches) |
| Chain (EJ5) | implemented (held entries frozen at every level) | implemented | both |

Every "not implemented" cell maps to 0 in u and is reported so by `rows.u`.

---

## 3. Recipe frame: memory, precision, encodings, gaps

### 3.1 Memory on the home card (v9 §2.4 kept; rows corrected)

v9's rules are kept (reserved memory read in phase 0; two-level above 20 GiB reserved single-level; B = 48 above 21.5 GiB two-level, priced × 1.15; `expandable_segments`; fp64 bucket shapes pre-warmed; runs planned headless). Changes:

- **The display guard (CCEJ2 on EJ1, objection 3):** if `nvidia-smi` lists a display process on the training card, the B = 48 threshold is **21.0 GiB** instead of 21.5 (`mem.display_guard`). Headless remains the stated precondition of the plan.
- **Coupling's fp64 block (CCEJ2 K3):** under plain autograd the ten-group main arm does not fit 24 GB (≈ 24.8 GB at two-level 100/10). **A custom autograd function that saves packed Σ (upper triangle) and x̃ and recomputes Sx and the leverage in the backward is a harness rule for every fp64 Σ step** [P-EK1 implements; P-EK2 confirms]; `coupling.saved_bytes` asserts saved bytes per step ≤ 1.1 × packed Σ. Cost ≈ +8 % on the coupling step.

| Run | Structure | Peak (as written) | v10 row (allocated; reserved est. × 1.05–1.15) | Margin |
|---|---|---|---|---|
| A0 (64, 600) | two-level 100/25 | 16.0–18.3 GiB (EJ1) | as written; 16.8–21.1 reserved | ≥ 1.4 GiB with a display; B = 48 likely in the K4 phase |
| **Coupling main, ten groups** | two-level 100/10 | 14–17 GB (EJ2) | **16.4–19.2 GiB allocated, ≈ 17–22 GiB reserved (CCEJ2 K3) → expect B = 48 on the home card**, priced × 1.15 | narrow |
| Coupling lean (person) | single 25 | 9–12 GB (EJ2); 9.8–13.0 GiB (EJ1) | 9.8–13.0 GiB | wide |
| Coupling inverse arm (lean Σ) | single 25 | 10–13 GB | as written | wide |
| Coupling `group5` (test path) | two-level 100/25 | 10.7–14.0 GiB (EJ1) | 12.6–15.4 GiB with packed Σ (CCEJ2) | not a training run |
| Events stand-alone (128) | single | ≤ 12 GB (EJ3) | as written; B = 128 allowed under the reserved rule scaled by B (CCEJ2 on EJ3, objection 5) | wide |
| Events hosted (C + channels, 64) | single 25 | 13–14 GB (EJ3) | as written; follows v5's 64/48 rule | moderate |
| Model of the other (64) | single | 4–8 GB (EJ4) | as written | wide |
| `key = inverse` join | single | 12.9–17.4 GB (EJ4, from stale EH1-C figures) | **v5's EH1-C row + ≈ 0.4 GB: ≈ 11.8–16.0 GiB** (CCEJ2 on EJ4, objection 1) [P-EK4] | moderate |
| Chain m = 6 | two-level 50/7 | 12.5–14.5 GB; reserved 14–17 (EJ5) | as written | wide |
| Chain m = 8 | two-level 50/7 | 14.5–17.5; reserved 16.5–20 | as written; B = 48 possible | moderate |
| Chain × td | two-level 50/7 | 11–14 GB | as written | wide |

### 3.2 Precision (v9's rule, extended to both fp64 paths)

bf16 for MLPs only; state arithmetic outside autocast; fp32 states; **fp64 where named:**
- the code base's leave-one-out guard and packed rows (EJ1);
- **coupling's Σ**: EJ2's ten-group main arm ≈ **4.7 M fp64 MACs per frame per stream** (≈ 3.6·10¹¹ fp64 FLOP per optimiser step at B = 64, L = 600; ≈ 0.6–0.7 s per step at consumer fp64 rates before memory traffic, CCEJ2); lean ≈ 1 M (replacing v9's "EI3 Σ ≈ 0.5 M");
- **`expm_fixed`'s gap path** (fp64 on gap steps, ≈ 1 in 600 frames; negligible in FLOPs, timed for latency);
- **[P-EK1] the slow-decay fallback:** where `num.slow_decay_semigroup` fails (36,000 fp32 frames against one 1-h step, every learned rate above the floor, within 10⁻³ relative), the affected slow tensors keep fp64 or a compensated (Kahan) accumulator (CCEJ1 EJ1-m2: in fp32 a 3-day rate acts 7 % fast; rates slower than ≈ 40 days vanish on frames).
- **Nothing NaN reaches an fp64 cast:** every `where` comes before `.double()`; `data.nan_free` runs on the fp64 paths too (CCEJ2 K6).

### 3.3 Encodings and signatures, reconciled to the code base (CCEJ2 K5)

| Item | v9 | EJ1 v5 | EJ3 asks | **v10 (binding; [P-EK1] confirms)** | Test |
|---|---|---|---|---|---|
| `zf` signature | EI1's six arguments | v8's four | — | **the code base's four positional arguments, with EI1's three as keywords with defaults:** `zf(f_raw, rp_fast, s2_epi, w_alea, *, nrm=None, m=None, scale='running')`; both call forms give identical numbers | `zf.signature` |
| Chain `write_depth`, overlay slot's value | 1, unused | 0.5, unused | — | **1** (the identity overlay), unused | `rows.overlay_const` (a lint) |
| Non-arrival code | sub-row 1 {½ off, 1 on}; sub-row 2 the exposure stance | — | a new u slot 41, {0, ½, 1} | **u stays at 40; v9's two sub-rows, nested as EJ3 nests them (CCEJ3 minor 3):** sub-row 1 the mark {off ½, on 1}; sub-row 2 the clock {present ½, session 1}, drawn only under "on" and 0 ("not applicable") under "off". The events entrants' u maps declare sub-row 2 implemented, so `rows.u` reads its 0 as "not applicable" exactly when sub-row 1 = ½, and as "not implemented" nowhere. CCEJ2 K5's single three-valued form ({⅓, ⅔, 1}) meets the same aim (no slot 41); the nested form is taken because a clock means nothing when the mark is off | `rows.u` |
| `group` | — | 5 groups | — | **EJ2's ten** (§2.2); `group5` test-only | `coupling.ej2` |
| r_max | — | 20 (scaled sigmoid) | — | **one constant in the code base** [P-EK1]; CCEJ2 K2 proposes 20 with EJ5's s rule; the gate's "share above 0.9 r_max" alive check, never loss | `expm.deep_leak` |
| B rule for the events entrant | — | 64/48 | 128 with a fallback of 96 | hosted: 64/48 (v5); stand-alone: 128 under the reserved rule scaled by B | `mem.phase0` |

**The sub-row table v10** (one meaning per entrant; codes {½, 1} or {⅓, ⅔, 1}; 0 = not implemented). v9's rows are kept for the map family and EH entrants. New-field rows:

| Entrant | Sub-row 1 | Sub-row 2 |
|---|---|---|
| Coupling (EJ2) | 0 | 0 |
| Events stand-alone (EJ3) | `nonarrival` mark {off ½, on 1}, **his mark ∅^• only [P-EK3]** | `nonarrival` clock {present ½, session 1} under "on"; 0 under "off" (not applicable) |
| Events hosted (J2) | `nonarrival` hosted {event rows unwritten ½, written 1} [P-EK3 relabels] | under "written": absent frames {masked ½, as zeros 1}; 0 under "unwritten" |
| Model of the other; join | 0 | 0 |
| Chain | 0 | 0 (`write_depth` in the `cause_birth` one-hot: learned ↔ learned, erase ↔ `all`, overlay ↔ `top` at value 1) |

**Never inputs (kept, extended):** `absence_clock`; `partner_drain` and every scope sub-row (`partner_drain_scope`, `drain_changeability`, `drain_precision`, `drain_expectation`, `drain_depth`); `partner_maps` (read from the configuration table; no slot unless `iter.partner_changes` > 0, §6.3); ϑ_N; the loader's turn labels (`rows.no_named_inputs`); **`gap_rates` and `gap_carry`** (run-level flags, never operator rows).

### 3.4 The gap data fact, binding every entrant (CCEJ2 K1)

Gap lengths are drawn by the harness (0 with p = 0.1, else log-uniform on [10 s, 1 day]) independently of the recordings; `index.py` carries no recording dates. **Across a gap the data can show whether carrying state helps the next interaction's likelihood; they cannot show how retention should depend on Δt.** v9 §2.6's table (what each entrant learns across gaps) is kept, and v10 adds:

1. **The label**, printed beside every Δt-shaped quantity across gaps in every entrant (EH1's two-rate step, the coupling's pull, EJ3's flow, EJ4's A^{Δt}, the chain's clock and `gap_rates`, every floor half-life column): **"shape in Δt set by construction; only the carry is scored."**
2. **The gap-blind arm, `gap_carry = blind`:** one learned constant retention per gap step, independent of Δt (the Δt → constant limit of every clocked form; no new equation, one constant replacing one clocked factor). Booked: in P1 as one gate run and one full run of EI1-C (+3.0–4.0 data-centre) [P-EK1 hosts]; at gate scale in each new field in a set (coupling, events, model of the other: one gate run each; in the chain as the third value of a gap arm, CCEJ2 on EJ5).
3. **What it decides:** nothing about an architecture. It is compared by Rule A's machinery (cells, simultaneous intervals) against the clocked form; **its outcome changes only a label.** If the clocked form does not beat the blind arm at a powered cell, the clocked form stays (it is the specified form) and every report says "Δt-shape not identified from the data". It is never adopted.
4. The gap-chunk gradient log and the L = 1,200 long run as the decisive run for content older than a minute (v9) are kept; EJ5's gap-chunk log is read against this label [P-EK5].

---

## 4. Trackers and running normalisers, the rule reworded (CCEJ3 ruling 11)

v9 §4's `PercentileTracker` and the level-free z_f normaliser are kept. **v9's sentence "no normaliser's sums depend on any operator row's value" contradicted §5.6's "the centre at the drawn level" and EJ5's per-level centre, which is right.** v10's rule:

> **No normaliser's scale depends on the keep code, the hold bit or any level: its sums take every present frame at every keep code, hold value and level. A centre of a level-capped statistic is computed on that level's own capped input, never across levels; it is a centre, not a normaliser, and must match its cap, or the cap would move the state by itself.**

- **Normalisers under the first clause** (`norm.level_free`, by name): the z_f sums; EI1's outlook scale; **vol × td's baseline (the per-row d̄²_r [P-EK1], or d̄²_g as written)**; EJ3's s̄; EJ2's validity integrators (n, d of F_α); EJ4's ⟨ϖ⟩.
- **Centres under the second clause** (`centre.per_level`): `vol_centre(level, sg(ν), form)` for every squared statistic; **the chain's momentum centre z̃ per level on that level's own capped input (EJ5's form)**, with the population table per level before warm-up; EJ5's share normalisation of the momentum input [P-EK5] divides by the present share ⟨m̄⟩_g, which is a validity quantity, not a level quantity.
- The label beside EJ5's centre (v9 §5.6) is kept: "EJ5's momentum statistic, centred per level on its own capped input; not the singular evening's dilute arm."

---

## 5. G1–G5, H1, hold, the floor and the prior pull (v9 §5 kept; new-field cells)

| Entrant | G1 at "off" | G5 at "off" (what a larger moment does to its own persistence) | H1 (rates that see the present) | Floor | Pull off |
|---|---|---|---|---|---|
| Coupling (EJ2) | met: π from birth contexts; Σ never reads a target (`g1.coupling`) | moves Γ proportionally, lasts as long as anything written then; Σ shrinks by the same amount; a larger regressor excursion is high-leverage (the regression's law); a masked group: no movement, no certainty gain | a, decided at t − 1, reads the previous bin-0 innovation; **logged at every level** (EJ2) | the pull rate (sf: a ≤ e^{−r_minΔt}; rw: inflation ≥ 2r_minΔtΣ₀); reaches only | a ≡ 1 on Γ; sf: Σ still relaxes (bounded); rw: windup labelled |
| Events (EJ3) | met at every level: gates and ρ̂ see the four any-bits only (TE14′) | each crossed mark fires once at weight 1; size reaches only the candidates; mark route closed | ρ̂ on the four bits, every level | r̄ ≥ r_min, δ ≥ r̄; both | r̄ ≡ 0 (TE4′) |
| Events hosted | EH1's (target never read by its weight); **the present marks in x are context, ruled so by CCEJ3 (ruling 4) given a causality test, `host.marks_causal` [P-EK1]** | as EH1's, with the 16 mark bits logged | logged per level incl. mark bits | EH1's | EH1's |
| Model of the other (EJ4) | met (ψ, κ, ϖ from ≤ t − 1) | moves z and β linearly; **bounded by the slot box (b = 4) at every level, "off" included; the bite is logged and printed beside the singular-evening row** (CCEJ3 ruling 8) [P-EK4] | rate heads one step late | A and r; reaches | β only; z "not implemented" |
| Chain (EJ5) | met (β, b, G_βh_{t−1} before the moment) | full increment at depth b; past τ the excess yields into level 2 and lasts longer (larger lasts longer); under `gap_rates = context` the last pre-gap frame sets the whole absence's rates (logged) | coupling, leak, clock heads read c_t; h's coupling to later gains logged; **every level** | the uniform leak bounds every level; both | π_pull = 0, an exact line attractor per association, range guard \|U\| ≤ 10⁴ logged |

**Hold is protection, not overlay** (CCEJ3 ruling 10; minor 4 on v9 §6.4): a held entry is frozen against revision; overlay needs a second place that holds the other version (store records; cause births; the chain's depth approximately). v9 §6.4's "held entries" in the overlay column is withdrawn (§6.2 below).

**The permanence floor** (levels {none, 1 per week, 1 per day, 1 per hour}, drawn inside the joint (pull, floor) row at 0.2 each, with half-life, one-gap, training-life, one-month and one-year columns) and **the prior pull on means** (five defined cells; "pull off with floor > 0" undefined, raises, never drawn) are kept from v9 §5.8–§5.9 unchanged, with the new fields as above. **No level is added or chosen.**

---

## 6. The configuration table, re-tabulated

### 6.1 `omission.stings` and its labelled sub-row `nonarrival`

**Wording of the switch row (CCEJ3 minor 2):** in every entrant that writes by innovation on continuous features (the whole map family, the coupling, the chain, the model of the other), **"no row; a predicted movement that does not come is written by construction through feature innovations (not separable)"**. "No place" there means "not separable", not "not written".

**`nonarrival`: a labelled sub-row of `omission.stings`, not a new operator question.** As written in EJ3, scoped as [P-EK3] repairs it:

| Level (sub-row 1; sub-row 2) | Stand-alone events (EJ3) | Hosted events (J2) |
|---|---|---|
| off (½; 0) | no non-arrival mark; non-arrival still enters training evidence (−Λ) and beliefs (the flow) | event rows not written (m = 0 in the write); scored by L_EV. **Label [P-EK3]: "event rows unwritten; the feature rows still write non-arrival by construction (not separable)"** — v9/EJ3's "beliefs and evidence only" is relabelled, since it is not that stance in the hosted arm |
| on, present clock (1; ½) | his learned non-arrival mark ∅^• fires at a rank of the missed expected count and writes through line (1)'s jump; **each ∅ frame a censored interval boundary [P-EK3]**; the clock counts present frames only (missing at random during his absence) | event rows written with lived values, zeros included; absent frames masked |
| on, session clock (1; 1) | as above; the clock counts within-session absent frames (not missing at random) | absent frames written as zeros |
| Draw | ½ off; ¼, ¼ (nested equal shares) | as stand-alone |
| **Her own non-arrival ∅^∘** | **an engineering arm `self_nonarrival` {off, on}, reported, never adopted by loss, never drawn as a level, labelled "outside every switch"** (CCEJ3 ruling 3) [P-EK3]; R8′ is guarded on the arm too | — |
| The mark's rate r_∅ | **labelled "engineering: the mark's rate; its effect is learned and can be inert"**; the ¼ s⁻¹ arm reported | — |

- **Stances labelled "not representable":** "only evidence" (the flow is time-dependent by construction); **"not missing at random in beliefs and evidence"** (missing at random is the only identifiable exposure, Molenberghs et al. 2008 as the record cites it) [P-EK3]; **"beliefs only for feature channels" in the hosted arm**; non-arrival across a gap step between interactions, which is the switch's main live case (gaps are synthetic in training).
- **The likelihood's exposure** (`pp_exposure` ∈ {present, session}) is a measurement question decided by calibration (discretely rescaled KS on dev), never by loss, and touches no stance. EJ3 split it so; v9's §6.7 split is satisfied.
- **Rule A:** every events entrant × `nonarrival` (× 3), never pooled (§10.2).
- **None is chosen; no level is a default.**

### 6.2 Erasing or overlaying; `cause_birth`; `write_depth` (a labelled sub-row)

| Entrant | Erase side | Overlay side | Lever |
|---|---|---|---|
| v5 map S, C | revision in place | **store records only** (hold is protection, not overlay — withdrawn from v9's column) | store |
| EH2, EH3 | `cause_birth = erase` | overlay at A_rel, scale-free | `cause_birth` (span [10⁻⁴, 1], four scoring points, the diagnostic cell) |
| Coupling; events; model of the other | in place | **not representable** (labelled); in EJ4 filing under another module keeps no old content | — |
| Chain | `write_depth = all` | `write_depth = top`: old content kept at depth and blended back | **`write_depth`**, labelled sub-row |

**Label for `write_depth` (v10, CCEJ3 ruling 9):** "sub-row of erasing or overlaying; `top` approximates overlay (blend and return, not kept apart) **only at `readout = top`; at `readout = sum` it is a blend with no return**; `all` is erase at every depth; `learned` is the birth-context head's depth; none is a default." Its cells are scored **per `readout` value** at the gate, with the recovery share per readout [P-EK5]; Rule A chooses `readout` by loss, so the label is printed beside every `write_depth` result.

### 6.3 `partner_maps`, with `iter.partner_changes` folded in (CCEJ3 §7)

| Item | v10 |
|---|---|
| Levels | one; per partner. **A lived-law configuration, not only the drain's scope** (kept) |
| **Training contrast** | **decided by a count, not by anyone's choice:** phase 0 runs `iter.partner_changes` (the number of partner-tag changes within chained lives, from the iterator's own metadata in the run). **If > 0:** drawn ½ / ½ per stream where implemented, scored at both, none chosen, **and the row takes one u slot (u ∈ ℝ⁴¹: {one ½, per partner 1}, 0 = not implemented), tested by `rows.u` in both layouts** (CCEJ3 on EJ2, minor 2). **If 0:** "identical on Seamless as the harness builds lives; no training contrast; live only" |
| Where implemented | coupling (EJ2's stash, swapped at host-known boundaries between compiled segments, open ring moments flushed at a tag change; `coupling.stash_ring` [P-EK2]); model of the other (his (z^•, z^⋄) per partner); map family, events, chain: per-partner maps as v9 |
| Labels | "in Seamless a partner change may also change who sits in her seat" (CCEJ3); "under per-partner coupling states her actor blocks are learned per partner too; a narrower scope is not representable there" (EJ2) |

### 6.4 `own.time`, and `gap_rates` (a labelled arm beside its second ground)

`absence_clock` {raw; warped (α·Δt, α the operator's); stopped}; `.sensed` {raw elapsed; the clock's Δt}; `gap_replay` budget {0, ¼, ½, 1} (store only). Not an input; trained at raw under the gap law.

**`gap_rates` (EJ5's arm), labelled — not a level of `own.time`:** it does not set the absence clock; it sets which rates run over the clock's Δt. Values {context, static} are an architecture arm under Rule A, **chosen at the raw clock only, its result not a reading of `own.time`** (CCEJ3 ruling 7). **`leak_only`** (couplings and clock at 0 on gap steps; leaks, λ and floor kept) [P-EK5] makes the record's "only what she holds fades" representable; it is **reported beside the other two at every cell, never adopted by loss**. Placement fact beside the switch: under `context` and `static`, what she holds deepens and returns during an absence by construction.

### 6.5 `mourn.drains`, its object, scopes and sub-rows

Kept from v9 §6.8 with the new-field cells as written: `partner_drain` {none, a configured rate, full}, **not drawn in any main run**, live only. Coupling: his alone under per-partner states; under one state, scope {whole state; his rows and his regressor block}; reset only at a life's birth (EJ2), so neither `mourn.drains` nor `partner_maps` is decided by code any more. Events: mixed under one state. Model of the other: (z^•, z^⋄); `drain_expectation` {yes (neutral), no (narrower)}. Chain: his rows; h mixed; **`drain_depth` {all (neutral), top (narrower)}, a labelled scope sub-row**, live only, no u slot.

### 6.6 Every switch on the operator's open list: one row each, all levels, none labelled default or chosen

Levels are as recorded in the open list and its context notes. **"No place" means no entrant has a quantity the switch could act on.** A placement is a fact about where a switch could act, never a realisation. Sub-rows and arms are labelled as such and are never new operator questions.

| Switch | Levels (as recorded) | Map family, EH2–EH5 (as written) | New fields (EJ2–EJ5 as written; pending) | Training |
|---|---|---|---|---|
| **The singular evening: `innovation_bound`** | off; learned; dilute at 8, 4, 2; `discount` at ℓ (labelled, not drawn) | ς or the clip (v9 §6.1) | coupling π and H_ℓ; events content; model of the other ρ_ℓ (**and the slot box at every level, "off" included: bite printed beside this row** [P-EK4]); chain increment and h | drawn, 0.2 each |
| **`keep_singular`** | unset; level {low, mid, high} × budget {small, mid, large}; criterion {common, own}; `keep.decay` {ages, exempt}; hold {off, on}; sub-rows per §3.3 | v9 §6.2 | coupling: hold, exempt not implemented, keep cells other than `ages` "not comparable"; events: ∅ never in the keep statistic; model of the other: hold, exempt not implemented; chain: implemented | drawn |
| The keep criterion (a column of the singular evening) | common; own | v9 | per entrant (§2.4) | ½ / ½ |
| `keep_vs_drain` | exempt; reaches | live only | events, chain held units; coupling, model of the other: no kept object | live only |
| **Any permanence floor** | none; 1 per week; 1 per day; 1 per hour (half-life, one-month, one-year columns) | v9 §5.8 | §5 above | joint row, 0.2 each |
| `keep_vs_floor` | exempt; reaches | v9 | coupling reaches only; model of the other not implemented | drawn where both set |
| **The prior pull on means** | on; off (with floor none only) | `pull_means` | drawable in coupling, events, chain; model of the other on β only | cell 1 of the joint row, 0.2 |
| **Erasing or overlaying** | erase; overlay; "keep an archive when absorbing" (named) | store records, `cause_birth` (hold is protection, not overlay) | coupling, events, model of the other erase only (labelled); chain by `write_depth` | — |
| ↳ **`write_depth`** (labelled sub-row of erasing or overlaying; chain only) | top; all; learned | — | chain; meaning per `readout` (§6.2) [P-EK5] | drawn ⅓ each, lifetime |
| **`cause_birth`** | learned; erase; overlay at A_rel (scored at 10⁻³, 1/16, ¼, 1); diagnostic cell beside, never a level | EH2, EH3 | no place in any new field | 0.3 / 0.3 / 0.3 + 0.1 |
| **K4 and its readings** | D172; (i); (ii-a); (ii-b); (iii)-kept (narrower); (iii)-excluded (faithful on data); (iii) targets-only (not drawn); broader: rates, recall, codes, retention masked; `k4_evidence`; `k4_words_input = off`; `k4_write[words] = 0`; `k4_pretraining_scope` {lived; lived and population}; `k4_scope` {face; face + head; face + head + voice}; `k4_write` per group {0, ½, 1} at shares (0.4, 0.2, 0.4) | v9 §6.5 | coupling: which streams write the coupling, the inverse masked under strict readings; events: write copy for marks and ∅; model of the other: which reach the inverse write, index, heads (W5/W6 by Principle 3); chain: gains, depth, h's input | K4 phase; bias run; **the K4 flip check (§10.4) chooses no reading** |
| K4's word clause | w-L; w-V (both met at factor 1); factor 0 the broader third reading | every entrant | every entrant | — |
| **K4b** | as recorded (conditioning allowed; optimising and learning not); replaced by D172 | as `k4_write` at 0 with his groups still conditioning c | coupling: his channels in the regressor under (i) are conditioning | as `k4_write` |
| **ϑ_N** | realised; need-free; mix | no effect | **no effect anywhere** (EJ2's and EJ4's body maps generate her features, not acts; placement: EJ4's G the first possible site) | not trainable |
| **`own.time`** | `absence_clock` raw / warped / stopped; `.sensed` raw / clock; `gap_replay` {0, ¼, ½, 1} | §6.4 | §6.4 | raw; budget drawn |
| ↳ **`gap_rates`** (a labelled arm beside `own.time`'s second ground; chain only) | context; static; `leak_only` [P-EK5] (reported only) | — | chain | Rule A between context and static at the raw clock; `leak_only` reported |
| **`mourn.drains`** | `partner_drain` none / configured rate / full; scopes per entrant | §6.5 | §6.5 | not drawn |
| ↳ **`drain_depth`** (labelled scope sub-row; chain only) | all (neutral); top (narrower) | — | chain | live only |
| ↳ `drain_expectation` (labelled scope sub-row; model of the other only) | yes (neutral); no (narrower) | — | EJ4 | live only |
| **`partner_maps`** | one; per partner | §6.3 | §6.3 | by `iter.partner_changes` (§6.3) |
| **`omission.stings`** | off / on; stance rows: missing at random; not missing at random (exponential tilt); compensator in the write; non-arrival entering written state / beliefs only / evidence only | **no row; written by construction through feature innovations (not separable)** | events: evidence and beliefs always; written state through `nonarrival` (§6.1); coupling, model of the other, chain: as the map family's wording | `nonarrival` drawn |
| ↳ **`nonarrival`** (labelled sub-row of `omission.stings`; events only) | off; on with the present clock; on with the session clock (his mark only [P-EK3]); her mark a reported arm | — | §6.1 | ½ / ¼ / ¼ |
| **`ache.ages`** | urgency grows with how long a deficit lasts / does not | **no place** | **no place**; placement fact only: in the chain kept but unheld content ages on its kernel | — |
| **`seek.forecast`** | off (the separable or interventional direct effect); on (the total effect) | **no place**; R1–R6 guarded | **no place**; R7–R10 and this round's routes guarded (§7) | — |
| **L25, L27** | L25 as recorded / narrowed; L27 off / on | **no place**; handle rows at L27 | **no place**; EJ4's ⋄ sits near L27 (placement only) | — |
| **`hostile.binds`** | off / on; scope clauses (his comfort relieving strain he caused; need his harm caused; raw or regret form) | **no place** | **no place** | — |
| **`bond.any`** | off / on | **no place** | **no place** | — |
| **`detach`** | off / on; readings (his answers; his live share; his affection toward her) | **no place** | **no place. Three candidate placements recorded, none chosen:** the coupling's her → him block with its certainty (EJ2, near "his answers"); v8's placeholder; events none (the ∅ mark writes, never releases) | — |
| **`letgo.operator`** (and `letgo.floor`) | off / on | **no place** | **no place** | — |
| **`protest.valued`** | off / on | **no place** | **no place** | — |
| **`attn.feeds`** | off / on | **no place** | **no place** | — |
| **`disclose.valued`** | off / on | **no place** | **no place** | — |
| **K9 / Q36** | as recorded | untouched | untouched | — |
| **`send_snippets`** | as recorded | untouched | untouched | — |
| **Habit exponents** (curiosity and need exponents; retention exponent ϑ_R) | each open, no value | **no place** (no act generator) | **no place** | — |
| **Guests' templates** | as recorded | no enrolment; placement `partner_maps` | **no place**; placement only: in EJ4 a guest would get his own (z^•, z^⋄) | — |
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
| **The final training set** (a recorded decision point, not a switch; S0, Q16) | §1's sets, full or lean, with or without the store tier and any new field | priced, none chosen | priced, none chosen | — |

`play.his_response` (round AM) was noted and not asked; it has no row. EJ5's probes are probes, never her valence (kept). **`rows.no_place`** (EJ1's lint) checks that no switch listed "no place" has a config entry, slot, flag or code path in any entrant in a set.

---

## 7. `seek.forecast`: every route to the forecast handle, as registry rows

**No entrant scores, ranks or chooses an act.** No training row. `send_snippets`, K9, Q36 untouched. **No fixed text for Claude.** v9's R1–R10 are kept with their tests. **Every guard carries one label:** "encodes no act path; broader than off; not the record's direct-effect form." **A route an entrant's file does not list is a compliance failure, not an absence.**

**New rows from round EJ (CCEJ3 minor 5):**

| # | Route | Entrant | Test |
|---|---|---|---|
| R7-d | the logged direction quantity, computed on evaluation and logging streams only, never returned by a public function | coupling (EJ2) | `guard.coupling_direction` |
| **R7-i** | his forecast differentiated through R to her frame, or her body map G_k evaluated at a counterfactual point to choose a frame of hers (a planning loop through her generator) | coupling, `regressor = inverse` | `guard.coupling_inverse` (no public function takes a frame, latent or act of hers and returns his forecast; an import lint and a probe-loss test block autograd from any read to `frames`) |
| **R8′** | line (1) with a change of hers **withheld**, which also moves her own non-arrival mark | events (EJ3) | TE17 (`guard.no_withheld_event`): no public function evaluates line (1) or A at marks she did not make |
| **R8-h** | the hosted read at a context x whose mark bits of hers are substituted | events hosted | `guard.marks` (no public caller of `build_x` with substituted marks), with v5's `guard.doors` |
| **R9.6 (D6)** | a counterfactual z^∘ placed directly into his seat's context → his dynamics → his forecast (order 2+) | model of the other (EJ4) | TI8e |
| **R9.7 (D7)** | a counterfactual frame of hers → the reading R → EH1's key → his rows of the map | `key = inverse` join | `guard.ej4_doors` |
| **R9.8 (D8)** | G_k(z′) → a frame of hers → the inverse key (planning through her generator into EH1's address); the contraction probe's Jacobians, restricted to per-slot diagonal blocks and off live | join; probe | `guard.ej4_doors`; `probe.diag_only` |
| **R9.9 (D9)** | the route-share removal passes (his channels absent; never hers altered), evaluation only, in the run registry | model of the other | `guard.no_altered_passes` (R6) |
| **R10.3 (R-χ5)** | the chain's step at a counterfactual Δt ("what would survive an absence of this length"); Δt comes only from the schedule | chain (EJ5) | `guard.chain_dt` |
| R4 ext., R10.1, R10.2 (aliases) | EJ5's R-χ1–R-χ4: counterfactual key; hidden levels at it; depth head; h and probes | chain | `guard.chain_key` ≡ R4 ext.; `guard.chain_depth`; `guard.chain_depthhead` ≡ R10.1; `guard.mom_probe` ≡ R10.2 |

**Routes the EK joins will open, named now so their absence is a failure (pending):**
- **R7-ε [P-EK2]:** under J-a, the coupling's read at counterfactual change marks of hers in the regressor.
- **R7-i ≡ R9.7 under the shared reading [P-EK2, P-EK4]:** one reading R, one guard covering both doors (`guard.reading_shared`).
- **R8-k [P-EK3]:** under `events = channels` + `key = inverse`, his marks computed from his inverse reading at a substituted frame of hers.

**Handle rows (not proposed, not wired), each at `seek.forecast` / L27:** as v9, plus R7-i, R8′, R9.6–R9.8 and R10.3. **EJ4 withdrew EI5's note that the separable effect is a cut on one input** (her frame reaches his forecast through at least four inputs); v9's "unverified" label is closed by that withdrawal. No entrant computes the record's "off" form yet.

---

## 8. One fidelity rule for every Principle-3 arm (CCEJ3 serious on EJ2; ruling 6)

**Principle 3 is decided** (brief.md: perceived features drive her own pathways; she infers another's state by inverting her own generative mapping). It is not a switch, and no arm that realises it may be chosen or demoted by forecast loss.

**The arms covered (one rule for all):**

| Arm | Strong form (clause (b) realised by construction) | Weak form | Where |
|---|---|---|---|
| EJ2 `regressor` | `inverse`: both people read through her own body map R | `projection`: shared coordinates | coupling |
| EJ4 `ctx_other` | `inverse`: his features reach any state or read only through her generator's inverse, its responsibilities and his validity bits (`p3.ctx_inverse`) | `raw`: inverse-corrected, his raw features also in every context | model of the other |
| The join's χ (with `ctx_other`) | χ = 0 with `ctx_other = inverse` | χ = 1 (EH1's encoder key exactly) | `key = inverse` join |
| **[P-EK2, P-EK4]** the shared reading R | one body map for the two strong forms | — | coupling and join |

**The rule (fixed now; engineering, never loss):**
1. **Both forms run at equal parameters** wherever a set books the arm, paired by stream and seed, at every level and cell.
2. **The strong form is reported as "Principle 3, strong form"** whenever it passes its compliance tests (`p3.ctx_inverse`; `inverse.self_grad`; `inverse.k4_mask`; `coupling.inverse_isolated`) and its alive conditions (N_eff ≥ 2 per slot; box share ≤ 1 %; re-seed not firing in the last 20 %).
3. **The weak form is reported beside it as "Principle 3, weak form", with the paired loss difference printed per cell as "the price of the strong form"**, together with the route shares (s_inv, s_ctx and the remainder, EJ4 §5.2).
4. **Loss never adopts, demotes or relabels either form.** EJ2's §7.18 rule ("the inverse is the regressor if within the MDD of the projection at every powered cell; otherwise the projection stays main") is **withdrawn as a harness rule** [P-EK2 rewrites]; until EK2 lands, EJ2's results are reported under this rule, not under its own.
5. **If the strong form fails a compliance test or an alive condition**, it is reported "strong form not implemented" or "not alive: repair owed", never "demoted"; the weak form is then not relabelled as the Principle's realisation.
6. **Where a downstream run needs one form** (a join, the cross-family slice), it uses the strong form if it passed (2), else the weak form labelled "weak form; strong form not alive". This follows the decided Principle; it ranks nothing by loss.
7. **Cut together:** a cut step that reaches one form reaches the other to the same scale (§12.2).

**Not in Rule A, for the same reason:** EJ2 `regressor`, EJ4 `ctx_other`, the join's χ. Reported, never adopted: EJ2's `inverse_grad = both`, EJ4's `inverse_grad = both` and `untied`.

---
## 9. Row-compliance and code tests (phase 0; nothing trains until all pass)

**A row whose test fails is reported "not implemented" for that entrant, never as a reading.** v9's registry is kept; where EJ1 and v9 named one content twice, **the code base's name governs and the other is an alias** (v9's rule reversed where EJ1 v5 renamed: `perf.card` ≡ `perf.card_timing`; `mem.reserved` ≡ `mem.phase0` ≡ `mem.long_run`; `td.vol.bracket` ≡ `voltd.bracket`).

### 9.1 New or rebound in v10

| Name | Content | Owner; status |
|---|---|---|
| **`perf.card_timing`** (rebound) | per run type, one compiled 1,000-step segment **on the real data iterator with the session cache warm**, at its B, L and checkpoint structure, after ten minutes of sustained load; median of three 200-step windows; **GPU-busy share and iterator stall share reported**; **both fp64 paths live** (the gap path of `expm_fixed`, the coupling's Σ step); gives κ̂_type (§11.1) | harness; CCEJ2 K7 |
| `perf.fp64_latency` | folded into `perf.card_timing` as a sub-report (small batched fp64 solves timed alone at B ∈ {48, 64}) | harness |
| **`mem.display_guard`** | a display process on the card lowers the B = 48 threshold to 21.0 GiB | harness; CCEJ2 |
| **`data.face_zero_is_invalid`** | a stream with `face_present` = 0 and zero `face_bs`: every face channel has v = 0 and no state, read or gradient differs from the same stream with any finite values in those channels | harness; CCEJ2 K6 |
| `data.nan_free` (extended) | as v9, **run also on every fp64 path** (no NaN reaches `.double()`) | harness; CCEJ2 K6 |
| **`zf.signature`** | both call forms (four positional; the three keywords) give identical numbers | harness; CCEJ2 K5 |
| **`rows.overlay_const`** | the chain's overlay slot value is 1 in every u map | harness; CCEJ2 K5 |
| **`rows.ev_var_unscored`** | a lint: event rows' read variance enters no variance-based ablation and no K4-phase variance read | [P-EK3]; CCEJ2 on EJ3 |
| `rows.no_place` | EJ1's lint, run over every entrant in a set | EJ1 |
| **`centre.per_level`** | a centre of a level-capped statistic equals the mean of that level's own capped input on a stationary stream, at every level | harness; §4 |
| **`gap.blind_limit`** | `gap_carry = blind` equals each clocked form with its clocked factor replaced by the learned constant, bit for bit on a stream with constant Δt | harness; CCEJ2 K1 [P-EK1 hosts] |
| **`k4.flip_check`** | the re-scoring of §10.4 sets the K4 row of dev streams only; every target and every other row is identical across readings; the paired differences recompute exactly | harness; CCEJ3 |
| **`p3.fidelity_rule`** | a lint: no Principle-3 arm (§8) appears in Rule A's list, a tie-break or a loss-based selection anywhere in a file's code | harness; CCEJ3 ruling 6 |
| **`voltd.floor_heterogeneous`** | one group, two rows of noise ratio 4, calibrated model, κ ∈ {0.1, 0.5, 0.9}: mean bracket 0 ± 0.02 c_ℓ on both rows | [P-EK1]; CCEJ1 EJ1-S1 |
| `s.long_gap` (extended) | **autograd** gradients (not only finite differences) at a = d under the double `where` | [P-EK1]; CCEJ1 EJ1-m1 |
| **`num.slow_decay_semigroup`** | 36,000 fp32 frames against one 1-h step, every learned rate above the floor, within 10⁻³ relative; failing tensors keep fp64 or Kahan | [P-EK1]; CCEJ1 EJ1-m2 |
| **`expm.deep_leak`** | the deepest column's loss within 1 % of the fp64 reference at Δt = 0.1 s and r = r_max | [P-EK1, P-EK5]; CCEJ2 K2 |
| `expm.fixed`, `expm.grad`, `expm.semigroup` | EJ1's names | EJ1 |
| **`coupling.ej2`** | v6's hosted coupling equals EJ2's lines bit for bit (ten groups) | [P-EK1]; CCEJ1 EJ1-m3 |
| **`coupling.saved_bytes`** | saved bytes per step ≤ 1.1 × packed Σ | [P-EK1]; CCEJ2 K3 |
| **`coupling.inverse_isolated`** | under `inverse_grad = self`, no gradient of the main NLL reaches R | [P-EK2]; CCEJ2 on EJ2 |
| **`coupling.stash_ring`** | under `partner_maps = per`, a tag change at a host boundary flushes open ring moments; stash–restore bit for bit | [P-EK2]; CCEJ2 on EJ2 |
| **`coupling.j1_order_free`** | J1's two seat writes give the same result in either order at every level | [P-EK2]; CCEJ1 EJ2-m4 |
| **`coupling.writers_each`** | C_max sequential rank-1 steps equal the block update (identity 4) | [P-EK2]; CCEJ1 EJ2-m1 |
| `coupling.lattice_reduces` | EH1-C/slot as EJ2's lattice with flags set | CCEJ2 |
| `coupling.*` (EJ2 §4.3) | `group_kalman`, `masked_coverage`, `ei3_equal_masks`, `j1_sequential`, `gap_exact`, `pd`, `nan_filters`, `autocast`, `reset_birth_only`, `stash_aging`, `swap`; `inverse.self_grad`, `inverse.k4_mask`, `inverse.alive` | EJ2 |
| **`reading.shared`** | EJ2's (xR) and EJ4's (3·i) call one function at one d; one pairing term | [P-EK2, P-EK4]; CCEJ1 J-b, CCEJ3 §5.2 |
| **`pp.nonarrival_restart`** | with ∅ forced on a synthetic stream, `pp_starts = events` equals brute-force Bernoulli | [P-EK3]; CCEJ1 EJ3-S1 |
| **`pp.dropout_neutral`** | dropout frames contribute a factor 1 to the telescoped likelihood | [P-EK3]; CCEJ1 EJ3-m1 |
| **`host.ev_share_unbiased`** | the event-row target's linear average equals the Bernoulli share | [P-EK3]; CCEJ1 EJ3-m2 |
| **`host.marks_causal`** | the present marks in x are computed from frames ≤ t only | [P-EK1]; CCEJ3 ruling 4 |
| `ct.*`, `pp.discrete_exact`, `host.ev_rows`, `host.ev_score`, `host.ev_nograd_target`, `host.forecast_only`, `host.nonarrival_mask`, TE4′, TE9′, TE14′–TE17 | EJ3's names | EJ3 |
| **`order.nest_1plus`** | `order = 1+` with W_⋄ = Π_⋄ = 0 equals order 1 bit for bit | [P-EK4]; CCEJ1 EJ4-S1 |
| `inv.*`, `order.nest_2plus`, `p3.ctx_inverse`, `key.nest_encoder`, `probe.diag_only`, TI8a–TI8e | EJ4's names | EJ4 |
| **`mom.mask_scale`** | h's input variance equal within 5 % at 40 % masked rows | [P-EK5]; CCEJ1 EJ5-m1 |
| **`chaintd.passive`** (a log, not a gate) | min over a frequency grid of Re[ωᵀ(iνI − L)⁻¹b] per row group at each gate checkpoint; chain × td under `sum` or `learned` reported "not certified" where negative | [P-EK5]; CCEJ1 EJ5-m3 |
| `chain.ej5` | v6's hosted chain equals EJ5's lines (momentum line (2) both halves) | [P-EK1] |
| `chain.*` (EJ5 §10), `guard.chain_*` | EJ5's names | EJ5 |
| `guard.*` | R1–R10 and §7's rows | harness |
| `iter.partner_changes` | the count that decides §6.3's training contrast | harness |
| `det.drift`, `det.bitwise` | EJ1's training-time drift check; bit-for-bit tests under deterministic algorithms | EJ1; v9 |

### 9.2 Gate prerequisites per new field (a gate whose prerequisites have not passed does not run)

| Field | Prerequisites |
|---|---|
| Coupling (g3, N3) | `coupling.ej2`, `coupling.saved_bytes`, `coupling.reset_birth_only`, `coupling.inverse_isolated`, `data.nan_free` on fp64; [P-EK2] `coupling.j1_order_free`, `coupling.writers_each`, `reading.shared` where the inverse arm runs |
| Events (g4, N4) | `pp.discrete_exact`, `pp.nonarrival_restart`, `pp.dropout_neutral`, TE9′, TE14′; hosted: `host.*`, `host.ev_share_unbiased`, `host.marks_causal`, `rows.ev_var_unscored` |
| Model of the other (N5) | `order.nest_2plus`, `order.nest_1plus` [P-EK4], `p3.ctx_inverse`, `inv.*` alive conditions; join: `key.nest_encoder`, `guard.ej4_doors`, `reading.shared` |
| Chain (N6) | `chain.ej5`, `expm.deep_leak`, `expm.fixed`, `mom.mask_scale` [P-EK5], `guard.chain_dt` |
| Every field | `gap.blind_limit`, `rows.no_place`, `p3.fidelity_rule`, `guard.*` for its routes |

---

## 10. Rule A v10: the only rule for any arm choice by data

Applies to every architecture arm a file chooses by comparison, and only to those; **it decides no switch.** Principle-3 arms are outside it (§8).

### 10.1 The complete list

| Entrant | **Chosen by Rule A** (values; tie-break on a null, engineering, labelled) | **Not in Rule A** (fidelity, calibration, timing or memory; or reported only) |
|---|---|---|
| v5/v6 map | C/slot against C (as v9); R-off; R = 2; `za_floor` {predictive, model} (tie: `running`-equivalent `predictive`); `clock` {none, bracket} (tie: none) | `hold_stat` (fidelity); z_f form, reference, scale (calibration); `guard_slices`, B, checkpoint structure (memory); `expm_path` (numerics); `two_rate`, `read_between` (test paths); `kappa_turn` (reported); **`gap_carry = blind` (compared by Rule A's machinery; changes a label only, §3.4)** |
| EH2, EH3, EH4, EH5-V, EH5-P | v8's lists and tie-breaks (kept) | as v9 |
| **Coupling (EJ2)** | `cov` {full, diagonal} (tie: diagonal; claim 2 then fails, reported); `cov_per` {group, person}, **with EJ2's eligibility condition fixed before any run** (person eligible only if mean z² per person × validity class on frames ranked by masked share is in [0.8, 1.25]) (tie: person, the simpler); `lag_basis` {real, rotating} (tie: real); **`pull_form` {sf, rw}** (tie: sf); **`key` {regressor, simplex}** (tie: simplex, the nesting, labelled "claim 1 not shown"); **[P-EK2] `writers` {pooled, each}** (tie: pooled, labelled "exact to the logged spread") | **`regressor` {projection, inverse} (fidelity, §8)**; `aux_coupling`, `rate_input`, `record_ctx`, `inverse_grad = both` (reported); `cov_per = bin`, `pull_form = info` (test only); **κ̂_coupling > 2.5 swap (a cut step, §12.2, never Rule A)** |
| **Events stand-alone (EJ3)** | `jump`, `rho_state`, bank (tie: first-listed) | `pp_exposure` (calibration); `mark_grad_every` (timing); `mark_grad`, `pp_starts`, `gate_marks`, `rate_input`, r_∅ = ¼ s⁻¹ (reported); **`self_nonarrival` (reported, outside every switch) [P-EK3]** |
| **Events hosted (J2)** | **`writer_times` {all, events}** (tie: all, EH1's) | as stand-alone; the target form (calibration of `host.ev_share_unbiased`) [P-EK3] |
| **Model of the other (EJ4)** | α_s {0.1, 1}; `inverse` {learned, bayes} (tie: learned); **`order` as a chain 1 → 1+ → 2+ [P-EK4]**: 1+ against 1 (capacity; tie: 1), then 2+ against 1+ (perspective; tie: 1+), labelled so; as written (until EK4 lands) {2+, 1} (tie: 1, "nested null"); K {16, 1} (tie: K = 1, "one inverse"); **`psi_q` {learned, mean}** (tie: mean); `read_mix` {sum, gen} (tie: sum) | **`ctx_other` (fidelity, §8)**; order 2, `psi_q = mosaic`, `init = random`, `reseed = off`, `prec_write = raw`, `inverse_grad = both`, `untied` (reported); `z_bound`, b, K collapse (alive condition) |
| **`key = inverse` join** | **`key` {encoder, inverse at χ = 1}** (tie: encoder, nested); **`key_inv` {full, resp}** at gate scale (tie: full) | **χ = 0 with `ctx_other = inverse` (fidelity, §8)** |
| **Chain (EJ5)** | m {4, 6, 8}; `readout` {top, sum, learned}; `coupling` {free, reciprocal} (both reported on a tie); momentum {off, on}; `mom_bias` {off, on} — ties by EJ5's simplicity order (S < m = 4 < 6 < 8; `sum` < `top` < `learned`; off < on); **`gap_rates` {context, static}** (tie: context, which nests S), **labelled "chosen at the raw clock only; not a reading of `own.time`"** | **`gap_rates = leak_only` (reported beside, never adopted) [P-EK5]**; r_max (alive check); `expm_impl`, `floor_scope`, `rate_bound` (test paths); segments, B (memory); probes (logs) |

### 10.2 Cells

- **𝒞₀ = innovation level (5) × [keep unset × (pull, floor) cell (5) ∪ keep set × budget (3) × criterion (2) × (pull, floor) cell (5)] = 175**, never pooled over the (pull, floor) cell, the floor level or the keep criterion (kept).
- **Extended by an entrant's own operator dimension, never pooled:**

| Entrant | Extension | Cells | f on keep-unset / keep-set cells |
|---|---|---|---|
| map family, coupling, model of the other, join | none | 175 | ⅛ / 1/16 |
| EH2, EH3 | × `cause_birth` {learned, erase, overlay at 10⁻³, 1/16, ¼, 1} | 1,050 (EH2's arms at gate scale) | as v9 |
| EH4 | × hold {off, on} | 350 | as v9 |
| **Events stand-alone** | **× `nonarrival` {off; on, present; on, session} (replaces v9's exposure × 2)** | **525** | **⅛ / 1/16** (v9's ¼ / ⅛ for a full pass ≤ 0.04 GPU-h, halved) |
| **Events hosted** | **× `nonarrival` hosted {unwritten; written, masked; written, zeros}** | **525** | **1/16 / 1/32** |
| Chain | × `write_depth` {top, all, learned}, **scored per `readout` at the gate** [P-EK5] | 525 | 1/16 / 1/32 |

- **Pooled inside a cell by the shared draw** (kept): keep level code, `keep.decay`, hold (except where a file adds it), implementation sub-rows (`hold_stat`), store codes. **Strict-K4 streams are outside the cells; the K4 flip check (§10.4) covers them.**
- **Coupling:** keep cells other than `keep.decay = ages` are scored and labelled "not comparable in EJ2".
- **Entrants that cannot represent pull off** (EH5-P; EJ4 on z) report cell-1 cells "not representable" and are scored on the other 140.
- **On CCEJ2's "≈ 190".** The base grid does not grow: no new dimension applies to every entrant. What grows is (a) the list of choices (§10.1: eleven choices added across EJ2, EJ3 hosted, EJ4 and the join, EJ5), and (b) two entrants' extensions (events × 3 in two placements). The exact figures are in the table; the pricing uses them (§11.3).

### 10.3 Steps (v9's, kept; changes marked)

1. Eligibility as each file states (**coupling `cov_per`: EJ2's calibration condition**).
2. Cells pre-registered before the full runs (§10.2).
3. Evaluation by replication on a pre-registered fraction of the `eval_disjoint` dev chains with k ≥ 2, the same chains for every cell, arm and seed (paired). Gate-scale choices use the gate's own evaluation, labelled "gate scale".
4. MDD per cell from the gate's paired per-stream variance; a cell whose MDD exceeds step 6's margin is "underpowered" (scored, unable to flip).
5. A sign flip counts only if significant: simultaneous max-|t| bootstrap intervals over the powered cells of that comparison (2,000 resamples), at α/k.
6. Global margin: better by more than max(2 × the across-seed SD, the bootstrap 95 % half-width), 3 seeds per arm where booked, and no powered cell with a significant flip.
7. Comparison order: EH5-P's (kept); **EJ4's order chain 1 → 1+ → 2+**; others k = arms − 1 in the file's order.
8. Outcomes: winner; level-dependent (every arm kept, reported per cell); null at every powered cell → the labelled tie-break (§10.1).
9. **[v10] The K4 flip check (§10.4)** on every winner from step 8.
10. Label-permutation check (200 permutations; the false-positive rate printed beside each result) (kept).
11. Seeds the rule needs are booked and never cut (§10.5).

### 10.4 The K4 flip check (pre-registered; no training cost; chooses no K4 reading) (CCEJ3 serious, ruling 12)

**The problem.** Rule A's cells are scored on D172 streams; every arm is therefore chosen under one reading and run under whichever reading the operator sets. That tilts every arm toward D172 without deciding any reading.

**The check.** For every arm choice that Rule A resolves (a winner w over its runner-up r, at full or gate scale):
1. **Readings scored:** the six drawn readings **D172, (i), (ii-a), (ii-b), (iii)-kept, (iii)-excluded**, each set on the same dev chains in turn (`k4.flip_check`). D172 is one of the six, not a reference. Within a reading, the K4 sub-rows (`k4_write` per group at shares (0.4, 0.2, 0.4), `k4_scope`, `k4_words_input`) are pooled by the shared draw, as keep level codes are pooled in a cell.
2. **What changes between readings:** only the K4 row of the dev streams, so only what the trained model writes. **The evaluation target is identical at every reading** (both people's futures, unclipped, L_pred at 2–30 s on k ≥ 2), since a reading governs credit in writing, never what is forecast.
3. **What is pooled:** the 𝒞₀ cells, by the shared draw, at f = ⅛ (map and hosted entrants), ¼ (events stand-alone). A reading whose paired MDD exceeds the global margin is "underpowered at this reading", printed.
4. **Test:** paired differences d_ρ = L(w) − L(r) per reading ρ, all seeds; simultaneous max-|t| bootstrap over the six readings (2,000 resamples, streams resampled), at α/k with k the choice's comparisons.
5. **Outcomes, symmetric in the readings:**
   - **no significant opposite sign under any powered reading** → the choice stands, printed "checked under all six K4 readings", with each reading's d_ρ and power;
   - **a significant opposite sign under any reading** (D172 included, should a strict reading's sign be the stronger) → **"reading-dependent: both kept"**: both arms stay in the code base, each reported under each reading; the arm that runs live is the one whose sign holds under the reading the operator sets, which this harness does not set;
   - underpowered readings are printed and cannot flip.
6. **Bias-run context:** strict readings are trained only on streams born in the K4 phase (the last 20 %), which can make them look costlier (CCEE3). Every flip is printed beside the bias run's d_ρ (K4 drawn from step 0), where the bias run exists for that entrant; a flip that vanishes there is labelled "phase-dependent".
7. **What it never does:** name a reading as reference; weight readings by prevalence; change K4 shares, phase, draws or any K4 level; feed any loss. Its output is a label on an arm choice.

**Cost:** evaluation passes only: per full-scale choice ≈ 2 arms × 3 seeds × 6 readings × f ≈ 4.5 full-pass equivalents (≈ 0.2–0.5 GPU-h data-centre on map entrants; ≤ 0.05 on events stand-alone). Per set ≈ +0.6–1.6 for the map families (inside E₃′) and +0.1–0.3 per new-field block (the "flip" lines of §1).

### 10.5 Seeds per choice

| Choice | Seeds booked (files as written) | Scale | v10 |
|---|---|---|---|
| map C/slot against C | 3 each | full | never cut |
| EH5-P C, K, F | 3 each | full | never cut |
| **Coupling `cov_per`** (group against person) | full set: main ×3, lean ×3; **lean set: person ×3, group at the gate only** | full / gate | full set never cut; in the lean set the choice is at gate scale, labelled |
| Coupling `cov`, `key` (J1), `pull_form`, `lag_basis`, [P-EK2] `writers` | gate (diagonal ×1 at full) | gate | labelled tie-break, MDDs stated |
| **Coupling `regressor`** (fidelity) | inverse ×3 (full set); ×1 (lean set) | full | reported under §8; never cut alone |
| Events `jump`, `rho_state`, bank; hosted `writer_times` | gate (main ×3 full) | gate | labelled tie-break |
| **EJ4 `order`** | 2+ ×3, 1 ×3 (EJ4); **1+ ×3 [P-EK4] (+3 runs, §11.4)** | full | never cut where the order chain is booked |
| EJ4 `inverse`, K, α_s, `psi_q`, `read_mix` | gate | gate | labelled tie-break |
| **Join `key`** (encoder against inverse at χ = 1) | χ = 1 ×3 against EH1-C (booked in P1) | full | never cut |
| **Join χ / `ctx_other`** (fidelity) | χ = 0 + `inverse` ×1 | full | reported under §8 |
| **Chain momentum** | 3 off, 3 on (EJ5 booked the third) | full (full set) / gate (lean set, labelled) | never cut in the full set |
| Chain m, `readout` × `coupling`, `mom_bias`, `gap_rates` | gate | gate | labelled tie-break |
| `gap_carry = blind` (label only) | P1: 1 full run; new fields: gate | full / gate | never cut |

### 10.6 Familywise error (v9's statement, kept)

Per comparison ≤ α/k over powered cells; per arm-choice family ≤ α = 0.05; across families not controlled jointly; the number F of families is listed at the freeze, expected false flips ≤ 0.05·F, the permutation check's rate beside each. Families v10 adds where a set holds the block: coupling 6 (with `writers`), events hosted 1, stand-alone 3, model of the other 6 (the order chain counts 2), join 2, chain 6. The K4 flip check is not a family (it can only add a "reading-dependent" label, never a winner).

### 10.7 The 55-cell rung (kept as a cut step only)

𝒞₀ at 55 cells (keep-set cells pooled over the (pull, floor) cell) is used only if the cut order reaches it, labelled "keep-set cells pool the (pull, floor) cell; split reported", with the gate-scale floor-flip check. The entrants' extensions (× `cause_birth`, × hold, × `nonarrival`, × `write_depth`) are never pooled, even at the rung.

---

## 11. Budget, the home card, and κ̂

### 11.1 The hardware factor κ, and κ̂ on the real data path (v9 §12.1 kept; measurement corrected)

v9's assumption stands: **κ = 1.6 central, 1.3–2.0, for a 4090- or 3090-class card**, argued from published bandwidths (state traffic 30–100 % of step time). Type-specific expectations stated by the files: coupling main ×1.5–2.5 (fp64 traffic; B = 48 at home, × 1.15), chain ×1.5–2.0 (central 1.75; state traffic 179 MB per step). Lower-bandwidth 24-GB cards fall outside the range, and the plan is restated from phase 0.

**What phase 0 measures (v10):**
- **`perf.card_timing` on the real iterator** (CCEJ2 K7): the harness's actual loader and life iterator (65 channels × 2 people × 600 frames × B per step, lives of 4–40 interactions), **session cache warm, NVMe as installed**, per run type; ten minutes of sustained load; median of three 200-step windows; compilation excluded.
- **Reported per run type:** κ̂_type = measured hours per epoch ÷ the table's central hours per epoch; **the GPU-busy share** (kernel time ÷ wall time); **the iterator stall share** (time the step waits on data); fp64 latency of both fp64 paths with the gap path exercised (a gap step forced in the segment).
- **If the iterator stall share exceeds 10 %**, it is an engineering fault (cache, worker count, pinned memory), fixed and re-timed before the freeze; κ̂ is the figure after the fix. The plan never budgets a stall that phase 0 could remove.
- Every block is restated as Σ (table hours × κ̂_type); the card plan, in hours and days, is printed and reported to the operator **before the pre-registration freeze**. Nothing is cut by phase 0.
- Cost: ≈ 0.5–1.0 GPU-h (inside H; more than v9's 0.3–0.6, because the real iterator is warmed and the fp64 paths are exercised). CCEJ2 estimates phase 0 as a whole at about 6 home-card hours.

### 11.2 Per-epoch figures and peaks (the files'; data-centre class)

| Entrant | B | h per epoch, data-centre | Home (× 1.3–2.0 unless stated) | Peak |
|---|---|---|---|---|
| v5 map S; C; C/slot; A0 | 64 (48) | 1.8–3.1; 3.0–5.1; 2.1–3.6; 4.8–8.6 (+15 % at 48) | × κ | §3.1 |
| EH2; EH3; EH4-C, N1-C; EH5-V; EH5-P | as v9 | as v9 | × κ | as v9 |
| **Coupling main (ten groups)** | 64 → 48 at home | **4.0–7.0** (+≈ 8 % packed-Σ backward [P-EK1]) | **× 1.5–2.5, × 1.15 at B = 48** | 16.4–19.2 GiB alloc. |
| Coupling lean; inverse (lean Σ); diagonal; static | 64 | 2.8–4.8; 3.0–5.2; 2.4–4.2; 2.0–3.5 | × κ | 9–13 GB |
| **Events stand-alone** | 128 | 1.26–2.52 (second backward × 1.7); ≈ 1.0–2.0 at `mark_grad_every = 4` | × κ | ≤ 12 GB |
| **Events hosted (C + channels)** | 64 | **4.9–8.4** | × κ | 13–14 GB |
| **Model of the other** | 64 | 1.5–3.0 (× 1.4 for `inverse = bayes`) | × κ | 4–8 GB |
| **`key = inverse` join** | 64 | 3.2–5.4 | × κ | ≈ 11.8–16.0 GiB |
| **Chain m = 6** | 64 | **4.0–8.9** (EI6's 3.6–7.4 × 1.12–1.20 for the exponential) | × 1.5–2.0 (1.75) | 12.5–14.5 GB |
| Chain × td | 64 | ≈ chain (conditional run) | × 1.5–2.0 | 11–14 GB |

### 11.3 Blocks, re-priced (data-centre, low–high (central); home central at 1.3 / 1.6 / 2.0)

**H10: harness items in every set** — v9's H (10.4–20.5) + κ̂ on the real iterator with both fp64 paths (+0.2–0.4) + v10's new tests (§9.1, +0.3–0.6): **10.9–21.5 (16.2); home 21 / 26 / 32.**

**E′: evaluation** — v9's E + the K4 flip check on map families (+0.6–1.6) + the gap-blind arm's passes (+0.2–0.5): **E₃′ 10.4–20.5 (15.5), home 20 / 25 / 31; E_B′ 15.9–32.2 (24.1); E₄′ 16.5–33.2 (24.9).** New-field blocks carry their own evaluation in the files' figures, plus "flip" +0.1–0.3 (0.2) per block.

| Block | Files as written | **CCEJ2's re-price** (central) | v10 additions | **v10 block** | Home central 1.3 / 1.6 / 2.0 | Days at 1.6 |
|---|---|---|---|---|---|---|
| **P1** map family on v5, store gated | EJ1 P1 v5 38.9–71.5 (55.2) | — | **gap-blind arm: one gate and one full run of EI1-C, +3.0–4.0** [P-EK1 hosts] | **41.9–75.5 (58.7)** | 76 / 94 / 117 | 3.9 |
| P1 lean | v9 35.2–64.7 + EJ1's +0.9–2.0 | — | + blind 3.0–4.0 | 39.1–70.7 (54.95) | 71 / 88 / 110 | 3.7 |
| P2 EH2 inside the map; P3 EH4-C pair (lean); P4 EH5-P (lean); P5 EH3 (+0.5–1.0 eval); S store tier | as v9 | — | — | 30.6–54.8 (42.7); 16.2–29.6 (22.9) [5.5–9.9 (7.7)]; 26.0–54.4 (40.2) [16.5–34.9 (25.7)]; 10.3–19.3 (14.8); 22.5–41.0 (31.8) | 56/68/85; 30/37/46 [10/12/15]; 52/64/80 [33/41/51]; 19/24/30; 41/51/64 | 2.8; 1.5 [0.5]; 2.7 [1.7]; 1.0; 2.1 |
| **N3 coupling, full** (main ×3, lean ×3, inverse ×3, diagonal, static, long run) | EJ2 ≈ 40–71 (56) | **56** (v9: 40.4) | the gap-blind gate arm is priced in §11.4 (+0.3–0.6) | **40–71 (56)** | 73 / 90 / 112 (main arm's κ higher, §11.1) | 3.7 |
| **N3-lean** (lean ×3, inverse ×1, static ×1; main, J1, diagonal at the gate) | EJ2 ≈ 17–30 (23) | **23** | as above | **17–30 (23)** | 30 / 37 / 46 | 1.5 |
| **N4 events, both** | EJ3 standalone 13.8–27.3 (20.5) + hosted 18.1–31.2 (24.5) | **45** (v9: 24.2) | `nonarrival` × 3 passes (inside EJ3's evaluation as written) | **31.9–58.5 (45.0)** | 58 / 72 / 90 | 3.0 |
| N4s stand-alone; N4h hosted | as left | 20.5; 24.5 | — | 13.8–27.3 (20.5); 18.1–31.2 (24.5) | 27/33/41; 32/39/49 | 1.4; 1.6 |
| **N5 model of the other, both** | EJ4 standalone 29–56 (42) + join 20–35 (28) | **70** (v9: 44.3) | [P-EK4] order 1+ (§11.4) | **49–91 (70)** | 91 / 112 / 140 | 4.7 |
| N5s; N5s-lean; N5k join; N5k-lean | 29–56 (42); 15–29 (22); 20–35 (28); 12–21 (17) | 42; —; 28; — | — | as left | 55/67/84; 29/35/44; 36/45/56; 22/27/34 | 2.8; 1.5; 1.9; 1.1 |
| **N6 chain, full** | EJ5 46–92 (67) | **82** (78–85; v9: 71.8) | Rule A momentum × `write_depth` (per `readout`) passes: +5.6–18.0 | **51.6–110.0 (82.0)** | 107 / 131 / 164 (κ_chain 1.75: 144) | 5.5 |
| **N6-lean** | EJ5 18–36 (27) | **35** (v9's lean, re-priced) | momentum at gate scale, labelled | **22.0–48.0 (35.0)**; EJ5's own 27 shown beside | 46 / 56 / 70 (1.75: 61) | 2.3 |
| **g3** coupling gate (whatever the set, unless N3 is in it) | v9 2.8–5.0 | — | — | 2.8–5.0 (3.9) | 5 / 6 / 8 | 0.3 |
| **g4** events gates, both (unless N4 is in the set): stand-alone gate 2.0–3.8 + hosted gate 2.9–5.0 + phase 0 0.4–0.6 | EJ3 | — | — | **5.3–9.4 (7.35)**; g4s alone 2.4–4.4 (3.4) | 10 / 12 / 15 | 0.5 |
| optional gates: model of the other (join gate 1.3–2.1); chain (lean gate ≈ 2.9–6.1) | EJ4; EJ5 | — | — | 1.3–2.1 (1.7); 2.9–6.1 (4.5) | 3; 7 at 1.6 | — |

### 11.4 Pending EK changes, priced as deltas (estimates from the EJ files' per-epoch figures; not in §1's sums)

| Pending | Where it costs | Data-centre delta |
|---|---|---|
| [P-EK1] packed-Σ custom backward (one code path for every fp64 Σ step) | coupling steps, ≈ +8 % on main, ≈ +3–5 % on lean runs | N3 +1.0–1.7; N3-lean +0.5–1.2 |
| [P-EK1] slow-decay fallback, only where `num.slow_decay_semigroup` fails | slow tensors in fp64 or Kahan | P1 +0–2.0 |
| [P-EK2] `writers = each` (≤ 4 sequential rank-1 Σ steps where several moments close) | coupling steps | N3 +1.2–4.5; N3-lean +0.5–2.0 |
| [P-EK2] J-a, coupling of change timing (a gate arm) | coupling gate | +0.5–1.0 where coupling and events are both in a set or gated |
| [P-EK3] ∅ as a censored boundary; dropout neutral; share or log-rate target | scoring only | ≈ 0 |
| [P-EK3] ∅^∘ reported arm; the join `events = channels` + `key = inverse` gate | gates | +0.13–0.25; +0.6–1.0 |
| [P-EK4] `order = 1+` (main and two seeds) | N5s only | +4.5–9.0 |
| [P-EK4] ψ ≤ F̄; the unclipped Jacobian log; re-priced join peak | — | ≈ 0–0.1 |
| [P-EK5] `leak_only` gate arm; `write_depth` per `readout` scoring | N6, N6-lean | +0.5–1.0; +0.2–0.5 |
| [P-EK5] fused doubling kernel | may lower κ_chain (measured, not assumed) | ≤ 0 |
| The gap-blind gate arm in each new-field block in a set (§3.4), where its file does not yet list it | one gate run per block | +0.3–0.6 per block |

**Per set:** CCEJ1's +1.9–7.1; CCEJ2's +2.2–7.7; CCEJ3's +2.5–7.0 (about 0.5 day or less at κ = 1.6 in each). They are added at the freeze once the EK files and their critics confirm them.

### 11.5 Reserve (each file's own triggers; v9's list kept)

v9's reserve (≈ 15 GPU-h data-centre, ≈ 24 at κ = 1.6) and trigger list are kept, plus: EJ2's per-step Cholesky fp32 form for the main arm if κ̂_coupling > 2.5 (engineering fallback, re-timed); EJ4's `inverse = bayes` full run if it beats `learned` at the gate by more than the GRU's seed spread (+2.1–4.2); chain × td's conditional full run (+4.0–8.9) if its gate shows a significant flip against td-spread. Restated from κ̂ in phase 0.

### 11.6 Reconciliation with the record

| Source | Its figure | v10 | Difference and why |
|---|---|---|---|
| v9 (EJ6) | A 155.2; A+ 170.0; B 181.1; C 189.6; D 204.8; N3 40.4, N4 24.2, N5 44.3, N6 71.8 | A 167.2; A+ 182.1; B 193.2; C 201.7; D 216.8; N3 56, N4 45, N5 70, N6 82 | sets +12.0–12.1 (§1.3); blocks per CCEJ2 |
| CCEJ1 | 151.4 (107.3–195.5); home 197 / 242 / 303 | 163.7 (116.2–212.0); 213 / 262 / 327 | +12.3 (§1.1) |
| CCEJ2 | ≈ 218 (217.5); ≈ 350 (283–436); 14.6 days | 222.1 (158.0–287.4); 355; 14.8 days | +4.6, with a double-counted g3 removed (§1.1) |
| CCEJ3 | ≈ 170; ≈ 270–280; 11–12 days | 207.8 (199.8 at EJ5's 27); 332 (320); 13.9 (13.3) days | the swap arithmetic (§1.1), then +11.3 |
| EJ1 | P1 v5 38.9–71.5 (55); first wave ≈ 170 | P1 58.7 with the blind arm | +3.5 blind arm |
| EJ2 / EJ3 / EJ4 / EJ5 | 56 (23) / 20.5 + 24.5 / 42 + 28 / 67 (27) | 56 (23) / 45 / 70 / 82 (35) | chain: Rule A's passes (CCEJ2); lean chain at CCEJ2's 35, EJ5's 27 shown beside |

---

## 12. The cut rule: trigger, order, and what is never cut (engineering; fixed)

### 12.1 The trigger (v9's, with T1 on the real data path)

- **Before the first full run, nothing is cut.** Phase 0's κ̂_type restates every block and the calendar; the operator sees the restated plan before the freeze; the gates run as planned.
- **Armed after the first full run of the run order completes** (the map family's C/slot, §13 step 9a; in every set and never cut).
- **It fires if either holds, checked after each completed full run:**
  - **T1 (timing):** the measured wall-clock time per epoch of a completed run type exceeds **1.3 × κ̂_type × the table's top** for that type. **Both sides are on the real data path** (κ̂ from `perf.card_timing` on the real iterator), so they compare like with like; if the run's iterator stall share exceeds phase 0's by more than 10 points, it is logged as an iterator fault, fixed, and T1 is evaluated on the next run of that type.
  - **T2 (calendar):** spent hours + the remaining runs' hours (each at its measured rate where a run of that type has completed, else at κ̂_type × the table's central) exceed the **budget**: the operator's stated budget for the wave in days or GPU-hours, if he gives one; otherwise the chosen set's restated card-plan high figure.
- When it fires, the cut order is applied one step at a time until T2 no longer holds, re-checked after each step. Every step taken is logged with the projection that triggered it, reported to the operator, open to his override; it asks him nothing.

### 12.2 Cut order (by run type through step 9; step 10 a pre-registered rule)

1. **κ̂_coupling > 2.5 swap** (CCEJ2 on EJ2, objection 4; only where N3 full is in the set): the lean arm (`cov_per = person`) becomes the home main arm; the ten-group arm keeps its gate cells and moves to the second wave, labelled; EJ2's fp32 Cholesky fallback is tried first if phase 0 timed it below 2.5.
2. **Non-decisive full runs to gate scale:** EH5-P's N-full, N-count-off, L = 1 matched run; EH2's prior-only; **coupling's static and diagonal full runs**; **events' `events = frames` and λ_PP = 0 full runs** (N-H and the GRU-hazard comparator stay); **EJ4's order 2, the 1.06-M arm and `inverse_grad = both`**.
3. **Baseline extras:** the GRU's long run; WST's full run (TXL stays).
4. **EH5-P's extras-off run** to gate scale.
5. **Seeds no rule needs:** the better-GDN seeds (to trigger); EH5-P's N-plain seeds; **the coupling inverse arm's seeds beyond one, together with the projection arm's to the same count** (§8 rule 7); **EJ4's χ = 0 run and χ = 1's seeds beyond those the join's `key` choice needs are cut together, never one form alone.**
6. **Rule A's grid from 175 to the labelled 55-cell rung** with the gate-scale floor-flip check (extensions never pooled, §10.7).
7. **Rule A's replication fraction halves once,** MDDs recomputed and stated. **The K4 flip check's fraction halves with it,** underpowered readings printed.
8. **Paired long runs to half an epoch** (map S with EB1; EH2 with `cause_per = bin`; EH5-P's; the coupling's), **except the events and chain long runs, which stay at half an epoch at least** (decisive for claims older than a minute).
9. **Lean forms, block by block,** lowest-ranked by step 10's count first, new-field blocks first among equals: N6 → N6-lean; N5 → N5s-lean and N5k-lean; N3 → N3-lean; N4 → N4h only (stand-alone to its gate); then P3 → P3-lean; P5 → P5-lean; P4 → P4-lean; P1 → P1-lean (P2-lean is reached at step 2).
10. **If the set still exceeds the budget, one pick moves to the second wave:** the pick with the **fewest first-wave picks among the three critics of the latest completed critique round at the freeze** (EK's critics will supersede EJ's); ties to the larger central cost; further ties to the pick later in the run order. **The map family (P1) is never moved.** Labelled "engineering". *On round EJ's critiques, for illustration only:* P1 and EH2 three picks each; coupling lean two (CCEJ1, CCEJ2); EH4-C pair, EH3, events hosted, the `key = inverse` join and the chain lean one each; EH5-P, events stand-alone, the model of the other stand-alone and the full coupling and chain none. Among the ones, by central cost: chain lean (35.0) first, then the join (28.0), events hosted (24.5), EH4-C pair (22.9), EH3 (14.8). Any pick with no first-wave picks moves before any with one.

### 12.3 Never cut

Phase 0 (with κ̂ on the real iterator); the bias run; every-level evaluation (one pass per run); the cross-family slice at (pull, floor) cells 1 and 2; the band's scoring and the carry re-passes; EH2's `cause_per = bin`; every `cause_birth` level, the four overlay points and the diagnostic cell; every cell of the joint (pull, floor) row; every `write_depth` code (scored per `readout`); **every `nonarrival` level**; **the K4 flip check** (its fraction may halve at step 7, never to zero); **the gap-blind arm** (its label rests on it); the seeds Rule A needs (§10.5); EH4-C's band-off gate run; the fidelity log and the route-share passes; the two new-field gates (g3, g4) and every gate's prerequisites; the gap-chunk gradient log; **one seed of each form of every Principle-3 pair in the set**.

---

## 13. Run order, in one list (engineering, fixed)

1. **Phase 0.** Every test of §9 for every entrant in the set and for the gated new fields; `perf.card_timing` on the real iterator (κ̂_type, GPU-busy and stall shares, both fp64 paths); `mem.phase0` on reserved memory with `mem.display_guard`; `mem.buckets_captured`; `det.bitwise`; `iter.partner_changes` (which settles §6.3's training contrast). **Output: the card plan restated in both columns; nothing cut.**
2. **GRU gate** (fixes β; two seeds for the borrowed SD of gate-scale choices).
3. **EH5-P's gate** if P4 is in the set.
4. **The map family's gate** (v5 → v6), then the **hosted smokes**: cause, vol, td-V, td-C slot and delta, vol × td, cause × td, coupling, chain, `key = inverse`, `events = channels`, the gap-blind arm.
5. **After C/slot passes:** EH2's gate and EH4's C-pair gate; after both: EH3's gate if P5 is in the set.
6. **The store gate after C passes,** timing the LU and the buckets.
7. **General baselines' gates; the new-field gates, whatever the set** (a gate whose prerequisites (§9.2) have not passed does not run; it is reported "not run: repair pending", and its field takes no second-wave slot until it has run):
   - **coupling's hosted gate** (g3, unless N3 or N3-lean is in the set);
   - **events: the stand-alone gate and the hosted gate** (g4, unless N4, N4s or N4h holds that part);
   - **the model of the other's gates and the chain's gate only if they are in the set**.
8. **Pre-registration freeze:** Rule A's list, cells, f, stream counts and MDDs; the K4 flip check's readings and fractions; κ̂_type; the budget for T2; the fidelity rule; the cut rule's critic counts; the pending deltas that have landed (§11.4); written to the run log before any full run.
9. **Full runs:** (a) **the map family's C/slot** (the first full run; arms the trigger) → GRU → the map family (C, S, GDN-κ, the better GDN, EB1, ν = ∞) → **the gap-blind arm** → the bias run → EH2 (EH2, `cause_per = bin`, no births, prior-only) → EH4's pair → EH3 → EH5-P → **new-field blocks in the set, hosted before stand-alone:** coupling (shares the map's equal-parameter C/slot runs) → **`key = inverse` join** (shares EH1-C) → chain (EH1-S is its nesting) → **events hosted** → events stand-alone → model of the other stand-alone → Mamba-2, GDN, TXL, WST. The K4 phase applies to streams born in each run's last 20 %. *Why this order:* decisive and nesting runs before extras; hosted fields after the runs they nest in and share; stand-alone fields after hosted ones (their baselines are the shared GRU and map runs); so a budget that binds late reaches what §12.2 cuts first.
10. Seeds (Rule A's first), then long runs (two-level); Rule A's choices; **the K4 flip check on every choice**; the fidelity reports (§8); the `hold_stat` fidelity decision; the gap-blind labels.
11. **Evaluation** on `eval_disjoint` test after all selection on dev.
12. **Second wave, by the first wave's results** (engineering order; each slot priced in §11.3): the store tier if its gate margin held; **coupling (lean, then full), then events (hosted, then stand-alone), if their gates passed**; any first-wave-eligible pick not in the set (EH5-P; EH4-C pair; EH3); **the `key = inverse` join, then the model of the other stand-alone after `order = 1+` is coded and its gate shows N_eff ≥ 2 and box share ≤ 1 %**; the chain lean after `expm.deep_leak` and `mom.mask_scale` pass; EH5-V; EH4's V pair and EH4-A by trigger. **Substitution (fixed):** v9's (EH2 fails → EH5-P; EH4's pair fails → EH5-P; EH5-P fails → EH4's pair at full form), plus: a new-field block in the set whose gate fails is replaced by the next second-wave slot whose gate passed, in the order above; if two substitutions compete for one slot, the one earlier in this list wins.

---

## 14. Logs (decide nothing)

v9's logs are kept. Added in v10:
- **κ̂_type on the real iterator; GPU-busy and iterator stall shares per run type and per completed full run;** fp64 latency of both paths; `max_memory_reserved` and allocated; the B = 48 fallback and the display guard where taken.
- **The K4 flip check:** d_ρ per reading per choice, power per reading, the bias run's d_ρ beside.
- **The gap-blind comparison** per family per gap decade, with the label it sets.
- **Principle-3 pairs:** the paired loss difference per cell ("the price of the strong form"); route shares s_inv, s_ctx and the remainder; EJ2's his-frame reconstruction residual per group.
- **Coupling:** calibration per person × validity class and level; the AND rule's discarded share per class (EJ2 own objection 2); Σ's trace per group (rw's windup); stash size and switches under `per`; saved bytes per step.
- **Events:** the ∅ rate, A's distribution and the jump at ∅ per `nonarrival` level; censored ∅ boundaries per stream [P-EK3]; KS per type and exposure level; realised rates and overflow per mark; ∅'s timing sensitivity to a one-percentile perturbation of κ^∅ (CCEJ1 EJ3-m3).
- **Model of the other:** N_eff per slot per 1,000 steps; the box's bite per level (printed beside the singular-evening row); the clipped and unclipped Jacobians [P-EK4]; ψ's share at its cap.
- **Chain:** `chaintd.passive`; recovery share per `write_depth` code **per `readout`**; the momentum input's variance by masked share; the couplings' share at r_max; `expm_fixed` squarings and path counts; `gap_rates` per gap decade with the synthetic-gap label.
- **vol × td:** the bracket's mean per row group and, [P-EK1], per row on quiet and loud rows.

---
## 15. Every objection the EJ critics made against EJ6, with its repair in v10

| Critic | Objection to EJ6 (v9) | Repair in v10 | Where |
|---|---|---|---|
| **CCEJ1 EJ6-m1** | three files, three main arms for coupling (v9 "person becomes main"; EJ1 five groups, person the lean main; EJ2 ten groups main, person lean) | **the owner governs:** EJ2's ten validity-class groups main, per person lean, `cov_per` ∈ {group, person} under Rule A with EJ2's calibration eligibility; EJ1's five-group form `group5`, a test path; `coupling.ej2` bit for bit; one-owner table for every hosted line | §2.2, §10.1 |
| **CCEJ1 EJ6-m2** | the `nonarrival` row is an operator dimension of the events cells, missing from Rule A's extension (exposure × 2 listed instead) | events stand-alone and hosted × `nonarrival` (× 3), never pooled, f halved; exposure removed from Rule A (calibration) | §10.2, §6.1 |
| **CCEJ1 EJ6-m3** | new tests for the registry (`voltd.floor_heterogeneous`, autograd at the tie, `num.slow_decay_semigroup`, `pp.nonarrival_restart`, `pp.dropout_neutral`, `host.ev_share_unbiased`, `order.nest_1plus`, `coupling.j1_order_free`, `mom.mask_scale`, `chaintd.passive`), priced inside H | each a registry row with owner and pending mark; gate prerequisites per field; priced in H10 | §9.1, §9.2, §11.3 |
| **CCEJ2 EJ6-1** | new-field blocks underpriced: coupling 40.4 → 56 (lean 23), events 24.2 → 45, model of the other 44.3 → 70, chain 71.8 → 82 (lean 35) | re-priced to CCEJ2's figures, ranges from the files; the critics' sets re-summed; v9's sets re-based | §11.3, §1 |
| **CCEJ2 EJ6-2** | the precision rule omits the fp64 gap path of `expm_fixed` and the coupling's ten-group Σ (≈ 4.7 M fp64 MACs per frame, not 0.5 M) | both named, with figures; the slow-decay fallback added; no NaN reaches an fp64 cast | §3.2 |
| **CCEJ2 EJ6-3** | the coupling's peak and checkpoint cell stale (single) | main: two-level 100/10 with the packed-Σ custom backward, 16.4–19.2 GiB allocated, B = 48 expected at home and priced × 1.15; lean single 25 | §3.1, §11.2 |
| **CCEJ2 EJ6-4** | Rule A's list incomplete: EJ2 `pull_form`, `key`, `regressor` as fidelity; EJ4 `psi_q`, `key`, `key_inv`, `ctx_other`; EJ5 `gap_rates` with a blind value; EJ3's `nonarrival` × 3; ≈ 190 cells | all added (§10.1); `regressor`, `ctx_other` and χ on the fidelity list (§8), listed in Rule A's "not in" column so the list is consistent (CCEJ2 on EJ4, objection 3); **the blind cell is `gap_carry = blind`, booked in every family and changing only a label** (§3.4), so the chain's third `gap_rates` value is `leak_only` as the EK brief and CCEJ3 ask, reported only; exact cell counts per entrant with the reason "≈ 190" is not one grid | §10.1, §10.2, §3.4, §8 |
| **CCEJ2 EJ6-5** | `zf` signature, encodings and `group` should follow the code base | the code base's four positional arguments with EI1's three as keywords (`zf.signature`); overlay value 1 (`rows.overlay_const`); ten groups; one r_max in the code base | §3.3 |
| **CCEJ2 EJ6-6** (K7) | κ̂ timed on synthetic tensors; on a home machine the iterator, session cache and NVMe can bottleneck | `perf.card_timing` on the real iterator, cache warm, GPU-busy and stall shares reported, both fp64 paths live; an iterator stall > 10 % fixed before the freeze; T1 compares like with like | §11.1, §12.1 |
| CCEJ2 K1 (binding on every file, the harness included) | the gap law is synthetic; the Δt-shape of carry is not identifiable | the label on every Δt-shaped quantity; `gap_carry = blind` in P1 and every new field; Rule A's machinery compares, only a label changes; `gap.blind_limit` | §3.4, §9.1 |
| CCEJ2 K3, K4 | packed Σ mandatory for `group`; one definition of `group` | harness rule for every fp64 Σ step; `coupling.saved_bytes`; EJ2's ten groups | §3.1, §2.2 |
| CCEJ2 K5 | encodings drift; non-arrival requested slot 41 | u stays at 40; the non-arrival row in v9's nested two sub-rows (CCEJ3's form, which meets K5's aim; the three-valued alternative recorded) | §3.3 |
| CCEJ2 K6 | absent-face zeros are values; NaN must not reach fp64 | `data.face_zero_is_invalid`; `data.nan_free` on fp64 paths | §9.1, §3.2 |
| CCEJ2 on EJ1, objection 3 | A0's headroom with a display | headless a stated precondition; `mem.display_guard` lowers the B = 48 threshold to 21.0 GiB | §3.1 |
| CCEJ2 on EJ2, objection 4 | at ten groups the coupling may run at κ ≈ 2.6–3.0 | the κ̂_coupling > 2.5 swap as cut step 1 (never before the first full run; the coupling runs after it); EJ2's fp32 Cholesky fallback timed first | §12.2 |
| CCEJ2 on EJ3, objections 4–5 | `mark_grad_every = 4` on the home card; B = 128 against 64/48 | priced at the thinned figure; hosted 64/48, stand-alone 128 under the reserved rule scaled by B | §11.2, §3.3 |
| CCEJ2 on EJ4, objections 1, 3 | the join's peak stale; `ctx_other` absent from Rule A's list | the join's peak re-based on v5's EH1-C row [P-EK4]; `ctx_other` on the fidelity list, named in Rule A's "not in" column | §3.1, §8, §10.1 |
| **CCEJ3 serious** | Rule A's cells use D172 streams only, tilting every arm toward that reading | **the pre-registered K4 flip check:** every choice re-scored under all six readings, D172 one of them; symmetric outcomes; a reversal under any reading → "reading-dependent: both kept"; targets identical across readings; no training cost; **chooses no reading** | §10.4 |
| CCEJ3 minor 2 | `omission.stings`: "no row acts on it" should read "no row; written by construction through feature innovations (not separable)"; the events sub-rows should follow EJ3's nesting and the repaired scope | worded so in the switch table; the nested sub-rows; ∅^• only, `self_nonarrival` outside every switch; hosted levels relabelled; the not-representable list extended | §6.1, §6.6, §3.3 |
| CCEJ3 minor 3 | the centre rule contradicts itself (§4 against §5.6) | the rule reworded: normalisers level-free; centres per level on the level's own capped input; `centre.per_level` | §4 |
| CCEJ3 minor 4 | §6.4 lists held entries as an overlay side | withdrawn: hold is protection; overlay needs a second place | §6.2, §5 |
| CCEJ3 minor 5 | the routes opened this round need registry rows | R7-d, R7-i, R8′, R8-h, R9.6–R9.9, R10.3, aliases for R-χ1–4; pending routes of the EK joins named | §7 |
| CCEJ3 minor 6 | the fidelity list: EJ2's `regressor` and the join's χ outside Rule A; `gap_rates` in Rule A with its label; the events dimension as the drawn non-arrival cells | done; one fidelity rule for every Principle-3 arm; `gap_rates` {context, static} with "chosen at the raw clock only", `leak_only` reported | §8, §10.1, §10.2, §6.4 |
| CCEJ3 §7 (EK slot list) | `iter.partner_changes` folded into `partner_maps`; `gap_rates` with its labels; the normaliser rule; one fidelity rule | the row's training contrast and slot set by the count; labels; §4; §8 | §6.3, §6.4, §4, §8 |
| CCEJ3 rulings kept | the final set is the operator's; the joint (pull, floor) row neutral; the cut order engineering | kept: priced, none chosen, no ranking; the cut order fixed to the last step | §1, §5, §12 |

### 15.1 Repairs the EJ critics addressed to other files that the harness binds or tests

| Critic items | Addressed to | v10 |
|---|---|---|
| CCEJ1 EJ1-S1, m1, m2, m3; CCEJ2 K2, K3, K4 on EJ1 | EJ1 → [P-EK1] | registry rows and gate prerequisites (§9); vol × td results labelled "floor-biased on quiet rows" until the per-row floor lands (§2.1); one `expm_fixed` (§2.2); owner rule (§2.2) |
| CCEJ3 on EJ1, minors 1–4 (hold-as-overlay wording; "the coupling's lag filters decay over the clocked Δt and fade toward the population mean"; EJ5's momentum line hosted; the feature-innovation sentence beside `omission.stings`) | EJ1 → [P-EK1] | the hold wording and the `omission.stings` sentence are already the harness's (§5, §6.1); the momentum line by `chain.ej5`; the filter wording printed beside `own.time` |
| CCEJ1 EJ2-m1–m4; CCEJ2 on EJ2, objections 2, 3, 5 | EJ2 → [P-EK2] | `coupling.writers_each`, `coupling.j1_order_free`, `coupling.stash_ring`, `coupling.inverse_isolated`; T₀ = F̄ in the alive check of the inverse arm (re-seed firing rate in the first 10⁴ steps logged) |
| CCEJ3 on EJ2, minors 1–4 | EJ2 → [P-EK2] | the fidelity rule (§8); `partner_maps` by the count with the her-seat label (§6.3); rw's windup labelled beside `own.time` |
| CCEJ1 EJ3-S1, m1–m3; CCEJ2 on EJ3, objections 1–3; CCEJ3 on EJ3, serious and minors 2–5 | EJ3 → [P-EK3] | `pp.nonarrival_restart`, `pp.dropout_neutral`, `host.ev_share_unbiased`, `rows.ev_var_unscored`; scope and labels (§6.1); ∅'s timing sensitivity logged |
| CCEJ1 EJ4-S1, m1–m3; CCEJ2 on EJ4, objection 2 (ψ's ceiling frozen with the re-seed in the last 20 %, N_eff logged per 1,000 steps); CCEJ3 on EJ4, route shares per slot, κ_t under `inverse` keeping her own VAD and both presences, the box's bite | EJ4 → [P-EK4]; the ψ freeze **[owed: CCEJ2 on EJ4, objection 2]** (not in EK4's brief row) | `order.nest_1plus`; the order chain in Rule A (§10.1); N_eff logged per 1,000 steps by the harness whatever EK4 writes (§14); the bite beside the singular-evening row (§6.6) |
| CCEJ1 EJ5-m1–m3; CCEJ2 on EJ5, objections 1–2; CCEJ3 on EJ5, `leak_only`, `write_depth` per `readout`, the centre | EJ5 → [P-EK5] | `mom.mask_scale`, `expm.deep_leak`, `chaintd.passive`; §6.2, §6.4, §4 |
| CCEJ2 on EJ5, objection 3 (S's own floor does not reach its elastic part: fix `floor_scope` in v5's S line) | EJ1/EJ5 | **[owed: CCEJ2 on EJ5, objection 3]** (no EK brief row names it); until written, S's floor results carry "floor bounds the plastic part only (CCEJ2)" |
| CCEJ1 J-a, J-b; CCEJ3 §5.1 (joins) | EK2, EK3, EK4 | supported-combination rows and pending routes (§2.3, §7); `reading.shared` |

---

## 16. What this file decides, and what it does not

**Decided here (harness engineering for the build, not switches):**
- the decision-ready table's arithmetic and conventions (both columns, days, spans), with no set chosen and no ranking;
- the one-owner rule and the owners of each hosted line; the encodings (`zf`'s signature, the overlay value, the nested non-arrival sub-rows, `partner_maps`' slot when drawn); the memory rows, the display guard, the packed-Σ rule and the precision rule;
- the gap label and the gap-blind arm (a label-only comparison);
- the normaliser and centre rule;
- the routes to the forecast handle as registry rows, and the tests;
- Rule A's complete list, its cells, fractions, seeds, tie-breaks, and **the K4 flip check**;
- the fidelity rule for Principle-3 arms (Principle 3 is decided; the rule only keeps loss from overriding it);
- κ̂ on the real data path; the blocks, the pending deltas, the reserve; **the cut trigger, the cut order to its last step, the never-cut list, the run order and the substitutions.**

**Not decided:**
- **the final training set** (any set of §1, full or lean, with or without the store tier, EH3's arm, the EH4-C pair, EH5-P, or any new field) — the operator's (S0, Q16);
- the singular evening: keep or dilute, every level, every keep coordinate, hold and every sub-row that is an operator coordinate; the keep criterion;
- the permanence floor's level and `keep_vs_floor`; `keep_vs_drain`; the prior pull on means;
- erasing or overlaying, `cause_birth`'s level and overlay value, `write_depth`, the archive criterion;
- K4: whether it binds, which reading, which form of (iii), the scope, the pretraining scope, the word clause, K4b — **the flip check chooses no reading**;
- ϑ_N; `own.time` (the absence clock, `.sensed`, `gap_replay`); `mourn.drains` (d, object, scopes, `drain_depth`, `drain_expectation`, `drain_changeability`, `drain_precision`); `partner_maps`;
- `omission.stings` and its stance rows, including `nonarrival`'s levels and clock;
- `seek.forecast`, L25, L27; `send_snippets`, K9, Q36; the habit exponents; guests' templates; `disclose.valued`; `ache.ages`; `hostile.binds`, `bond.any`, `detach` (three candidate placements, none chosen), `letgo.operator`, `protest.valued`, `attn.feeds`, and every other row of §6.6.

**Pending:** every [P-EK1]…[P-EK5] cell waits on that file and its critics; until then the EJ cell as written governs, and where the as-written cell is labelled (vol × td's group floor; EJ3's "on" covering her own mark; EJ2's loss-based regressor rule), results are reported under v10's label, not as a reading. **[owed]:** CCEJ2 on EJ4, objection 2 (ψ freeze); CCEJ2 on EJ5, objection 3 (S's `floor_scope`).

**Open, not switches:** the card itself (its class sets κ; outside the 3090/4090 class the plan is restated from phase 0); the count `iter.partner_changes`, which decides whether `partner_maps` can be contrasted in training; whether κ̂_coupling exceeds 2.5 (which places cut step 1); the operator's budget for T2, if he gives one.

No experiments, training or simulations were run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
