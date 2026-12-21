# Critic CCEI2, round EI: trainability and implementability

Critic CCEI2, round EI, 2026-12-21. My angle is trainability and implementability:
- whether EI1 can be coded directly with the store on and every hosted setting, within one 24-GB GPU;
- whether each new-field design (EI3–EI6) can be trained on Seamless Interaction as the loader gives it (shapes, objective, masks, gaps);
- gradient flow and stability over chained sessions and day-long gaps;
- memory and GPU-hours;
- whether EI2 (harness v8) is sufficient, fair and consistent with the files as written;
- budget and run order for two or three training picks.

I followed the Critique section of op-round-EI/00-brief.md as written.

**Read:**
- problem-core-operation.md, the 2026-12-21 decision in full;
- op-round-EI/00-brief.md;
- EI1–EI6 in full where they bear on code, shapes, memory, tests, interfaces, objectives, budgets and rules, and the equations of each;
- op-round-EH/critic-CCEH2.md in full, for J1–J7 and the S-items, and the EH files where the EI files cite them;
- the top of report.md: the summary and Report 133;
- training/data/README.md and training/data/loader.py, for shapes only.

**No data was opened. Nothing was trained, simulated or run, and I made no private checks.** Every memory, time and multiply-add figure below is my own arithmetic from the shapes and per-epoch figures the files state. Where I convert A100-class hours to a 24-GB card, the factor is my estimate from published memory bandwidths and an earlier note in this repository (is-v2-round-A/A1: an RTX 4090 at "about 1.5× the hours" of an A100). None of these figures is evidence.

---

## 0. Equation count first

