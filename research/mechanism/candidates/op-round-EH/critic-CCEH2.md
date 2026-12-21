# Critic CCEH2, round EH: trainability and implementability

Critic CCEH2, round EH, 2026-12-21. Angle: whether EH1 can be coded directly with the store on and every hosted setting; shapes, gradient flow, stability over chained sessions and day-long gaps, memory and GPU-hours on one 24-GB GPU, live parity; whether EH6 (harness v7) is sufficient, fair and consistent with EH1–EH5 as they were actually written; budget and run order for two or three training picks.

**Read:**
- problem-core-operation.md (both decisions; the 2026-12-21 section in full);
- op-round-EH/00-brief.md, with its Critique section followed as written;
- EH1–EH6: in full where they bear on code, shapes, memory, tests, interfaces, budgets and rules; the equations of each;
- op-round-EG/critic-CCEG2.md in full, and the EG files where the EH files cite them;
- the top of report.md (the summary and the Report 132 header).

**No data was opened. Nothing was trained, simulated or run. I made no private checks.** Every memory, time and multiply-add figure below is my own arithmetic from the shapes and per-epoch figures the files state. They are estimates, not measurements and not evidence.

---

## 0. Equation count first

| Design | Parent (per the brief) | Count as written | Longer or shorter than the parent | Honest? |
|---|---|---|---|---|
| **EH1** code base v3 | EG1 | 3 display lines and 3 assignments per setting, write form and flag; each hosted setting (cause, vol, td, td-C, vol × td) is its own 3 | **The lines EH1 owns (S, C, read) are identical** (246 and 296 tokens in its script). Hosted lines: cause +10 % (it now carries EG2's log-form lines), vol +4 %, td and td-C identical, vol × td new (−10 % against EG3-A with its table). All six line sets together: +2.3 %. Where-list +4 items | yes. Its own script; compare within the file only |
| **EH2** causes, safe and scale-free | EG2 | 3 (λ carried in a table; η = (Λ, H) as one rule on a stacked state; read) | **+1.7 %** on CCEG1's footing (292 against 287). The scale-free levels, tempering and numerics change only where-list definitions | yes |
| **EH3** causes of discounted futures | the shorter of EG2 and EG3-C (EG3-C) | 3, with one recurrence (η). Line (1) is a function again, not a carry | **+14 %** against EG3-C with its table (299 against 262); +34 % against EG3-C's displayed lines alone; +4 % against EG2 | yes. All the growth is EG2's side: the likelihood normaliser and the mixture read |
| **EH4** TD on the lived part | EG3 | 3 per setting (M; Λ, V or A; read) | **0 %** in EG3's convention for C, V and A. (2A) is +1 token (≈ +0.3 %) on CCEG1's footing. Where-list +2 items (z_f with ŝ²_f; c_ℓ) | yes |
| **EH5** changeability and precision | EG4 (part V), EG5 (part P) | 3 per family and arm | **V: +5.9 %** (287 against 271), all of it c_ℓ written into line (2). **P: arms C and K 0 %; the new arm F +7.1 %** against EG5's KDN arm | yes |
| **EH6** harness v7 | EG6 | exempt | — | — |

**No design added a line. Three files got longer (EH2 +1.7 %, EH3 +14 % against its shorter parent, EH5-V +5.9 %, EH5-P arm F +7.1 %); EH1's own lines and EH4's lines did not grow at all.** Each file counts on its own footing, so the percentages compare a file with its parent, not files with each other. EH1 used its own script (cause 270 tokens), while EH2 and EH3 used CCEG1's (EG2 287): the two are not comparable.

---

## 1. Facts that bind several designs (cited below as J1–J7)

**J1. Checkpoint boundaries now hold contexts, so "every 10 steps" (CCEG2 H5) is the wrong repair for the map family.**
- With H1 applied, each ring record carries the birth context c (512 fp16 per seat), and in the K4 phase c_w beside it. A record per seat is then ≈ 1.31 kB (c 1,024 B, logits 256 B, weight logits 32 B, flag), so the **current 600-step block is ≈ 1.6 MB per stream, ≈ 101 MB at B = 64, and ≈ 180–200 MB in the K4 phase**.
- The ring is written out of place (EG1's design, needed so that a closing inside the chunk sends gradient to the MLP; EE1's T22). A checkpoint segment saves its inputs, so **every boundary holds its own version of the current block**, plus the map state (S: 2 × 910 × 128 fp32 ≈ 60 MB at B = 64).
- At L = 600 with a boundary every 25 steps: 24 × (101 + 60) MB ≈ **3.9 GB**, not EH1's "+0.3 GB".
- At L = 1,200 with a boundary every 10 steps: 120 × 161 MB ≈ **19 GB** outside the K4 phase and ≈ 29 GB inside it, before activations and the 1,200 per-step outputs (≈ 3 GB). That does not fit 24 GB.
- EH2 found the same thing for the cause module (its §3: single-level every 10 at 22.9–25.5 GB) and proposed **two-level checkpointing** (outer segments of 100 steps, inner of 10): 12 + 10 = 22 live boundaries, ≈ 3.5 GB for the S long run (≈ 5.5 GB in the phase).
- *Repair (no line changes):*
  - two-level checkpointing is the default in EH1's `core.py` for every L = 1,200 run of a map entrant (≈ +25 % time on those runs only, ≈ +0.6–1.0 GPU-h in EH1's plan);
  - each file's memory table states its boundary term as (number of live boundaries) × (state + current ring block + tables);
  - a phase-0 memory test runs one L = 1,200 chunk in the K4 phase at B = 64 (B = 48 for A0) with `torch.cuda.max_memory_allocated` logged.
- The alternative, EH2's in-place, no-gradient context field (its C33), also fixes memory. But it removes the within-chunk gradient from closings into the MLP, which EH1 keeps. **It is a different gradient flow, not a free saving.** I would keep EH1's versioned field and use two-level checkpointing.

