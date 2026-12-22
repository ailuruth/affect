# Critic CCES2, round ES: trainability and implementability on the home card

Critic CCES2, round ES, 2026-12-22. My angle is the CCES2 row of the brief's Critique table:
- whether ES1 (code base v10.4, harness v18) can be coded directly with every hosted setting and fits a 24-GB card with headroom;
- whether each ES operation trains stably on Seamless's 100-ms windows, what it learns across gaps, and what it costs on both hardware classes;
- whether ES1's harness part is sufficient, fair and consistent with the files as written.

**Read for this file:**
- op-round-ES/00-brief.md (its Critique section is my brief);
- problem-core-operation.md (the operator decision of 2026-12-21);
- brief.md at the repository root (there is no research/mechanism/brief.md);
- the top of report.md: the summary, the open list with its round-ER context notes, and Report 143;
- critic-CCER1.md, critic-CCER2.md and critic-CCER3.md;
- ES1–ES6 in every section that touches code, interfaces, gaps, stability, memory and price; their ER parents where an ES file points to them.

No data, loader output or data-prep file was opened. The shapes used here are the ones the ER and ES files quote, and CCER2 checked them against loader.py's code.

**Terms (as CCER2):**
- *Data-centre* means A100-80G-class GPU-h.
- *Home* means one 24-GB card. Home h = data-centre GPU-h × κ, at κ 1.3 / 1.6 / 2.0 (central 1.6); days = home h ÷ 24.
- The **4090 / 3090** columns use per-block κ̂ on CCEQ2's one footing: EQ1's type priors (T 1.6 / 2.6, W 2.0 / 2.1, L 0.9 / 1.1, D 0.8 / 1.0, other 1.0) applied to each owner's time shares.
- Memory rule: headroom ≥ 1.8 GiB with a display, ≥ 2.0 GiB headless; reserved = allocated × 1.15.

None of this is measured. My private arithmetic is in /tmp/claude-0/CCES2/: sets.py for the sums, and chk.py for the surrogate gradient and two tensor sizes. **None of it is evidence.**

---

## 0. Equation count first, and longer or shorter than the ER parent

I reproduced each figure from the designer's own count table. CCES1 owns the token recount.

| Design | Lines | Main count (weak / R sym. / R wr.) | ER parent (same footing) | Change |
|---|---|---|---|---|
| **ES1** v10.4 + harness v18 | 3 per setting (2 in the chain primary) | **2,954** over 28 blocks, byte-identical | ER5 (v10.3) 2,954 | **same (0 %)** |
| **ES2** satiable body run-ready | 3 | — / **468 / 547**; J-allo-a hosted 468 / 547 (525 / 604 with the draws written in) | ER1 447 / 526 | **longer +21 (+4.7 % / +4.0 %)**: the step operator 𝒮 defined once so the record is valued by its full step |
| **ES3** turn-taking projection run-ready | 3 | **372 / 392 / 475**; J-vp-tc 869 / 889 / 972 | ER2 361 / 381 / 464 | **longer +11 (+3.0 % / +2.9 % / +2.4 %)**: the ball projection on M and the majority rule. Against EQ6 main it is still −33.6 % weak |
| **ES4** bank operational; J-tc-a-e | 3 per setting | **I: 889 / 909 / 992**; **E: 1,122 / 1,142 / 1,225** | I against ER3 838 / 858 / 941; E against ER6's J-tc-a 935 / 955 / 1,038 | **I longer +51 (+6.1 % / +5.9 % / +5.4 %)**; **E longer +187 (+20.0 % / +19.6 % / +18.0 %)**. E is now the longest setting in the record |
| **ES5** replay final; J-rp-hq | 3 per setting | main **461 / 461**; join **698 / 777** | ER4 461 / 461 | **main the same (0 %)**; the join is +237 (+51.4 %) on ER4 and 210 shorter than ER4 and ER1 side by side |
| **ES6** J-tc-a frozen | 3 | **942 / 962 / 1,045**; J-ct-ag 626 / 705; J-ct-a-c 665 / 744 | ER6's J-tc-a 935 / 955 / 1,038; EQ4's J-ct-a 638 / 717 | **longer +7 (+0.7 %)**, the displayed K-mean of ghosts. J-ct-ag is **12 shorter** than J-ct-a; J-ct-a-c is +27 |

**Verdict on the count.**
- Every design stays at three lines per setting.
- Two main settings are unchanged to the token (ES1, ES5 main).
- Four grew, each by a displayed term that a repair asked for: ES2 +4.7 %, ES3 +3.0 %, ES6 +0.7 % and ES4 +6 % / +20 %.
- The only new setting that got shorter than its reference is ES6's J-ct-ag (−1.9 % against EQ4's J-ct-a).
- **No repair in this file adds a line or a displayed token.**

---

## 1. ES1: code base v10.4 and harness v18

### 1.1 Strongest form

ES1 turns forty objections into code, tests and labels with no display change: CCER2's twelve items and O-1 to O-7, CCER1's m1–m5, and CCER3's four corrections, table F and O7-12. The parts that matter most on this angle are these.
- **A traced, typed source declaration (`SourceDecl`), from which the harness derives G_f.** It has a coverage trace (`guard.source_coverage`) and a check that realised paths really are realised (`guard.realised_paths`). A family can no longer pass the guard by declaring nothing.
- **`SgT`,** a stop-gradient that is the identity in value, in vjp and in jvp.
- **`gap_form ∈ {fold, substep}` per family,** under a host branch on `sch.any_gap`. Its table names each family's filed absence step, and it states that the anchor's map path is not affine because of (2S)'s clip.
- **The split `ActDraw`** (past and implied parts), with `acts.implied_eps_scope`.
- **The twin draw,** at the same ε.
- **The ghost from a counter-keyed generator in the iterator.**
- **Block keep flags.**
- **ER4's host items:** `SecondBase.forget` with gap arguments, `wr.z`, the overwrite log, `floor_reach`'s u slot local to [P-ER4], the joint (absence flow, `gap_replay`) draw, and `lr_groups`.
- **One V2 rule, V2.pk:** native 10-ms arrays, anchored at each span's own peak, and tested for sharpness and stability against ER6's placebo.
- **The κ rule for second views.**
- **`nest.v17_1` in three parts,** with v17 at `fold_gaps = off` as the reference.
- **The sets re-summed** (B.1, eleven sets).

I spot-checked B.1 against my sets.py and it reproduces: W1 194.50, W4 193.00, W5 196.80 and W9 219.90, and 4090 278 h for W5. **For the EQ and ER families v10.4 is codable**, subject to three repairs below (O-1, O-2, O-10) that touch act families and the jvp test.

### 1.2 Does v10.4 admit every ES family as filed? The reconciled interface list

Each designer filed an interface list against v10.4, written in parallel. I read the five lists item by item against ES1's v10.4-1 to -14:
- ES2's I-1 to I-15 (I-4 is the leaf typing);
- ES3's 12 items;
- ES4's table: `tc.bank`, the ghost bank, 𝓗 with the bank, the never-read set and routes;
- ES5's 15 items (`rp.ctx_read_free` among them);
- ES6's I-1 to I-11.

Key: "✓" means v10.4 has it as written; "≈" means it is present but in a different form, or partly; "✗" means it is absent or in conflict.