| Design | Comparator (per the brief) | Count as written | Longer or shorter | Honest? |
|---|---|---|---|---|
| **EI1** code base v4 | EH1 | 3 display lines and 3 assignments per setting, write form and flag; nine settings, each its own 3 | **The lines EI1 owns (S, C, read) are identical token for token** (273 and 354 on CCEG1/CCEH1's footing). Hosted cause: −0.7 % against EH1 (EH2's lines as written). vol × td: +2.0 % (the level-3 clock). cause × td: +3.7 % against EH3 (the read through A(τ)). All blocks: +1.0 % against EH1 with EH3 hosted. td-C/delta adds no block | yes. Two new no-gradient ratio-of-sums normalisers sit outside the count under CCEH1's four conditions, as every TD entrant's trackers already do |
| **EI2** harness v8 | — | exempt | — | — |
| **EI3** coupling state | EH1-C (its exact nesting, identity 2) | 3 (Γ, Σ, read). The shared Kalman gain is an unstored sub-expression; the lag filters are a stated linear recurrence | **−13 % against EH1-C** (307 against 354); +59 % against td-C (193), the comparator the file also quotes | yes. **My ruling: EH1-C is the right comparator.** It is the same ground (a lived certainty state on bins, written from both seats) and EI3 nests it by two flags. td-C covers TD outlooks, not lived bins |
| **EI4** event model | the nearest EH ground: a state stepped exactly in elapsed time (EH4-C) | 3 (flow and jump on a stacked state; the compensators; the read) | **+27 % against EH4-C** (283 against 223); +4 % against EH1-S; −5 % against EH3 | yes. The event head (a convolution, squared, against a no-gradient percentile, under a straight-through indicator) is a selection on recorded features, not on state, so it stays a where-list primitive. If the surrogate's shift were ruled a normaliser, the file's fallback (κ detached, T_e fixed) keeps the count |
| **EI5** model of the other | EH1-S (a recurrent state forecasting both people from both windows) | 3 (stacked slots Z, her manner β, read) | **+41 % against EH1-S** (384 against 273); +8.5 % against EH1-C; +72 % against EH4-C. **The longest line set of the round** | yes. The responsibility softmax and the mixture moments are written out, not hidden |
| **EI6** persistence | EH1-S (its exact nesting at m = 2) | primary form 2 lines (chain; read); 3 with the momentum arm | **−6 % against EH1-S and one equation fewer** (231 against 246, on EH1's own script); +15 % with the momentum arm (282) | yes. matrix_exp is counted as the ZOH primitive every SSM uses. Note the different script: EH1's own script gives EH1-S 246, and CCEH1's gives 273. Compare only within the file |

- **No design exceeds three lines.** EI1 did not grow where it owns the lines. Two new-field designs are shorter than their nearest EH ground: EI3 against EH1-C, and EI6's primary form against EH1-S. EI4 and EI5 are longer, each because its field adds a term no EH line has (an integrated intensity; a responsibility softmax over her own generators).
- **One bookkeeping discrepancy, for the coordinator's table.** "td-C" is 193 tokens in EI1 and EI3 but 223 in EI4 and EI5 ("EH4-C, (1)+(2C)+(3)"). These are two transcriptions of the same setting: EI1 displays (1·tC) and (2·tC) in one block, while EH4 writes its own line (1). No verdict depends on it, but the coordinator should quote one figure.

---

## 1. Facts that bind several designs (cited below as K1–K6)

**K1. Every budget in this round is in A100-class hours, but the target is a home desktop with one 24-GB card.**
- EI1 §5.4 says so explicitly ("A100-80G class"). EI2 §12 uses the same per-epoch figures and heads the section "one 24-GB GPU". EI3–EI6 scale from those figures.
- Every 24-GB card is a consumer or workstation part: RTX 3090/4090 at ≈ 0.94–1.0 TB/s, and A5000, RTX 4500 Ada or L4 at 0.3–0.77 TB/s. That is against an A100-80G's ≈ 2.0 TB/s. FP64 on these cards runs at 1/32–1/64 of their FP32 rate.
- These entrants are small (≈ 1 M parameters), recurrent and stepped once per frame. Their step time is set by state traffic (EI1's map is ≈ 60 MB per step at B = 64; EI6's chain ≈ 179 MB) and by kernel launches, not by tensor-core throughput.
- **My estimate:** ×1.3–2.0 the A100-class hours on a 4090- or 3090-class card, and more on a lower-bandwidth workstation card. The FP64 work is small in every file (EI1's guard ≈ 0.15 M per frame averaged; EI3's Σ ≈ 0.5 M per frame), so it adds minutes per epoch in FLOPs. The latency of small batched FP64 solves is the part to time.
- **Consequence:** EI2's cut trigger ("if measured step times exceed §12.1's tops by more than 30 %") fires by construction on any such card. A first wave of ≈ 160 A100-hours is ≈ 210–320 hours, or ≈ 9–13 days, on the home card, not 6.7.
- *Repair (engineering, no line changes):*
  - phase 0 times one 1,000-step segment of every run type on the actual card;
  - every block is restated as (A100-class hours) × κ_type, with κ_type measured per run type;
  - the cut trigger compares measured time against κ_type × the table, not against the table.
  - Until phase 0 runs, budgets are quoted in both columns.

**K2. The memory rule should read reserved memory, with the headroom of the actual card.**
- EI1 logs `torch.cuda.max_memory_allocated`. The caching allocator's reserved memory is what fails, and it includes fragmentation.
- Fragmentation is likely here, because the fp64 bucket changes shape from segment to segment (v4-5). A display on the home card, the CUDA context and cuDNN workspaces take another ≈ 0.5–1.5 GB.
- A "24 GB" card has ≈ 23–23.5 GiB usable.
- *Repair:*
  - the phase-0 test logs `max_memory_reserved` beside allocated;
  - two-level checkpointing applies whenever reserved exceeds 20 GiB single-level;
  - the B = 48 fallback applies whenever two-level reserved exceeds 21.5 GiB;
  - `expandable_segments:True` is set in the allocator configuration;
  - phase 0 pre-warms all four fp64 bucket shapes, so their graphs and allocations exist before the first full run.

**K3. NaN-free inputs before any recurrence or convolution.**
- The loader returns f0 = NaN in unvoiced frames, the whole `voice` block as NaN where the voice stream is missing, and zeros in `face_bs` where no face is present.
- The EH layout and EI5 zero-fill with a validity mask ("a voice channel is 0 where it is nan").
- **EI3 feeds ū into four leaky integrators** with time constants up to ≈ 25 s, and EI4 feeds lived features into an 8-tap convolution. Both say only "presence-masked" (face presence). A single NaN in a linear recurrence persists for the rest of the life.
- *Repair:* one harness function builds z-scored, zero-filled channels and their per-channel validity, used by every entrant, with a test `data.nan_free` on a synthetic stream that has NaN f0 and a missing voice block.

**K4. Persistence beyond a chunk is learned only from material in the same chunk as a gap.**
- State is carried and detached across 60-s chunks. A day-long gap is one step, so a gap inside a chunk passes gradient. But only writes made in that chunk before the gap (≤ 60 s, ≈ 30 s on average) are credited for what survives it.
- This binds every entrant, and it matters most for designs whose claim is slow persistence: EI6's deep levels and consolidation clock, and EI4's slow levels c̄ and rates r̄.
- With interactions of about 3.7 minutes on average (≈ 4,000 hours over 64,619 interactions, from the README's counts), roughly one chunk in four contains a gap step.
- *Repair:*
  - log the share of each slow head's gradient that comes from chunks containing a gap step;
  - treat the L = 1,200 long run as the decisive run for any claim about content older than one minute;
  - EI6 and EI4 state that their slowest rates are "initialisation, plus floor, plus ≤ 120 s of pre-gap credit" (EI6 already labels timescales beyond a day).
- This changes no line and no data.

**K5. The u layout: the new rows fit without new operator slots.**
- **EI6's `write_depth` ∈ {top, all, learned} is the erase-or-overlay coordinate by EI6's own mapping** (erase ↔ all, overlay ↔ top, learned ↔ learned), and EI6 has no `cause_birth`. *Repair:* carry it in v8's three-slot `cause_birth` one-hot for the chain entrant (overlay value unused), with the mapping printed in the entrant's u map. One network shape, no new slot, and a value is still drawn for every stream.
- **`drain_depth` is live only** (`partner_drain` is not drawn), so it is a configuration-table row with no slot.
- **EI4's exposure** (censoring at absence, or all session time) is not on the operator's list; it is a modelling choice. *Repair:* decide it by calibration (time-rescaled KS including and excluding absent spans), as `zf_scale` is decided, and give it no slot.
- **The pull bit is v8's 40th slot.** EI3, EI4 and EI6 implement "pull off" stably. EI5 implements it on β only and labels z "not represented".
- **u stays at 40.**

**K6. The doors to the forecast handle in the new fields are more than v8's placeholders.**

| Design | Placeholder in v8 | What the file actually opens |
|---|---|---|
| EI3 | R7 | R7 (a read at a substituted her-block) and **the logged direction quantity** |
| EI4 | R8 | R8 (TE12) |
| EI5 | R9 | **five doors D1–D5, including a planning loop through her own generator (D3) and autograd from his forecast to her inputs (D4)** |
| EI6 | R2 | **four routes**: the read at a counterfactual key, the hidden levels at that key, **the depth head at a counterfactual context, and h with its probes at counterfactual inputs** |

- *Repair:* v8's R7–R9 row becomes one row per file-named door, each with its test name in §9.1's registry.

---

## 2. Per design

### 2.1 EI1: the map code base v4

**Strongest form.**
- **It closes every CCEH2 item in code, each with a named test.** I checked each one:

| CCEH2 item | EI1 v4 | Closed? |
|---|---|---|
| **J1** (versioned ring blocks; long runs over 24 GB) | segmented, append-only ring (earlier segments immutable, held by reference); two-level checkpointing (100/10) for every L = 1,200 run; boundary terms in every table; `mem.phase0` in the K4 phase | **yes.** I re-derived its §3.3 boundary terms: L = 600 single every 25 gives 24 × (60 + 4.6 + 4 MB) + 101 MB ≈ 1.7 GB, which matches its 1.64. L = 1,200 two-level gives ≈ 1.5 GB |
| **EH5-S1** (`xr` 6.5–32 GB) | in place, generation-stamped, capacity span + L = 5,296 | **yes.** Identity 19's overwrite argument is right: a slot is overwritten at g + N ≥ g + span + L, past every read the chunk's recompute makes. It keeps fp64 masses (≈ 350 MB once), not CCEH2's fp32 rebased form. That is immaterial now that the ring is held once |
| **J2** (cold trackers; nan) | population until warm; +∞ sentinel; keep codes only after the first snapshot | **yes** |
| **J3** (four `td_evidence` signatures) | `td_evidence` → π, `err_var(..., qbar)`, `zf`; one test-name table | **yes in form.** `zf`'s signature differs from v8's (2.2, S3) |
| **J4** (u) | the overlay level in the slot's value; a sub-row table | **partly**: its sub-row codes are {½, 1}, while v8's are {0, 1} (2.2, S3) |
| **J5** (hold rows) | the module governs; vol × td maps to 0 | **yes** |
| **J6** (c_ℓ) | 64 nodes, ν ≥ 1; at sg(ν) with the derivative as a reported arm | **yes.** sg(ν) answers CCEH1's EH1-m4, which outweighs my J6 wish for a derivative |
| **J7** (host syncs) | bucket from the host schedule per segment; padded π = 0; `_assert_async` every 1,000 steps | **yes** |
| **EH1-S1** (CCEH1's 31× negative case) | direct fp64 leave-one-out solve for s_j > 0.99, fixed shape J per packed row (identity 15: Σ s_j < J); safe denominator | **yes.** The trace bound is right: tr((I + ΠB)⁻¹ΠB) = Σ λ/(1 + λ) < J |
| EH3-S1, EH4-S1 (z_f) | frame form at q_{t−1}; running normaliser; τ₁ ≤ 0.3 s gate with a box; `zf_scale` by calibration | **yes** |
| EH3 interfaces [F2]–[F4] | `err_var(per_hypothesis)`; EH2's `birth_prior`; X5 at fixed a with the `lik_grad` arm | **yes.** v8 still lists X5 and the A(τ) read variance as [owed]; EI1 delivers both (2.2, S3) |

- **Can EI1 be coded directly now?**
  - **Store off: yes,** for S, C, C/slot, GDN, EB1 and ν = ∞, and for the hosted cause, vol, td-spread, td-C (slot and delta), vol × td and cause × td. Each is behind the §2.6 interface, with its module's tests.
  - **Store on: yes.** The numerics are closed, and the shapes are fixed per segment. The remaining risk is memory headroom (S1 below), not correctness.
  - **Every hosted setting: yes.** The one open interface is the hosted new-field slots, `second = coupling` (EI3) and `second = chain` (EI6). Neither is in v4's supported table yet (minor 4).
- **Gradient flow** is unchanged from EH1, where it was clean: no √π, first-order tiny writers, autograd inside per-step checkpoints, and within-chunk closings training the MLP through the stored birth context. The leave-one-out guard's unselected branch has a safe denominator, so it carries no infinite gradient.
- **Budget:** P1″ = 38.0–69.5, central ≈ 54, which matches v8's P1 (37.2–69.2, central 53.2). EI1's first wave, 111–200 with central 155, is 4–5 below v8's A+ (≈ 160), because v8 adds Rule A's replicated cells to E. **v8 governs.**

**Objections, each with a repair.**

**Serious: none.**

**Minor (each with a repair).**
1. **The A0 peak of ≈ 19.5 GB leaves less margin than it looks** (K2), for four reasons:
   - **The guard's buffer is ≈ 466 MB, not 47 MB.** §2.4 states "[n_bucket, J, J, J] fp64 at J = 10, n_bucket = all 910 rows × B = 64: ≈ 47 MB". But 910 × 64 × 10³ × 8 B ≈ 466 MB. Inside the per-step checkpoint that is transient, but the backward recompute holds the LU factors and outputs at about that size again.
   - The figures are allocated memory, not reserved, and the fp64 bucket shapes vary.
   - The home card's display and context take more.
   - Taken together, A0 at (64, 600) two-level may reach ≈ 20.5–22 GiB reserved: still under 24, but with ≈ 1.5–3 GiB of margin, not 4.5.
   - *Repair:* compute the guard's solves in four row slices inside the step (the same arithmetic in sequence, ≈ 117 MB transient); apply K2's reserved-memory rule; keep A0 at B = 48 as the stated fallback if `mem.phase0` reports reserved > 21.5 GiB. Neither changes a number in the lines.
2. **Budget class (K1).** *Repair:* restate §5.4 with κ_type from phase 0.
3. **The bit-for-bit claims of identity 21** (`ring.segments`, `ckpt.two_level`) hold only if the forward is deterministic. Scatter or index-add with atomics in the closing pool, and cuBLAS split-K, are not. *Repair:* run those two tests under `torch.use_deterministic_algorithms(True)`, and the training runs with a tolerance check of 10⁻⁶ relative, logged.
4. **The hosted new-field slots are not in §2.6.** *Repair:*
   - add the rows `second = coupling`, `key = regressor` (EI3; ring field x at birth; store refused) and `second = chain` (EI6; store on as its arm; chain × td reserved);
   - add `ckpt` segment sizes as parameters (EI6 asks for 50/7);
   - add `rows.u` maps for both.
5. **The per-segment fp64 bucket recompiles per distinct shape.** *Repair:* four buckets × the two segment lengths, captured in phase 0 (K2). Already implicit in v4-5; state it.
6. **Encodings that v8 must match:** sub-rows at {½, 1} against v8's {0, 1}; `zf`'s six-argument signature; `zf_scale = tracker`; vol × td owned here, while v8 says EH4 owns it. *Repair:* one table, set in harness v9. I propose EI1's {½, 1}, because 0 then always means "not implemented", which `rows.u` can test.

**Stability over chained sessions and gaps:** as EH1. A gap is one step, the ceiling holds under r_min > 0, and the normalisers do not decay over gaps (correct: both sums scale together).

**Verdict: in. Serious 0, minor 6.** It is codable now with the store on and every hosted setting from rounds EF–EH. Two engineering items remain before a run: the reserved-memory rule with the sliced guard, and the measured card factor.

---

### 2.2 EI2: harness v8

**Strongest form.**
- **A real re-tabulation:** every v7 cell that CCEH2 marked stale is checked against EH1–EH5 as written, and its own [owed] markers tell the reader what is not yet delivered.
- **Rule A is now one written procedure:**
  - eligibility; pre-registered cells evaluated by replication on the same chains;
  - MDDs from the gate's paired per-stream variance;
  - max-|t| simultaneous intervals at α/k;
  - the global margin; outcomes and tie-breaks fixed in advance;
  - a label-permutation check;
  - familywise error stated per comparison, per family and across families.
  - Replication is the right design for power: every cell is scored on the same 1/8 of dev chains, rather than splitting streams among 55 cells.
- **The prior pull is drawn** as a five-cell joint row with defined "off" semantics per entrant.
- **The floor table has half-life, month and year columns**, all re-derived correctly in closed form (I checked the 1/week row: 0.986 per gap and 0.014 after a month).
- **The sets add up.** I re-summed each:
  - A = 15.0 + 11.0 + 53.2 + 42.7 + 22.9 = 144.8;
  - A+ = 159.6;
  - B = 167.1;
  - C = 175.6;
  - D = 190.8;
  - store +31.8.

**Objections, each with a repair.**

**S1 (K1). The budget is priced for "one 24-GB GPU" from A100-class figures, so the cut order fires by construction.**
- §12's heading, §12.6's trigger and §12.3's "days at the centre" assume the per-epoch figures will hold on the home card. They come from EH1's A100-class arithmetic.
- At ×1.3–2.0, set A+ is ≈ 210–320 hours (9–13 days), and §12.6 step 1 would cut before the first full run.
- *Repair:*
  - κ_type measured in phase 0 per run type;
  - every set printed in both columns;
  - the trigger becomes "measured > κ_type × table top by 30 %";
  - "days at the centre" quoted after phase 0.
- No set or pick changes, but the operator sees the true calendar.

**S2. Rule A's 55 cells pool keep-set streams over the floor and pull cells, which contradicts its own rule.**
- 𝒞₀ = 5 × [5 (keep unset × (pull, floor)) ∪ 6 (keep set × budget × criterion)] = 55. The six keep-set cells do not cross the five (pull, floor) cells.
- So every keep-set cell pools over floor levels and the pull cell, while step 2 says "never pooled over floor levels (or the pull cell)" (CCEH3 EH5-S1).
- **The full cross is 5 × (5 + 6 × 5) = 175 cells.**
- EI6 adds its own non-pooled dimension (`write_depth` × 3) on top.
- *Repair, either:*
  - (a) the full 175-cell grid, with f halved on the 150 keep-set × floor cells. For EH1's slot/delta choice: 6 runs × (25 × ⅛ + 150 × 1/16) passes × 0.04–0.11 h ≈ 3.6–9.9 GPU-h, against v8's 1.7–4.5, so E₃ grows by ≈ +2–5;
  - (b) or keep 55, state the pooling over (pull, floor) inside keep-set cells, and add a pre-registered gate-scale check that no floor level flips sign there.
- I prefer (a): it obeys the rule as written, at a cost the reserve absorbs.
- **Do the booked seeds support the rule?**

| Choice | Seeds booked | Rule A run as |
|---|---|---|
| EH1 slot against delta | three each (C in P1, C/slot in P2) | full scale |
| EH5-P's C, K, F | three each | full scale |
| EI3 `cov` | three each | full scale |
| EI5 `order` | three each | full scale |
| EH2's nine arms, EH3's filing arms, EH4's arms, EI4's arms, EI5's `inverse`, EI6's readout × coupling | none | gate scale (labelled tie-break) |
| EI6 momentum on against off | three for off, two for on | **under step 6's "3 seeds per arm"; one momentum seed short** (+3.6–7.4, or the label) |

**S3. The [P-EI1] cells and the [P-EI3]…[P-EI6] placeholders were written before those files landed, and several now differ.** Cell by cell:

| v8 cell | File as written | Change |
|---|---|---|
| §2.4: two-level at L = 1,200 only if the phase-0 test exceeds 20 GB; else single every 10 | EI1: **every** L = 1,200 run two-level; L = 600 two-level above 20 GB | take EI1's rule (simpler; the budget already prices two-level) and read it as reserved memory (K2) |
| §1.1 store: A0 two-level or B = 48 "if > 22 GB" | EI1: 20 GB → two-level 100/25; B = 48 in the K4 phase | take EI1's threshold, read as reserved |
| §12.1 peaks "counted" (EH1-S 11.7; EH1-C 12.7–17.2; A0 18.7–21.2) | EI1 v4 segmented: S 11.0; C 12.0–16.5; A0 17.0–19.5 two-level; vol 12.4 compiled / 17.4 eager | replace, and add the guard slice and reserved-memory note (EI1 minor 1) |
| §7 `zf(f_raw, rp_fast, s2_epi_fast, w_alea)`; scale "η₁ω₁ or running" | `zf(f_raw, rp_fast, s2_epi, nrm, m, scale)`; scale ∈ {running, tracker, model} | EI1's signature and three scales (tracker is CCEH2's self-normalised arm) |
| §3.3 sub-rows: C {deviation 0, certainty 1}; td {frame 0, outlook 1}; EH3 {b̃ 0, z_f 1}, outlook "only if EI1 extends" | EI1: C {½, 1}; td {½, 1}; cause × td {⅓, ⅔, 1} with outlook delivered | one encoding (EI1 minor 6); EH3's outlook delivered |
| §5.7 `hold_stat` fidelity: a binary "traces to a kept moment" (int32 last-keep step); decision only if the interval excludes 0 at all three level codes, else both drawn | EI1 v4-11: decayed weight ratio P_keep/P_all; winner per keep code; on a null, `deviation` labelled | **two fidelity measures and two decision rules for one sub-row.** Take one. I propose EI1's ratio, which is continuous and has a lower variance on the 8-stream sub-batch, with v8's "both stay drawn on a null" (which decides nothing on no evidence) |
| §8: EH3 read variance and X5 [owed] | EI1 delivers both (3·x); v4-10 | mark delivered |
| §2.4: fp16 birth logits [owed EH1-m1] | EI1 v4-2 | delivered |
| §1.2 vol × td "owned by EH4, imported by EH1" | EI1: "owned here" (one module in the code base) | EI1 owns it, since EH4 is not deepened this round |
| §1.3 hold | td-C/delta: deviation through `hold.py` | add the row |
| §1.1 EI3 | hosted, `second = coupling`, `key = regressor`; nesting EH1-C/slot by `key` and `cov`; 23–42 (32) | fill |
| §1.1 EI4 | stand-alone `ctfamily/`; baselines GRU + hazard head, N-H, `events = frames`; 10.5–20.9 (16) | fill (re-priced below) |
| §1.1 EI5 | stand-alone `family = inverse`; nesting K = 1, order 1, `untied`; 23–43 (33) | fill |
| §1.1 EI6 | hosted `second = chain`; nesting EH1-S at m = 2; 33–66 (47) | fill |
| §14.2 doors | as K6 | one row per door |
| §14.2 floor/pull | EI3 a ≡ 1 on Γ stable; EI4 r̄ ≡ 0 stable; EI5 β only, z not represented; EI6 π_pull = 0 with mass conserved (range guard \|U\| ≤ 10⁴) | fill; EI3, EI4 and EI6 can draw the five-cell row |
| §14.3 pricing formula (hosted ≈ 15, stand-alone ≈ 26) | the files book more (EI3 32, EI6 47) or less (EI4 16) | the files' own figures govern; the formula stays a fallback |

- *Repair:* one re-tabulation pass, as in rounds EG and EH. No redesign is needed.

**Minor (each with a repair).**
1. **K5.** *Repair:* `write_depth` in the `cause_birth` one-hot for the chain entrant; `drain_depth` a live-only row; exposure decided by calibration. u stays at 40.
2. **K3** belongs in §2.4's recipe frame. *Repair:* one channel-building function and `data.nan_free`.
3. **The run order has no place for new-field gates before the pre-registration freeze.** §12.7 step 7 puts them "if in the set". *Repair:* run EI3's hosted gate and EI4's stand-alone gate in step 7 regardless of the set, at ≈ 3.9–7.3 GPU-h together. Their alive and calibration results are then known when the second wave is ordered.
4. **The reserve (≈ 15 GPU-h) is in A100-class hours.** *Repair:* scale it by κ.

**Sufficient?** After S1–S3, yes for EI1 (store off and on, every hosted setting), EH2, EH4's C pair, EH3 and EH5-P. EI3–EI6 enter through §14 once their placeholder rows are filled from the files.

**Fair?** Yes in method:
- one data seed per stream for every entrant;
- replicated cells;
- each entrant's own nesting baseline as decisive;
- seeds the rule needs never cut.

It is unfair in calendar only, through S1.

**Consistent with the files?** Not yet (S3).

**Verdict: in, as a specification. Serious 3, minor 4.**

---

### 2.3 EI3: a state of who moves whom (dyadic coupling)

**Strongest form.**
- **The cleanest experiment among the new fields.** EI3 nests EH1-C/slot exactly by two flags (`key = regressor`, `cov = full`; identity 2). The comparison at equal parameters reuses EH1's booked C runs, and the 0.70 M arm separates the gain from width.
- It is a recursive-least-squares fast weight with delayed multi-horizon targets, a mean-reverting prior toward a learned population at a context-decided rate, and exactness over gaps. That is a "mesa layer" (online least squares inside a sequence layer) with a TVP-VAR prior.
- **No matrix inverse.** One pooled dyadic writer per bin makes each write rank 1, so the fp64 Σ step is a scalar division. Positive definiteness is preserved exactly (identity 4), and Σ is bounded by max(Σ_{t−1}, Σ₀).
- **Hosted on EH1's code base,** using its ring (one field added), closing schedule, birth contexts, trackers, K4 path and `OperatorRows`.

**Feasible on Seamless as is?** Yes:
- **Shapes from the loader:** both persons' 65 channels (`face_bs` 52, `head_deg` 3, `voice` 9, log(1 + `stt_word_emits`)), `face_present`, and the harness's lives and gap law. Nothing the loader does not give is needed, and no pair-level turn label is read.
- **Memory:** Σ is [64, 7, 129, 129] fp64 ≈ 60 MB, Γ ≈ 30 MB, and the ring's x field ≈ 20 MB.
  - Under EI1 v4's segmented ring, the per-boundary term falls from EI3's 0.21 GB (which used EH1 v3's versioned 101-MB block) to ≈ 0.1 GB.
  - Σ and Γ are fields updated every step, so they stay versioned per boundary: ≈ 2.2 GB at 24 boundaries.
  - **The peak is ≈ 10–13 GB at (64, 600), below EI3's 11–14 GB; the long run ≈ 11–14 GB two-level.** It fits with margin.
- **Compute:** ≈ 2 M MACs per frame. In training, the fp64 traffic is ≈ 60 MB read and written a few times per step, ≈ 0.3–0.5 GB per step. That is bandwidth-bound at minutes per epoch even on a consumer card at 1/64 FP64 rate, as EI3 says.
- **Budget: 23–42 GPU-h, central 32** (A100-class; × κ on the home card). Seven full runs of 2.6–4.6 h is consistent with EH1-C's rate and a cheaper write.

**Objections, each with a repair.**

**Serious: none for trainability.**

**Minor (each with a repair).**
1. **The shared Σ per bin is downdated on rows whose mask is 0.** EI3's own objection 1. In the K4 phase his covered groups are masked on his rows, and face absence is common. So Σ shrinks for rows that received no mean update, and the read's variance ω(1 + xᵀΣx) is too small exactly there.
   - The NLL then pushes ω up for those rows across all streams: a learned miscalibration, not a crash.
   - *Repair:* make `cov_per = person` (Σ per bin × target person, +116 k numbers, +60 MB) the main arm rather than an arm. Scale π per person by that person's mean row mask in the bin. Log the read's calibration (mean z² per person × group) on masked-heavy frames.
2. **K3:** the lag filters integrate ū, and f0 is NaN in unvoiced frames. *Repair:* zero-filled channels with validity; `data.nan_free`; a validity-weighted filter (φ ← α φ + (1 − α)(v ⊙ Pū) with a separate validity integrator, or simply zero-fill, stated).
3. **The innovation e = Y − Γ̄x̃ is a 129-term sum,** and under bf16 autocast it loses ≈ 2–3 decimal digits against the size of Γx. *Repair:* lines (1)–(3)'s state arithmetic outside autocast (fp32 Γ, fp64 Σ), with only the MLP in bf16. The file says "bf16 MLP, fp32 Γ", but its forward pass does not show the autocast boundary.
4. **`second = coupling` and `key = regressor` are not yet in EI1's interface** (EI1 minor 4). *Repair:* EJ's code base adds the slot, with TE2 against `slot_C` at J = 1.

**Gradient flow and stability:** the Kalman step is differentiable everywhere (the denominator is ≥ π⁻¹ > 0), and gradients through Σ's rank-1 downdates are bounded by Σ ≼ max(Σ_{t−1}, Σ₀). The rate a is exact in Δt; a day-long gap relaxes (Γ, Σ) toward (Γ₀, Σ₀) in one step.

**Verdict: in. Serious 0, minor 4. The most trainable new field of the round,** hosted and with an exact nesting.

---

### 2.4 EI4: when each person's next change comes (continuous-time events)

**Strongest form.**
- **A 17-KB state with an exact closed-form compensator.** Line (2) integrates line (1)'s flow in closed form: no Monte Carlo integral (Mei and Eisner need one) and no ODE solver (neural CDEs need one). A day-long gap is one step with bounded gradients (|∂c/∂ log r̄| ≤ |c̄ − c₀|/e).
- **Events cannot collapse to never or always,** because the rate is fixed by rank per second of lived time.
- **The self-predictable-event trap is closed** by `mark_grad = forecast_only`: the event head learns only from the forecast loss, and the intensities learn to predict those events.
- **It fits easily:** ≈ 5–10 GB, no ring, no fp64, no data-dependent shapes.

**Trainable as written? Mostly. Two items are serious for a 100-ms frame clock.**

**S1. The likelihood treats frame-quantised, often simultaneous events as continuous-time points.**
- Events are decided per 100-ms frame. At the default bank, the eight marks total ≈ 4 events per second per person, so with both people ≈ 8 per second, or 0.8 per frame.
- So P(≥ 2 events in one frame) ≈ 1 − e^{−0.8}(1 + 0.8) ≈ 0.19, and the summed intensity times one frame is ≈ 0.8, nowhere near the λΔ ≪ 1 regime where log λ(T) is a good stand-in for the probability of the frame.
- L_PP scores "the next event of any type, its time and its type": one type k* at T_t, with no rule for ties and a point density at a quantised time. On a 100-ms clock this biases the intensities: it under-credits types that co-occur, and it over-concentrates mass at frame starts.
- *Repair, with the same closed form and no new state (line (2) unchanged):* score each frame interval exactly as interval-censored data:

  ℓ_t = −Σ_k Λ^k_t(T_t − Δ) + Σ_{k fired at T_t} log(1 − e^{−[Λ^k_t(T_t) − Λ^k_t(T_t − Δ)]}) − Σ_{k not fired at T_t} [Λ^k_t(T_t) − Λ^k_t(T_t − Δ)],

  censored as now. This is the exact discrete-time likelihood of the frame-level event record under line (2)'s continuous intensity. It tends to the current form as Δ → 0, and it handles ties without an ordering.
  - Test `pp.discrete_exact`, against a brute-force Bernoulli simulation in phase 0, which is a code test, not an experiment.
  - KS calibration uses the same discretisation (randomised time-rescaling for discrete data).

**S2. The rank threshold depends on an unbounded statistic and a fixed-range histogram.**
- s = (conv)² has no scale anchor. The forecast loss can grow or shrink the convolution freely, and only ranks matter for the indicator.
- The tracker is EH1's `Pct`: 128 log bins over a fixed range. If s drifts outside that range, the percentile saturates at an edge bin. Realised rates then leave the bank, and "never-fire and always-fire are impossible" fails.
- Inside the range, bin quantisation (a factor of 1.155 per bin) puts the threshold at a bin edge, so the 2-per-second mark (p = 0.8) can fire at a rate off by the mass of one bin.
- Meanwhile the surrogate slope σ′((s − κ)/T_e)/T_e scales with s, so T_e and the convolution's scale trade against each other.
- *Repair:*
  - rank s/s̄ (the ratio EI4 already computes for z_s²), whose scale is fixed near 1, in place of s, in both the tracker and the surrogate;
  - fix T_e (the file's own fallback) at the s/s̄ scale;
  - log the overflow share and the realised rate per mark per stream;
  - TE9 extended to a drifting-scale synthetic stream.
- None of this changes the event definition (still a rank of a learned statistic) or the count.

**Minor (each with a repair).**
1. **The second backward costs more than ×1.35.**
   - The convolution's forecast-only gradient has to traverse the whole recurrence again (events → state → every later forecast), and with checkpointing the recompute runs again too.
   - My estimate is ×1.6–1.8 per step. That raises per-epoch time from 1.0–2.0 h to ≈ 1.2–2.5 h, and the total from 10.5–20.9 (16) to **≈ 13–26 (central ≈ 19.5)**.
   - *Repair:* re-price, and time both passes in phase 0.
   - Alternatively, run the second backward only every k-th step (the convolution has 4 k parameters), labelled, which recovers most of the cost.
2. **Censoring "at the first frame where either person is absent"** with absence read per frame from `face_present` would censor at every short face dropout, which is common. Intervals would then be truncated short, and long waits under-scored. *Repair:*
   - absence means a gap step, the interaction's end or a stated minimum absence (for example ≥ 2 s without face and voice);
   - frame-level presence masks which marks can fire (as ε × pres already does);
   - exposure is decided by calibration (K5).
3. **ε̄ = min(1, Σ_k ε_k)** has zero gradient whenever two or more marks fire (≈ 19 % of frames). *Repair:* a smooth saturation, 1 − Π_k(1 − ε_k), which equals the hard form on indicators and keeps the surrogate gradient.
4. **K3 and K4** for the convolution's input and the slow rates r̄.
5. **A new stand-alone code path (`ctfamily/`, ≈ 5 files)** brings implementation risk beside EI1's tested core. *Repair:* reuse EI1's `layout`, `lived`, `levels`, `OperatorRows` and recipe (the file says so), and run N-H (the Hawkes nesting, TE5) at the gate as the end-to-end check.

**Gradient flow:** the jump's Jacobian is (1 − ε̄i) ≤ 1, and the flow's is bounded, so nothing explodes over 600 steps. The convolution learns only through a biased straight-through surrogate (accepted, and logged by its gradient norm).

**Verdict: in. Serious 2, minor 5.** After S1 and S2 it is **the cheapest new field to train** (≈ 19.5 GPU-h central, A100-class).

---

### 2.5 EI5: reading him through her own model (internal models of the other)

**Strongest form.**
- **The only design in which his state is, by construction, in her generator's coordinates.** Under `inverse_grad = self`, his frames reach her body map only through stop-gradient copies (TI7). The K4 table states which of his streams reach the inverse write, the index and the heads under each reading.
- **The second-order slot ⋄** is cut by an exact flag (order 1, TI1) if the data do not support it.
- **No ring, no fp64, static shapes.** CCEH2's J1 and J7 cannot arise.
- **Peak ≈ 4–8 GB; 23–43 GPU-h, central 33.**
- **"Each recorded person serves as her":** with ≈ 129 k person-slots over 64,619 interactions, persons recur (≈ 30 interactions each on average). So lives of 4–40 interactions per person are available, and every person's frames train the self-read and, through others' streams, the other-read.

**Objections, each with a repair.**

**S1. The responsibility softmax will collapse.**
- q_k = softmax(log p_k − ½ Σ_{65 channels} ρ_ℓ(ϖ^{½}ε_k)). The log-likelihood differences between modules are sums over 65 standardised channels, so they are tens of nats as soon as modules differ at all.
- The responsibilities are then nearly one-hot from early training. Only the winning module's G_k and Ẽ_k receive gradient (the pairing term L_pair is also responsibility-weighted), and the rich get richer.
- The learned precision ϖ makes this sharper as it grows.
- The file's repair (distinct initialisations, usage logged, "K = 1 is the honest arm") reports a collapse but does not prevent one, so the K = 16 claim would likely be lost to optimisation, not to the data.
- *Repair, with no new loss term (so the objective stays one likelihood):*
  - **temper the responsibility likelihood by 1/F** (the mean over channels, not the sum), with a learned scalar temperature initialised at 1/F and annealed toward 1 over the curriculum. A temperature inside the softmax is a parameter, not a line.
  - **Initialise G_k from a K-means split of population frames** (an initialisation, not a law).
  - **Add a dead-or-starved trigger** (EH2's pattern): a module whose 1,000-step usage falls below 1/(10K) is re-initialised from the highest-usage module plus noise, logged.
  - Effective module count ≥ 2 becomes an alive condition at the gate, not a log.

**S2. The predictive-coding write has no bound on its step.**
- Z_t = Z̄ + Σ_k q_k κ ⊙ Ẽ_k(ϖ ⊙ ς ⊙ ε_k). Here ‖Ẽ_k‖₂ ≤ 1 and κ ∈ (0, 1), but **ϖ is an unbounded learned precision**, and Z itself is unbounded (only Z^∞ = 3 tanh(·) is).
- The loop Z → G_k(Z) → ε → Z is a gradient-like fixed-point step. Its local gain is I − κ Ẽ diag(ϖ) J_G. Once ϖ grows on well-predicted channels (which the NLL rewards), the spectral radius can pass 1, and Z oscillates or diverges inside a 600-step chunk. tanh saturates in G_k, and gradients vanish.
- *Repair:*
  - **normalise ϖ inside the write by its channel mean** (ϖ / mean(ϖ)), so ϖ sets relative channel weights and κ alone sets the step size;
  - **bound Z** with |Z| ≤ 4 (a clip or a scaled tanh on the slot), an engineering bound like ν ≥ 1;
  - log ‖ΔZ‖ per step and a sampled estimate of the local contraction;
  - make "no slot at the bound for more than 1 % of steps" an alive condition.

**Minor (each with a repair).**
1. **D_θ can carry the forecast** (EI5's own objection 3), and its input c reads his raw frames. *Repair:* the generator path's NLL share becomes a gate-reported number before any full run (the file logs it), with `read_mix = gen` under Rule A as written.
2. **The read is the dominant cost:** 448 generator evaluations per stream-step for both seats, ≈ 5.6 M MACs. *Repair:* in training, evaluate only at the harness's drawn τ (the file says so); the 7 bins are needed live only.
3. **The second-order slot ⋄ receives direct signal only through λ_• > 0.** *Repair:* state the harness's value in the file and log ⋄'s gradient norm. If ⋄'s gradient is ≈ 0, order 1 wins by Rule A's null, as designed.
4. **K3** is handled. K4 applies to its slowest A timescales (up to 1 h at initialisation).

**Gradient flow:** truncated over 600 steps, with no fp64 and no data-dependent shapes. `functional_call` with detached parameters is a second graph node over the same weights, so there is no extra memory.

**Verdict: in. Serious 2, minor 4. The boldest design of the round** (§3). It is trainable once the softmax is tempered and the step bounded. Without S1's repair, the K = 16 result would likely say more about optimisation than about her repertoire.

---

### 2.6 EI6: persistence across timescales (a chain under every association)

**Strongest form.**
- **The primary form is shorter than EH1-S and nests it exactly at m = 2 (TE1, bit for bit).** It is a compartmental, Metzler, tridiagonal generator per association, so it is a positive diagonal SSM after diagonalisation, and the file says so.
- **The floor commutes with the chain** (identity I3), so the floor is one exact scalar on every level.
- **The prior pull's "off" is drawable**, with mass conserved and a range guard on the deepest level.
- **Hosted on EI1** as `second = chain` behind `forget`, `write` and `mread`.

**Memory and cost as stated:**
- U is 2.80 MB per stream (≈ 179 MB per step at B = 64). It is a field updated every step, so it is versioned per boundary.
- Under two-level checkpointing 50/7 at L = 600 (≈ 19 live boundaries): ≈ 3.4 GB of boundaries plus a 7-step inner segment (U, Ū and V per step ≈ 0.55 GB × 7 ≈ 3.8 GB) plus EH1's other activations. **≈ 12–14 GB, as the file says. It fits only under EI1's two-level driver; single-level every 10 is ≈ 19–21 GB.**
- **13–15.5 M MACs per frame live, and 33–66 GPU-h (central 47).**

**Objections, each with a repair.**

**S1. matrix_exp over 114,688 tiny matrices per step, at Δt from 0.1 s to one day, has no fixed cost or shape.**
- Per step at B = 64 the operation forms 64 × 14 × 128 = 114,688 exponentials of 6 × 6 generators, and backpropagates through them. PyTorch's backward forms the exponential of a 12 × 12 block matrix, several times the forward's cost.
- The number of scaling-and-squaring steps grows with ‖ΔtL‖. With a fastest coupling near 1 s⁻¹, a one-day gap needs ≈ 17 squarings. The softplus couplings have no upper bound, so ‖ΔtL‖ is unbounded even on 0.1-s frames.
- A batched library exponential either chooses its degree from the batch's norms (which can synchronise with the host inside a compiled segment, J7's problem) or runs its highest-degree path for every matrix. Either way, gap steps in a few streams set the cost for all.
- EI6's per-epoch figure (×2.0–2.4 of S) does not price this.
- *Repair (engineering, no line changes; tested by TE12–TE13):*
  - **bound the couplings:** g·a_k, g·b̃_k, ℓ_k ≤ r_max (for example 20 s⁻¹), labelled like ν ≥ 1;
  - **write a fixed-cost exponential:** a degree-8 Taylor (or [6/6] Padé) after scaling by 2^{−s}, with s = s_max fixed (≈ 22 covers r_max × 1 day), and the squarings applied per stream by `where(step < s_i, E @ E, E)`. Here s_i comes from Δt_i, which the host schedule knows, so the cost and shape are fixed, nothing syncs, and the gradient is autograd through the squarings;
  - time it in phase 0. My estimate of a contingency is +10–20 % on EI6's training runs.

**Minor (each with a repair).**
1. **K4 binds EI6 most.** The consolidation clock and the deep levels (9 h; a last leak of 1/(3 days)) receive credit only for writes made ≤ 60 s before a gap in the same chunk. *Repair:* the gap-chunk gradient log; claims about consolidation are decided on the L = 1,200 long run; the file's label ("initialisation plus floor row") extended to every level slower than one hour.
2. **Rule A's "3 seeds per arm" for momentum** (EI2 S2). *Repair:* one more chain + momentum seed (+3.6–7.4), or a "gate scale" label.
3. **`write_depth` needs a place in u** (K5), and its cells multiply Rule A's grid by 3 for this entrant. *Repair:* the `cause_birth` one-hot, and f halved on its cells.
4. **The two-level segment sizes (50/7) differ from EI1's (100/25, 100/10).** *Repair:* EI1's driver takes the segment sizes as parameters (EI1 minor 4), with `mem.phase0` at m = 6 and m = 8.
5. **The probes v and a carry their own losses.** They are detached (TE14), so R3's `guard.probe_grad_zero` covers them. *Repair:* none beyond listing the probe parameters as the only ones trained by a non-harness loss, in the registry.

**Re-priced:** as written 33–66 (central 47). With the expm contingency and one momentum seed: **≈ 40–80, central ≈ 59** (A100-class).

**Verdict: in. Serious 1, minor 5.** It is the most expensive new field and relies on EI1's two-level driver.

---

## 3. One most promising, one boldest

**Most promising: EI1.**
- It is the one code base on which every map candidate since EA runs as a setting, now with EH2, EH3, EH4 and EH5-V supported and with two new-field settings ready to host (EI3, EI6).
- Every trainability item from CCEH2 is closed in code with a named test, and nothing remaining touches a line.
- Among the new fields, **EI3** is the most promising: hosted, with an exact nesting, fp64 that costs nothing, and no serious trainability objection.

**Boldest: EI5.**
- It changes what his state is: a point in her own generator's coordinates, read by inverting her forward models, with a model of her held in his seat.
- It is the only entrant that serves Principle 3 by construction, not by shared coordinates.
- It also carries the largest trainability risk of the round (S1, S2). Both are repairable without a new loss term.

---

## 4. Joins and special cases (each at most three equations)

- **EI3 and EH1-C/slot are two corners of one hosted setting:** `second = coupling` with `key` ∈ {simplex, regressor} × `cov` ∈ {diagonal, full}. Identity 2 makes the (simplex, diagonal) corner EH1-C/slot at J = 1. Three lines.
- **EI6 ⊃ EH1-S** at m = 2 (TE1). EI6 is EH1's `second = chain`. Refused: chain × cert, chain × cause, chain × vol (four assignments).
- **EI3 with `regressor = inverse`** (new; EI3 names it, I state the form):
  - x_t is built from lag filters of **a per-frame inverse reading** of each person through her generator, Σ_k q_k Ẽ_k(ϖ ⊙ ε_k) at a fixed reference latent, with no carried Z, instead of from a projection P of raw frames;
  - the inverse is a where-list function (EI5's G_k, Ẽ_k, no recurrence), so the count stays three: Γ, Σ, read;
  - it puts EI3's coupling into her own coordinates (Principle 3), at the cost of EI5's collapse risk (EI5 S1's repair applies).
- **EH1 with `key = inverse`** (EI5's named join): EH1's sparsemax key replaced by her modules' responsibilities at a one-shot inverse of the present frame. Three lines.
- **EH1 with `writer_times = events`** (EI4's J-a): EH1's (1C), (2C), (3), with the closing writers gated by EI4's event head. Three lines; it inherits EI4's S2.
- **EI4 and EH4 are kin, not a nesting:** EH4's rows are Laplace points of EI4's expected-count curve per context slot. Refused: EH1's map with EI4's intensity read (four lines).
- **EI6's momentum line (2) and EI1's running normaliser** both integrate the same normalised innovation z̄. In a hosted EI6, line (2) should read EI1's normaliser, not a second copy. The file already says so.

---

## 5. Training picks for the home desktop (proposed, not decided)

**Picks from all rounds since EA (unchanged in substance from CCEH2; this round makes them buildable):**
1. **EI1, the map family:** S, C, C/slot, the better GDN, GDN-κ, EB1, ν = ∞. The store tier runs full only if A0 beats A2 at the gate by more than the GRU's seed spread.
2. **EH2 inside EI1** (`second = cause`), with C/slot's seeds booked here.
3. **EH4's C pair inside EI1** (`target = td`), with N2-C, N3-C and N4 at gate scale.
4. **Booked as an arm,** conditional on its corners passing their gates: **EH3 as cause × td** in EI1.

**Should a new-field design enter the first wave? No, as a full pick; yes, as gates.**
- On the home card the first wave already takes ≈ 9–13 days (K1). No new field yet has a gate result, and each new field's decisive baseline is a run inside picks 1–3.
- **EI3's hosted gate (2.5–4.5 GPU-h) and EI4's stand-alone gate (1.4–2.8, after S1 and S2) run in step 7 of the run order regardless of the set.** They reuse EH1's booked C runs and the GRU.
- **The second wave's first two slots go to EI3, then EI4,** if their gates pass. EI5 follows after S1 and S2 are repaired and its gate shows an effective module count ≥ 2. EI6 follows after S1, as the most expensive.

**Budget** (A100-class central from v8's set A+, plus my changes; home card at κ = 1.3–2.0, my estimate):

| Block | A100-class GPU-h | Central | Home 24-GB card (× 1.3–2.0), central |
|---|---|---|---|
| H (phase 0 incl. card timing κ_type, `mem.phase0` reserved, sliced guard, `pp.discrete_exact`, `data.nan_free`) | 10.3–20.3 | 15.3 | ≈ 20–31 |
| E₃ + Rule A on the 175-cell grid (S2 (a)) + P5's evaluation | 10.5–20.0 | 15.3 | ≈ 20–31 |
| P1 EI1 | 37.2–69.2 | 53.2 | ≈ 69–106 |
| P2 EH2 inside EI1 | 30.6–54.8 | 42.7 | ≈ 56–85 |
| P3 EH4's C pair | 16.2–29.6 | 22.9 | ≈ 30–46 |
| P5 EH3 arm | 9.8–18.3 | 14.0 | ≈ 18–28 |
| New-field gates (EI3 hosted; EI4 stand-alone) | 3.9–7.3 | 5.6 | ≈ 7–11 |
| **First wave** | **≈ 118–220** | **≈ 169** | **≈ 220–338 (≈ 9–14 days)** |
| Without EH3 | ≈ 108–201 | ≈ 154 | ≈ 200–308 |
| Lean (v8's leans; one-seed pair; P5 lean) | ≈ 97–182 | ≈ 140 | ≈ 182–280 |
| Store tier, if its gate fires | +22.5–41.0 | +31.8 | ≈ +41–64 |
| Second wave, first two slots: EI3 (23–42; 32), EI4 re-priced (13–26; 19.5) | +36–68 | +51.5 | ≈ +67–103 |

**Run order** (EI2 §12.7, amended):
1. **Phase 0.** Every test, plus:
   - card timing κ_type per run type;
   - `mem.phase0` on reserved memory;
   - the four fp64 buckets captured;
   - `data.nan_free`;
   - EI4's `pp.discrete_exact`;
   - `ring.segments` and `ckpt.two_level` under deterministic algorithms.
2. **GRU gate** (fixes β).
3. **EI1's map gate**, then the hosted smokes: cause, vol, td-C slot and delta, vol × td, cause × td, and `coupling` once added.
4. **After C/slot passes:** EH2's gate and EH4's C-pair gate. **After both pass:** EH3's gate.
5. **EI1's store gate after EI1-C passes,** timing the LU and the buckets.
6. **General baselines' gates; EI3's hosted gate and EI4's stand-alone gate,** whatever the set.
7. **Pre-registration freeze:** Rule A's cells (175 or the labelled 55), f, MDDs, κ_type, and the fidelity rule (one measure).
8. **Full runs:** GRU → EI1 (C/slot, C, S, GDN-κ, the better GDN, EB1, ν = ∞) → the bias run → EH2 (EH2, `cause_per = bin`, no births, prior-only) → EH4's pair → EH3 → Mamba-2, GDN, TXL, WST.
9. Seeds (Rule A's first); long runs (two-level); Rule A's choices; `hold_stat` by fidelity.
10. **Evaluation** on `eval_disjoint` test.
11. **Second wave:**
    - the store tier if its gate held;
    - EI3, then EI4 (if their gates passed);
    - EH5-P (C, K, F);
    - EI5 after S1 and S2;
    - EH5-V; EI6 after S1;
    - EH4's V pair and EH4-A by trigger.

---

## 6. Slots for round EJ (a deepening round)

**If EJ starts before 2026-12-23 03:00 KST: 6 designers, 3 critics.**

| Slot | Kind | Task |
|---|---|---|
| EJ1 | deepens EI1 | **Code base v5, frozen.** EI1's minors 1–6: the sliced leave-one-out buffer; the reserved-memory rule with B = 48 fallback; deterministic tests; the hosted slots `second = coupling` (EI3) and `second = chain` (EI6) with their interface tests and segment sizes as parameters; one sub-row encoding {½, 1}; EI6's fixed-cost exponential as a core primitive; card timing in phase 0 |
| EJ2 | deepens EI2 | **Harness v9 and the training plan for the home card.** S1 (κ_type, both columns, cut trigger re-based); S2 (the 175-cell grid or the labelled 55, and seed counts per choice); S3 (every [P-EI1] and [P-EI3…6] cell filled from the files); K3, K5 and K6; one `hold_stat` fidelity measure and rule; the new-field gates in the run order |
| EJ3 | deepens EI3 | **Coupling state, training-ready:** `cov_per = person` as main; validity-weighted filters; the autocast boundary; the `regressor = inverse` arm (§4) written and counted; its hosted u map, tests and budget on v5 |
| EJ4 | deepens EI4 | **Event model, training-ready:** S1 (the interval-censored likelihood); S2 (rank of s/s̄, fixed T_e, overflow logs); the smooth ε̄; the exposure decided by calibration; the second backward re-priced or thinned; the J-a join with EH1 written and counted |
| EJ5 | deepens EI5 | **Model of the other, training-ready:** S1 (tempered responsibilities, K-means initialisation, dead-or-starved trigger, module count as an alive condition); S2 (normalised ϖ in the write, bounded Z, contraction log); the `key = inverse` join with EH1 written and counted |
| EJ6 | deepens EI6 | **Persistence, training-ready:** S1 (bounded couplings, fixed-cost exponential); the gap-chunk gradient log; the third momentum seed or its label; `write_depth` in the `cause_birth` one-hot; chain × td (reserved in EI6) written and counted, or refused with the count |

Every slot deepens, as a deepening round should. The three new fields that the critics converge on most will be visible in the EJ critiques.

**If EJ starts after 2026-12-23 03:00 KST: 2 designers, 1 critic.**

| Slot | Kind | Task |
|---|---|---|
| EJ1 | deepens EI1 + EI2 | **Code base v5 and harness v9 in one file:** EJ1's and EJ2's tasks above, merged. The priority is what blocks the first run on the home card: κ_type and the re-based cut trigger, the reserved-memory rule, the sliced guard, one sub-row encoding, Rule A's grid, and the filled [P-EI…] cells |
| EJ2 | deepens EI3 (with EI5's inverse as an arm) | **Coupling state, training-ready and hosted on v5:** EJ3's task above, with `regressor = inverse` as the Principle-3 arm, so that one design carries both the most trainable new field and the boldest idea at one budget |

The single critic covers mathematics, trainability and the principles checklist together. The trainability items to carry are K1–K6, EI1 minors 1–6, EI2 S1–S3, EI3 minor 1, EI4 S1 and S2, EI5 S1 and S2, and EI6 S1.

---

No experiments, training, simulations or data access were made for this review. Every figure is arithmetic from the files' stated shapes and per-epoch times, or a labelled estimate of the home card's speed from published bandwidths; none is a measurement. No operator switch is decided. The repairs proposed here are engineering choices for the build, not switches:
- checkpoint structure and memory rules;
- input validity;
- likelihood discretisation;
- statistic normalisation;
- tempering and bounds;
- the exponential's implementation;
- encodings in u;
- the statistics of arm choices;
- the budget and run order.

No fixed text for Claude is proposed.
