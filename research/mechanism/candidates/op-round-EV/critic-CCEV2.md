# Critic CCEV2, round EV: trainability and implementability on the home card

Critic CCEV2, round EV, 2026-12-22. My angle is the CCEV2 row of the brief's Critique table:
- whether EV1 (code base v10.7, harness v21) can be coded directly with every hosted setting and fits a 24-GB card with headroom;
- whether each EV operation trains stably on Seamless's 100-ms windows, what it learns across gaps, and its GPU-hours in both hardware classes;
- whether EV1's harness part is sufficient, fair and consistent with the files as written.

**Read for this file:**
- op-round-EV/00-brief.md (its Critique section is my brief);
- problem-core-operation.md (the decision of 2026-12-21, last section);
- brief.md at the repository root (there is no research/mechanism/brief.md);
- the top of report.md: the summary, the open list with its context notes, and Report 146;
- critic-CCEU1.md, critic-CCEU2.md and critic-CCEU3.md (CCEU2 in full; CCEU1 and CCEU3 where they touch counts, code, gaps and prices);
- EV1–EV6 in every section that touches counts, interfaces, code, gaps, stability, memory and price, and their EU parents where an EV file points back to them.

No data, loader output or data-prep file was opened. Shapes are the ones the files quote.

**Terms (as CCEU2):**
- *Data-centre* = A100-80G-class GPU-h.
- *Home* = one 24-GB card; home h = data-centre GPU-h × κ at κ 1.3 / 1.6 / 2.0 (central 1.6); days = home h ÷ 24.
- The **4090 / 3090** columns use per-block κ̂ on **CCEQ2's one footing**: type priors T 1.6 / 2.6, W 2.0 / 2.1, L 0.9 / 1.1, D 0.8 / 1.0, multiplied by each block's time shares.
- Memory rule: headroom ≥ 1.8 GiB with a display, ≥ 2.0 headless, read at device level.
- **Sensitivities are printed beside the central figure, not in it.**

My private arithmetic is in /tmp/claude-0/CCEV2/sets.py (κ̂ on the one footing and the set sums). **None of it is evidence.**

---

## 0. Equation count first, and longer or shorter than the EU parent

The figures are the designers' own count tables on CCEH1's script. CCEV1 owns the recount.