| Asked by | Item | v10.4 | What v10.5 must still add |
|---|---|---|---|
| ES6 I-2, I-3 | **the draw for the first real frame after a gap, formed after the sub-step; the keep tracker advanced on the sub-step's aux** | **✗** | ES1's `family_loop` runs `slot.gap_substep` and then reuses `drw`, which was formed after t − 1, before the absence. It does not advance `trk` on the sub-step either. So for every act family `nest.v17_1` (2) fails (see O-1) |
| ES6 I-1; ES4 (ghost bank); ES6 §4 (third key) | **ghost tensor `[B, L, K_g, d_z]`, law per regime** (clipped normal in training, truncated live) | **✗** | ES1 files one ghost per frame, truncated in both regimes. ES6 §3.1 shows a truncated ghost is not exchangeable with the clipped implied draw. ES4 needs one more ghost for the ghost bank, and ES6 needs a third key for `tc.draw_as_ghost` (O-2) |
| ES2 I-4 | the leaf typing `draw_to_his` / `draw_to_her_own` | ≈ | ES1's `SourceDecl` has (source, realised, own_cf), and its own_cf is "never-rendered". ES2's share subtracts â (her **rendered** act) as well as â^tw. ES2's record also mixes lived ĝ and the share in one tensor, with K, V and rate caches derived from it (O-3) |
| ES2 I-2 | `W.proj_R1`: R†∘R applied to a 65-d act on her seat's mask | ✗ | a frozen-R call on acts-on runs only |
| ES2 I-7 | per-group Adam ε (10⁻¹² for `allo.body`) and the λ_b re-run rule | ≈ | `lr_groups` carries multipliers only (O-7) |
| ES2 I-12 | **the two-pass acts variant** | ✗ | `family_loop` forms draws per frame and calls `W.acts.draw` itself. A family's `run_chunk` with acts needs a harness entry `W.acts.draw_batch(readers, eps)` and `allo.two_pass_equal` in the 0b group |
| ES2 I-1, I-3, I-5, I-6, I-8 to I-11, I-13 to I-15 | twin, re-entry under sg, ϑ_N's u slot, the affine fold, sg-transparent mode, probes, routes, drains, n.r. rule, nest, κ | ✓ (or ≈ in name: O8-4 is reserved, `Family.drain` scope `his_half_mask` is new) | O8-4 named; `drain(scope='his_half_mask')` added to the protocol |
| ES3 item 1 | **the gap split inside a block scan** (`run_chunk`) | ≈ | v10.4-2 places the sub-step in `family_loop` and in the map path. A block-scan `run_chunk` must split blocks at gap frames, and `slot.conform.gap_fold` must run on `run_chunk` too (O-4) |
| ES3 items 2, 3, 5–8, 10, 12 | block flags, run_chunk/carry_out, B.10 column, registries, acts ∅, n.r. rule, memory, nest | ✓ | registries gain ρ_M, the U_r normalisation, the 0.75 bar |
| ES3 item 4 | **one V2 rule; B.12 fields `peak_path`, `phase_lock`, `both_share`, `her_unlabelled_voiced_share`, `vad_live_removed`, `rule_source`** | ≈ | v10.4 fixed V2.pk. ES3 filed a different rule (V2″) and asked ES1 to choose. ES3 also found that V2.pk's stability statistic has no drift term (O-5) |
| ES3 item 11 | `sets.requires_cells`: J-vp-tc admissible only with V-T and the V-J block booked | ✗ | one set validator |
| ES4 | **family `tc` with `tc.bank ∈ {off, on}`**; aliases `er3`, `tcae`; [P-ER3] retired into [P-ES4] | ≈ | ES1 hosts `er3` as its own family (O10). v10.5 should take ES4's form: one family, `er3` as an alias |
| ES4 | **routes TC9–TC11 ↔ O7-13…O7-15; new O7-16…O7-18** | **✗ (collision)** | ES1 closed exactly this collision by sending TC9–TC11 to O10-1…O10-3. ES4 re-opens it. Renumber ES4's routes O10-4 (the bank on draw-minus-ghost), O10-5 (his own view) and O10-6 (the ghost bank) (O-8) |
| ES4 | 𝓗 extended to the bank (𝓜, θ, g, its read); the bank read by his targets only | ≈ | J-tc-a's declaration (v10.4-4) gains the bank leaves under `source`. `es4.read_bank_his_only` and `guard.tcae_one_way` join the O7 group |
| ES4 | views stacked on **3B** rows | ≈ | v10.4-8 says "2B rows"; generalise to n_v·B |
| ES4 | ω_max, 𝓜̄, `rate_view`, `null_view`, `ghost_k` in the engineering registry | ≈ | ω_max is listed; add the others |
| ES5 items 1, 2 | `SecondBase.forget(Z, dt, dt_real, dt_clock, gap, rt, cfg, u)`; `mread` returning (read, need-free read) | ≈ | ES1's signature is `forget(st, gap, Delta, dt_clock, budget)`. One signature must be fixed, plus the two-output `mread` (O-9) |
| ES5 item 3 | **iterator: every synthetic gap ≥ 100 frames before its chunk's end** | ✗ | This changes the shared iterator, so it touches `fair.same_inputs` and `nest.v17_1` (1) (O-9) |
| ES5 item 4 | `wr.b` (body at birth); per-item parameter-version stamp | ✗ | two writer fields |
| ES5 item 7 | the keep flag's inputs exposed to the test harness (`rp.chi_flag_inputs_blind`) | ✗ | a test hook |
| ES5 item 9 | `SecondBase.drain(st, scope, d)` with his-side masking | ≈ | protocol member |
| ES5 item 11 | **`rp.ctx_read_free`: v10's contexts c and the heads η, λ, q̂ read no output of any read** | **✗** | ES5's Proposition 2 (no write, selection or retention reads the need) rests on this host property. It must be a v10.5 host certificate, tested once for the map host (O-9) |
| ES5 items 5, 6, 8, 10, 12–15 | overwrite log, lr groups, `floor_reach`, joint draw, cache, registries (RP6 new), κ, hosted row, nest | ✓ (RP6 ≈) | RP6 ↔ O11-6 |
| ES6 I-4 to I-10 | stacked views, `act_reader('draw')` **with C̄₀'s draw and ghost rows in `source`**, taints, registries (`ghost_k` rule, `tc.c0_tie`), hosted row, memory, `nest.er6_tca` | ≈ | add C̄₀'s rows to J-tc-a's declaration; `tc.c0_tie` and the `ghost_k` rule to the registry; `nest.er6_tca` |
| ES6 I-11 | ER6's Σ_c printed **re-anchored at each span's peak** | ≈ | V2.pk prints `sigma_100ms` at ô ± 1; re-anchor it |
| all ES | [P-ESn] rows: counts, κ, memory, routes, `nest.es_on_er` | by design | filled once CCES1's recounts are booked |

**In short.** v10.4 admits every **ER** family and is codable for them. It admits **no ES family as filed without at least one more item**:
- ES3 needs the fewest: the block-scan gap split, the B.12 fields, the set validator and one V2 decision.
- ES2 needs the leaf-type mapping, `proj_R1`, per-group ε and the two-pass hook.
- ES4 needs the family form, the ghost tensor and a route renumbering.
- ES5 needs the protocol signature, the iterator margin, `rp.ctx_read_free` and two writer fields.
- ES6 needs the draw re-formation after the sub-step, the ghost law per regime and C̄₀ in its declaration.

None of these changes a display line.

### 1.3 Objections to ES1, each with a repair

**O-1 (serious for the conformance group of every act family; no line change): the gap sub-step leaves the draw and the keep tracker on the pre-gap state.**