**J2. The trackers have two warm rules.**
- EH1, EH2, EH4 and EH5 say a level code is **inactive** (EH1: `nan`) until 10/(1 − p) samples.
- EH6 §4.1 says the **population table** governs until warm, and gives the reason: a per-frame statistic (the harness's common z̄²) reaches 10⁵ samples only on lives longer than ≈ 2.8 h. Under a cold start the 99.99th code would be scored as "unset" on most streams.
- EH1's own gate check, "tracker warm-up share under 20 % of post-curriculum steps", would fail on the common criterion at the high code for that reason.
- Also, `nan` as a sentinel is fragile. Comparisons against nan return False, which is fine, but any arithmetic on κ before the `where` (for example ς's rsqrt against a level, or a log) gives nan gradients in the unselected branch.
- *Repair:* EH6's rule binds everywhere: population until warm, with the share logged. Take the population table from the training batch's own trackers, summed without gradient at each 10 % checkpoint, at no extra pass. Where a file keeps a cold sentinel, it is +∞ (never active), not nan. TR6 is imported by every file.

**J3. "One `td_evidence`" has four signatures and two z_f forms.**

| Where | Signature | Returns | z_f |
|---|---|---|---|
| EH1 §2.5 | `td_evidence(m, s, om, g, Sb, kp, kn, clock)` | (π, err_var_C) | where-list 10: z_f² = (f − M̄_h k_t)²/ŝ²_h, per row, at the **bootstrap** key |
| EH4 §3 | `td_evidence(m, g, vs, om, v_boot, clock, boot_noise)` plus a separate `err_var(…, setting)` | π only | **frame form**: e_f = f − (M̄ k_{t−1})_{h=1}, at the **write** key, fastest row, the same value on all seven rows |
| EH6 §7 | `td_evidence(m, ς, ω, γ, k_prev, k_now, Σ̄)` | (π, err_var) | per row at k_t, as EH1 |
| EH3 (call) | `td_evidence(m, g, gh, sigma(…), dt, cfg, u)` | π, and needs a **per-hypothesis** variance no other signature gives | per row at the present posterior q̄_t |

- EH4's §2.3 algebra shows that the per-row form is biased on slow rows (1.2 at 410 s with Δμ = 1, 1.8 with Δμ = 2), while the frame form stays at 1.00 ± 0.014. **EH4 owns `td_stat` (EH1 says so), so the frame form governs.** EH1's where-list 10, EH6 §7 and EH3 carry the form EH4 rejected.
- The TT namespace collides again:
  - EH1: TTn = EG3's Tn for n = 17…30, with TT30 the rate test, TT32 "same function object" and TT33 the vol × td bracket.
  - EH4: TT20 = rate test (EG3's T30), TT23 = Riccati, TT24 = guard, TT30 = compiled = eager, TT32 = the key-route diagnostic, TT34–TT40 new.
  - EH6: T-TD1–T-TD5.
- *Repair:*
  - `td_evidence` returns π only, with EH4's signature (`boot_noise` as the gate arm).
  - `err_var(Σ̄, kp, kb, g, ω, setting)` is a second shared function, with a `per_hypothesis=True` mode that returns [·, K] for the cause × td entrant.
  - `zf(f_raw, rp_fast, s2_fast)` is a third, in EH4's frame form.
  - EH6 owns one numbering table, test name → content, and every file imports by name, not number.

**J4. The u layout still does not meet in four places.**
1. EH2 asks for a 40th slot (the overlay level z_A).
2. EH1's `hold_stat` (sub-row bit 1 in C) has no place in v7, where sub-row 1 is "own-statistic scope; other entrants 0".
3. EH3 uses a 2-slot `cause_birth` (learned = all zeros), which v7 withdraws.
4. EH1 maps v6's floor (2 slots) and store (4 slots), while v7 has floor 3 and store 3.

Also, EH5-P projects 39 inputs, while v7 specifies c = [u; log δt; g_t] ∈ ℝ⁴¹.
- *Repair, keeping 39 slots and one network shape:*
  - **encode z_A as the value of the overlay one-hot slot** (0.5 + z_A/2 ∈ [0.5, 1]; any nonzero value means overlay; U1 round trip extended);
  - sub-row 1's meaning per entrant becomes a table in v7 (C: `hold_stat`; cause: `keep_stat`; td: `keep_statistic`; vol: `keep_changeability`);
  - EH3 uses v7's 3-slot one-hot;
  - EH1's T45 is re-run against v7;
  - EH5-P widens to 41.

**J5. Hold support differs between the code base and the modules.**
- EH1 §2.6 lists cause as "not implemented" and vol × td as "deviation".
- EH2 implements hold on cause (C31).
- EH3 implements it on cause × td.
- EH4 implements it in C and V, but in A it "raises at construction" (TT35).
- *Repair:* the module governs (EH2, EH3 and EH4 own their settings). EH1's supported-combination table copies each module's T-H result. vol × td hold is "not implemented" until EH4-A implements it.

**J6. c_ℓ at "learned" is computed three ways.**
- EH1: "by quadrature without gradient".
- EH4: a 32-point Gauss–Hermite sum, differentiable in ν.
- EH5: 64 nodes, differentiable, and its check shows that 32 nodes are off by 1.4·10⁻³ at ν = 1 and 1.5·10⁻² at ν = ½. EH5 floors ν at 1; EH4 does not.
- *Repair:* one `vol_centre(level, ν, form)` from EH5, with 64 nodes, differentiable in ν, and ν ≥ 1 in every entrant that squares ς̃Z (EH4-A included). EH6 §5.6's table quotes the 32-point values and also allows log1p "at learned or dilute". **EH5, EH1 and EH4 all restrict log1p to dilute levels.** v7 should say dilute only.

**J7. Host syncs and data-dependent branches inside compiled segments.**
- EH1's `cert_write` has `assert (den > 0).all()` and `if idx.n:` every step. Both force a device-to-host sync, and under CUDA graphs per 25-step segment both are graph breaks.
- EH1's per-step bucket choice ({1/8, 1/4, 1/2, 1} of rows) is also data-dependent inside a captured segment.
- *Repair:*
  - fix the bucket per segment: the maximum over the segment's steps, read from the store's replay mask before the segment, which the precomputed schedule already exposes;
  - run the fp64 path unconditionally on that bucket, empty or not;
  - accumulate min(den) on device, and assert every 1,000 steps (or use `torch._assert_async`).
- The LU timing plan then times what will actually run.

---

## 2. Per design

### 2.1 EH1: the map code base v3

**Strongest form.**
- **It closes every CCEG2 item against EG1, in code and with a named test.** I checked each:

| CCEG2 item | EH1 | Closed? |
|---|---|---|
| EG1-S1: J > 2 increment off by 1 + πΣ̄ε, negative at 10⁸ | Σ̄ and 𝐀 cast to fp64 **before** `pair_contract`; den asserted; T26″ with fractional keys next to held slots. Its private table (112× and negative in 105/300 at 10⁸ in fp32; 6.9·10⁻⁸ in fp64) matches my algebra in CCEG2 | **yes** |
| EG1-S2 = H1: far-bin weight heads ungraded on 60 % of streams | `record_ctx = birth_c` default; every key and weight logit recomputed at closing (`closing_heads`); T49′, T40′; per-bin weight-head gradient logged; `logits` kept as a gate arm | **yes** for the ring. Store records keep logits only (EH1's own objection 9, logged), so the store tier keeps the old cut |
| H2: trackers | `Pct` in `MapCore`'s state; 128 log bins over [10⁻⁴, 10⁴]; reset per life; read at t − 1 (identity 12, T53); hold over unheld entries (T54); T51, T52 | **yes**, except the warm rule (J2) |
| H3: u | v6's 39 slots, no extra slot; T45 | **partly** (J4: v7 moved slots; `hold_stat` has none) |
| H4: Python branch on a per-stream row | `tree_where(cfg.strict(u), …)` | **yes** |
| H5: long runs | every 10 by default | **yes as asked, but J1** |
| H6: every-level sign rules | slot against delta goes to Rule A [P-EH6] | **yes** |
| H7: band pair | booked by EH4, outside EH1's C/slot run | **yes** |
| minor 1: J_eff per batch; LU timing | per-row J_eff with four padded buckets (T27′, T56); timing plan with a pre-registered use; +2–4 GPU-h contingency | **yes** (J7 for the bucket inside graphs) |
| minor 2: hand-written backward | autograd inside a per-step checkpoint; the O(s²) additions-only exclusive Cauchy–Binet sum (identity 10) | **yes**. I re-derived the split S_j = Σ_{l<j} r_l + Σ_{k>j} R_k + Σ_{k<j} U_{k,j+1}, and it covers every pair (k, l) with k, l ≠ j exactly once |
| minor 3: trackers as state | as H2 | **yes** |
| minor 5: td-C ≠ EG3-C; vol × td refused | one `td_evidence` with φ^TD and the KTD variance; TT20 retired; vol × td supported (1·tA)–(3·tA) | **yes** in forms, **no** in signature and numbering (J3) |
| minor 6: A0's K4 phase | compared within A0 only; effective strict share reported | **yes** |

- **Identity 11 (tiny writers at first order) is right:** G = diag(π) − diag(π)B diag(π) + O(π³), so G_ii = π_i is the exact value and derivative to first order. No 1/π of a tiny number is formed.
- **The budget adds up.** My sum of its rows:
  - first wave 43.0–79.4 (central 61.2); with the store tier 65–119 (central 92);
  - its full-run row (14.5–24.9) is 0.2–0.6 above the sum of its per-epoch table (14.3–24.3), which is immaterial.
- **Can EH1 be coded directly now?**
  - **Store off: yes,** for S, C, C/slot, the GDN family, EB1 and ν = ∞, apart from J7's sync points.
  - **Store on: yes,** after J1 and J7. The numerics are right; memory and graph capture are what is left.
  - **Hosted cause and vol: yes,** behind the interface, once EH2's and EH5's modules replace the interim ones.
  - **td, td-C and vol × td: yes in lines, but not yet one thing in code** (J3: signatures, z_f's form, test numbers).
  - **cause × td: reserved,** with the interface ready (see EH3's table).

**Objections, each with a repair.**

**S1 (J1). The long-run and A0 peaks do not hold once contexts sit in versioned ring blocks.**
- EH1 §3.3's "+0.3 GB ring contexts" counts the ring once.
- With 24 boundaries at L = 600 the ring term is ≈ 2.4 GB, or ≈ 4.3–4.8 GB in the phase. So:
  - C reaches ≈ 12.7–17.2 GB (≈ 14.6–19.6 in the phase);
  - **A0 at (64, 600) reaches ≈ 18.7–21.2 GB, past EH1's "under 19 GB" line**, though still under 24.
- At L = 1,200 every 10, S and EB1's "11–12 GB" becomes ≈ 25–27 GB, and A0's long run at B = 48 also exceeds 24 GB.
- *Repair:* J1 (two-level checkpointing for every long run; boundary term written into the table; a phase-0 memory test in the phase). For A0 at L = 600, either every 25 two-level or B = 48 throughout. Budget: +0.6–1.0 GPU-h on S and EB1's long runs, and +0.5–1 on the store tier's A0 long run.

**Minor (each with a repair).**
1. **J2:** the cold warm rule and the nan sentinel. *Repair:* EH6's population-until-warm; +∞ where cold.
2. **J7:** host syncs and per-step buckets inside graphs. *Repair:* as J7.
3. **J3:** `td_evidence` returns (π, var) here, π elsewhere; z_f per row at k_t here, frame form in EH4; the TT numbers collide with EH4's. *Repair:* J3's three functions and one name table. EH1's where-list item 10 takes EH4's form.
4. **J4, J5:** `hold_stat` has no v7 slot; the cause and vol × td hold rows disagree with EH2 and EH4. *Repair:* J4's sub-row table; J5.
5. **J6:** c_ℓ at learned "without gradient". *Repair:* EH5's differentiable 64-node `vol_centre`.

**Gradient flow.**
- Clean: no √π; fp64 LU with a finite derivative; first-order tiny writers; autograd everywhere.
- Closings across a chunk boundary train the heads (on detached stored c). Closings inside a chunk train the heads and the MLP.
- The remaining cut is the store's replay weights (logged).

**Stability.** As EG1: gaps are one step, the ceiling holds under r_min > 0, and the hull holds.

**Live parity.** T24, T27′, T39, T49′ and T52 (trackers inside).

**Verdict: in.** Serious 1, minor 5. Store-off can be coded now. Store-on and the long runs need J1's checkpoint driver first, which is a day's work in `core.py`.

---

### 2.2 EH2: causes, numerically safe and scale-free

**Strongest form.**
- **The three EG2 defects are closed exactly.**
  - The carry is a log-posterior in fp32, so neither pass takes a log of a stored probability (C8′ at a 200-nat gap).
  - C2 is exact by construction: under `lik = off` the table is bypassed and the key is recomputed from the record by EH1's own function.
  - The **new numerical finding is real and important.** The expanded likelihood Σ OY²Λ̃ − 2Σ OYΛ̃M + Σ O(Λ̃M² − log Λ̃) has absolute fp32 error ≈ 10⁻⁷ Σ OΛ̃y², which at Λ̃ ≈ 10⁶ is hundreds of nats in cause differences. Forming the residual first makes the error proportional to the misfit. That is the same lesson as EG1's fp64 B: when certainty is large, cancellation must not happen in fp32. The cost is equal (Λ̃ and R at the same shape).
- **Tempering by w_i** makes the E-step and the M-step use one observation model (C27), at 0.1 PK′.
- **The scale-free levels** (α = A_rel(sg N + 1)) keep P(new | equal fit) constant in N (C28), with stop-gradient on N, so the network cannot move a level.
- **The memory section is the best in the round.** It writes Peak ≈ boundaries × S + segment × A + L × d + F and shows why single-level every 10 is wrong for a heavy-state entrant. I checked its arithmetic:
  - 120 × 0.117 GB + 10 × 0.3 GB + 3 GB + 2.5 GB ≈ 22.5 GB;
  - two-level: 22 × 0.117 + 3 + 3 + 2.5 ≈ 11 GB.
  - Both agree with its table, and J1 generalises it to EH1.
- **The budget adds up** as written: 27.7–49.2, central ≈ 38.

**Objections, each with a repair.**

**S1. Its decisive comparison relies on runs that no file books.**
- EH2 counts only if it beats EE1-C/slot "by more than both twice the seed SD and the bootstrap half-width". It takes "C/slot's seeds from EH1" and "C/slot's long run shared with EH1".
- **EH1 books seeds for S, C and the better GDN only, and long runs for S and EB1 only.** So C/slot has one seed, and the rule's seed SD for the nesting baseline does not exist.
- The long C/slot run is not needed (EH2's long pair is EH2 against `cause_per = bin`). The seeds are needed.
- EH6's P2 does book C/slot's seeds (4.0–7.0), so the harness is right and EH2 is not.
- Also, EH2 prices its long runs at 3.0–5.3 each, ≈ ×1.1 of the per-epoch time, while its own two-level checkpointing costs "≈ +25 %", which gives 3.4–6.0.
- *Repair:* book C/slot's two extra seeds in EH2's plan (+4.0–7.0), or state that the margin borrows the pooled seed SD of the map family, labelled. Re-price the long pair at ×1.25 (+0.8–1.4). **EH2 inside EH1 is then ≈ 33–57, central ≈ 45.**

**Minor (each with a repair).**
1. **The in-place c_w proposal changes the gradient flow (J1).** EH2's tensors and memory assume the context field carries no gradient and is written in place. EH1 keeps the field versioned and attached within the chunk. Under EH1's version, the encoder gets within-chunk gradient through a_ω at closing; under EH2's, only through code and ā at birth. *Repair:* EH1's versioned field with two-level checkpointing (EH2 already states the +79 MB per boundary). C33 is kept only as the fallback, and the gradient difference is labelled.
2. **u ∈ ℝ⁴⁰ (J4).** The overlay level drawn log-uniformly within its third is invisible to the context unless encoded somewhere. *Repair:* z_A carried in the overlay slot's value; 39 slots kept.
3. **Hold on cause (J5).** EH2 implements it; EH1 says "not implemented". *Repair:* EH2's C31 governs; EH1's table follows.
4. **Responsibility gradients at large Λ̃.** ∂a/∂M̄ scales as a(1 − a) · O Λ̃ (y − M̄). With Λ̃ up to 10⁶ under ω_min = 10⁻⁶ at "off" and "learned", single steps can carry gradient spikes that global clipping at 1.0 hides as slow learning. *Repair:* log the per-step norm of the responsibility Jacobian (max over causes) beside the clip share. A gate arm `lik_grad = sg_state` (stop-gradient of M̄ and Λ̃ inside line (1) only, the write keeps its gradient) is reported if the clip share exceeds 5 %.

**Gradient flow and stability.**
- No solve.
- λ is finite by construction.
- α ≥ 10⁻⁶(N + 1).
- Λ ≥ min(Λ₀, Λ_init).
- A gap is one step (C7).

**Live parity.** C21 and C30, the table and trackers included.

**Verdict: in.** Serious 1, minor 4. **With S1 repaired it is my second pick, inside EH1.**

---

### 2.3 EH3: causes of discounted futures

**Strongest form.**
- **The cheapest way to put causes on a reach beyond 60 s.**
  - No ring, no table and no schedule (≈ 0.26 M numbers per stream, ≈ 1 MB).
  - Every write's heads come from c_{t−1}, carried in the state, so **neither CCEG2's F3 nor H1 touches it** (one step in 600 crosses a chunk).
  - One posterior per moment, computed once, so the carry and its numerics vanish.
- **The per-hypothesis KTD variance** Σ̄_pj(1 − 2γq̄_j) + γ²(Σ̄q̄²)_p + (1 − γ²)ω is a sum of squares in disguise: Σ_l Σ̄_l(δ_lj − γq̄_l)² ≥ 0. I checked the expansion. It reduces to EG3-C's err_var on a one-hot q̄.
- **Its four-corner square is the right experiment design.** EG3-C, EG2 and EE1-C/slot are corners that the other picks already train, so EH3 adds one arm, and rule 3's interaction contrast is a clean 2 × 2.
- **The budget adds up:** 10.2–18.5, central ≈ 14 (lean ≈ 8).
- **The memory estimate is in range.** My arithmetic: at L = 600, 24 × 64 MB + 25 × 0.26 GB + 1.5 + 2.5 ≈ 12 GB.

**The interfaces it assumed, against the files as written:**

| EH3's assumption | What the files say | Status | Repair |
|---|---|---|---|
| **[F1]** EH1's supported table accepts (cause, td, discounts, posterior) and refuses the store | EH1 §2.6: a reserved row that raises at construction until EH3 lands; the store with cause is refused; hold "—" | **holds, after a one-line flip**; hold differs (EH3 implements it) | flip the row when TX1–TX26 pass; hold per J5 |
| **[F2]** EH1's `td_evidence(m, γ, ς, ω)` returns EG3-C's π and passes the rate test | EH1: `td_evidence(m, s, om, g, Sb, kp, kn, clock)` returns (π, err_var) with the variance **summed over K** at the key pair (kp, kn). EH4: π only, other arguments. EH6: a third signature. **None gives the per-hypothesis variance [·, K] that EH3's Λ̃ needs** | π: **holds in form, not in signature**; variance: **missing** | J3: `td_evidence` → π; `err_var(…, per_hypothesis=True)` → [·, K]; EH3's `loglik_post` calls it; TX6 and TT17 test both |
| **[F3]** EH4's z_f helper takes a forecast at the present posterior and a per-frame scale | **EH4's z_f is the frame form at the write key:** e_f = f − (M̄ k_{t−1})_{h=1}, the same value on all seven rows, ŝ²_f from the fastest row at k_{t−1}. EH3 wrote CCEG1's per-row form at q̄_t, which EH4 shows is biased on slow rows | **does not hold** (S1 below) | S1 |
| **[F4]** EH2's `cause_birth` returns (α, O-mask) per stream, overlay scale-free | EH2 exposes `birth_prior` (the log prior) and `resp_mask`. **Its erase floor is relative** (α_rel,floor(sg N + 1)), and the learned branch is floored relatively. EH3 uses an **absolute** α_floor = 10⁻⁶ at erase and learned, does not state sg N in overlay, and uses a **2-slot** `cause_birth` | **mismatched in three places** | import EH2's `birth_prior` and `resp_mask` unchanged; TX7/TX8 asserted against EH2's C28 (erase bar 18.67 nats at every N); v7's 3-slot one-hot |

**Objections, each with a repair.**

**S1. The "calibrated surprise of EH4" is not EH4's, and TX17′ fails or tests nothing.**
- EH3's z_f² on row p is (f − (M̄_t q̄_t)_p)²/ŝ²: the present frame against each row's own **discounted** forecast from the present posterior.
- EH4 §2.1 shows E[(f − M_h k_t)² | s] = σ² + (g(s) − M_h(s))². That is biased on every slow row whenever the frame mean depends on the context, which is the normal case.
- TX17′ draws "a two-state Markov chain … each with its own cause and i.i.d. features" and asserts mean z_f² = 1 per discount.
  - If the two states have different means, TX17′ fails on slow rows, and phase 0 blocks all training.
  - If they have equal means, it tests nothing.
- Identity X10 ("with switching contexts it stays 1, because z_f never reads the outlook shift") is the claim EH4 refutes.
- *Repair:* EH4's frame form with EH3's own carried read posterior:
  - e_f = f − (M̄ q_{t−1})_{h₁}, which EH3 already feeds to c as "the fresh part on the fastest row";
  - ŝ²_f = η₁ times the fastest row's mixture predictive variance at q_{t−1};
  - the value is the same on all seven rows of (o, c);
  - TX17′ asserts EH4's closed form 1 + pΔμ² with different means per state.
- No line changes (z_f is a where-list item).

**Minor (each with a repair).**
1. **[F2] and [F4]** as tabulated. *Repair:* J3's `err_var(per_hypothesis)`; EH2's birth prior imported.
2. **The Jacobian claim (X5) holds only with a frozen.** EH3 says the one-step Jacobian ∂M_t/∂M̄_t is entrywise non-negative and that EG3's bounded backpropagation carries over. That holds for the slot write at fixed responsibilities. Here a depends on M̄ through the likelihood (and y through q̄), and the softmax Jacobian has both signs, scaled by Λ̃ (as EH2 minor 4).
   - *Repair:* restate X5 "at fixed a". TX5 checks the write Jacobian with a held fixed. Log the per-step responsibility-Jacobian norm and the clip share. A gate arm `lik_grad = sg_state` is reported if the clip share exceeds 5 %.
3. **The long-run memory is understated.** At L = 1,200 every 10: 120 × 64 MB + 10 × 0.26 GB + 3 + 2.5 ≈ 15.8 GB, plus 1–2 GB in the phase, so ≈ 17–18 GB against "12–15". It fits. *Repair:* state the boundary term; or two-level, as J1.
4. **Its decisive rules need its corners' seeds.** Rule 1 (against EG3-C, twice the seed SD) and rule 3 (the 2 × 2 contrast) need seeds of EG3-C, EG2 and C/slot. These exist only when EH4's C pair is booked at full form (EH6 sets A or D) and C/slot's seeds are booked (EH2-S1). Under sets B or C (P3 lean), EG3-C has one seed. *Repair:* EH3 states its rules per set, and borrows EH3's own seed SD for EG3-C under a lean P3, labelled (it already offers this at +2.0–3.5).
5. **The ā head under erase and overlay.** As in EH2, the new-cause head trains on a third of streams. *Repair:* the same dead-or-starved trigger EH3 already has (≈ 0.2 GPU-h).

**Verdict: in.** Serious 1, minor 5. **The boldest design of the round, and trainable at small marginal cost once its corners pass their gates.**

---

### 2.4 EH4: TD on the lived part

**Strongest form.**
- **Its algebra settles which surprise statistic a TD map should read.** §2.3's exact expectations on a switching key show:
  - EG3's whole error is off by 10²–10³ on slow rows even with exact keys (true transitions are outlook shift);
  - CCEG1's per-row fresh form keeps a context-dependent bias (to 1.8);
  - the frame form at the write key stays at 1.004–1.014 on every row.
- It costs nothing new: e_f is EG3's existing i1 feature. It is row-local in (o, c) (TT38), and outlook shifts are never shrunk by ς.
- **It is the most trainable map, unchanged:**
  - 8.5–10 GB at L = 600;
  - every write's heads from c_{t−1};
  - the hull and a non-negative Jacobian in C (TT22);
  - the band in the C pair only, so the V pair's runs shrink.
- **One `td_evidence` and one `err_var` written as functions** with the rate test. The γ²v term in π becomes a gate arm (`boot_noise = pi`), which is the right place for it.
- **The key-route diagnostic** is the first trainability-safe way to show a G5 coupling: JVPs at logging steps, a `key_detach` test flag, nothing decided.
- **The budget adds up:** 28.7–49.9, central ≈ 39. The hosted minimum (C pair, 4.5–8) agrees with EH6's P3 lean (5.0–8.9).

**Objections, each with a repair.**

**S1. z_f's scale assumes i.i.d. frames and a fastest discount near one frame, and the gate does not hold τ₁ there.**
- ŝ²_f = Σ̄k² + η₁ω₁ with η₁ = (1 + γ₁)/(1 − γ₁) converts the fastest row's return-scale noise to a per-frame variance under i.i.d. frames.
- Real 10-Hz face, head and voice features are autocorrelated over several frames.
  - For AR(1) frames with lag-1 correlation ρ_f, the variance of the discounted average is (1 − γ)/(1 + γ) · σ² · (1 + γρ_f)/(1 − γρ_f). So η₁ω₁ overstates σ² by (1 + γ₁ρ_f)/(1 − γ₁ρ_f).
  - That is ≈ 2.0 at τ₁ = 0.1 s (γ₁ = e⁻¹) with ρ_f = 0.9, and ≈ 5.7 if τ₁ is learned up to 0.4 s.
  - The reference forecast (M̄k_{t−1})_{h=1} also smooths over more frames as τ₁ grows.
- Then mean z_f² at "off" sits near 0.5 or well below. That is at or outside the gate's [0.5, 2] **for a structural reason, not a training failure**, and every dilute level ℓ then means a different number of SDs per channel group.
- EH4 logs τ₁ and η₁ but does not make τ₁ a gate condition. The discounts are learned and ordered, so nothing holds τ₁ near Δt.
- *Repair (no line change; the switch untouched):*
  - (a) **pre-register τ₁ ≤ 0.3 s at the end of the gate as an alive condition**, with the fastest discount's parametrisation bounded at [Δt_min, 0.3 s] if the condition fails (an engineering bound, like ν ≥ 1);
  - (b) a **self-normalised arm** `zf_scale = tracker`: divide z_f² by the stream's running median of z_f² / 0.455 from the same `Pct` tracker (no gradient, already state). This removes channel-group autocorrelation from the level's meaning. Gate arm, reported under Rule A;
  - (c) the gate condition becomes "mean z_f² per person × channel group in [0.8, 1.25] under the chosen scale".

**Minor (each with a repair).**
1. **J3:** EH4's TT numbers permute EG3's (TT20 = rate, TT24 = guard, TT30 = compiled = eager, TT32 = key route), while EH1's TTn = EG3's Tn and TT32 = "same function object". Imported tests would collide in phase 0. *Repair:* EH6's name table.
2. **J5:** hold in A raises; EH1 lists vol × td hold as "deviation". *Repair:* EH4 governs; EH1's row reads "not implemented".
3. **The hosted form cannot run rule 3.** EH6's P3 (the C pair) omits N2-C, N3-C and N4. So "learned discounts beat N2-C; certainty beats N3-C; bootstrapping beats N4" cannot be decided in the first wave. *Repair:* N2-C, N3-C and N4 at gate scale inside P3 (≈ 0.4–0.8 GPU-h), with rule 3 labelled "gate scale" until the second wave.

**Gradient flow and stability.** As EG3: the hull, the C Jacobian ≥ 0 with row sums ≤ 1, and the evidence clock.
- z_f gets gradient only at learned and dilute levels, through ς into ω₁ and τ₁. That coupling is why τ₁'s drift matters (S1).

**Live parity.** TT30 compiled = eager; TT34 trackers.

**Verdict: in.** Serious 1, minor 3. **Its C pair is my third pick, hosted in EH1.**

---

### 2.5 EH5: changeability and precision

**Strongest form.**
- **Part V.**
  - c_ℓ in closed form at dilute levels and by a 64-node differentiable sum at learned. It is the only file that checked the quadrature (32 nodes is not enough at ν ≤ 1).
  - Log1p only at dilute levels. The far bins are trained through stored contexts.
  - τ by `searchsorted` on a running cumulative key mass, which removes CCEG2's 640-record sparsemax recompute.
- **Part P.**
  - Arm F (`kdn_fwd`) is checked equal to the exact moment-matched marginal (6.5·10⁻¹⁵) and to EF1-C's (2C) at J = 1, and the ordering n₀ ≤ n_F ≤ n_K holds over 1.5·10⁵ steps.
  - The choice rule is finally written to be able to choose: 20 pre-registered cells, MDDs fixed from the gate, Bonferroni, a pooled-winner outcome, the label-permutation check, and seeds booked and never cut.
- **The budgets add up:** V 34–63 (central 47); P 29–60 (central 43). The P seeds row, 2 × (C + K + F + N-plain) = 8.2–18.4, matches its per-epoch figures.

**Objections, each with a repair.**

**S1 (V). The key-only ring is versioned at every checkpoint boundary.**
- xr is [4,096, 128] fp64 per stream, ≈ 4.2 MB, so ≈ 0.27 GB at B = 64.
- It is appended every step as part of the state, so each boundary holds a version:
  - 24 × 0.27 ≈ **6.5 GB at L = 600**;
  - 120 × 0.27 ≈ **32 GB at L = 1,200 every 10**.
- Neither figure is in EH5's 11.5 GB (compiled) or its "14–16 GB" long run.
- The main ring also stores c and c_w on every record (2 × 512 fp16), not only in the phase as EH1 does. That doubles J1's ring term.
- The live state, 8 MB per partner, is not a problem; the training boundaries are.
- *Repair:*
  - xr carries no gradient, so write it **in place** with a write-generation counter: a read at step t sees only records with generation ≤ t, which is exactly EH2's C33 pattern, and the recompute is idempotent;
  - store it as fp32 masses rebased at each chunk start (2.1 MB), with the clock in fp64;
  - store c_w only in the K4 phase (EH1's layout);
  - two-level checkpointing in the long pair (J1);
  - a phase-0 memory test at L = 1,200.
- With these, V's peaks return to ≈ 11–12 GB (L = 600) and ≈ 13–15 GB (L = 1,200).

**S2 (P). The two-stage rule can run with the seeds booked, but its error rate is not what it states, and it is a second rule beside Rule A.**
- **Seeds.** Three each for C, K and F, plus N-plain, are booked. So both stages can be run, including "both kept" in stage 1 (two stage-2 comparisons, inside its 3-comparison Bonferroni). **Yes, it can run.**
- **Its familywise claim rests on normal quantiles.** MDD_c ≈ 3.99 SE_c uses z_{1−α_c} with α_c = 0.05/60. But the seed part of SE_c has df = 2 × 4 = 8 at most, and the gate's per-cell SE comes from **two** learning-rate runs (df = 1). With df = 8 the one-sided t-quantile at 8.3·10⁻⁴ is about 4.3 rather than 3.1, so the "≤ 0.05 over 60 tests" is optimistic by a large factor.
- **Its likely outcome is already visible.** F ≡ K on one-hot keys and differs only on shared columns, so stage 1 is most likely null, which goes to F if eligible. Stage 2 then compares C with F. The rule chooses honestly, but its outcome on a null is the labelled tie-break, and the report should say so beforehand.
- **EH6's Rule A** (max-|t| simultaneous bootstrap intervals over powered cells, a global margin of 2 × seed SD, underpowered cells unable to flip) is a different rule for the same choice.
- *Repair:*
  - one rule: Rule A, with EH5's 20 cells as its pre-registered cell list and EH5's stage order as its comparison order;
  - t-quantiles at the pooled seed df (or the max-|t| bootstrap, which avoids the normal approximation);
  - SE_c from the gate's paired per-stream variance, not from a two-run lr spread;
  - the permutation check as both files state it.
- Cost: none in training.

**Minor (each with a repair).**
1. **`fwd_scan` is a sequential, untested kernel** (EH5 says so, O4). A compiled 600-step loop per layer with autograd is ≈ 18 k launches per chunk. That is plausible (≈ +5–20 %), but compile time and graph breaks on the installed stack are unknown. *Repair:* T-E9 and a 1,000-step timing in phase 0 regardless of the set, so F's eligibility is known before the gate; EH5's stated fallback (gate scale only; stage-1 null to K, labelled) is kept.
2. **J4:** c is 39 wide here, against v7's 41 (u, log δt, g_t). *Repair:* v7's c.
3. **J6:** EH5's `vol_centre` is the right one. *Repair:* EH1 and EH4 import it.

**Verdict: in.** Serious 2, minor 3. **Second wave:** part V after S1, and part P as the first non-map family, once its kernel is timed.

---

### 2.6 EH6: harness v7

**Strongest form.**
- **The right structure for a file written in parallel:** as-written cells governing, [P-EHn] for pending, [owed] for orphan repairs, and row-compliance tests deciding what is implemented.
- **The tracker class is fully specified:** int64 counts, update after read, reset only at birth, checkpointed, parity-tested. Its **population-until-warm rule is the correct one** (J2), and its argument for it (per-frame statistics never warm on short lives) is right.
- **One OperatorRows class with a reconciliation table per entrant.** The `gap_replay` bit is dropped, and EG5's r_drain is taken out of c (a real out-of-distribution input caught).
- **Rule A** is a sound statistical design: simultaneous intervals, a cell can flip only if powered, a global margin, a permutation false-positive check.
- **The budget is priced per pick and per set, with none chosen.** I re-added every block:
  - H 10.1–20.1;
  - P1 35.0–63.5;
  - P2 28.0–50.0;
  - P3 15.4–26.9 (lean 5.0–8.9);
  - P4 25.8–51.8;
  - sets A 94.5–169.5 (132), B 104.9–194.4 (150), C 110.9–204.3 (158), D 121.3–222.3 (172).
  - **All add up.**
- **The cut order is by run type, so it ranks no candidate.** The never-cut list protects the bias run, every-level evaluation and the seeds a rule needs.

**Objections, each with a repair.**

**S1. The pending column was written before EH1–EH5 landed, and several cells now differ from the files.** I checked each:

| v7 cell | v7 says (pending) | The file as written | Status |
|---|---|---|---|
| EG1 [P-EH1]: c_w in every record, recompute; fp64 B; per-row J_eff; LU plan; `hold_stat` | as listed | all delivered (§2.1 table); `hold_stat` is an **operator sub-row**, not an arm | **delivered**; `hold_stat` needs a slot (J4) |
| EG1 trackers | cold start "as written", population in v7 | EH1 cold start with a nan sentinel | **conflict** (J2) |
| EG2 [P-EH2]: log table; C2 exact; scale-free; tempering; `ctx_at = last`; far-bin from L = 1,200 every 10; α gradient | as listed | all delivered; **every 10 single-level replaced by two-level** (single-level ≈ 22.9–25.5 GB) | **delivered, with a better long-run form**; §12.1's EG2 peak (17–20.5 GB every 10) is stale |
| EG2 hold | owed | EH2 implements hold (C31) | **delivered** |
| EG2 u | import 39 | EH2 asks for 40 (z_A) | **open** (J4) |
| EG3-C [P-EH4]: z_f "(f − M̄_h k_t)²/ŝ²_h" (§7) | the per-row form at the bootstrap key | **EH4: the frame form at the write key**, fastest row, the same on all rows | **stale**: wrong form |
| EG3 `keep_statistic` (§3.3 sub-row 1) | {whole, present, z_f} | EH4: {common, own (= z_f)}; "whole" withdrawn as a criterion (a gate arm only) | **stale** |
| EG3 shares (0.25, 0.25, 0.5) | [P-EH4] | EH4: (0.4, 0.2, 0.4) | **delivered** |
| EG3 hold | owed | EH4: own bit in C and V; raises in A | **delivered (C, V)**; A "not implemented" |
| `td_evidence` (§7) | (m, ς, ω, γ, k_prev, k_now, Σ̄) → (π, err_var) | EH1 and EH4 each have another signature; EH3 needs per-hypothesis variance | **conflict** (J3) |
| TT namespace | EG3's T17–T30 renumbered by EH1 | EH1 and EH4 renumber differently | **conflict** (J3) |
| EG4 [P-EH5]: c(level); log1p "at learned or dilute" | as listed | **dilute only** (EH5, EH1, EH4) | **stale wording** (J6) |
| EG4 τ ring, both seats, far bins | as listed | delivered; **xr versioning costs memory** | **delivered**; memory open (EH5-S1) |
| EG4 second-wave budget | ≈ 28–50 (lean 24–41) | EH5-V: 34–63, central 47 (lean 29–54) | **stale, +6–9 central** |
| EG5 [P-EH5]: `kdn_fwd`; μβ/n*; Rule A; γ̄ key-flagged | as listed | delivered, but **EH5 states its own rule** (Bonferroni, 20 cells), not Rule A | **two rules** (EH5-S2) |
| EG5 c | ℝ⁴¹ | EH5: 39 | **open** (J4) |
| EG5 [owed]: probe capped; rule 3 carry window | owed | EH5: T-A1′ capped at 10⁶; secondary rule at gaps ≥ 10 min | **delivered** |
| H4, H5 [owed] for EG2, EG4 | owed | EH2 and EH5: `tree_where`; two-level (EH2), every 10 (EH5) | **delivered** (EH5 needs S1) |
| cause × td (§8) | three lines as described; z_f; budget ≈ 6–11 (8.5), no seeds, second wave | EH3: as described, but with the per-row z_f (EH3-S1); budget 10–18.5 (central 14) with two seeds, lean 5.5–10.5 (8) | **consistent with EH3's lean form**; z_f is open |

- *Repair:* one pass: each [P-EHn] turned into "as written, tested by …" from the table above; the stale z_f, `keep_statistic`, log1p and budget cells corrected; the conflicts resolved by J2–J6.

**S2. The tracker spec is right, but every EH file implements another warm rule (J2).**
- The population table also needs a source. "Re-measured without gradient at every 10 % checkpoint" names no data pass.
- *Repair:* sum the batch's own trackers at each 10 % checkpoint (no extra pass, no cost). TR6 is binding on every entrant, and the EH files take the rule.

**S3. The budget is consistent with itself but low against the files as written.** My re-pricing, with each designer's own figures:

| Block | v7 | Against the file as written | Re-priced (central) |
|---|---|---|---|
| P1 (EH1) | 35.0–63.5 (49) | EH1's gate has 3 more map runs plus the K4 gate runs (7.1–15.4 against 5.9–12.4 + part of H); +4 % per map epoch; J1's two-level on the long runs | ≈ 37–68 (**≈ 52**) |
| P2 (EH2) | 28.0–50.0 (39) | EH2's long pair is EH2 with `cause_per = bin` at ×1.25 (two-level); EH2's added gate runs; C/slot seeds already booked | ≈ 30–53 (**≈ 41**) |
| P3 (EH4 C pair) | 15.4–26.9 (21) | matches EH4; + N2-C, N3-C, N4 at gate scale (EH4 m3) | ≈ 16–28 (**≈ 22**) |
| P4 (EH5-P) | 25.8–51.8 (39) | matches EH5 within ≈ 1 | ≈ 26–54 (**≈ 40**) |
| E | 6–9 (3 picks); 7–10 (4) | EH5's rule evaluation alone is 2–4.5 (240 passes), and EH3 adds 0.5–1 | +1–3 where EH5 or EH3 is in the set |
| Second wave: EG4 | 28–50 | EH5-V: 34–63 (47) | **≈ 47** |
| Second wave: cause × td | 6–11 (8.5) | EH3: 10–18.5 (14) with seeds; lean 8 | 14, or 8 lean |

- **Re-priced sets:** A ≈ 137 (v7 132); B ≈ 157 (150); C ≈ 165 (158); D ≈ 180 (172). These are my arithmetic, not measurements.
- §12.1's EG2 peak (17–20.5 GB with the strict pass, every 10) is the single-level form that EH2 shows is over 24 GB, so it must read "two-level, 11.5–14.1 GB".
- *Repair:* re-price from EH1–EH5 as written (table above). §12.1's peaks get the boundary term (J1). EH5-V's memory is stated after its S1 repair.

**Minor (each with a repair).**
1. **J6:** log1p "at learned or dilute" in §5.6. *Repair:* dilute only.
2. **Rule A against EH5's rule (EH5-S2).** *Repair:* Rule A governs, with EH5's cells and order.
3. **J4:** sub-row 1 has no `hold_stat`; z_A has no slot. *Repair:* the per-entrant sub-row table; z_A in the overlay slot's value.
4. **The cut order's item 2 ("the second extra C/slot seed")** weakens the nesting baseline that EH2's rule and EH3's rule 3 both use. *Repair:* move it below item 5 (long runs), or state that its cut makes EH2's margin borrow the map family's pooled seed SD, labelled.

**Sufficient?** After S1–S3, yes for EH1 (store off and on), EH2, EH4's C pair and EH5-P. EH3 enters through §8 once J3 and EH3-S1 are applied.

**Fair?** Yes. Strict readings are compared within compliant entrants, every level is side by side, and the cut order is by run type.

**Consistent with the files as written?** Not yet: S1–S3. As in round EG, the fix is a re-tabulation, not a redesign.

**Verdict: in, as a specification.** Serious 3, minor 4.

---

## 3. One most promising, one boldest

**Most promising: EH1.**
- It is the one code base on which every map candidate since EA runs as a setting: EE1, EE2's store, EE3's map, EF1/EG1, and now EH2, EH3, EH4 and EH5-V behind one interface with tests.
- Every trainability item from CCEG2 is closed in code with a named test.
- What remains is a checkpoint driver (J1), sync points (J7) and an interface table (J3). None touches a line.

**Boldest: EH3.**
- It puts latent causes on bootstrapped futures with no ring, no table, no wait and no far-bin cut. One posterior per moment, computed once, files a moment's whole discounted outlook.
- It is the only design whose causes can hold expectations past 60 s.
- Its four-corner square makes it the cleanest experiment of the round: three corners are already in the first-wave picks.

---

## 4. Joins and special cases (each at most three equations)

- **EH3 ⊂ EH1** as `second = cause, target = td, rows = discounts` (the reserved row). Corners, exact by flags:
  - EH2 at `target = lived` (TX22);
  - EH4-C at `prior = key, lik = off` (TX21, through the bypass);
  - EE1-C/slot at both.
- **EH4-A ≡ EH1's vol × td** (1·tA)–(3·tA), with EH5's `vol_centre` (J6). The lines are identical, and only the where-list's c_ℓ source differs.
- **EH5-V ≡ EH1's `second = vol`** with c_ℓ and xr (after EH5-S1).
- **EH2 at `prior = key`, `lik = off`, D = 0 ≡ EH1's C/slot** (C2, exact by bypass).
- **EH5-P arm F at J = 1 equals EH1-C's (2C) increment** (T-E7). They are kin, not a join: n beside Λ would be a fourth state.
- **Refused** (more than three assignments): cause × vol; cause or vol with the store; EH5-P's count inside EH1; td with V and Λ together.

---

## 5. Training picks for the home desktop (proposed, not decided)

**Picks from all rounds since EA:**
1. **EH1, map family** (EE1/EF1/EG1 repaired): S, C, C/slot, the better GDN-λ/γ, GDN-κ, EB1, ν = ∞. The store tier (EE2 reduced) runs full only if A0 beats A2 at the gate by more than the GRU's seed spread.
2. **EH2 inside EH1** (`second = cause`): EH2, `cause_per = bin`, no births, prior-only. C/slot's two extra seeds are booked here (EH2-S1).
3. **EH4's C pair inside EH1** (`target = td`): EH4-C and N1-C with the band, seeds and half-epoch long pair; N2-C, N3-C and N4 at gate scale.
4. **Booked as an arm, conditional on its corners passing their gates: EH3** (≈ 14 central). It completes the square at small marginal cost.

**Why not EH5-P in the first wave, against CCEG2's EG5 pick last round.** Its new arm F runs on an untested sequential kernel, and its rule needs nine seeds to choose among arms whose likely difference is small. With picks 1–3 all on one code base, the GRU gate already checks the harness end to end. EH5-P takes the first slot of the second wave, with T-E9 and F's timing run in phase 0 so that its eligibility is known in advance. **Substitution:** if EH2 fails its gate, EH5-P takes its slot; if EH4-C's pair fails, EH5-P does.

**Budget** (one 24-GB GPU; 1 epoch per full run; the files' per-epoch figures; my arithmetic):

| Block | GPU-h | Central |
|---|---|---|
| H: harness (phase 0, incl. J1's memory test, J7, TR1–TR7, T26″, C2, C8′, TT31, T-E9; GRU, baselines, bias run) | 10.1–20.1 | 15 |
| E: evaluation (every level, slice, band, carry re-passes, Rule A, permutation check, the 2 × 2 square) | 6.5–10 | 8 |
| P1′: EH1 (gate, full, K4 phase, seeds, long runs with two-level) | 37–68 | 52 |
| P2′: EH2 inside EH1 (with C/slot seeds; the long pair at ×1.25) | 30–53 | 41 |
| P3′: EH4's C pair (with N2-C, N3-C, N4 at gate scale) | 16–28 | 22 |
| EH3 arm (its plan without evaluation) | 9.5–17.5 | 13.5 |
| **First wave** | **≈ 109–197** | **≈ 151 (≈ 6.3 days)** |
| Lean: P1 lean; P2 lean; P3 lean (one-seed pair); EH3 lean | ≈ 86–157 | ≈ 121 (≈ 5 days) |
| Without EH3 | ≈ 99–179 | ≈ 138 |
| Store tier, if its gate fires (with two-level for A0's long run) | +23–41 | +32 |

**Run order.**
1. **Phase 0.** Nothing trains until every test passes. That includes:
   - T26″, T27′, T28″, T49′ and T51–T56;
   - C2 exact and C8′;
   - TT31 under EH4's frame form;
   - TX17′ under EH3's repaired form;
   - the tracker tests TR1–TR7;
   - U1–U3 against v7;
   - **J1's memory test at L = 1,200 in the K4 phase**;
   - the LU timing at B = 48 and 64;
   - T-E9 and F's timing (for the second wave).
2. **GRU gate** (fixes β).
3. **EH1's map gate**, then the hosted smokes (cause, vol, td, td-C, vol × td, cause × td).
4. **EH2's gate and EH4's C-pair gate after C/slot passes** (C2 and TT19/T-TD4 import it). **EH3's gate after both pass** (its corners).
5. **EH1's store gate after EH1-C passes**, timing the LU and the per-segment buckets.
6. General baselines' gates. **Pre-registration freeze:** Rule A's cells, stream counts and MDDs.
7. **Full runs:** GRU → EH1 (C, S, C/slot, GDN-κ, the better GDN, EB1, ν = ∞) → the bias run → EH2 (EH2, `cause_per = bin`, no births, prior-only) → EH4's pair (EH4-C, N1-C) → EH3 → Mamba-2, GDN, TXL, WST. The K4 phase applies to streams born in each run's last 20 %.
8. Seeds; long runs (two-level); Rule A's choices.
9. **Evaluation** on `eval_disjoint` test after all selection on dev.
10. **Second wave:**
    - the store tier, if its gate margin held;
    - EH5-P (C, K, F, N-plain, …), first;
    - EH5-V after its S1;
    - EH4's V pair and EH4-A by trigger;
    - EE3 when its kernel exists; EE4 lean.

**Cut order** (EH6's, by run type, with my minor 4): non-decisive full runs, then seeds no rule needs, then baseline extras, then long runs to half an epoch, and the C/slot seed last.

---

## 6. Slots for round EI (a widening round)

**At least half the designers start from new fields or viewpoints.** Each new-field design must still be at most three equations, trained end to end on Seamless Interaction through the harness, with shapes and a budget, and must enter through v7's template on EH1's code base or as a separate family.

**If EI starts before 2026-12-23 03:00 KST: 6 designers, 3 critics.**

| Slot | Kind | Task |
|---|---|---|
| EI1 | deepens EH1 | **The code base v4, frozen for training:** two-level checkpointing with boundary terms in every memory table and the phase-0 memory test (J1); population-until-warm trackers (J2); per-segment buckets with no host sync (J7); `td_evidence`, `err_var(per_hypothesis)` and `zf` as three shared functions with one test-name table (J3); the hold and support table from the modules (J5); `vol_centre` imported (J6) |
| EI2 | deepens EH3 | **Causes of discounted futures, training-ready:** EH4's frame-form z_f at q_{t−1} (EH3-S1); [F2]–[F4] mapped as in §2.3's table; X5 stated at fixed a, with the responsibility-Jacobian log and the `lik_grad` arm; its rules per budget set |
| EI3 | **new field: synaptic consolidation (computational neuroscience)** | A trained multi-timescale write in the manner of cascade or "bidirectional" synapse models (Fusi, Drew and Abbott 2005; Benna and Fusi 2016): each association a short chain of coupled variables with learned couplings, written by the present moment, at most three lines, against EH1's S as the nesting |
| EI4 | **new field: dynamical systems (Koopman operator learning)** | The state as a lifted observable evolved by a learned linear operator updated online from both people's 100-ms windows (DMD-style, with a learned lift). At most three lines; compared with SSMs and EH1's map; a gap as one step through the operator's spectrum |
| EI5 | **new field: point-process statistics** | Interaction events from both people's channels as a learned multivariate Hawkes or neural point process, whose excitation kernels are the state, written by each event. Trained on the likelihood of both futures; the timing of what follows as the native quantity |
| EI6 | deepens EH6 | **Harness v8:** S1–S3 above; Rule A as the only arm rule (EH5's cells); one u with z_A and the sub-row table; the re-priced sets; an entry template exercised by EI3–EI5 |

Three of six (EI3–EI5) start from new fields, which is half.

**If EI starts after 2026-12-23 03:00 KST: 2 designers, 1 critic.**

| Slot | Kind | Task |
|---|---|---|
| EI1 | deepens EH1 + EH6 | **The code base v4 and harness v8 in one file:** J1–J7, EH6's S1–S3, Rule A governing, and the re-priced picks and run order of §5 |
| EI2 | **new field: synaptic consolidation** (or Koopman operator learning, if the coordinator prefers a dynamical-systems viewpoint) | One trained short operation from that field, at most three lines, entering through v8's template, with its nesting baseline on EH1's code base and a budget for the home desktop |

One of two (EI2) starts from a new field, which is half. The single critic covers mathematics, trainability and the principles checklist together. The trainability items to carry are J1–J7, EH1-S1, EH2-S1, EH3-S1, EH4-S1, EH5-S1/S2 and EH6-S1–S3.

---

No experiments, training, simulations or data access were made for this review. Every figure is arithmetic from the files' stated shapes and per-epoch times, not a measurement. No operator switch is decided. The repairs proposed here are engineering choices for the build, not switches: checkpoint structure, buffer placement, tracker warm-up, function signatures and test names, parametrisation bounds, the statistics of arm choices, and the budget and run order. No fixed text for Claude is proposed.