| Design | Lines | Main count (weak / R sym. / R wr.) | EU parent, same footing | **Change** |
|---|---|---|---|---|
| **EV1** v10.7 + harness v21 | 3 per setting (2 in the chain primary) | **2,954** over 28 blocks (de-glued 2,956 beside) | EU1 2,954 | **same (0 %)**; no repair touches a display |
| **EV2** slow manifold (J-sm) | 3 | **209 / 229 / 312**; arm `hardtanh` 219 / 239 / 322; **J-sm·𝒮 482 / 529 / 612** | EU4 209 / 229 / 312 | **main identical** (one symbol renamed, a_t's form changed token for token); **arm +10** (CCEU1 estimated +7); the join is new: 137 shorter than EU2 B on each footing |
| **EV3** particle state | 3 | **392 / 412 / 495**; `ot` 419 / 439 / 522; **J-ps·sm 440 / 460 / 543** (hardtanh 449 / 469 / 552) | EU5 392 / 412 / 495 (de-glued 394 / 414 / 497) | **identical on the binding script; −2 on the de-glued footing**; joins new |
| **EV4** unnamed categories | 3 | **— / 467 / 546**; `sg` arm 493 / 572; **J-cat-b 625 / 704** | EU6 409 / 488 | **longer: +58 (+14.2 % / +11.9 %)**, all in line (2) (the clearing mask with hysteresis) |
| **EV5** need family frozen | 3 per setting | **A — / 462 / 541; B 619 / 666 / 749; C — / 744 / 823** (C de-glued 746 / 825) | EU2, the same | **identical in every setting** (displays byte-copied) |
| **EV6** acts line frozen | 3 per setting | **record 917 / 937 / 1,020**; E 1,156 / 1,176 / 1,259; perm 1,248 / 1,268 / 1,351; **J-ct-ag·h 646 / — / 725** | EU3, the same; J-ct-ag 626 / 705 | **identical** for the record line, E and the arm; **J-ct-ag·h +20 (+3.2 %)** |

**Verdict on the count.** Every design keeps three lines per setting.
- EV1, EV5 and EV6's record line are unchanged to the token; EV3 is unchanged on the binding footing.
- **Longer:** EV4's main (+58, for a fix that removes the remnant and makes births a one-frame test), EV2's arm (+10), and EV6's contingency line (+20, for an own-view rate).
- **No repair in this file adds a line or a displayed token.** Two repairs restate a display at equal count: J-ps·sm on EV2's forward-Euler step (§2.2, R-EV3-1; EV2 shows that change is token-neutral), and EV4's log-birth term written stably in code only (§2.3).

**Out:** none. Every objection below has a repair that keeps its design at three lines, learned and unnamed.

---

## 1. EV1: code base v10.7 and harness v21

### 1.1 Strongest form

EV1 turns all sixteen items of CCEU2 §1.4, CCEU1's four EU1 items and CCEU3's four objections into code, tests and labels, with no display change. The parts that matter on this angle:
- **One body law as one object by construction:** a registry of shared primitives with one owner each and identity tests (`body.module_of_record`, `lint.one_body_law`, `sm.module_of_record`), and the bit test run against `run_ref`, not against the fused kernel itself.
- **A class lattice for every state kind** (act families, acts-refused families, tags as labels, set-valued state with capacity, population buffers, derived leaves, `cleared_at_gap` windows). This was the serious hosting objection.
- **Three durations; route prefixes O12–O15; `hard.path`, `hard.categorical`, `round` on the grid; counts from the schedule only; one `max_delay` per (family, form)** with coverage on eight lives and forcing at first-taint frames; **draws keyed by real frame** with `iter.key_chunk_invariant`; the mixture read; per-stream `sch.*` bits with `perf.host_sync_scan`; `scan_kind`, `own_line(n)`, gap-row compaction, `num.sigma_exact`; one equal-state definition.
- **B.1:** twenty-one distinct sets and seven scale rows. I re-ran them: B.1 reproduces CCEU2's Z1–Z16 and scale rows to the hundredth, and corrects CCEU2's EU5 scale row from 220.30 to 220.37 (CCEU2 summed 36.2 while quoting 36.3; the stated correction gives 36.27). **That correction is right.**

**For every EQ, ER, ES, ET and EU family, v10.7 is codable as written, with three exceptions:** the two EU code paths that raise (which v10.7 correctly marks "configurable only with the [P-EVn] fix"), and EU6's `cat.pop_slots_born`. It fits the card: v10.7 adds no parameters, and coverage runs at B = 8 take < 1 GiB.

### 1.2 Does v10.7 admit every EV family as filed? The reconciled list of what v10.8 must still add

The EV owners filed against v10.6 or v10.7 in parallel with EV1. I read each list item by item against EV1's v10.7-1 to -20, BL-1 to BL-8 and A.11 (N1–N23):
- EV2's V-1 to V-16;
- EV3's V-1 to V-14;
- EV4's 19 items (§13);
- EV5's V-1 to V-17;
- EV6's 18 items (§13, I-1 to I-18).

**EV5's filed module (EV5 §1.2) is the code of record.** EV1's own rule says that [P-EV5]'s text governs if it meets BL-1 to BL-8, and EV5 §1.4 says the same. I therefore read every body or port call in EV1–EV4 against EV5's module, not against EV1 §2.3.

Most items are present (✓) or present under another name (≈). Below are **only the items where v10.7 and an EV file conflict or v10.7 lacks the item: this is the one list of what v10.8 must still add.** None changes a display line.

| # | Asked by | Item | v10.7 | **What v10.8 must add or settle** |
|---|---|---|---|---|
| **W-1** | EV5 V-1; EV1 v10.7-1, -2 | **where the module of record lives** | ✗ (two layouts) | EV1 registers three files: body/law.py, need/port.py and num/nrm.py. EV5 files **one** file, engine/body/law.py, holding `BodyLaw`, `NeedPort`, `DeadZone`, `nrm`, `RunFused` and `derange`. **EV5's governs.** v10.8 makes EV1's three paths re-exports of the same objects (`is`-identical) or retires them. `body.module_of_record` checks `engine.body.law.*`, and `lint.one_body_law` takes EV5's name scan (`composed`, `ramp_st`, `dead_zone`) **and** EV1's member scan (`coef`, `lack`, `anticipated`, a duration-taking step). `num.nrm` is `need.nrm` (one object) |
| **W-2** | EV1 BL-1; EV5 §1.1; EV2 §8; EV4 §7 | **the body step's name and signature** | **✗ (three call forms; two of them raise)** | BL-1 names `step(x, gap, D_flow, dt)` with `composed` as its alias; EV5 names **`composed(x, gap, D_flow, dt = 0.1)`** and **retires `step` so that it raises**. EV2's join calls `body.step(gh, gap, D_clock, D_flow)` (one argument too many, so the call raises under either). EV4's J-cat-b calls `W.body.step(x, inp.gap, inp.D_clock, W.rows.body_held(u))`, EU2's signature that both EV1 and EV5 retired. **Under the code of record, J-sm·𝒮 and J-cat-b both fail at their first gap frame.** *Repair:* one function with two names that never raise (`step = composed`, the same object), signature (x, gap, D_flow, dt). EV2 and EV4 pass the host's D_flow; their fades read D_clock outside the law. Add **`body.call_sites`**, an AST check of the arity at every call of the module's members, run in phase 0a |
| **W-3** | EV1 BL-3; EV5 §1.3 | **`run_ref`'s independence** | ≈ | EV1 makes `run_ref` a `BodyLaw` method built on `s.apply` (so the module tests itself through its own `apply`). EV5 puts `run_ref` in tests/body_ref.py, importing only torch, with `body.ref_independent`. **Take EV5's.** Add: `run_ref` runs eager, never under `torch.compile` (an inductor graph may contract mul+add into an FMA) |
| **W-4** | EV5 V-3; EV1 BL-3 | **the backward tolerance of `body.run_fused_bit`** | ✗ (fixed tolerance) | 10⁻⁶ + 10⁻⁶\|g\| is too tight for a 600-frame chunk (§2.4, T1). *Repair:* compare both fp32 backwards with an **fp64 `run_ref`** at \|Δ\| ≤ 4·L·u·Σ_t\|g_t\| (u = 2⁻²⁴, L the chunk length), and keep 10⁻⁶ + 10⁻⁶\|g\| on 32-frame chunks. The forward bit claim stands |
| **W-5** | EV5 V-3 (from memory: to be checked when coded) | **denormals in `RunFused`** | ✗ | A = e^{−D(ι+ℓ)} reaches the subnormal range on long gaps at fast rates. Eager PyTorch keeps subnormals; a kernel compiled with flush-to-zero does not. Bit equality then fails on exactly the gap frames. *Repair:* a `det_mode()` clause that compiles `RunFused` without flush-to-zero, and one synthetic case in `body.run_fused_bit` with subnormal A |
| **W-6** | EV2 §8 (`port.key`); EV5 §1.2 | **the port's call** | ✗ | The record's `NeedPort` has only `forward(base [B, H_d, d_q], dn [B, 8], perm)`. EV2 calls `port.key(base=…, dn=…)` with base [B, L, 32]. *Repair:* EV2 calls `port(base.flatten(0, 1)[:, None], dn.flatten(0, 1), perm)` and reshapes. No `key` alias (two names for one port would let a second signature in) |
| **W-7** | EV4 item 11; EV5 §5.1 | **one sham index** | ✗ | EV4's C-N asks for a `body.perm` hook. EV5's module already holds `need.derange(B, key)` (a keyed derangement, one per chunk). *Repair:* C-N uses `need.derange`. `port.sham_derangement` covers it; no second derangement |
| **W-8** | EV5 V-6; EV1 B.1 | **A-N in `requires_cells`** | ✗ | EV5 books a sham for A lean (+1.3 data-centre on every set holding A lean; not drawn on the acts adder). v10.7's `requires_cells` and B.1 lack it. Add it; §4 re-sums the sets with it |
| **W-9** | EV5 V-2; EV2 V-3; EV3 V-6 | **D_flow's shape per declared part** | ≈ | EV5 needs D_flow [B, L, 8] (`held` per body variable); EV2 needs one [B, L, 1] for z and the body's [B, L, 8] in the join; EV3 asks for accessors `W.own_time.clock(inp)` and `.flow(inp)`. *Repair:* `W.own_time(Δ, cfg, part)` returns (Δ_raw, D_clock, D_flow[part]) with `held` per declared part (A.11 N4 already asks owners to declare parts); `.clock` and `.flow` as accessors on the same call |
| **W-10** | **EV2 V-4**; EV1 v10.7-6 | **a substep count from a parameter snapshot** | **✗ (EV2's n is still not admitted)** | v10.7-6 admits only schedule-tagged tensors and constants, "never the parameter itself". EV2's n = max(1, min(⌈D_flow/(0.8 τ̂_∅)⌉, n_cap)) reads **τ̂_∅, a detached host copy of the parameter, read once per optimiser step**. That is right on the merits: a constant τ_ref ≤ τ_lo = 0.125 s would cap the horizon at 0.8·512·0.125 ≈ 51 s, and a larger constant breaks h ≤ 0.8. *Repair:* **`num.hard` kind `sched` with a declared snapshot**: a host float refreshed only between optimiser steps, hashed into the step log, never inside a forward. Its forced flip is n ± 1. Test `sm.n_schedule_only` (EV2's). **Until this exists, [P-EV2] (and J-ps·sm on its substeps) raises exactly as [P-EU4] did** |
| **W-11** | EV2 §4.2, V-2; EV1 §2.4 | **the absence as a per-stream tick plan** | **✗ (EV1's loop is still batch-serial in time)** | EV1's `family_loop` runs `gap_substep` inside the frame loop at every gap frame. `W.gap_rows` removes the masked rows' memory, **but the sequential length is still 600 + Σ over gap frames of that frame's n.** That is ≈ 2,400 ticks per chunk at birth, the EU4 figure CCEU2 objected to. EV2's **tick plan** (each stream expanded on the host into its own substep and frame ticks, padded with identity ticks, all streams in lockstep) brings it to ≈ 1,246 (p95 1,624). *Repair:* A.11 N3 admits `own_line(n)` with **`plan = per_stream_ticks`**, the family owning `run_chunk`. `gap.own_line_equal` compares the tick plan with n calls of `step` per stream; `iter.pad_identity` holds per tick (W-12) |
| **W-12** | EV2 §8 code | **an identity tick that is exact** | ✗ | EV2's reference `scan` computes z = zb + c(a z + (1 − a)T − zb). At a pad tick (a = c = 1) at pull on (zb ≠ 0), zb + (z − zb) ≠ z in fp32, so `iter.pad_identity` fails bit for bit. *Repair (code, same function):* z = c·(a z + (1 − a)T) + (1 − c)·zb, which is exactly z at a = c = 1, or `where(pad_tick, z, ·)` on the schedule-tagged bit |
| **W-13** | EV2 §5; EV1 v10.7-11 | **the fused scan's parameter gradients** | ✗ | EV2's per-stream kernel keeps p, z and the scratch within 16 KB of shared memory; that holds (§2.1). Its reverse kernel must also accumulate ∂L/∂Ũ and ∂L/∂Ṽ (2 × 128 KB fp32) across 64 blocks and ≈ 1,600 ticks. That does not fit shared memory, and global atomics break `det_mode`. *Repair:* the reverse kernel writes the per-tick pre-activation adjoint δ_t [B, K, N] and p_t (≈ 425 MB each at K = 1,624); the parameter gradients are then **one batched GEMM in a fixed order** (Σ_t δ_t z_{t−1}ᵀ, Σ_t p_t g_{z,t}ᵀ). Deterministic, and memory stays inside §2.1's headroom |
| **W-14** | EV2 V-8, V-12; EV1 v10.7-11; EV3 V-14 | **σ_max by the Gram matrix, deterministically** | ≈ | `eigvalsh` or `eigh` through cuSOLVER is not promised bit-reproducible. *Repair:* at R ≤ 64, form UᵀU on the device and take its eigendecomposition in fp64 on the CPU inside the same once-per-step host read as τ̂_∅ (W-10). At V-SM-j (R = 1,728) a CPU `eigh` per step costs ≈ 0.5–1 s. Either book it (≈ +0.3–0.6 data-centre GPU-h at the cell's step count, my estimate) or use a fixed-iteration warm-started Lanczos under stop-gradient with the label "σ_max approximate at V-SM-j" |
| **W-15** | EV2 V-12; EV4 §5; EV5 §1.3 | **trajectory tolerances that grow with length** | ✗ | `sm.kernel_vs_loop` (\|Δz\| ≤ 10⁻⁶ + 10⁻⁶\|z\| over ≥ 1,600 ticks) and EV4's `chunk_vs_step` compare two reduction orders along a non-expansive recurrence. Rounding differences do not decay along slow directions (Jacobian eigenvalues → 1); they add, up to ≈ K·log₂N·u ≈ 10⁻³ in the worst case. *Repair:* (i) one-step, teacher-forced comparisons at 10⁻⁶ + 10⁻⁶\|z\|; (ii) trajectory checks against an fp64 loop at K·c·u(1 + \|z\|) with c = log₂ N |
| **W-16** | EV3 V-14; EV1 v10.7-2 | **`sm.Step` as one object shared by J-sm and J-ps·sm** | **✗ (the two step forms differ)** | EV3's (2·sm) uses **a_t = e^{−Δ^f/τ}** with τ ∈ [0.1, 100] s (EU4's step). EV2 now files **a_t = 1 − Δt^f/τ_t** with τ ∈ [0.125, 100] s and h ≤ 0.8. EV3 also says "EV2's compacted substep schedule", while EV2 files a tick plan. `sm.module_of_record` would fail. *Repair:* `sm.Step(z, C, τ, Δ^f, Δ, zb, r_min)` takes the drive C as an argument (so EV3 can pass W[e; σ(e)⊙ε] + b and EV2 can pass Wξ + η). EV3 restates (2·sm) on EV2's a_t and τ range (token-neutral by EV2's count; CCEV1 to recount) and runs EV2's tick plan per particle row, with ε = 0 and k = 0 on substeps, the fades at D_clock/n per substep, and `sch.resample` only on real-frame ticks |
| **W-17** | EV6 I-5, F15; EV1 v10.7-7 | **`max_delay` of the tc family** | ✗ (two forms of one value) | EV1: δ + 2 for the record line and E, δ + 31 for the perm arm (per form). EV6 declares **δ + 31 family-wide**, so that the host reads no flag, and prints the per-form bounds as `tc.first_effect_bound`. EV1's own rule ("the owner's declaration binds") makes **EV6's** the value. Book coverage beside at **≈ 2.1 central, ≤ 4.5 upper** (EV1's 2.1 scaled by EV6's window ratio 54/25; arithmetic, not measured; EV6's ≤ 3.2 was on v10.6's 1.5) |
| **W-18** | EV6 §5; EV1 §2.2 | **`window_covers` on the event-sparse life** | **✗ (it raises by design)** | EV1's guard asserts `window_covers` on **all eight** lives while its comment says "declared bound on the event-dense life". On the event-sparse life, a gated first effect can come after δ + 31 (EV6's write is gated by exposure, the bank by his presence), so the guard raises "declared delay too short". Where the gating event falls outside the window, the effect is silently uncovered. *Repair:* assert on the event-dense life only. On the other seven, extend the window to the life's end, record each site's first-effect frame **measured from its gating event**, and print it (`guard.first_effect_by_life`). The label stays |
| **W-19** | EV6 I-8 to I-10, F16–F17 | **the crossing hook** | ✗ | v10.7-14 registers ET4's (iii-b) (a count of crossings, offline) as the one hook of `guard.bank_no_crossing_reader`. EV6 replaces it with **(iii-b′)** (fixed-time values on shifted dyads) and makes **no crossing hook registrable**. It also adds "log 20" to the narrowed wording and names the quantile statistic `bank.scale_q90`. Take EV6's three changes, with its negative controls |
| **W-20** | EV6 I-1, I-2, I-4, I-8, I-16 | **the contingency line J-ct-ag·h** | ✗ | `ctg.rate_view ∈ {his, her}`, alias `ctgh`; a third mask χ• for ctg in the stacked MLP_c call; h^{χ•} declared `realised`; `guard.ctgh_one_way`, `guard.ctgh_his_view_cols`; `nest.ctgh_ctg`; B.2's row at 8.8 (not 7.95) |
| **W-21** | EV6 I-6 | J-iv-a's key ring under "moves" | ≈ | reads D_flow; declared through N4 |
| **W-22** | EV3 §6.3, V-8; EV4 item 11; EV2 V-9 | **`requires_cells` per EV family** | ✗ | EV2: V-SM-j, V-SM-b, V-SM-m, **V-N-sm, J-sm at R = 40**. EV3: **C1, C2, C6**. EV4: A1, A2, A4 and the EH2 cell at **K_eq traced (307 or 511)**; under J-cat-b also L-b and C-N. EV5: A-N, V-N, R-N, L-bχ, L-b. EV1 holds EU-era lists only |
| **W-23** | EV3 §7; EV1 B.2 | **EV3's block** | ✗ (stale) | B.2 books EU5 at 36.27. EV3 books **38.79** (C6 added; two-pass correction applied); `sg` at full scale is **+12.6** beside (EV1 printed +2.16, a gate-scale figure); J-ps·sm gate cell ≈ 3.3 beside |
| **W-24** | EV2 §9; EV1 B.1 | **EV2's block holds the arm's cell** | ✗ | EV2 books 25.65 = main 13.5 + V-SM 9.45 + the hard-tanh gate cell 2.7. **So on EV figures Z17 and Z18 are one set** (§4). The J-sm·𝒮 adder is 19.55 |
| **W-25** | EV4 items 9, 14; §7 | **EV4's hard sites and `max_delay`** | ≈ | held mask, `first_true` (argmax kind), capacity drop, **c_t (a step kind; its flip is the other side of its threshold)**, `put_at` as a unique-index scatter; `max_delay` 160 |
| **W-26** | EV2 V-13; EV3 V-7 | **the meaning of `max_delay = 0`** | ≈ | EV2 declares 0 (her readings reach z and the read on the same frame); v10.7's host default for J-sm is 1 and EV3 declares 1. *Repair:* define max_delay as the largest first-effect lag in frames, with 0 allowed; the window stays max_delay + 20 |
| **W-27** | EV2 V-2, §6; EV4 §3 | **one family, two gap forms** | ✗ | J-sm·𝒮 runs z on `own_line(n)` and the body on its composed pair; J-cat-b holds b on the absence row, fades Ξ, and applies the pair on the next real frame. *Repair:* `gap_form` declared per component; `gap.own_line_equal` on the z part, `slot.conform.gap_fold` on the body part |
| **W-28** | all EV | never-by-loss list (B.6), routes (B.7), labels (B.8), B.10 columns | ≈ | EV2's V-11 (with `sm.act`); EV4's item 12; EV5's V-7; EV6's I-12; routes O12-4 (J-sm·𝒮), O14-5 (J-cat-b), O13-1 and O13-3 "never computed" with EV3's `guard.ps_input_provenance` and `guard.ps_realised_only`; each [P-EVn] column as filed |

**In short.** v10.7 admits every EV family's *state and lattice*. **It admits none of the new-field or body-holding EV families as filed without at least one W-item:**
- **EV5** needs W-1, W-3 to W-5 and W-8. These are code housekeeping; its own module is right.
- **EV6** needs W-17 to W-21.
- **EV2** needs the most: W-2, W-6, W-10 to W-15 and W-27. **W-10 and W-11 are the two that decide whether its absence is cheap and legal.**
- **EV3** needs W-16 (J-ps·sm only) and W-22 to W-23. Its main line is admitted as filed.
- **EV4** needs W-2 (J-cat-b only), W-7, W-22 and W-25.

### 1.3 The two code paths that raised in round EU: fixed?

- **EU4's substep count reading τ_∅ (a parameter):** **fixed in EV2's code, not yet admitted by v10.7.** EV2's snapshot form is correct and graph-capturable. But v10.7-6's "never the parameter itself" rejects it, and EV1's status column still says "configurable only with a schedule-only count". W-10 settles it. One cost: the tick plan for batch k + 1 can only be built after optimiser step k (it reads τ̂_∅). That is a few milliseconds on the CPU per batch, and it must be timed inside `perf.block_profile`.
- **EU5's Python `if` on a [B] tensor:** **fixed in EV3 and admitted by v10.7-10.** The stance branch is `where(inp.gap & inp.held)` per stream; resampling is a per-stream `sch.resample` bit through `where`; `ps.where_per_stream` tests it. I found no remaining batch-wide branch in EV3 §5.1. The ancestor draw runs on every row every frame and is discarded where ρ = 0: wasted work of < 1 k MAC, not an error.

### 1.4 Objections to EV1, each with a repair

**O-1 (implementability, serious for every body-holding join; 0 tokens): the module of record has three call forms.** Shown in W-1 and W-2. EV1 accepts that [P-EV5] governs, yet writes BL-1 in the opposite naming. Both joins written this round call a signature that raises. *Repair:* W-1, W-2 and `body.call_sites`.

**O-2 (price and implementability, serious for EV2 and J-ps·sm; 0 tokens): compaction is not the fix for batch-serial time.** Shown in W-11. *Repair:* the tick plan as a host-side A.11 form, with `perf.block_profile` printing `sm.substep_share` against the tick count.

**O-3 (consistency; 0 tokens): v10.7-6 rejects EV2's snapshot.** Shown in W-10. *Repair:* the `sched` kind with a declared snapshot.

**O-4 (numerics; 0 tokens): fixed tolerances over long recurrences.** Shown in W-4 and W-15. *Repair:* fp64 references with tolerances that grow with length, plus one-step checks.

**O-5 (harness logic; 0 tokens): the event-sparse life raises.** Shown in W-18. *Repair:* assert on the event-dense life; on the others, print first effects measured from the gating event.

**O-6 (pricing footing): B.2 is stale for every EV block.** EV2 25.65 (arm inside), J-sm·𝒮 19.55, EV3 38.79 (`sg` +12.6 beside), A-N 1.3, J-ct-ag·h 8.8, J-cat-b 13.8, coverage up to 4.5 under EV6's window. *Repair:* §3's rows, and §4's re-sum.

**Sufficient, fair, consistent?**
- **Sufficient** for every EQ to EU family with the owners' fixes. **Not yet sufficient for any EV family as filed** (§1.2).
- **Fair:**
  - One input stage, one κ footing, keys by real frame and one equal-state definition hold.
  - Three seams. (i) With A-N booked, every need-keyed claim in the family has its sham, but v10.7's sets do not yet hold A-N (W-8). (ii) EV2 books an optional arm cell inside its block while EV3 and EV4 print their optional cells beside; the sets must say which (§4). (iii) The tick plan changes only EV2's own schedule. No other family's gap placement moves, so `nest.v20_1`'s non-interference part holds.
- **Consistent:** O-1 to O-5.

---

## 2. Per design: stability on 100-ms windows, gaps, objections with repairs, memory, price

### 2.1 EV2: the slow manifold run-ready, with J-sm·𝒮

**Strongest form.**
- **Still the shortest trained state in the record (229 on R sym.), now with what it forgets proved.** Proposition F bounds what two pasts keep apart after D seconds of flow, at most √(8.39 τ/D) of the radius. The hard-tanh arm removes that ceiling and can hold an exact flat (H1–H3).
- **The absence fixed in its numerics:** the forward-Euler share a_t = 1 − Δt^f/τ_t advances slow directions by exactly the clock's flow as λ → 1 (EU4's exponential share advanced 63–79 %), with h ≤ 0.8 everywhere and **no display change**.
- **The absence fixed in time:** a per-stream tick plan, ≈ 1,246 ticks per chunk at birth against ≈ 2,409 as EU4 coded it, with no masked rows and no host sync per gap.
- **The absence fixed in hardware:** a per-stream kernel at ≤ 16 KB of shared memory with Ũ and Ṽ read through L2.
- A scale-free alive bar, Gram σ_max, Π's z-columns started at ×10, and a measured horizon rule (`sm.trunc_move`).
- **J-sm·𝒮 written and counted (482 / 529 / 612),** 137 shorter than EU2 B. It is satiation-exact (U2) and need-blind in every write (U3), the need is gated by the held state (U4), and it nests J-sm bit for bit at W_d ≡ 0.

**Trains stably?** Yes in the state, by P1–P2 (unchanged, and now with a ∈ [0.2, 1] on every tick). Four points on this angle.
- **EV2-T1: the reverse kernel's parameter gradients** (W-13). *Repair:* the per-tick adjoint written out, then one fixed-order GEMM.
- **EV2-T2: tolerances over 1,600 ticks** (W-15) and the pad tick (W-12). *Repair:* as there.
- **EV2-T3: the hard-tanh arm at birth.** With W ~ 𝒩(0, 1/64) and a code ξ of norm about √64, about a third of the units start saturated, and a clipped unit passes no gradient. Nothing explodes (P2 holds), but a dead-unit share can make the arm look weaker for a reason unrelated to its resting set. *Repair (log only):* `sm.clip_share` (the share of units in the flat parts of clip, per tick) printed at the gate beside A6, read by nothing.
- **EV2-T4: in the join, the body learns only through z ⊙ (q − q⁰), and ‖z‖ ≈ 0.07 at birth.** EV2 labels this correctly. Under Adam, though, the ladder rule's update ratio does not show it (§2.4, T2). *Repair:* the join's ladder reads `port.body_grad_share` and `body.theta_walk`'s displacement-to-path ratio, as proposed for EV5 C.

**Across gaps.** The absence is the same line at ξ = 0, run on the tick plan with n from the snapshot. What persists is bounded by Proposition F under main and is the learned resting set's projection under the arm. Synthetic gaps teach only η's operating point and τ_∅. Chunks of 60 s are detached, so no gradient credits a direction for holding beyond a chunk. That label is filed; it holds.

**Memory.**
- The tick plan's gathered drive [64, K, 1,024] fp32 takes ≈ 425 MB at K = 1,624, and W-13's δ and p another ≈ 0.85 GB.
- Headroom **≥ 11 GiB** for main, the arm and the join (EV2 filed ≥ 12 GiB before W-13). V-SM-j stays ≥ 9 GiB, unfused. Pass.

**Price (one footing).**
- J-sm block 25.65 (main 13.5 + V-SM 9.45 + arm cell 2.7) at **1.05 / 1.45 → 26.9 / 37.2 h**.
- The tick plan makes the unfused scan more launch-bound. At L .6 / T .2 / D .2 the footing gives 1.02 / 1.38: within the booked figure, printed beside.
- **J-sm·𝒮 adder 19.55** (main 14.15 + V-N-sm 2.7 + R = 40 2.7). On a blended footing (the body copy at EU2 A lean's 1.67 / 2.15) it is **1.08 / 1.48 → 21.1 / 28.9 h**. EV2 printed 20.5 / 28.3 on J-sm's κ̂.
- `sm.trunc_move`'s n_cap = 2,048 cell +1.5 beside; W-14's V-SM-j eigendecomposition ≈ +0.3–0.6 beside.

### 2.2 EV3: the particle state, final, with J-ps·sm

**Strongest form.**
- **The dropped mass carried** in L_G (0 tokens; M_t ∈ (0, 1/α], so the term cannot blow up). P-A is restated for any α ∈ (0, 1] at the corrected exact cell (β_r = 1, ω ≡ 1, c = ∞, keep off). `ps.mass_unbiased` has a **negative control** that must fail without the term.
- **Bounded by construction:** the move noise now enters the GRU's input, so every hypothesis stays in [−1, 1]^d at every floor, stance and absence length (P-B), and s_φ is clamped.
- **The collapsed cloud now fails two bars:** pre-resampling ESS/N and `ps.distinct_anc` (I re-did CCEU2's T1 example: ESS/N ≈ 0.06, distinct ancestors 1).
- **Per-stream masks** throughout; the Sinkhorn arm displayed (419 / 439 / 522); the two counterfactual routes withdrawn with `guard.ps_input_provenance`; **C6** (a mixture head at equal state) booked as a decisive comparison. This narrows the claim to what a carried population alone gives: resolution without travel, and re-identification after a gap.
- **J-ps·sm written** (440 / 460 / 543), with P-C: each particle stays in the unit ball and is non-expansive in z, the noise inside tanh.

**Trains stably?** Still the riskiest of the round, but no longer unbounded. Three points.
- **EV3-T1 (serious for J-ps·sm only; 0 tokens net): J-ps·sm is written on EU4's step, not EV2's** (W-16). As filed, a_t = e^{−Δ^f/τ} with τ_lo = 0.1 s gives the under-advanced absence flow that CCEU1 found and EV2 repaired. Its substeps are said to follow "EV2's compaction", which EV2 does not use. *Repair:* W-16. Restated on EV2's step, P-C (i)–(ii) still hold: a = 1 − h ∈ [0.2, 1], so the step stays a convex combination.
- **EV3-T2: the gradient's variance after the carried mass.** The `lg` term reaches λ through log q_A. With collapse it is bounded (−log M_t ≤ ≈ 2 nats when one slot copies the heavy particle). *Repair (log only):* `ps.logmass` (median, 1 % quantile) printed beside `ps.grad_snr`.
- **EV3-T3: the `sg` cell is now priced at full scale (+12.6), not +2.16.** That matches CCEU2 T2's "at the full run's scale" and is correct. It stays beside, under the lineage rule.

**Across gaps.** No evidence (k = 0), no resampling; the weights fade on the clock.
- Under "moves", one GRU step reads log(1 + D_flow), so the spread is learned in D_flow from synthetic gaps only.
- Under "only fades", no move and no noise; each hypothesis only relaxes toward W̄₀.
- Under J-ps·sm on EV2's step: tanh draws every hypothesis toward one resting point (the cloud forgets its spread); hardtanh can keep distinct particles on distinct points of a resting flat. Both labels are filed. They are the strongest reason to run J-ps·sm's cell at all.

**Memory.** ≥ 8 GiB headroom (main) and ≥ 6 GiB (J-ps·sm) as filed. Pass.

**Price (one footing).**
- Lean net **38.79** (with C6) at 1.02 / 1.42 → **39.6 / 55.1 h**.
- J-ps·sm gate cell ≈ 3.3 beside. Its own footing (the fp32 population scan dominates) is ≈ **0.99 / 1.35** (my shares L .3, D .5, T .2), so ≈ 3.3 / 4.5 h.
- `sg` +12.6 beside under its rule; N = 8 ≈ 25.0 (priced only).

### 2.3 EV4: the unnamed categories final, with J-cat-b

**Strongest form.**
- **Two kinds of slot, exactly:** a held category (mass ≥ n_die) or a row of zeros (Proposition 1). It follows that there is **no rebirth on an inherited slot** at pull on (Proposition 2, n₀ = n_min + softplus) and **no remnant and no reuse within the 15-s lag** (Proposition 3). Births are a one-frame likelihood-ratio test with stateless hysteresis, n_min against n_die (Proposition 4). These are the right fixes, at +58 tokens, all in line (2).
- **The `sg` arm written and counted** (493 / 572), with a proved non-expansive state Jacobian under it (Proposition 5).
- **J-cat-b written (625 / 704):** her body's level enters the embedding. The lack is read nowhere (`catb.lack_unread`), and L-b and C-N are booked.
- **The EH2 cell specified to the shape:** K_eq = 307 or 511 from the traced count, with `ckpt_every` set for memory.

**Trains stably?** Plausibly, with one serious tension and two code repairs.
- **EV4-T1 (serious for stability; 0 tokens): the churn fix and the gradient bound pull in opposite directions.**
  - EU6's low-mass gradient path was bounded at 1/n_min = 2. Clearing at n_die = 0.1 makes it **1/n_die = 10**. Proposition 5's per-frame gain through a held slot's score is then up to (w/2)·λ‖e‖·‖e − U/n‖/n_die. With LN'd e (‖e‖ ≈ 5.7) and λ ≈ 0.7 at birth, that is ≈ 100 for a slot about to die, and **≈ 500 if the churn rule fires** (n_die = n_min/25 = 0.02).
  - The hysteresis makes slots live longer *by passing through exactly that low-mass band*. So the churn rule's remedy feeds the gradient rule's trigger.
  - *Repair (pre-registered order; by measured quantities, never by loss):* the churn rule runs first. **If it fires, the run is `sg`** (the gain bound grows fivefold, so the full-gradient run is not the one to measure). Otherwise the gradient rule reads `cat.grad_norm_by_age` at the final n_die. `cat.gain_bound` is printed by mass band (≥ n_min; n_die to n_min), not only by age.
- **EV4-T2 (code, 0 tokens): a NaN path at the birth term.** log α_t with α_t = (N + 1)σ(·) underflows to log 0 when σ(·) < 10⁻⁴⁵ in fp32. The −∞ entry gives the softmax a zero upstream gradient, but 0 × ∂log(a)/∂a = 0 × ∞ = NaN. *Repair:* compute log α_t = log(N + 1) + logsigmoid(·) in code (the same function, displayed as written). Also guard `onehot(ks)` at capacity (ks = −1).
- **EV4-T3:** the EH2 cell at K = 511 (≈ 106 MB of Ξ per frame at B = 64; `ckpt_every = 14`) is ≈ 9 GB by my estimate, consistent with EV4's "5–9 GB". **`mem.reserved` first, as filed.**

**Across gaps.** "Only fades" only; ring and convolution buffer `cleared_at_gap`; slots may die on the absence row and are cleared whole. The rate is learned on synthetic gaps only (labelled). In J-cat-b the absence row holds b and applies the body's composed pair on the next real frame (W-2's signature).

**Memory.** Main: wide margin. EH2 cell: as T3. Pass.

**Price (one footing).**
- Main slot 21.1 at **1.28 / 1.70 → 27.0 / 35.9 h**.
- J-cat-b beside main 13.8 → **17.7 / 23.5 h** (the body runs inside the scan, an L-type share, small).
- Rule-fired reruns 0–4.4 beside.

### 2.4 EV5: the need family frozen on the code of record

**Strongest form.**
- **The serious objection of round EU closed in the right direction:** one module file, imported by the host and every setting and join; identity checked with `is`, never `isinstance`; a source scan for second implementations; **`run_ref` import-isolated**; `body.display_ref` (fp64, from the display's text: the first test in the record that checks the code against the display); `body.loop_is_ref`.
- Every row of the conflict is closed to one value, and **no forward value moves** (U2's +0.0 now holds by `DeadZone`'s form).
- U3 restated on ν_need per setting, with the body's rate parameters placed (CCEU3's seam).
- **A-N**, the missing sham for A lean, under one derangement and one admission rule.
- One `max_delay` per setting (A 601, B 21, C to the life's end); A2′ moved to validation streams.
- Displays byte-identical, frozen in a table.

**Trains stably?** Yes, as EU2 (B the most trainable block in the record; C the thinnest in memory). Two points on this angle.
- **EV5-T1 (consistency of a test; 0 tokens): the fused backward's tolerance is too tight** (W-4). For a body variable with slow rates, A_t ≈ 1 − 10⁻⁶. Reordering the accumulation into g_{b,t} (one term from the next step, one from the read, one through `lack`) changes each step by about one ulp. Along A_t ≈ 1 these differences add over 600 frames to ≈ 600·u·\|g\| ≈ 3.6·10⁻⁵\|g\|, well above 10⁻⁶ + 10⁻⁶\|g\|. **The test would fail for a correct kernel.** *Repair:* W-4.
- **EV5-T2 (C alive at ×1; 0 tokens): the ladder rule cannot see an inert body under Adam.** EV5 keeps C at base ×1, with the port active on ≈ 10 % of variables at birth. The ladder rule reads the body group's update ratio. Under Adam at ε = 10⁻¹², an update's size is ≈ lr whatever the gradient's size, so a body fed only by noise still shows a full-size update ratio (CCEU2's EU2-T2 walk). The ratio then neither fires nor certifies life.
  - *Repair (pre-registered, by measured quantities, never by loss):* the ladder reads `port.body_grad_share` (C's body gradient against the read's) **and** `body.theta_walk`'s displacement-to-path ratio. If the share is below 10⁻² at 5 % of the gate run, or the displacement-to-path ratio is below 0.1 at 20 %, C re-runs at ×10 (the booked +1.2 beside).
  - `port.need_active_share` at 1 %, 5 % and 20 % stays as filed. The same rule applies to J-sm·𝒮's body (§2.1 T4) and to J-cat-b's.
- **W-5** (denormals) belongs here too.

**Across gaps.** One composition everywhere, the host-formed D_flow inside `composed`, the fades on D_clock. C's `gap_substep` never steps the body. Exact under U1.

**Memory.** A ≥ 7.5 GiB (per-frame acts ≥ 17); B ≥ 11.5; C ≈ 5.2–5.5. Pass.

**Price (one footing).**
- A lean 13.7 → 22.9 / 29.5 h; **A-N 1.3 → 2.2 / 2.8**; A acts 4.6 → 5.9 / 7.7; B 9.67 → 11.2 / 16.2; V-N 1.86 → 2.2 / 3.1; C 40.8 → 53.0 / 68.5.
- The whole family over a base that holds EQ6: **71.93 → ≈ 97.4 / 127.8 h**, as EV5 files and I re-ran.

### 2.5 EV6: the acts line of record, frozen

**Strongest form.**
- The record line, E and the arm byte-identical to EU3, with Proposition C's χ• clause restored by proof.
- The crossing guard made strict: **no crossing computed anywhere**, with (iii-b′) as a fixed-time test of the null's calibration, and negative controls that raise on a crossing flag or a count hook.
- **One `max_delay` per family**, with no flag read.
- J-ct-ag·h with an own-view rate, so that Proposition C holds at every (pull, floor) cell for the contingency line too, at +20 tokens.
- The Schur null written with its ridge, and a 22-row freeze table.

**Trains stably?** As ET4, ET6 and EU3, which CCET2 and CCEU2 found stable (fp64 banks, a bounded bet, a capped weight, the measured 𝓜̄, the calibrated head with both biases). J-ct-ag·h adds one MLP_c row (+0.53 M MAC) and takes memory to ≥ 11.5 GiB. Pass.

**Coverage on event-dense and event-sparse lives.** The bound δ + 31 is right on the event-dense life and covers every tc form. On the event-sparse life, EV1's guard as coded raises or misses effects (W-18). *Repair:* W-18. EV6's `tc.first_effect_bound` print fits that repair directly.

**Across gaps.** v10.7's per-frame reference sub-step: rings, traces and windows frozen (no `cleared_at_gap` on the act lines, which EV6 states); ω added once to 𝓜 and 𝓜⁰; D_clock for every decay.

**Price (one footing).**
- Record line 10.4 → 12.3 / 17.3 h; E 15.2 → 17.9 / 25.2; I 13.0 → 14.3 / 20.0.
- **J-ct-ag·h ≈ 8.8 → 10.2 / 13.3**; J-iv-a 4.85 → 6.1 / 8.0; J-ta″ 8.6 → 11.5 / 15.9.
- All four adders with the contract ≈ 33.0 → 40.5 / 55.0 h.
- **Coverage beside: 2.1 central, ≤ 4.5 upper** (W-17).

### 2.6 EV1 on the card

v10.7 adds no parameters. Its new tests run on synthetic tensors (seconds to minutes), and its coverage runs at B = 8 under `det_mode()` take < 1 GiB. W-13's adjoint buffers are EV2's (≈ 0.85 GB). **Every hosted EV family fits with ≥ 6 GiB headroom at its booked batch** (the tightest: J-ps·sm ≥ 6, A's per-frame acts with the two-pass decode ≥ 7.5).

---

## 3. κ̂ per card for every EV block, on CCEQ2's one footing

| Block | Shares / source | **4090 / 3090** | Data-centre (net; central) | Home h 4090 / 3090 |
|---|---|---|---|---|
| EV1 coverage (beside every set with an act or value-form family) | guard runs, launch-bound | ≈ 0.9 / 1.1 | **2.1** (≤ 4.5 under EV6's window, W-17) | 1.9 / 2.3 (≤ 4.1 / 5.0) |
| **EV2 J-sm block** (main 13.5 + V-SM 9.45 + arm cell 2.7) | L .5, T .25, D .25 (tick-plan sensitivity L .6: 1.02 / 1.38 beside) | **1.05 / 1.45** | **25.65** | **26.9 / 37.2** |
| **EV2 J-sm·𝒮 adder** (main 14.15 + V-N-sm 2.7 + R = 40 2.7) | J-sm's, with the body copy at A lean's | **1.08 / 1.48** | **19.55** | **21.1 / 28.9** |
| EV2 n_cap = 2,048 cell (if its rule fires); V-SM-j eigendecomposition | as the block | 1.05 / 1.45 | +1.5; +0.3–0.6 | beside |
| **EV3 lean** (N = 16, with C6, two-pass decode) | L .20, T .25, D .55 | **1.02 / 1.42** | **38.79** | **39.6 / 55.1** |
| EV3 J-ps·sm gate cell (beside) | L .3, D .5, T .2 (mine) | ≈ 0.99 / 1.35 | ≈ 3.3 | ≈ 3.3 / 4.5 |
| EV3 `sg` at full scale (if its rule fires) | as lean | 1.02 / 1.42 | +12.6 | beside |
| **EV4 main slot** | L .50, T .30, W .15, other .05 | **1.28 / 1.70** | **21.1** | **27.0 / 35.9** |
| **EV4 J-cat-b beside main** | as main | 1.28 / 1.70 | **13.8** (26.1 alone) | **17.7 / 23.5** |
| **EV5 A lean / A-N / A acts** | as CCEU2 | 1.67 / 2.15; 1.67 / 2.15; 1.29 / 1.67 | 13.7 / **1.3** / 4.6 | 22.9 / 29.5; **2.2 / 2.8**; 5.9 / 7.7 |
| **EV5 B / V-N / J-vp-n main** | as CCEU2 | 1.16 / 1.68 | 9.67 / 1.86 / 3.11 | 11.2 / 16.2; 2.2 / 3.1; 3.6 / 5.2 |
| **EV5 C with R-N** | as CCEU2 | 1.30 / 1.68 | 40.8 | 53.0 / 68.5 |
| **EV6 record line / E / I** | as CCEU2 | 1.18 / 1.66; 1.18 / 1.66; 1.10 / 1.54 | 10.4 / 15.2 / 13.0 | 12.3 / 17.3; 17.9 / 25.2; 14.3 / 20.0 |
| **EV6 J-ct-ag·h** / J-iv-a / J-ta″ | as CCEU2 | ≈ 1.16 / 1.51; 1.25 / 1.65; 1.34 / 1.85 | **8.8** / 4.85 / 8.6 | 10.2 / 13.3; 6.1 / 8.0; 11.5 / 15.9 |
| base parts (map family and g3; cache; EQ6) | — | 1.42 / 1.87; 1.80 / 2.35; 1.10 / 1.54 | 167.65 (+3.9); 0.75; 15.7 | — |

Phase 0a's `perf.block_profile` replaces every κ̂. **None is measured.** On the one footing the 3090/4090 ratio of every EV block stays inside 1.28–1.45, which is CCEQ2's band.

---

## 4. The critics' home sets (EV1's 21), re-summed with the EV figures (none ranked)

**Label (CCEQ3's, kept):** "The cut order applies only inside a set the operator has chosen, on an overrun the operator has accepted. It never selects, ranks or proposes a set. The order of rows follows the critics' files, not any preference."

Base = anchor 146.9 + EN2 lean 20.75 + EQ6 lean 15.7 + cache 0.75 = 184.10; sets that add g3 add 3.9. **Each EU block is replaced by the EV block that deepens it:**
- EU2 A lean → EV5 A lean **+ A-N** (15.0; booked by its owner on every set holding A lean); A acts, B, V-N and C unchanged;
- EU3's lines → EV6's (unchanged in price);
- **EU4 → EV2's block 25.65, which holds the hard-tanh arm's cell, so Z17 and Z18 become one set**;
- **EU5 → EV3's 38.79**;
- EU6 → EV4's 21.1 (unchanged).

| Set (not a ranking) | Blocks (EV) | Data-centre | Home days at κ 1.3 / 1.6 / 2.0 | 4090: h; days | 3090: h; days | Δ vs EV1's B.1 |
|---|---|---|---|---|---|---|
| Z1 | base + A + A-N + B + V-N | **210.63** | 11.41 / 14.04 / 17.55 | 295; 12.3 | 391; 16.3 | +1.30 (A-N) |
| Z2 | base + A + A-N + A acts + E | **218.90** | 11.86 / 14.59 / 18.24 | 306; 12.7 | 405; 16.9 | +1.30 |
| Z3 | base + C (with R-N) | **224.90** | 12.18 / 14.99 / 18.74 | 310; 12.9 | 408; 17.0 | 0 |
| Z4 | base + B | **193.77** | 10.50 / 12.92 / 16.15 | 268; 11.2 | 356; 14.8 | 0 |
| Z5 | base + A + A-N + B | **208.77** | 11.31 / 13.92 / 17.40 | 293; 12.2 | 388; 16.2 | +1.30 |
| Z6 | base + A + A-N + A acts + B | **213.37** | 11.56 / 14.22 / 17.78 | 299; 12.5 | 396; 16.5 | +1.30 |
| Z7 | base + A + A-N + A acts + I | **216.70** | 11.74 / 14.45 / 18.06 | 302; 12.6 | 399; 16.6 | +1.30 |
| Z8 | base + g3 + A + A-N | **203.00** | 11.00 / 13.53 / 16.92 | 287; 12.0 | 379; 15.8 | +1.30 |
| Z9 | base + g3 + A + A-N + A acts | **207.60** | 11.24 / 13.84 / 17.30 | 293; 12.2 | 387; 16.1 | +1.30 |
| Z10 | Z9 + B + V-N | **219.13** | 11.87 / 14.61 / 18.26 | 307; 12.8 | 406; 16.9 | +1.30 |
| Z11 | Z10 + J-vp-n main (only under its rule) | **222.24** | 12.04 / 14.82 / 18.52 | 310; 12.9 | 411; 17.1 | +1.30 |
| Z12 | Z9 + EV6 record line | **218.00** | 11.81 / 14.53 / 18.17 | 305; 12.7 | 404; 16.8 | +1.30 |
| Z13 | Z9 + C | **248.40** | 13.46 / 16.56 / 20.70 | 346; 14.4 | 455; 19.0 | +1.30 |
| Z14 | Z8 + ET3 main | **236.10** | 12.79 / 15.74 / 19.68 | 330; 13.8 | 434; 18.1 | +1.30 |
| Z15 | Z9 + ET3 main | **240.70** | 13.04 / 16.05 / 20.06 | 336; 14.0 | 442; 18.4 | +1.30 |
| Z16 | base + g3 + C | **228.80** | 12.39 / 15.25 / 19.07 | 315; 13.1 | 415; 17.3 | 0 |
| **Z17 = Z18** | base + A + A-N + EV2 block (arm cell inside) | **224.75** | 12.17 / 14.98 / 18.73 | 309; 12.9 | 409; 17.0 | Z17 +4.00; Z18 +1.30 |
| Z19 | base + B + EV3 | **232.56** | 12.60 / 15.50 / 19.38 | 307; 12.8 | 411; 17.1 | +2.52 |
| Z20 | Z10 + EV4 | **240.23** | 13.01 / 16.02 / 20.02 | 334; 13.9 | 442; 18.4 | +1.30 |
| Z21 | base + g3 + A + A-N + A acts + EV4 | **228.70** | 12.39 / 15.25 / 19.06 | 320; 13.3 | 423; 17.6 | +1.30 |
| *scale* s1 | base + EV2 block | 209.75 | 11.36 / 13.98 / 17.48 | 284; 11.8 | 377; 15.7 | +2.70 |
| *scale* s2 | base + EV3 | 222.89 | 12.07 / 14.86 / 18.57 | 296; 12.3 | 395; 16.4 | +2.52 |
| *scale* s3 | base + EV4 | 205.20 | 11.12 / 13.68 / 17.10 | 284; 11.8 | 375; 15.6 | 0 |
| *scale* s4 | Z5 + EV2 block | 234.42 | 12.70 / 15.63 / 19.54 | 320; 13.3 | 425; 17.7 | +4.00 |
| *scale* s5 | Z10 + EV2 block | 244.78 | 13.26 / 16.32 / 20.40 | 334; 13.9 | 443; 18.5 | +4.00 |
| *scale* s6 | Z10 + EV6 record line | 229.53 | 12.43 / 15.30 / 19.13 | 319; 13.3 | 423; 17.6 | +1.30 |
| *scale* s7 | Z10 + EV3 | 257.92 | 13.97 / 17.19 / 21.49 | 346; 14.4 | 461; 19.2 | +3.82 |
| *scale (new)* | base + EV2 block + J-sm·𝒮 adder | 229.30 | 12.42 / 15.29 / 19.11 | 305; 12.7 | 406; 16.9 | new |
| *scale (new)* | Z5 + EV2 block + J-sm·𝒮 adder | 253.97 | 13.76 / 16.93 / 21.16 | 341; 14.2 | 454; 18.9 | new |
| *scale (new)* | base + EV4 + J-cat-b | 219.00 | 11.86 / 14.60 / 18.25 | 301; 12.6 | 399; 16.6 | new |

**Reading the table (facts, no ranking).**
- **On EV figures, EV1's twenty-one sets are twenty distinct sets** (Z17 = Z18, as Y12 = Y17 merged in round EU).
- Data-centre 193.77–248.40. **At κ 1.6 they take 12.92–16.56 days; on the one footing, 11.2–14.4 days on a 4090 and 14.8–19.0 on a 3090.**
- What moved the sums: A-N (+1.3 on every set holding A lean, ≈ +0.09 day at κ 1.6), EV3's C6 (+2.52), and EV2's arm cell inside its block. The anchor still dominates every sum.
- **Not booked in any row** (sensitivities beside):
  - coverage ≈ +2.1 (≤ 4.5 with EV6's window);
  - the ladder re-runs +0.98 / ≈ 0.9 / ≈ 1.2, and C's likely ×10 re-run under §2.4's rule;
  - EV6's `ghost_k` cells +0.92 / +0.93 and confirmation gates +0.47 / +0.38;
  - EV2's n_cap cell +1.5 and V-SM-j eigendecomposition +0.3–0.6;
  - EV3's `sg` +12.6 and J-ps·sm cell ≈ 3.3;
  - EV4's rule reruns 0–4.4;
  - `fd` +0.88; the V2.pk-d CPU pass 0.1–0.3; the unfused body runner ≤ 0.3.
- **Configurable only after v10.8:**
  - every set holding EV5's blocks needs W-1 to W-5 and W-8;
  - every set holding EV6's needs W-17 to W-21;
  - Z17 = Z18, s1, s4, s5 and the J-sm·𝒮 rows need W-2, W-6, W-10 to W-15 and W-27;
  - Z19, s2 and s7 need W-22 and W-23 (and W-16 for J-ps·sm);
  - Z20, Z21, s3 and J-cat-b need W-7, W-22 and W-25 (and W-2 for J-cat-b).

---

## 5. Most promising and boldest (on this angle)

- **Most promising: EV5 (the need family frozen on the code of record).**
  - It is the file that made "one law" one importable object with identity tests, an independent reference runner and a display check. Every body-holding join of this round (J-sm·𝒮, J-cat-b) can now rest on it, once W-2 aligns their calls.
  - It carries the record's most trainable block (setting B, J-vp-n) and its thinnest (C) unchanged. It closed the last unbooked sham (A-N). It is identical to the token.
  - Its open items are code housekeeping (W-1 to W-5, W-8) and one ladder reading (T2). None touches stability.
- **Boldest: EV3 (the particle state, with J-ps·sm).**
  - It is still the only carried distribution over whole hypotheses, now with an unbiased forward at the exact cell for every α, a bounded cloud, and a decisive comparison (C6) that can refute it.
  - J-ps·sm is the boldest join of the round. It is a population of hypotheses each moving on a learned slow manifold, which under hardtanh could keep *where on a resting set* she is uncertain across an absence. No single trajectory can do that.
  - It is also the costliest new field (38.79, decode-bound). It needs W-16 before its join is codable.
- **Beside them (facts, not picks):**
  - EV2 is the most stable new state by construction, and is now honest about what it forgets. Its absence needs W-10 and W-11 to be both legal and cheap.
  - EV4's slot logic is now exact, but its gradient path got worse at death (EV4-T1).
  - EV6 needs only harness alignments.
  - EV1 is right in almost every item and wrong in two places that matter (O-1, O-2).

---

## 6. Joins and special cases (each at most three equations)

| Join or nesting | Lines | On this angle | Price adder (data-centre) |
|---|---|---|---|
| **J-sm·𝒮** (EV2; written, 482 / 529 / 612) | 3 (tuple, R-S1) | trainable as J-sm. The body's gradient passes through z ⊙ (q − q⁰), slow at birth (ladder on `port.body_grad_share`, §2.4). Needs W-2, W-6 and W-27 | 19.55 (with its sham and R = 40 cells) |
| **J-ps·sm** (EV3; written, 440 / 460 / 543) | 3 | P-C per particle. Codable only on EV2's step and tick plan (W-16); EV3 restates (2·sm) at equal count | ≈ 3.3 gate cell beside; a full run ≈ EV3 lean |
| **J-cat-b** (EV4; written, 625 / 704) | 3 (tuple) | the body inside the scan through `apply` (bit-equal to `run_ref`'s op order). Needs W-2 and W-7; EV4-T1 applies to it unchanged | 13.8 beside main; 26.1 alone |
| **J-ps·sm with `sm.act = hardtanh`** (EV3 counts it, 449 / 469 / 552) | 3 | the one form where the cloud's spread along a resting set can survive an absence. It inherits EV2-T3's dead-unit share (print `sm.clip_share` per particle) | as J-ps·sm |
| **J-ct-ag·h ⊃ J-ct-ag** (EV6; `nest.ctgh_ctg`); record line = ET4's H ⊃ ET6's J-tc-a | 3 | one acts line serves every set; Z12 unchanged | 8.8; record line 10.4 |
| **Refused on this angle** | | J-sm·𝒮 and J-cat-b sharing one body copy in one set (two families, one body: refused since round ER); J-sm-b, the body's level into line (1) (EV2 records it, unbooked: a write path for the level, so a placement for `ache.ages`, at ≈ +5 tokens); a need port into J-cat-b's placement (a write, refused by CCEU3 and EV4) | — |

**Special cases (exact by flags):**
- J-sm·𝒮 at W_d ≡ 0 is J-sm bit for bit (`nest.jsm_s_jsm`).
- J-ps·sm at N = 1 with the noise off is J-sm with e in place of ξ.
- EV3 at N = 1 is a stochastic GRU, and at its exact cell gives FIVO with the carried mass.
- EV4 with births off, U frozen, ρ = 1 and κ₀ = 0 is normalised linear attention over K keys; it is a near (not exact) special case of EH2.
- EV5's settings at their ET flags are ET2, ET5 and (by recount) ET3.
- EV6's record line at `bank = off` is ET4's H.

---

## 7. For the home desktop (proposed, not decided; the final training set is the operator's)

From all rounds since EA, on this angle, I propose the same three lines as CCER2 to CCEU2, now in their EV forms, on the shared base (the v10.x map family with EH2, EN2 lean, the cache):
- **EQ6** (J-tc, with the reference gap sub-step and stacked views);
- **EV5 setting B** (J-vp-n with J-vp main inside it, V-N if the port is wanted);
- **EV5 setting A** (the satiable body, lean, on the one `BodyLaw`, now with its sham A-N).

The criteria:
- codable on v10.8 with the fewest W-items (W-1 to W-5, W-8);
- stable on 100-ms windows with the repairs above;
- ≥ 7.5 GiB headroom at every stage;
- no new field yet.

Each new field is still one gate run from knowing whether its state is alive (J-sm: z used, `sm.trunc_move`; EV3: the cloud not collapsed; EV4: slots neither churning nor exploding), and none of those runs exists. **EV2 is the new field closest to that gate**, once W-10 and W-11 are in. Its scale row is printed below.

**None of the sets below is ranked. Which set is trained is the operator's.**

| Set (not a ranking) | Designs | Data-centre central | Home days at κ 1.3 / 1.6 / 2.0 | 4090 (one footing) | 3090 (one footing) |
|---|---|---|---|---|---|
| **Q1** | base + EQ6 + cache + EV5 B | 193.77 | 10.50 / 12.92 / 16.15 | 268 h; 11.2 d | 356 h; 14.8 d |
| **Q2** | Q1 + EV5 A lean + A-N | 208.77 | 11.31 / 13.92 / 17.40 | 293 h; 12.2 d | 388 h; 16.2 d |
| **Q3** | Q2 + EV5 A acts (J-allo-a under the contract) | 213.37 | 11.56 / 14.22 / 17.78 | 299 h; 12.5 d | 396 h; 16.5 d |
| *Q2 + V-N (for scale)* | Q2 + J-vp-n's equal-state block | 210.63 | 11.41 / 14.04 / 17.55 | 295 h; 12.3 d | 391 h; 16.3 d |
| *Q2 + EV2 (for scale)* | Q2 + the J-sm block (arm cell inside) | 234.42 | 12.70 / 15.63 / 19.54 | 320 h; 13.3 d | 425 h; 17.7 d |

**Adders for anyone composing another set** (data-centre net; 4090 / 3090 h):
- EV2 block 25.65 (26.9 / 37.2); J-sm·𝒮 19.55 (21.1 / 28.9);
- EV3 38.79 (39.6 / 55.1);
- EV4 21.1 (27.0 / 35.9); J-cat-b 13.8 (17.7 / 23.5);
- EV5 C 40.8 (53.0 / 68.5);
- EV6 record line 10.4 (12.3 / 17.3); E 15.2 (17.9 / 25.2); I 13.0 (14.3 / 20.0); J-ct-ag·h 8.8 (10.2 / 13.3) on EQ4 main 21.9;
- ET3 main 33.1 (43.0 / 55.3); g3 3.9.

**Prerequisites before any of these runs:** v10.8's W-1 to W-5 and W-8 (Q1–Q2; Q3 also W-17 to W-20 for the contract), the V2.pk-d CPU pass, and `perf.block_profile` with J-vp's fast path at the gate's measured clip share.

**What Q1–Q3 do not train:** acts beyond J-allo-a (Q3), replay (EV5 C), and every new field (EV2–EV4).

---

## 8. Slots for round EW (a deepening round)

### Six designers (if EW starts before 2026-12-23 03:00 KST)

| Slot | Kind | Task |
|---|---|---|
| **EW1** | deepen EV1 | **v10.8 and harness v22:** §1.2's W-1 to W-28 as code and tests. First EV5's module as the one file (W-1 to W-3, `body.call_sites`), then the tick-plan gap form (W-11, W-12) and the snapshot kind (W-10), then the length-scaled tolerances (W-4, W-15) and the event-sparse coverage (W-18). After that: the EV blocks booked (W-22 to W-24), §4's twenty sets re-summed on the one footing (none ranked, with the cut-order label), and Z17 = Z18 merged |
| **EW2** | deepen EV2 | **J-sm and J-sm·𝒮 codable on v10.8:** the join's calls on the record's signatures (W-2, W-6); the reverse kernel's fixed-order parameter gradients (W-13); the exact identity tick (W-12); Gram σ_max on the host (W-14); `sm.clip_share`; the join's ladder on `port.body_grad_share`; `gap_form` per component (W-27); `sm.Step` filed as the module J-ps·sm imports (W-16) |
| **EW3** | deepen EV3 | **J-ps·sm on EV2's step and tick plan** (W-16), restated at equal count; P-C re-proved on the forward-Euler share; `ps.logmass`; the `sg` form at α = 0.5 checked in the original (EV3's open item); C6's price confirmed |
| **EW4** | deepen EV4 | **the categories' gradient path at death:** the pre-registered order of the churn and gradient rules (EV4-T1); `cat.gain_bound` by mass band; the stable log-birth term and the capacity guard (EV4-T2); J-cat-b on the record's body signature (W-2) and `need.derange` for C-N (W-7) |
| **EW5** | deepen EV5 | **the frozen family's test numerics:** the fp64 `run_ref` with the length-scaled backward bound (W-4); the denormal clause (W-5); the ladder rule on body-gradient share and walk ratio (EV5-T2), the same rule offered to every join that holds a body |
| **EW6** | deepen EV6 | **the act lines' coverage logic:** first effects measured from gating events on the event-sparse life (W-18), with `tc.first_effect_bound` against them; the coverage price at δ + 51 under v10.8's forcing (W-17); J-ct-ag·h's host rows (W-20) |

### Two designers and one critic (if EW starts after 2026-12-23 03:00 KST)

| Slot | Kind | Task |
|---|---|---|
| **EW1** | deepen EV1 | **v10.8 and harness v22** with §1.2's list, the EV owners' code-level repairs of this file placed as [P-EVn] requirements (EV5's tolerance and denormal clause, EV2's kernel and identity tick, EV3's restated join, EV4's rule order and stable birth term, EV6's coverage), and §4's sets re-summed, none ranked |
| **EW2** | deepen one new field | **EV2 (J-sm and J-sm·𝒮) codable on v10.8.** On this angle it is still the new field closest to a first gate: the most stable state, the cheapest new block, and the field whose open items are engineering (W-10 to W-15) rather than stability. **EV3 with J-ps·sm** is the alternative, if the operator prefers the field that answers the brief's question about a distribution. That choice is the operator's or the coordinator's, not this file's |

---

No experiments, training or simulations were run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