*The defect.* In ES1 §2.4's `family_loop`, `drw` is formed at the end of step t − 1 from `W.acts.typed(slot, so, st)`. When frame t carries a gap, the loop runs `slot.gap_substep` and then `W.acts.complete(drw, …)` with that pre-gap `drw`. In the unfolded sequence (the reference of `nest.v17_1` (2)), the draw for the first real frame was formed after the absence row, from the post-absence code. The keep tracker likewise advanced on the absence row's aux, which ES1's loop never produces. So for EQ2 with acts, J-ct-a, J-tc-a, J-tc-a-e and J-allo-a:
- the past part (q̂, ẑ^act, ŝ) of the first post-gap draw differs from the reference;
- the keep flag served at t + 1 differs;
- `slot.conform.gap_fold` fails at its fp32 tolerance on gap streams.

*Repair.* Take ES6 §7.1's form as the per-frame default:
- run the family's own `step` on an absence row (presence 0, validity 0, `act_draw.valid = 0`, Δt = Δ, gap 1);
- merge it per stream with `tree_where`, and broadcast each stream's flag to its 7 pair rows;
- advance `trk` with `W.keep.advance_where(inp.gap, trk, aux_sub)`;
- re-form the draw's past part from the sub-step's state on gap streams. In training, ε keeps reading frame t's own reading.

Families that declared a cheaper `gap_substep` keep it only if `slot.conform.gap_fold` passes against this reference. Cost: unchanged (≈ +2 % launches; the draw head runs once more on ≈ 2 % of frames).

**O-2 (consistency): one ghost per frame, with one law.**
- ES6 §3.1 shows the training-time implied draw is clipped at ±ε_max (point masses at the bounds), while ES1's ghost is truncated. Even with the head calibrated in law the two are not exchangeable. ES6's private check puts the change-probability gap at up to 0.02–0.10 on a quadratic threshold.
- ES4 needs a second ghost for its ghost bank.
- ES6 needs up to K = 4 ghosts plus a fresh third key for `tc.draw_as_ghost`.

*Repair.* `inp.ghost` becomes [B, L, K_g, d_z], with K_g = max(`ghost_k`, 2) + 1 for the lesion key. The Philox key gains k. The law is per regime: clip(𝒩(0, I), ±ε_max) in training and 𝒩(0, I) truncated live. `inp.ghost[..., 0, :]` is reserved as the one exchangeable copy for J-tc-a-e. Tests: `acts.ghost_law_matches_draw`, and `acts.ghost_iid` per k. Memory: keys only, expanded on device, ≈ 0.4 MB per chunk at K_g = 5.

**O-3 (consistency with ES2 I-4): the source classes and leaf granularity.**

ES1's own_cf is "never-rendered acts of hers written into state". ES2's ϑ_N share (1 − ϑ)·sg(ĝ°(a) − ĝ°(a^tw)) contains her rendered act and her twin. It is stored inside the record's her half, from which K, V and the cached rates per record are derived.

As written, the coverage trace will find draw-dependent tangents in four places: the ring record, the K and V caches, and the rate cache. `guard.realised_paths` cannot freeze "the share" without also freezing the lived ĝ, because both sit in one tensor.

*Repair (harness and family code; no display change):*
1. Widen own_cf to "her draw written into her own memory, rendered or not, never paired with his outcome". This is ES2's `draw_to_her_own`, and `source` is ES2's `draw_to_his`.
2. Add a closure rule to `derive_group`: any leaf computed only from typed leaves takes the union of their types (K and V caches, rate caches, ES4's bank read).
3. ES2 stores the share as its own ring field and forms gᵢ = ĝᵢ − (1 − ϑ)·shareᵢ at the write. `realised_paths` then freezes the share field alone.

Test: `allo.theta_site_only` runs under v10.4-1's trace.

**O-4 (implementability): the block-scan families' gap step is outside the conformance test.** v10.4-2 runs the sub-step in `family_loop` and in the map path, while ES3's `run_chunk` is a 21-frame block scan. *Repair:* `slot.conform.gap_fold` runs on `run_chunk` as well as on `step` (ES3 §6.2 splits a block at a gap frame). `slot.conform.chunk_vs_step` covers a chunk with at least two folded gaps.

**O-5 (engineering choice, owed once, before R's pre-fit): V2.pk's stability has no drift term, and a second rule was filed.**
- V2.pk's stability test asks the anchors' median absolute deviation to be ≤ 20 ms within an interaction.
- ES3's V2″ fits a robust line (Theil–Sen) through each interaction's anchors, because two recorders' clocks can drift. ES3 also tests phase-locking across the band and corrects CCER1's half-width test: the width is set by the 2–8 Hz band, not by timing.
- A leak recorded through a pair of devices drifting by more than ≈ 20 ms over a few minutes would fail V2.pk's stability and be kept.

*Repair.* Keep V2.pk as the one removal rule, so the rule does not churn before phase 0a. Compute its stability statistic on the Theil–Sen residuals (ES3's P2) in place of the raw anchors, which is one line in `v2_pk`. Print ES3's κ_I, o_I and d_I in B.12 with the fields ES3 asks for. Pre-register this before R's pre-fit. It is an engineering choice made once for every set and family, never by loss, and it decides no switch. Cost: CPU only, unchanged (0.1–0.3).

**O-6 (consistency): the pricing footing in two ES files.**
- ES2 §11 sums its sets with EQ6 at 14.96 (pre-ER6) and its lean gross (14.2). On the one footing it is 13.7 net with EQ6 15.7: for example V4 + ES2 is 197.80, not 197.56.
- ES3 prints two footings (filed launch-bound 9.67 with EQ6, chunk-batched 6.24). Both are kept below; phase 0a decides.

*Repair:* B.1 books ES blocks net of phase 0b with EQ6 at 15.7 (§4).

**O-7 (implementability): `lr_groups` lacks per-group optimiser constants.** ES2 needs Adam ε = 10⁻¹² for `allo.body`; ES5 needs ×10 for its join's body and ×0.1 for the host context. *Repair:* `Family.lr_groups(cfg) -> dict[str, GroupSpec(lr_mult, eps, wd)]`, engineering, pre-registered. The test `opt.groups_applied` checks the optimiser's param_groups against the declaration.

**O-8 (consistency): route numbering.** ES4's TC9–TC11 ↔ O7-13…O7-15 re-opens the collision ES1 closed, and its O7-16…O7-18 sit in the O7 (EQ6 / J-tc-a) range although J-tc-a-e is hosted as [P-ES4]. *Repair:* TC9–TC11 ↔ O10-1…O10-3 (ES1's form). The bank on draw-minus-ghost becomes O10-4, his own view O10-5 and the ghost bank O10-6. O7-12 stays the ghost's route. `names.aliases` raises on any other reading.

**O-9 (fairness and host certificates): three ES5 items reach the whole harness.**
- **The iterator margin** (gaps ≥ 100 frames before a chunk's end) changes every family's training stream in a set that holds ES5. *Repair:* v18's iterator applies the margin to every family whenever a set holds [P-ES5]. `fair.same_inputs` hashes the iterator's gap placement, and `nest.v17_1` (1) is defined at margin off. Label: "the gap placement differs between sets with and without replay; a family's results are comparable only within one placement".
- **`rp.ctx_read_free`** must be a host property. v10's line (3) feeds the read through Π to the decoder, and the contexts c come from the host's context network. The test perturbs M and every read output and asserts c, η, λ and q̂ are bit-identical within the frame. It belongs to v10.5's map-host group.
- **One `SecondBase.forget` signature,** and `mread -> (read, read_need_free)`.

**O-10 (code): `SgT` and `jacfwd`.** `torch.func.jacfwd` and `jacrev` are built on `vmap`. A setup-context-style `autograd.Function` used under `vmap` needs `generate_vmap_rule = True` (or a `vmap` staticmethod), or the transform raises. *Repair:* set `generate_vmap_rule = True` on `SgT`. `num.sg_transparent_jvp` runs with `jvp`, `jacfwd` and `jacrev`.

**O-11 (memory rule): the CUDA context and solver workspaces.** v10.4-10 books EQ5 at `frame` at ≈ 2.5–2.7 GiB of headroom. ES6 §8 subtracts 0.2 GiB for cuSOLVER workspace and context and gets ≈ 2.3–2.5. A PyTorch CUDA context on a 24-GB consumer card commonly takes 0.3–0.6 GiB outside `torch.cuda.memory_reserved`, plus cuBLAS workspaces. *Repair:* `mem.reserved` reads `nvidia-smi`-level use (`torch.cuda.mem_get_info`), not the allocator's reserved figure, in phase 0a on both cards. For EQ5's first gate, ES6's fallback step 1 (Z recomputed from the saved Cholesky factor; values bit-equal; +0.5 % time) is taken by default, since it changes no value. Headroom then stays ≈ 2.1–2.6 GiB on the arithmetic.

**Sufficient, fair, consistent?**
- **Sufficient** for the ER families once O-1, O-2 and O-10 are in. Not yet sufficient for any ES family as filed (§1.2).
- **Fair:** one input stage, one κ footing and the L-heavy column hold. O-9's iterator margin is the one new fairness seam; O-6 is a pricing slip in the ES files, not in ES1.
- **Consistent:** O-1 (ES1's loop against its own `nest.v17_1` (2)), O-2 (ghost law), O-3 (source classes), O-8 (routes).

### 1.4 What v10.5 / v19 must still add (one list; no display changes)

1. **Per-frame gap reference = ES6's absence-row sub-step,** with the draw re-formed after it, the tracker advanced and pair rows broadcast. `gap_fold` also runs on `run_chunk` (O-1, O-4). [EQ2 acts, J-ct-a, J-tc-a, ES2 acts, ES3, ES4, ES6]
2. **Ghost tensor [B, L, K_g, d_z],** law per regime, with k in the key; slot 0 is the exchangeable copy (O-2). [ES4, ES6]
3. **Source classes:** own_cf widened, a closure rule for derived caches, and ES2's share stored as its own field (O-3). C̄₀'s draw and ghost rows go in J-tc-a's `source`, and the bank leaves in J-tc-a-e's. [ES2, ES4, ES6]
4. **Acts plumbing for J-allo-a:** `W.proj_R1`, `W.acts.draw_batch` for a two-pass `run_chunk`, and `allo.two_pass_equal`. [ES2]
5. **`lr_groups` with per-group ε and weight decay,** plus ES2's λ_b re-run rule in the engineering registry (O-7). [ES2, ES5]
6. **V2.pk with Theil–Sen stability;** ES3's statistics and B.12 fields printed; ER6's Σ_c re-anchored (O-5). [ES3, ES6]
7. **Family `tc` with `tc.bank`,** aliases `er3` and `tcae`; views stacked on n_v·B rows; ES4's registry entries; routes O10-4…O10-6 (O-8). [ES4]
8. **ES5's protocol:** one `forget` signature, two-output `mread`, `wr.b`, version stamps, `SecondBase.drain` with his-side masking, a keep-flag test hook, RP6; the iterator margin under `fair.same_inputs`; `rp.ctx_read_free` as a host certificate (O-9). [ES5]
9. **`sets.requires_cells`** (J-vp-tc with V-T and V-J); ES3's engineering entries (ρ_M, U_r normalisation, the 0.75 bar). [ES3]
10. **`tc.c0_tie`, the `ghost_k` rule** (time and a synthetic null, never L_pred), `nest.er6_tca`, and EQ5's fallback step 1 by default (O-11). [ES6]
11. **`SgT.generate_vmap_rule`** (O-10); `mem.reserved` on device-level free memory (O-11).
12. **[P-ESn] rows** at CCES1's recounts, with §3's κ̂ and §2's memory rows; `nest.es_on_er` per owner.

All of this is code and tests inside H10's allowance. No item needs data, and none adds a line.

---

## 2. Per design: stability on 100-ms windows, gaps, objections with repairs, memory

### 2.1 ES2: the satiable body, run-ready, with J-allo-a

**Strongest form.**
- ER1's serious objection is answered in the main line for +21 tokens. One step operator 𝒮 both fills the body and prices each remembered moment, by the drive drop its full step (intake and load) would bring under the body's own law.
- P0–P2 hold for every parameter value, the incentive is exactly zero at satiation, and P3′ (monotone, saturating) holds. The owner's random check found 0 violations in 20,000 parameter draws.
- All three of CCER2's stability items are taken: a zero-safe Ψ, a backward-only straight-through surrogate, and β initialised at 1 with a body group.
- The gap step is exact, because the body is affine.
- J-allo-a is written on the twin draw, and a two-pass variant (no-grad shares, then a chunk-batched pass with gradient) avoids the per-frame loop. Because every act-derived quantity is stop-gradient, the two-pass gradient equals the per-frame gradient. That is the correct observation, and it makes ϑ_N's site trainable at chunk-batched cost.

**Trains stably on 100-ms windows?** The body, the zero-safe drive and the full step: yes. Two points remain.

- **ES2-T1: the surrogate's reach is cubic-damped.** ES2 states that a satiated variable keeps gradient "about 3/β_s = 0.15 above the level". The surrogate replaces u by ũ = softplus(β_s(θ − ĥ))/β_s inside the L⁴ drive, so ∂Ψ/∂ĥ_v ∝ ũ_v³/Ψ · σ(β_s(θ_v − ĥ_v)). My private algebra (chk.py) at β_s = 20, d = ĥ_v − θ_v:

  | d | gradient, variable alone | gradient, with one other variable at deficit 0.2 |
  |---|---|---|
  | 0 | 3.5·10⁻² | 1.0·10⁻³ |
  | 0.05 | 8.4·10⁻³ | 5·10⁻⁵ |
  | 0.15 | 2.3·10⁻⁴ | 3·10⁻⁸ |

  Against these, an unsatiated reference at deficit 0.2 has a gradient of 0.4. The per-variable scalars (θ_v, ω_v, τ_{·,v}, MLP output row v) still move, because Adam normalises per element and ES2 sets ε = 10⁻¹². The hidden layers of MLP_k and MLP_ℓ, which all variables share, effectively see nothing beyond d ≈ 0.05. `allo.surrogate_reach` as filed tests only "nonzero".

  *Repair (backward only; forward bit-equal; P1 untouched).* Take the surrogate's backward from the **quadratic** drive, Ψ̃₂ = ‖ω ⊙ ũ‖₂², whose per-variable slope is 2ω_v²ũ_v, linear in ũ and independent of the other variables. Equivalently, lower the exponent in the backward only; this is an engineering line, pre-registered. Then:
  - `allo.surrogate_reach` asserts a **magnitude**: at d = 3/β_s, the surrogate gradient to θ_v is at least 10⁻² of the unsatiated reference's median;
  - A2's threshold reads "within the surrogate's measured reach".

- **ES2-T2: the λ_b re-run is not priced.** The pre-registered rule (re-run the gate at λ_b = 10 if the body's update ratio is below 0.1 of the read's) can add one main gate cell. *Repair:* book +0.98 (one 20 % main cell) as a sensitivity beside the lean, not in it.

**Memory (chunk-batched).** ES2 books ≈ 0.3 GiB transient for the full steps and drives in 100-frame segments, and ≈ 0.3 GiB for the read. On shapes:
- one fp32 tensor [64, 100, 2, 601, 8] is 0.23 GiB, and the step, the L⁴ drive and the surrogate save about 6–8 such tensors per segment: ≈ 1.4–1.8 GiB;
- one fp32 logit tensor [64, 600, 4, 601] is 0.34 GiB, and logits, bias and softmax for two reads save about 4: ≈ 1.4 GiB.

*Correction:* allocated ≈ 9.5–12.6 GiB, reserved ≤ 14.5, **headroom ≈ 8–9.5 GiB with a display. Still passes.** The owner's named fallback (50-frame segments) halves the drive part. The per-frame acts loop (≥ 18 GiB) and the two-pass variant (pass 2 as chunk-batched, ≈ 8 GiB) both pass.

**ES2-T3 (implementability):** the interface gaps in §1.2 (O-3, `proj_R1`, the two-pass hook, per-group ε). Until v10.5, J-allo-a raises at configuration, as ES2 itself says.

**Across gaps.** Exact by construction: the absence step (absent frame, γ = 1, duration κ_u(Δ)(1 − held)) and the real frame's step (γ = 0) compose into one coefficient pair. The real frame is never read with the gap flag. What an absence does to load is learned on synthetic gaps only (label carried). Rates slower than the 5-minute window are set by initialisation (ES2's label).

**Price (one footing).**
- Lean 13.7 net: **4090 22.9 h (0.95 d), 3090 29.5 h (1.23 d)**.
- Acts adder 4.5 on the per-frame loop: 5.8 / 7.5 h. The two-pass variant is phase 0a's measurement, not booked.
- κ̂: 1.67 / 2.15 chunk-batched; 1.29 / 1.67 for the per-frame acts loop.

### 2.2 ES3: the turn-taking projection, run-ready

**Strongest form.**
- The field's own 256-way objective on a gated linear recurrence, with a dyad memory written by one delayed step of the self-labelled cross-entropy. ES3 states this exactly (delayed SGD with staleness H + 1) and meta-trains it by L_VAP, as TTT layers do.
- **The step is provably stable for every parameter value:** U_r is spectrally normalised; CE is ½-smooth in M; the step is ≤ 1 ≤ 1/L; and the projection onto the Frobenius ball is non-expansive. The owner's random check found no increase.
- M is bounded by ρ_M = 8 for every life length, with M₀ inside the half ball so that a drain never needs the clip.
- ES3 also contributes three things beyond its slot:
  - a clock-free leak rule that **corrects CCER1's half-width test**: for a 2–8 Hz band the width is the band's (about 40 ms), and what timing jitter destroys is phase-locking;
  - the first measurement of the A/B offset as a by-product;
  - the gap split inside its block scan.
- Inputs and targets exist in the loader (CCER2 verified this from the code). ES3 is the cheapest new family in the round.

**Trains stably?** Yes, with two engineering points.

- **ES3-T1: the spectral normaliser underestimates early.** Eight power iterations with the vector carried between steps converge from below. In the first steps, or after a large update, ‖U_r‖₂ can exceed 1, and the "never raises CE" proposition needs ≤ 1. The safety margin is 4× (step ≤ 1 against 2/L ≥ 4), so nothing diverges. *Repair:* use the exact σ_max of the 50 × 256 matrix (`torch.linalg.matrix_norm(ord=2)`, negligible cost) once per optimiser step, or test `vap.write_stable` with the power-iteration value and print max ‖U_r‖₂ per checkpoint.
- **ES3-T2: the chunk-batched price assumes a fused sequential scan.** With the ball projection the M scan inside a block is sequential (21 steps). Written as 21 unfused tensor ops per block, it is 609 small launches per chunk again, and the 7.60 / 6.24 footing does not hold. *Repair (exact fast path):* within a block, compute the unclipped affine recursion by a parallel prefix, then check ‖M‖_F ≤ ρ_M at every step. If no step exceeds it, the clip was the identity throughout and the result is exact. Otherwise fall back to the sequential loop for that block only. `vap.clip_share` (already logged) predicts how often the fallback runs. Book the filed (launch-bound) footing until phase 0a's `perf.block_profile` times the fast path.

**ES3-T3:** V2″ is a second rule filed for one stage. Take O-5's merge (V2.pk with ES3's drift-robust stability; ES3's statistics printed).

**Across gaps.**
- On a folded gap, h decays by the input-free gate, M relaxes toward M̄₀ at its learned rate read from the decayed h, no outcome is paired across the absence, the code window and pending ring are cleared, and the real frame is then stepped in full.
- Both rates are learned on synthetic gaps only (label).
- In `run_chunk`, a block is split at a gap frame (O-4's test).

**Memory.** ≥ 12 GiB headroom (owner's); the block scan saves 21 × [64, 32, 50] fp32 ≈ 8.6 MB per block. Passes.

**Price (one footing).** Lean with EQ6 in the set:
- **filed footing 9.67** → 4090 11.2 h, 3090 16.2 h;
- **chunk-batched footing 6.24** → 9.5 / 13.6 h;
- stand-alone 11.03 / 7.60.

The home hours differ by ≈ 15 % between the two footings. κ̂ is 1.16 / 1.68 on the filed footing and 1.52 / 2.18 chunk-batched. The J-vp-tc V-J block is 2.12, and a main run 3.53 only under the complementarity rule.

### 2.3 ES4: the evidence bank operational, and J-tc-a-e

**Strongest form.**
- **The restart weight is capped** at ω_max = 19/36,000, a fixed engineering constant. The guarantee then has an operational meaning: at most one false crossing of log 20 per lived hour per bettor, for every parameter value.
- Presence is predictable, the null is his own view (Granger), and the decisive cell is split into two cells that each change one thing.
- **Proposition G:** live, under "her draw does not move him", the expected log-growth is ≤ 0 **whatever his null law**. The scope is labelled with six clauses.
- The read is bounded; three views run in one stacked call; the training-stream drift probe and the ghost bank are evaluations read by nothing.
- On this angle the recursion is benign:
  - ∂𝓜_t/∂𝓜_{t−1} ∈ (0, 1);
  - |g| < 8 nats per frame;
  - the bank is fp64;
  - **the gradient to the capped weight is bounded**: ∂𝓜/∂w_ω = ω_max σ′(w)/(ω + ã e^𝓜) ≤ 1 − σ(w) ≤ 1 (my algebra), so the cap cannot produce a gradient spike.

**Trains stably?** Yes, with two points.

- **ES4-T1: the bounded read can saturate on training streams.** In-sample (ER3's own label), the bank's log-wealth grows on Seamless. With 𝓜̄ = 10 nats, any bettor past ≈ ±20 nats sits on tanh's flat part. The decoder then passes no gradient to ã and w_ω, which only the decoder trains; L_grow still trains B̃ and W_s. *Repair (engineering, pre-registered, chosen by a measured share and never by loss):*
  - log `es4.read_sat`, the share of (frame, bettor) pairs with |𝓜| > 2𝓜̄, at the gate;
  - if it exceeds 0.5, run the gate once more at 𝓜̄ = 30 and print both;
  - label "the slow bettors' forgetting is set by initialisation where the read saturates".
- **ES4-T2: E trains from scratch, and its third view adds tensor work.** On one footing E's κ̂ is ≈ 1.18 / 1.66 (my arithmetic: J-tc-a's 1.15 / 1.61, with a third stacked view at a 0.05 share at T). The owner booked 1.15 / 1.61. The home hours move by ≈ 0.4 h.

**ES4-T3 (implementability):** the family form, the ghost tensor and the route renumbering (§1.2; O-2, O-8). E's ghost is `inp.ghost[..., 0, :]`, never the K-mean (ES6 §3.2 agrees).

**Across gaps.**
- The gap is one absence step: no bet, ν = 0, the bank fades toward log ω, and ω is added once.
- The run-length bound counts **steps of a life**, so an absence of any length costs one step (ES4's lived-hour label).
- Under O-1's reference sub-step, E's draw on the first real frame is formed after the sub-step.

**Memory.** E ≥ 9.2 GiB headroom (J-tc-a's 9.5 less the third view's 0.19 GiB under 50-frame checkpoints); I ≥ 10 GiB. Both pass.

**Price (one footing).**
- I adder 13.0 → 4090 14.3 h, 3090 20.0 h.
- E adder 14.85 → 17.5 / 24.7 h (owner's κ: 17.1 / 23.9).
- E's one-seed form is ≈ 10.0.

### 2.4 ES5: replay final, with need-conditioned replay (J-rp-hq)

**Strongest form.**
- The main setting is ER4 to the token, with every repair placed in the where-list or the harness:
  - non-expansiveness stated conditional on the selection;
  - the overwrite log with a bit-exact recompute test;
  - stale latents handled by a warm start and a slow host context, with `rp.key_drift` and per-item version stamps;
  - gap placement;
  - `floor_reach` as a placement fact.
- **The join is the most careful need-conditioned form in the record.** The need keys only the read's query, the tag source is the need-free read, and Proposition 2 (no write, selection, retention or body step reads the need's parameters) and Proposition 3 (the read at satiation equals the twin's bit for bit, **whatever the need was before**) are both exact.
- On this angle the join's need is a linear ramp, not ER1's L⁴ drive. Its surrogate σ(β_s u) therefore keeps a usable gradient (≈ 0.05 at d = 0.15; ES2-T1 does not arise here), and there is no square root (no NaN).

**Trains stably?** The write, yes. Three points.

- **ES5-T1: the join's body starts with no gradient unless W_d starts nonzero.** The body's only training signal is W_d·d̂ in the read query (the tag is stop-gradient). If W_d is initialised at 0, the body parameters see zero gradient until W_d has grown, and the ×10 body learning rate multiplies zero. *Repair:* pre-register W_d's initialisation, for example 𝒩(0, 1/8), and log `rp.body_grad_share` from step 0 (already listed).
- **ES5-T2: the slow host context changes the host inside a set.** ×0.1 on the host's context network is right for staleness. In a set that also trains the anchor's own run, though, ES5's host is a different training schedule of the same host. *Repair:* label "ES5's host context runs at ×0.1 from the anchor checkpoint; its anchor-relative results are against that host, not the anchor's own run". The age-0 corner and the uniform-replay baseline use the same host schedule.
- **ES5-T3:** the iterator margin and `rp.ctx_read_free` (O-9).

**Across gaps.** The order is stated and right for a non-affine family:
1. the map decays exactly in Δt;
2. one replay write within the `gap_replay` budget;
3. the body step (join);
4. the store is held;
5. then the real frame with its input and write.

The absence flow and `gap_replay` are drawn jointly, with the two non-separable cells printed and not drawn. The body's absence-load response is learned on synthetic gaps only (label).

**Memory.** ≈ 5.9 GiB headroom with the overwrite log (main), ≈ 5.8 (join). Passes, and is the thinnest of the new families after EQ5. On O-11's device-level reading, expect 0.3–0.6 GiB less.

**Price (one footing).**
- Main lean 33.1 (21.9–49.4) → 4090 43.0 h (1.79 d), 3090 55.3 h (2.30 d).
- Join 38.4 (26.2–55.6) → 49.9 / 64.5 h.
- κ̂ 1.30 / 1.67. The width is EO2's core range, which only phase 0a's profile can narrow. ES5 runs it before any set holds the slot, which is right.

### 2.5 ES6: J-tc-a frozen, with the guarded acts line run-ready

**Strongest form.** Three findings that make J-tc-a's placebo claims true at their stated level:
- **the ghost's law follows the draw's law per regime** (clipped in training, truncated live), found by ES6;
- **C̄₀'s ghost rows are tied to its draw rows,** so no estimate of her effect on him is inherited from recorded people at birth, after a drain, or at the pull-on target;
- **the exact statement is at count level, in the cells where the write weight and decay are fixed given the past** (keep off, singular-evening off, pull off).

On top of these:
- `ghost_k` cuts the contrast's variance by 37.5 % at K = 4, with the Jensen term at log level stated and a rule for K that reads only time and a synthetic null, never held-out L_pred, for the reason ES6 gives;
- **§7.1's gap sub-step is the correct reference for every act family** (O-1);
- the two views run as one call;
- EQ5's first-gate memory plan covers both cards with a pre-registered fallback order;
- J-ct-ag is the only new setting of the round that is shorter than its reference.

**Trains stably?** As J-tc-a, which ER6 and CCER2 already found stable: C in fp64, the rate and log S in fp64, MLP_c in bf16, chunk-aligned pair rows. Two points.

- **ES6-T1: the tie halves C̄₀'s learned ghost block,** so in training the ghost rows decay toward the draw rows' population point. Nothing in the loss pushes the ghost rows to the product of marginals any more. This is intended and stable: fewer parameters (1,520 against 2,160) and the same gradient paths. No repair; the label is ES6's.
- **ES6-T2: EQ5's headroom.** 2.3–2.7 GiB on the arithmetic passes, but O-11's CUDA context may take 0.3–0.6 GiB the allocator does not see. *Repair:* take fallback step 1 (Z recomputed; bit-equal; +0.5 % time) by default on the first gate, and read headroom at device level. On a 3090 the fp64 Cholesky adds +0.6–1.5 home h to the first gate (carried).

**ES6-T3 (implementability):** the ghost tensor and law, C̄₀ in the declaration, the `ghost_k` and tie registry entries, and `nest.er6_tca` (§1.2).

**Across gaps.** §7.1, absence row first:
- the pending buffer is written with its own flag;
- the decay runs over κ_u(Δ);
- the clocks reset;
- the ring and traces freeze;
- the draw is re-formed after the sub-step.

Exact against the unfolded sequence, bit for bit.

**Memory.** J-tc-a ≥ 9.5 GiB (the ghost maps are detached). EQ5 is above.

**Price (one footing).**
- J-tc-a adder 10.86 net → 4090 12.5 h, 3090 17.5 h; one-seed 6.46.
- EQ5 gates 10.4 → 13.0 / 17.2 h (+0.6–1.5 h on a 3090).

---

## 3. κ̂ per card for every ES block, on CCEQ2's one footing

| Block | Shares (owner's; mine where marked) | **4090 / 3090** | L-heavy | Data-centre net | Home h 4090 / 3090 |
|---|---|---|---|---|---|
| ES2 lean, chunk-batched | T .40, W .45, L .10, D .05 | **1.67 / 2.15** | 1.55 / 1.95 | 13.7 | 22.9 / 29.5 |
| ES2 acts adder, per-frame loop | T .25, W .20, L .50, D .05 | **1.29 / 1.67** | 1.10 / 1.30 | 4.5 | 5.8 / 7.5 |
| ES3 filed (launch-bound) | L .4, T .4, D .2 | **1.16 / 1.68** | 0.95 / 1.23 | 9.67 with EQ6 (11.03 alone) | 11.2 / 16.2 |
| ES3 chunk-batched (fused scan, ES3-T2) | T .6, W .2, D .2 | **1.52 / 2.18** | — | 6.24 with EQ6 (7.60 alone) | 9.5 / 13.6 |
| ES4 I (stacked views) | EQ6's, two views stacked | **1.10 / 1.54** | 0.97 / 1.17 | 13.0 | 14.3 / 20.0 |
| ES4 E | J-tc-a's + third view (T share .05, mine) | **1.18 / 1.66** (owner 1.15 / 1.61) | ≈ 1.02 / 1.25 | 14.85 | 17.5 / 24.7 |
| ES5 main | L .50, T .25, W .20, other .05 | **1.30 / 1.67** | 1.14 / 1.34 | 33.1 | 43.0 / 55.3 |
| ES5 join J-rp-hq | L .50, T .26, W .19, other .05 | **1.30 / 1.68** | ≈ 1.14 / 1.34 | 38.4 | 49.9 / 64.5 |
| ES6 J-tc-a frozen | EQ6's body + act head (share .23) | **1.15 / 1.61** | 1.00 / 1.22 | 10.86 | 12.5 / 17.5 |
| EQ5 gates (ES6) | fp64 at its time share | 1.25 / 1.65 | 1.11 / 1.36 | 10.4 | 13.0 / 17.2 (+0.6–1.5 on a 3090) |
| EQ6 lean (unchanged) | — | 1.10 / 1.54 | 0.97 / 1.17 | 15.7 | 17.3 / 24.2 |

Phase 0a's `perf.block_profile` replaces every κ̂. The O-1 sub-step (≈ +2 % on per-frame blocks) is inside each owner's run factor.

---

## 4. The critics' home sets, re-summed with the ES figures (none ranked)

Base = anchor 146.9 + EN2 lean 20.75 + EQ6 lean 15.7 + cache 0.75 = 184.10 (v15's footing: R, H\*_gate and the cache booked once). Each ER block is replaced by the ES block that deepens it:
- ER1 → ES2 (13.7; acts 4.5);
- ER2 → ES3 (9.67 on the filed footing; the chunk-batched footing beside it);
- ER3 → ES4 Setting I (13.0);
- ER4 → ES5 main (33.1);
- J-tc-a → ES6 (10.86).

The arithmetic is in sets.py.

**Label (CCEQ3's, kept):** "The cut order applies only inside a set the operator has chosen, on an overrun the operator has accepted. It never selects, ranks or proposes a set. The order of rows follows the critics' files, not any preference."

| Set (not a ranking) | Named by (ER round) | Blocks | Data-centre | Home days at κ 1.3 / 1.6 / 2.0 | 4090: h; days | 3090: h; days |
|---|---|---|---|---|---|---|
| W1′ | CCER1 R1 | base + ES4-I | **197.10** | 10.68 / 13.14 / 16.43 | 271; 11.3 | 359; 15.0 |
| W2′ | CCER1 R2 | W1′ + EQ2 memory + acts | **231.05** | 12.52 / 15.40 / 19.25 | 314; 13.1 | 416; 17.4 |
| W3 | CCER1 R3 | base + EQ2 memory + acts | **218.05** | 11.81 / 14.54 / 18.17 | 300; 12.5 | 396; 16.5 |
| W4′ | CCER2 L1 | base + ES3 (filed) | **193.77** | 10.50 / 12.92 / 16.15 | 268; 11.2 | 356; 14.8 |
| *W4′ chunk* | — | base + ES3 (chunk-batched) | 190.34 | 10.31 / 12.69 / 15.86 | 266; 11.1 | 353; 14.7 |
| W5′ | CCER2 L2 | base + ES2 | **197.80** | 10.71 / 13.19 / 16.48 | 280; 11.7 | 369; 15.4 |
| W6′ | CCER2 L3 | base + ES2 + ES3 (filed) | **207.47** | 11.24 / 13.83 / 17.29 | 291; 12.1 | 385; 16.1 |
| W7′ | CCER3 | base + g3 + ES2 | **201.70** | 10.93 / 13.45 / 16.81 | 285; 11.9 | 376; 15.7 |
| W8′ | CCER3 variant | W7′ + ES2 acts | **206.20** | 11.17 / 13.75 / 17.18 | 291; 12.1 | 384; 16.0 |
| W9′ | CCER3 variant | base + g3 + ES5 | **221.10** | 11.98 / 14.74 / 18.43 | 305; 12.7 | 402; 16.8 |
| W10′ | CCER3 variant | W7′ + ES5 | **234.80** | 12.72 / 15.65 / 19.57 | 328; 13.7 | 431; 18.0 |
| W11′ | CCER3 variant | W8′ + ES5 | **239.30** | 12.96 / 15.95 / 19.94 | 334; 13.9 | 439; 18.3 |
| *scale* | CCER1, CCER3 | base + ES6 (J-tc-a) | 194.96 | 10.56 / 13.00 / 16.25 | 269; 11.2 | 357; 14.9 |
| *scale* | (join) | base + ES4-E (J-tc-a-e) | 198.95 | 10.78 / 13.26 / 16.58 | 274; 11.4 | 364; 15.2 |
| *scale* | (join) | anchor + EN2 + ES5 join | 206.05 | 11.16 / 13.74 / 17.17 | 288; 12.0 | 378; 15.8 |

**Reading the table (facts, no ranking).**
- On the ES figures the eleven sets take **12.92–15.95 days at κ 1.6, 11.2–13.9 days on a 4090 and 14.8–18.3 on a 3090**. Against ES1's B.1 on the ER figures that is +0.0–0.2 days, because the ES blocks carry their repairs: ES2 +1.0 over ER1, ES3 +0.8, ES4-I +2.6 over ER3, ES5 +1.2 over ER4, ES6 +0.6 over J-tc-a.
- **Each ES block adds 0.4–1.0 day on a 4090 except ES5 (1.8 days, 2.1 for the join).** The anchor still dominates every sum.
- Not booked in any row:
  - ES2's λ_b re-run (+0.98);
  - ES4's 𝓜̄ re-run (≈ +0.97 if its rule fires);
  - ES6's `ghost_k = 4` gate cell (+0.88, only if its rule needs a gate-scale run);
  - the native-array V2 pass (CPU, 0.1–0.3).

---

## 5. Most promising and boldest (on this angle)

- **Most promising: ES3.**
  - It is the most nearly codable family on v10.4: four small items, against five to eight for the others.
  - Its write is stable for every parameter value by a stated proposition, its memory is bounded for every life length, and its inputs and targets exist in the loader.
  - It is the cheapest new block (6.2–9.7 with EQ6), with ≥ 12 GiB headroom.
  - It contributes a clock-free leak rule that improves the shared input stage for every family.
  - It stays a third shorter than EQ6 main.
- **Boldest: ES5's J-rp-hq.**
  - It trains replay, state tagging and a satiable need in one state, with the need provably kept out of every write, selection and retention, and satiation exact with history. That is the only form in the record where S6's tag lesion and Principle 6 are trained together.
  - It also carries the most implementation risk: a 12-MB store per stream, latents encoded under earlier parameters, an overwrite log for exact recompute, hard top-R selection every frame, a host certificate it depends on (`rp.ctx_read_free`), an iterator change, 5.8 GiB of headroom, and the widest price in the round (26–56).
- **Beside them (facts, not picks):**
  - ES2 gives Principle 6 and ϑ_N's site for 13.7 (+4.5 with acts), once ES2-T1's backward is quadratic.
  - ES6 makes J-tc-a's placebo exact where it can be, at +0.6.
  - ES4 is the longest setting in the record and its guarantee is live-only; its operational form (ω capped) is sound on this angle.

---

## 6. Joins and special cases (each at most three equations)

| Join | Lines | Count | On this angle | Price adder (data-centre) |
|---|---|---|---|---|
| **J-tc-a-e frozen** (ES4's Setting E on ES6's frozen J-tc-a: ghost law per regime, C̄₀ tie, ghost slot 0 for the bank; ES4's `rate_view = his`) | 3 | ≈ 1,122 / 1,142 / 1,225 (ES4's E; no K-mean is displayed, because the bank reads ghost 0) | the tie and the law per regime are parameter and iterator facts. They strengthen Proposition G's live scope and its training-time reading (`acts.implied_pit`). One stacked call on 3B rows | ≈ ES4-E (14.85); ≈ 13.9 beside J-tc-a |
| **J-rp-hq with ES2's step operator** (ES5's (1·rp-b) body written as ES2's 𝒮 for her seat; ES5's need d̂ = [θ − ĥ]₊ is ES2's u) | 3 | ≈ ES5's 698 / 777 (the same function; 𝒮 notation may save tokens; CCES1's to count) | no change in training. It makes ES5's body and ES2's body one parametrisation, so a set holding both trains the body line once per family, not two forms | 0 |
| **J-vp-tc** (ES3 §8) | 3 (tuple) | 869 / 889 / 972 | admissible only with V-T and the V-J block (`sets.requires_cells`); two carried states read together; the gap sub-steps run as one | V-J 2.12; a main run 3.53 only under the complementarity rule |
| J-allo-a (ES2 §6) | 3 | 468 / 547 hosted | needs §1.4 items 3–5 | +4.5 |
| **Refused** | | | ES2's incentive on ES3's projection (ES3 has no attention read to bias: four lines); a need-biased χ in ES5 (ES5 §1.2, refused on the brief's own criterion, and I find no trainable form that passes it); ES4's bank on ES3's projection (an e-process on bin patterns would need his own-view projection as its null, a fourth state rule; not written); ES5's store under EQ2's span step (two write rules) | — |

**Special cases (exact by flags):**
- ES2 at `incentive = intake`, with β init 0.1, the surrogate off and the leak on, is ER1 (`nest.allo_er1`, except on gap frames).
- ES3 at ρ_M = ∞, with U_r unnormalised and the mean rule, is ER2.
- ES4 Setting I at `null_view = her_comp` with ω uncapped and an unbounded read is ER3.
- ES5 main is ER4.
- ES6 at K = 1 with the tie off is ER6's J-tc-a (`nest.er6_tca`).
- ES5's join at W_d ≡ 0 is J-rp-h, and its body is then untrained (ES5's own label).

---

## 7. For the home desktop (proposed, not decided; the final training set is the operator's)

From all rounds since EA, on this angle, I propose three designs go forward on the shared base (the v10.x map family with EH2, plus EN2 lean):
- **EQ6** (J-tc, with ES6's gap sub-step and stacked views);
- **ES3** (J-vp, with ES3-T1 and T2);
- **ES2** (the satiable body, lean, with ES2-T1's quadratic backward).

The criteria are: codable on v10.5 with the fewest new items; stable on 100-ms windows once the repairs above are in; and fitting the card at every stage. These are the same three lines CCER2 proposed, now in their run-ready ES forms. M3 adds ES2's acts (J-allo-a) for anyone who wants ϑ_N with an argument in the first wave; it needs §1.4 items 3–5 first.

**None of the sets below is ranked. Which set is trained is the operator's.**

| Set (not a ranking) | Designs | Data-centre central | Home days at κ 1.3 / 1.6 / 2.0 | 4090 (one footing) | 3090 (one footing) |
|---|---|---|---|---|---|
| **M1** | base + EQ6 + cache + ES3 | 193.77 (190.34 chunk-batched) | 10.50 / 12.92 / 16.15 | 268 h; 11.2 d | 356 h; 14.8 d |
| **M2** | M1 + ES2 | 207.47 | 11.24 / 13.83 / 17.29 | 291 h; 12.1 d | 385 h; 16.1 d |
| **M3** | M2 + ES2 acts (J-allo-a) | 211.97 | 11.48 / 14.13 / 17.66 | 297 h; 12.4 d | 393 h; 16.4 d |

**Adders for anyone composing another set** (data-centre net; 4090 / 3090 h):

| Block | Data-centre | 4090 / 3090 h |
|---|---|---|
| ES4 Setting I | 13.0 | 14.3 / 20.0 |
| ES4 Setting E | 14.85 | 17.5 / 24.7 |
| ES6 J-tc-a | 10.86 | 12.5 / 17.5 |
| ES5 main | 33.1 | 43.0 / 55.3 |
| ES5 join | 38.4 | 49.9 / 64.5 |
| EQ2 memory + acts | 33.95 | 43.0 / 56.9 |
| EQ5 gates | 10.4 | 13.0 / 17.2 |
| g3 | 3.9 | — |

**Prerequisites before any of these runs:** §1.4's v10.5 list (code and tests inside H10's allowance) and the native-array CPU pass for V2.pk (0.1–0.3).

**What M1–M2 do not train:** her acts (M3, EQ2, J-ct-a, J-tc-a or J-tc-a-e would), ϑ_N with an argument (M3), replay (ES5), and EQ3 or EQ5 beyond its gates.

---

## 8. Slots for round ET (a deepening round)

### Six designers (if ET starts before 2026-12-23 03:00 KST)

| Slot | Deepens | Task |
|---|---|---|
| **ET1** | ES1 | **v10.5 and harness v19:** §1.4's twelve items as code and tests: ES6's absence-row sub-step as the per-frame reference with the draw re-formed; the ghost tensor and law per regime; the widened source classes with the closure rule; `draw_batch`; per-group optimiser constants; V2.pk with Theil–Sen stability; `tc.bank`; routes O10-4…6; ES5's protocol, iterator margin and `rp.ctx_read_free`; `SgT`'s vmap rule; device-level memory. Then the [P-ESn] rows filled at CCES1's recounts, `nest.es_on_er`, and the sets re-summed, none ranked |
| **ET2** | ES2 | **J-allo-a hosted:** the quadratic backward surrogate and the magnitude reach test; the share as its own ring field; the corrected chunk-batched memory row; the two-pass variant through `draw_batch`; ES5's body written as 𝒮 (one body parametrisation for both families) |
| **ET3** | ES3 | **J-vp on v10.5:** the exact fast path for the clipped block scan and its timing plan; exact σ_max for U_r; the V-J block's three cells specified to the shape; the alive bars; the per-vendor reporting |
| **ET4** | ES4 + ES6 | **J-tc-a-e frozen:** ES4's E on ES6's tie and per-regime ghost; ghost slot 0; the read-saturation rule; one route set; Setting I with the training-stream probe; prices on one footing |
| **ET5** | ES5 | **J-rp-hq run-ready:** `rp.ctx_read_free` proved on the map host; the iterator margin under `fair.same_inputs`; W_d's initialisation; the host-context label; a phase-0a profile plan that narrows 26–56 before any set holds it |
| **ET6** | EQ2, EQ4, EQ5 acts lines on v10.5 | **the act lines under one contract:** EQ5 with T3 and ES6's memory plan as the default; J-ct-ag (ES6) as EQ4's act form; EQ2's acts under the new draw re-formation; each line's 0b group listed |

### Two designers, one critic (if ET starts after 2026-12-23 03:00 KST)

| Slot | Kind | Task |
|---|---|---|
| **ET-a** | deepen ES1 | v10.5 / v19, phase-0b blockers first: the per-frame gap reference with the draw re-formed (O-1), the ghost tensor and law (O-2), `SgT`'s vmap rule (O-10), V2.pk's stability fix (O-5). Then the source classes, the ES protocol items and the route renumbering. Then the [P-ES3] and [P-ES2] rows filled |
| **ET-b** | deepen ES3, or the operator's choice among ES2–ES6 (else ES3) | the chosen line made runnable on v10.5 with this file's repairs (for ES3: the fast-path scan and exact σ_max), priced per card on §3's footing |

The single critic covers mathematics, trainability and the standing checklist together.

---

No experiments, training or simulations were run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
