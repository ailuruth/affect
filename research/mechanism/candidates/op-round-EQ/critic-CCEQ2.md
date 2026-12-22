# Critic CCEQ2, round EQ: trainability and implementability on the home card

Critic CCEQ2, round EQ, 2026-12-22. My angle (the brief's CCEQ2 row): whether EQ1 (code base v10.2, harness v16) can be coded directly with every hosted setting and fits a 24-GB card with headroom; whether each EQ operation trains stably on Seamless's 100-ms windows, what it learns across gaps, and what it costs in both hardware classes; whether EQ1's harness is sufficient, fair and consistent with the files as written.

**Read for this file:** 00-brief.md (its Critique section); problem-core-operation.md (the operator decision of 2026-12-21); brief.md at the repository root (there is no research/mechanism/brief.md); the top of report.md (summary, the open list with its context notes, Report 141); critic-CCEP1.md, critic-CCEP2.md and critic-CCEP3.md; EQ1–EQ6 in full; EP1–EP6 where an EQ file points to them. For shapes and QC field names only: training/data/README.md, training/data/qc.py (code only), research/data-prep/README.md §2. **No data was opened.**

**Terms** (as CCEP2): *data-centre* = A100-80G-class GPU-h. *Home* = one 24-GB card. Home h = data-centre GPU-h × κ, at 1.3 / 1.6 / 2.0 (central 1.6), and days = home h ÷ 24. **3090 and 4090** columns use per-block κ̂ on the one footing of §3. Memory rule: reserved headroom ≥ 1.8 GiB with a display, ≥ 2.0 GiB headless, and reserved = allocated × 1.15. Hardware figures are vendor spec-sheet numbers from memory and are marked as such; none is a measurement. My private arithmetic is in /tmp/claude-0/CCEQ2/ (kappa.py, sets.py, flat.py, leak*.py). **None of it is evidence.**

---

## 0. Equation count first, and longer or shorter than the EP parent

I reproduced each designer's figures from its own count table. Recounting tokens is CCEQ1's angle; I did not rerun the script.

| Design | Lines | Main count (R symbolic / R written) | EP parent (same footing) | Change |
|---|---|---|---|---|
| **EQ1** code base v10.2 + harness v16 | 3 per setting; 2 in the chain primary | 2,954 tokens over 28 blocks, byte-identical | EP1 2,954 | **same (0 %)** |
| **EQ2** J-ta″, `w2_step = line` (the first home run) | 3 | 644 / 723 | EP2 644 / 723 | **same (0 %)** |
| EQ2, `w2_step = span` | 3 | 726 / 805 | EP2 713 / 792 | **longer +13 (+1.8 % / +1.6 %)**: the damping scale max(1, ‖ς‖∞) is displayed |
| EQ2 memory alone | 3 | 385 (`line`); 467 (`span`) | 385 / 454 | same / +13 |
| **EQ3** Koopman | 3 | 285 / 364 | EP3 285 / 364 | **same (0 %)** (g* → g₀ swaps 2 tokens for 2); +35 if ν's `learned` form were written out (where-list on the accepted footing) |
| EQ3 J-k1 | 3 | 375 / 454 | 375 / 454 | same |
| **EQ4** contingency, main | 3 | 285 / 364 | EP4 285 / 364 | **same (0 %)**; +44 if a critic rules the debleed term must be displayed (329 / 408) |
| EQ4 J-ct-inn | 3 | 372 / 451 | 372 / 451 | same |
| EQ4 J-ct-a (first filed) | 3 | 638 / 717 | EP2's private sketch 555 / 634 | +83 against the sketch (a new setting, not a parent) |
| **EQ5** influence, main | 3 | 539 / 618 | EP5 488 / 567 | **longer +51 (+10.5 % / +9.0 %)**: the her-span-free solve Γ♭, P♭, S♭ is displayed |
| EQ5 J-iv-a | 3 | 713 / 792 | 661 / 740 | longer +52 |
| EQ5 J-ci′ | 3 | 399 / 478 | J-ci 356 / 435 | +43 |
| **EQ6** J-tc, main | 3 | weak 560; strong 580 / 663 | EP6 recounted 560; 580 / 663 | **same (0 %)** |
| EQ6 J-tc-inn | 3 | 610; 630 / 713 | CCEP1's form 638; 658 / 741 | new setting; 609 / 712 on one footing with CCEP1's, so +1 |
| EQ6 arm `nonarrival_ref = compensator` | 3 | 585; 605 / 688 | — | +25 on main |

**Verdict on the count.** Every setting stays at three lines. Four mains are unchanged to the token (EQ1, EQ2 `line`, EQ3, EQ4, EQ6). Two grew by a displayed, state-dependent term: EQ2's `span` (+13) and EQ5 (+51). **None got shorter.** No repair below adds a line.

---

## 1. EQ1: code base v10.2 and harness v16

### 1.1 Strongest form

EQ1 turns CCEP2's E1–E6 into code with no display change:
- one return type, `StepOut`, with `read`, `run_chunk`, `prepass`, `reenter`, `after_backward`, `kappa_shares` and `tf32_off` in the protocol;
- one adapter and one conformance group per family;
- the keep flag run on the family path (`family_loop`);
- declared cache negatives with indexed prefetch, and declared pair rows;
- acts re-entry on the family path, refused when a family exports no code;
- κ̂ by time share per block, with the 3090 and 4090 apart;
- per-block TF32 flags; CCEP1's four items; CCEP3's five table repairs.

The `train_chunk`/`family_loop` pair in §2.4 is short, branches only on run-level flags, and isolates pair rows from L_pred. I re-summed B.1's ten sets against v15's footing and they match (for example U4: 146.9 × 1.42 + 20.75 × 1.42 + 12.1 × 1.29 + 0.75 × 1.80 ≈ 255 h on a 4090, printed 254). **As a harness for the EP files it is codable.**

### 1.2 Does v10.2 expose every item EQ2–EQ6 ask for? (the audit)

EQ1 was written in parallel with EQ2–EQ6, so each EQ file lists what it needs. "✓" means v10.2 has it as written. "≈" means it is present under another name or in words only. "✗" means it is absent.

| Asked by | Item | v10.2 | Note |
|---|---|---|---|
| EQ2 §12 | `SecondBase` methods (`forget`, `write`, `mread`, `rates`, `stats`, `aux_out`, `init_state`) | ≈ | v10.1's, not restated; `aux_out` is used in `train_chunk` |
| EQ2 | `keep_lag` 'late' alias | ✓ | '1, late' → `buffer` |
| EQ2 | **`SecondBase.mread_rest(q)`** (the twin's read at W₀), callable only from `head_step` and the rolled-out twin; `guard.ta_twin_caller`; `ta.causal_order` | **✗** | EQ1 says H6 needs no adapter. EQ2 needs this hook for the twin |
| EQ2 | **ς per writer in the writer record (`wr.sing`)**, read by the span scale | **✗** (implicit) | v10.1's `sing.apply(wr, …)` writes it, but no named field exists for a slot to read |
| EQ2 | **per-arm learning-rate gate cells** (`gate.lr_per_arm`) | **≈** | B.6 says "each arm at its own best lr when [P-EQ2] books it", but no harness mechanism or test exists |
| EQ2 | `ruleA.cellwise[w2_step]`, `ruleA.k4_flip` | ≈ | the rule is in B.6 in words; there are no test names |
| EQ2 | TF32-off block names `ttt.step`, `ttt.K`, `ttt.solve` | ≈ | EQ1 names {K′, span_solve}; `ttt.step` is missing |
| EQ2 | κ size class "batched small SPD solve, n ≤ 16", apart from EP5's 97 × 97 | ✗ | EQ1 has one L type for every solve |
| EQ2 | cond threshold 10⁴ in the "engineering, never Rule A" list; `ttt.span_cond` | ✗ | μ_min is listed; the threshold is not |
| EQ3 §8 | `step`, `read`, `run_chunk`, `prepass`, `reader_only` | ✓ | |
| EQ3 | **`cd_her` = code° exported, with acts refused at configuration** (`slot.conform.acts_refused`) | **✗ (conflict)** | EQ1 sets EP3's `cd_her = None` and refuses acts because it is None. EQ3 exports code° to readers and refuses acts separately |
| EQ3 | aux key `f01` | ≈ | EQ1 uses `mu01_her`; an alias is needed |
| EQ3 | `kappa_types()` with tags `bf16_mlp`, `cscan`, `fp32_elem`, `graph_loop` | ≈ | EQ1 has `kappa_shares()` with T/W/L/D/F; an alias map is needed |
| EQ3 | **absence rows inside the time axis** (`inp.absence`, `inp.Delta`, `inp.back`; "B streams, L rows (frames and absence rows)") | **✗** | v10.2's batch has frames only. J-k1's `prepass` returns rows that would then not align with `map_step`'s frames |
| EQ3 | two-level scan and F1 as variants chosen by phase-0a timing | ✗ | there is no registry entry for timing-chosen engineering variants |
| EQ3 | ŝ and \|ε\| carried in the state (`carry_out = None`) | ≈ | EQ1 puts ŝ in `carry`. Either works; one must be named |
| EQ4 §12 | I-1 to I-3, I-6, I-7, I-15 | ✓ | |
| EQ4 | I-4 `inp.flag_ring` | ≈ | EQ1's `inp.keep_n` |
| EQ4 | I-5 `negatives_source`, `neg_index`, **`chunk.neg [B, 8, 300, 2, 32]`, `chunk.neg_src`** | ≈ | EQ1 has `negatives`, `neg_plan`, `negs`. The window count is not declared per family (EQ1 assumed 3–7) |
| EQ4 | **I-8: debleed as an offline materialisation before R's pre-fit and the cache** (`p3.debleed_offline`); V1 (β̂, ô per vendor); **V2 (whole-column removal per vendor)**; **V3 (a voice-masked second cache)**; admission filters Q′; fallback `debleed = ctg_only` | **✗ (conflict)** | EQ1's `inputs.debleed` "acts on inputs before any line, like `inputs.clean`", which is a step-time hook. EQ4 shows a step-time debleed fails the Principle-3 door. V2, V3 and Q′ are absent |
| EQ4 | I-8 QC field `ab_clock_lag_s` / `_valid` | ✗ | qc.py writes none (§4) |
| EQ4 | I-9 `kappa_types` | ≈ | alias |
| EQ4 | I-10 structural guard (traced graph) | ≈ | EQ1's Jacobian form; see §1.3 O-1 |
| EQ4 | I-11 routes O5-7 to O5-9 (J-ct-a) | ✗ | |
| EQ4 | I-12 J-ct-a 638 / 717 as an O5 setting (`ctg.source = draw`) | ✗ | EQ1 has J-ct-a as H6′ with EP2's ≈ 555 / ≈ 634 |
| EQ5 §8 | native `step(inp, sch, st, W, cfg)` | ✓ | **EQ1's EP5 adapter (§2.4) is now obsolete** |
| EQ5 | `sch.chunk_start` | ≈ | EQ1 replaced it with `sch.solve_tick`; both should be in `sch` |
| EQ5 | **`inp.eps` filled by the harness** (EN3's implied draw in training, the live draw) | ≈ | EQ1's adapter reads `st.act.eps`; one source should be named |
| EQ5 | **act-head guard type `HerSpanFree`; `W.acts.attach` typed** | **✗** | EQ1's `attach` only refuses None |
| EQ5 | **`ckpt.lineage`** (family, `iv.key`, `iv.code_solve`, `chi`, `acts`), inherited as a union, checked by `attach` and by every run loader | **≈** | EQ1 has "O6-18 by checkpoint lineage" (`guard.o6_full_key_no_acts`) but no lineage record and no union rule; B4″ is not tainted |
| EQ5 | family `drain(st, scope, d)` hook | ✗ | EQ1 has the rule (`rows.drain_normalised`), not the hook |
| EQ5 | `perf.chol97`, **`perf.flat48d`** (fp64 batched potrf at n = 48) | ≈ / ✗ | |
| EQ5 | routes O6-19 to O6-22, CI-1 to CI-3; gate B4″ | ✗ | |
| EQ6 §12 | E1 (`cd_her = None` allowed), `buffer`, `read` | ✓ | |
| EQ6 | **`sch` carrying held ρ_{ι,k} and T_e per row, gap bits and pair-window flags**; **running normalisers saved in `ckpt` and frozen at freeze 2** | **≈** | EQ1 has `after_backward` and `chunk_constants`. Serving per-row constants through `sch`, and saving and freezing them, is not stated |
| EQ6 | **`pair_rows = 7`**, `inp.pair`, `chunk.pair_end`, `chunk.pair_meta`; prefetch with 7 warm-up frames before w₀ | ≈ | EQ1 has `pair_rows = 4` (EP6's) and no warm-up frames |
| EQ6 | `qc.dead_time` with the clock-lag input **null on the present qc.py** | ✗ | EQ1 lists the field as a live input (v10.2-7, B.3) |
| EQ6 | routes TC1–TC8 | ≈ | EQ1 has O7-1 to O7-6; TC7 and TC8 are new |
| EQ6 | lineage guard: no act head on any tc checkpoint | ≈ | as EQ5 |
| EQ6 | the README file-table fix | ✗ | |

**In short:** the E1–E6 core is present. About a third of the items the EQ files list are present only under another name or in words, and about a third are absent. Three of the absent ones conflict with v10.2 as written: EQ3's code export, EQ4's debleed placement and EQ5's guard (see O-1).

### 1.3 Objections to EQ1, each with a repair

**O-1 (serious for implementability): v10.2's structural guard fails EQ5's repair by design, and a Jacobian test is blind behind a stop-gradient.**
- v10.2-7 requires a zero Jacobian of every act-reader input with respect to every her-source-indexed moment entry (S^{y∘}, S^{kk}_{•∘}, S^{kk}_{∘∘}).
- EQ5's her-span-free solve *partials her keys out*, so ν° reads Q♭ = S♭_{••} + ρnI − S♭_{•∘}X and Γ♭'s his columns read (S♭^{y•} − S♭^{y∘}X)(Q♭)⁻¹. Both depend on S_{•∘} and S^{y∘} by construction. The Jacobian is nonzero even though EQ5's invariance (T1, T2) holds.
- X is also under stop-gradient, so `jacrev` would report a zero derivative through X whether or not the dependence exists.
- Under B.3 as written ("J-iv-a not before an O6 checkpoint passes the structural guard"), J-iv-a could never run, and the guard would certify nothing about any slot that uses `sg`.
- *Repair:* the structural guard in v10.3 is a **value-perturbation invariance test**: EQ5's `guard.o6_her_span_free` (T1 outcome shift, T2 key shift, on stored moments, every (pull, floor) cell, with the power check that the joint solve moves by more than 10⁻²), generalised as `guard.act_reader_formed_with` for any slot with her-source moments.
- Add EQ5's typed door (`HerSpanFree`; `W.acts.attach` accepts only that type) for every family that exports an act-reader code, and EQ4's traced-graph check where the family has no moments.
- Retire the Jacobian form.

**O-2 (serious for Principle 3 and fairness): debleed is placed at step time.** EQ1's hook acts "like `inputs.clean`", inside the step. EQ4 §2.5 shows that a debleed computed at step time makes her state depend on his raw voice. That fails the pinned door `p3.ctg_state` and, through it, every family's door.
- *Repair:* v10.3 makes `inputs.debleed` an **offline phase-0a materialisation**. V1 (energy subtraction per vendor), V2 (whole-column removal per vendor, with validity 0) and the Q′ admission filters are applied to the stored cleaned features before R's pre-fit and the readings cache. `p3.debleed_offline` is in every family's 0b group.
- **Decide its value once, before R's pre-fit, independent of which set is trained**, so that adding or removing a contingency family from a set never forces the anchor's R and cache to be rebuilt. Otherwise the adder is R 1.5 + cache 0.75 data-centre GPU-h plus a re-run of every reading-based block.
- One **voice-masked readings cache** serves both EQ4's V3 and EQ6's pair-row voice rule. It is built only if either fires: +0.75 data-centre GPU-h and ≈ 36 GB of disk. With the main cache and the re-materialised features, disk is ≈ 75–110 GB. That is fine on a home NVMe drive, but it should be stated.

**O-3: there is no gap representation for chunk scans.** EQ3 inserts absence rows into the time axis. v10.2's iterator gives frames only. With inserted rows, J-k1's `prepass` returns more rows than `map_step` has frames, and L stops being static across streams.
- *Repair (no line change):* **fold each absence step into the coefficients of the first frame after the gap.** Two applications of line (2) compose into one affine step: A_t = (1 − a_tν_t)·e^{δλ}·e^{κ_u(Δ)λ_gap} on that row, with ϖ = 0 on the gap part under "only fades", and b_t unchanged, because a = 0 on the absence step.
- L stays 600, the scan and the prepass align with frames, and `gap_grad` acts on the gap factor alone.
- The harness supplies `inp.gap`, `inp.Delta` and `inp.back` on that frame. EQ5 and EQ6 already read gaps this way.

**O-4: κ̂ priors overstate the tensor-core share of per-frame loops.** In a Python per-frame loop at B = 64, an MLP like MLP_c (1,672 → 256) is ≈ 55 MFLOP per call. That is ≈ 0.5 μs of tensor time on an A100 against ≈ 5–10 μs of launch. So such kernels are launch-bound, not tensor-core-bound. Only chunk-batched work (EQ3's lift and read over B × L = 38,400 rows, the readings cache, chunk-level decoders) is tensor-bound.
- The T shares in EQ1 (0.25–0.35 for per-frame families) therefore inflate κ̂, mostly on the 3090.
- Under an L-heavy sensitivity (κ.py), the anchor is 1.11 / 1.30 rather than 1.42 / 1.87, and EQ6 is 0.97 / 1.17 rather than 1.10 / 1.54. B.1's "every set ≈ 1.3× as long on a 3090" becomes ≈ 1.17×.
- *Repair:* keep the priors, but print an L-heavy column beside them. Have `perf.block_profile` tag kernels by measured bound (achieved FLOP/s and bytes/s against peak), not by op type. Measure the small-solve size classes separately (`perf.chol16`, `perf.flat48d`, `perf.chol97`). **The phase-0a profile, not any prior, decides the per-card plan.**

**O-5: B.1 and B.2 carry the EP blocks, not the EQ blocks.** Corrected below (§8). The largest moves are EQ5 (31.4 → 50.9 net on its own footing) and EQ6 (12.1 → 14.96 net).

**O-6: stale adapter rows.**
- EP5's adapter is obsolete, because EQ5 is native.
- EP6's `pair_rows` is 7, not 4.
- J-ct-a is an O5 setting with its own read, not H6′.
- EQ3's `cd_her` is code° with acts refused.

*Repair:* add `Family.acts_allowed: bool` (default `cd_her is not None`), so that exporting a code and permitting acts are separate facts. `slot.conform.reenter` then raises on `acts_allowed = False`. The remaining renames are in §1.4's alias list.

**O-7: `ttt.span_cond` as an assert inside a multi-day run.** A raise on one frame would kill a home run that takes days.
- *Repair:* the assert at 26,881 runs in phase 0b on synthetic tensors. During training, the condition is logged on logged steps only, and EQ2's pre-registered μ_min doubling is the only action.
- The 65 × B small eigensolves per frame are not computed on unlogged steps.

**Sufficient, fair, consistent?**
- **Sufficient:** not yet. §1.4 lists what v10.3 must add.
- **Fair:** `fair.same_inputs` and the equal-state cells are right. The κ footing is not yet fair, because owner-declared shares differ by judgement, not by composition (§3). EQ4's V3 and EQ6's voice rule change only scorer inputs, which is fair if they are declared per family and printed beside every cross-quadrant result.
- **Consistent:** v10.2-7's QC clock-lag input does not exist (§4). The Jacobian guard contradicts EQ5 (O-1). B.1 is on EP blocks (O-5).

### 1.4 The reconciled list: what v10.3 must add (no display changes)

1. **Guard:** `guard.act_reader_formed_with` as value-perturbation invariance (EQ5's T1/T2 with the power check), plus a typed act-reader door (`HerSpanFree`-style). The Jacobian form is retired (O-1). [EQ5, EQ4, EQ1]
2. **`ckpt.lineage`:** family, `iv.key`, `iv.code_solve`, `chi`, `acts`; a child inherits the union of its parents' lineages; checked by `attach` and by every run loader; B4, B4′ and B4″ are tainted. [EQ5; EQ4's J-ct-a; EQ6]
3. **`Family.acts_allowed`**, separate from `cd_her`. [EQ3]
4. **Offline debleed:** V1, V2 and Q′ materialised before R's pre-fit; one value for all sets; one shared voice-masked cache built on demand (EQ4's V3 and EQ6's pair-row rule); `p3.debleed_offline`. [EQ4, EQ6]
5. **`qc.dead_time`:** Q is a null input as filed; M2 leads; M1 is a check; δ = 3 is the fallback; Q′ admission filters. The README row is corrected (operator's documentation). [EQ4, EQ6]
6. **Gaps folded into the next frame's coefficients** (O-3); `inp.gap`, `inp.Delta`, `inp.back` on that frame. [EQ3]
7. **`sch`, the schedule slice:**
   - it carries `chunk_start`, `solve_tick`, gap bits, pair-window flags, and per-row chunk-constants (EQ6's ρ_{ι,k} and T_e);
   - family no-gradient buffers are saved in `ckpt` and frozen at freeze 2;
   - `slot.conform.chunk_constants` covers them. [EQ5, EQ6]
8. **Pair rows and negatives per family:**
   - `pair_rows = M` (EQ6: 7); `negatives_count` (EQ4: 8 windows);
   - `inp.pair`, `chunk.pair_end`, `chunk.pair_meta`; prefetch with warm-up frames;
   - **static-shape rows** (§7 EQ6-T2);
   - one shared prefetch per batch. Per step, EQ4 needs ≈ 64 × 8 × 300 × 64 × 4 B ≈ 39 MB and EQ6 ≈ 64 × 7 × 307 × 49 × 4 B ≈ 27 MB. Both are small for NVMe random reads. [EQ4, EQ6]
9. **`inp.eps`** filled by the harness. [EQ5]
10. **`Family.drain(st, scope, d)`.** [EQ5]
11. **`SecondBase.mread_rest(q)`**, with `guard.ta_twin_caller` and `ta.causal_order`. [EQ2]
12. **`wr.sing`**: ς per writer, after `sing.apply`. [EQ2]
13. **`gate.lr_per_arm`, `ruleA.cellwise`, `ruleA.k4_flip`** as harness mechanisms and tests. [EQ2]
14. **Registries:**
    - engineering: the 10⁴ condition threshold, EQ5's ε_A and `iv.flat_dtype`, EQ6's T_e floor and cap;
    - reported arms: `inn_form`, `nonarrival_ref`, `pair_ref`;
    - routes O5-7 to O5-9, O6-19 to O6-22, CI-1 to CI-3, TC7, TC8;
    - gate B4″ (lineage-tainted; a price, not a level). [EQ2, EQ4, EQ5, EQ6]
15. **κ:**
    - owner tags mapped to T/W/L/D/F;
    - small-solve size classes timed apart;
    - the two-level scan and F1 as timing-chosen variants;
    - an L-heavy sensitivity column (O-4);
    - TF32 block names reconciled (`ttt.step`, `ttt.K`, `ttt.solve`). [EQ2, EQ3, EQ5]
16. **Aliases** (`names.aliases`): `f01` and `mu01` → `mu01_her`; `negatives_source` → `negatives`; `neg_index` → `neg_plan`; `inp.flag_ring` → `inp.keep_n`; `kappa_types` → `kappa_shares`; O4-a…e ↔ O4-1…5; TC- ↔ O7-.
17. **Hosted table [P-EQn] filled** (§0's counts). J-ct-a moves to O5 as `ctg.source = draw`, at 638 / 717.
18. **Memory rows:**
    - EQ5 at `tick = frame`: ≈ 4 GiB headroom;
    - EQ5 with fp64 her-block moments, if taken: −1.2 GiB;
    - EQ6 with static pair rows: +0.35 GiB.

    Each still passes the memory rule.
19. **B.1 and B.2 at the EQ blocks** (§8). The EP5 adapter is removed and `ttt.span_cond` is phase 0b only (O-7).

---

## 2. Footing for prices

Set blocks are net of phase 0, with R, H\*_gate and the readings cache booked once (v15's footing, as EQ1 B.1). Anchor 146.9 (v10.x map family with EH2); EN2 lean 20.75; g3 3.9; cache 0.75. EQ blocks as filed:

| Block | Data-centre, net (central) | Source |
|---|---|---|
| EQ2 memory lean (both span gate cells) | 25.45 | EQ2 §10.3 |
| EQ2 act adder | 8.5 | EQ2 |
| EQ3 lean | 19.3 (20.1 gross − 0.8 phase 0) | EQ3 §7 |
| EQ3 J-k1 adder | 14.5 | EQ3 |
| EQ4 lean (net of phase 0 and cache) | 21.9 | EQ4 §11.6 |
| EQ4 J-ct-a adder | 7.95 | EQ4 |
| EQ5 lean | 50.9 (51.8 gross − 0.9) on EQ5's FLOP-linear footing; **≈ 38.9 on a launch footing** (§6) | EQ5 §11; this file |
| EQ5 gates only | 14.3 (FLOP footing); ≈ 9.9 (launch footing) | EQ5; this file |
| EQ6 lean | 14.96 (net of 0b; one seed); 18.32 two-seed; **15.7–16.4 with the 7·B-row sensitivity** (§7) | EQ6 §11.3; this file |
| EQ6 with EQ4 in the same set | −0.6 (ctg L = 4 borrowed) | EQ6 |

---

## 3. κ̂ per card: the designers' figures on one footing

Each designer used its own type priors and its own shares. **One footing:** EQ1's type priors (central: T 1.6 / 2.6, W 2.0 / 2.1, L 0.9 / 1.1, D 0.8 / 1.0, F 7 / 10, for 4090 / 3090), applied to **each owner's own time shares**, because the owner knows its composition. The L-heavy column applies O-4 (per-frame MLPs at B = 64 launch-bound). None of this is measured.

| Block | Owner's κ̂ (4090 / 3090) | EQ1's prior (4090 / 3090) | **One footing** (EQ1 priors × owner shares) | L-heavy sensitivity |
|---|---|---|---|---|
| anchor, EN2, g3 (map family) | — | 1.42 / 1.87 | 1.42 / 1.87 | 1.11 / 1.30 |
| EQ2 memory, `line` | 1.25 / 1.6 | 1.34 / 1.72 | **1.24 / 1.62** | 1.06 / 1.25 |
| EQ2 memory, `span` | 1.19 / 1.52 | — | ≈ 1.19 / 1.53 | — |
| EQ2 act head | 1.30 / 1.77 | — | 1.34 / 1.85 | — |
| EQ3 Koopman | 1.59 / 2.25 (scan W at 1.75 / 1.9) | 1.70 / 2.38 | **1.62 / 2.42** | 1.58 / 2.23 (mostly chunk-batched, so stays tensor-bound) |
| EQ3 F1 fallback | 1.0 / 1.1 | 0.9 / 1.1 | 0.9 / 1.1 | — |
| EQ4 contingency | **1.05 / 1.3** (D at 0.5 / 0.8) | 1.38 / 1.83 | **1.10 / 1.41** | 1.01 / 1.20 |
| EQ5 influence | 1.28 / 1.72 (F at 2.0 / 4.0, share 0.09) | 1.30 / 1.68 | **1.67 / 2.27** at the owner's F share; **1.25 / 1.65** at an F time share of ≈ 0.02 (§6) | 1.11 / 1.36 |
| EQ6 timed contingency | 1.24 / 1.60 (L at 1.1 / 1.2) | 1.29 / 1.70 | **1.10 / 1.54** | 0.97 / 1.17 |
| readings cache | — | 1.80 / 2.35 | 1.80 / 2.35 | — |

**Where they differ, and why:**
- EQ4's low figure comes from a D prior of 0.5 / 0.8 on a 15 % decode share. EQ1 has 0.8 / 1.0.
- EQ6's L prior (1.1 / 1.2) is above EQ1's (0.9 / 1.1).
- EQ5 multiplies a FLOP-derived fp64 share (0.09) by a launch-derived κ (2 / 4). On EQ1's F prior that share would give 1.67 / 2.27. As a time share the fp64 block is nearer 0.02 (§6).
- EQ3 prices its scan below EQ1's W prior.

None of these is wrong in direction. They are on different footings. **Repair:** v10.3 prints the one-footing column and the L-heavy column, and phase 0a's `perf.block_profile` replaces both. Under the one footing the 3090/4090 ratio is 1.28–1.49 per block. Under L-heavy it is 1.15–1.23, except EQ3, which stays near 1.41 because it is the one family whose bulk is chunk-batched.

---

## 4. The dead time: qc.py writes no A/B clock-lag field (verified from the code)

**Verified (code only, no data):**
- training/data/qc.py's docstring says the A/B clock lag (from the cross-correlation of the two energy envelopes) and the lip-sync lag were "tried and dropped": r < 0.4 with lags at the window edges, because the audio is bleed-suppressed and jaws move while listening.
- Its `sample()` writes only `audio_s_diff_AB` and `video_s_diff_AB`, which are duration differences. `participant()` writes `ref_movement*_jaw_lag_s`, which is our video against Meta's Imitator stream, not an A/B lag. `best_lag()` exists but is called only for that reference.
- training/data/README.md's file table still lists "A/V lag, A/B clock lag" among qc.py's checks. Both are out of date.
- research/data-prep/README.md §2 agrees: "Audio–video lip sync and the A/B clock offset could not be measured reliably". Durations are identical A vs B on the five test interactions, and our video timing matches Meta's stream to one frame on V00 and V02.

**EQ4 and EQ6 are right.** CCEP2's repair (b) has no input today.

**What that leaves, priced:**
- **GPU-h: nothing.** M2 (the co-movement lift centre per modality pair and vendor) and the M1 check run on CPU over the dev split, inside phase 0a (EQ4: 0.1–0.3 data-centre-equivalent). Dropping Q removes no run.
- **In what is counted:**
  - If M2 is measured, δ = 2 + ⌈(|ô| + 2ŝ)/0.1 s⌉, and its bias is toward a longer δ.
  - If M2 is unmeasured on every pair, δ = 3 ("offset unmeasured").
  - At δ = 3, the table counts no cross-person pair closer than 0.3 s. EQ5's bin-1 cross exclusion is τ_off = 3 frames. EQ6's L_pair counts pairs at δ + 7 = 10 frames (1.0 s) or more.
  - The fastest answers (≤ 0.2–0.3 s) are not counted as contingency. They remain in the state through L_pred, and the D171 label covers this.
  - Each extra frame of δ removes one 0.1-s lag bin from the counts. It cannot create a contingency.
- **Restoring a field later** would be a CPU QC pass over the shards (the operator's run). The data-prep's loader read ≈ 880 s of dyad in 3.9 s, about 225× real time per process, so it is CPU-hours, not GPU-hours.
  - An energy-envelope field would fail again for the same reason.
  - A video field (face → face lift per interaction) is M2 per interaction, with too few events per interaction to be precise.
  - *Repair:* v10.3 drops Q as an input (null, labelled), keeps M2 per vendor as the measure, and uses `audio_s_diff_AB`, `video_s_diff_AB` and `own_speech_jaw_contrast` only as admission filters (EQ4's Q′). EQ6 notes the duration differences bound an offset only if the recordings start together, which nothing in the extraction checks. The README row is corrected.

---

## 5. Per design: stability, gaps, objections with repairs, price per card

### 5.1 EQ2: test-time memory with her acts, frozen at `line`

**Strongest form.** The first home run is v10's map path with an existing `second`, unchanged to the token at 723. Every repair sits in the where-list, the harness or a test. The `span` arm is reduced to two gate cells, each at its own learning rate, with a damping scale that is inert at "off" and bounds the condition number at every level (≤ 26,881). It has the smallest interface delta of the round: three hooks (`mread_rest`, `wr.sing`, `gate.lr_per_arm`) and two test names.

**Trains stably on 100-ms windows?** Yes:
- `line` is v10's own step;
- the span solve's condition is bounded independently of ς;
- fp32 with TF32 off on K′ and the solve;
- the unrolled-Cholesky fallback is named.

**Across gaps:** the fast weights only fade, by the absence clock. No write happens in a gap. The decay rate is learned and scored on the carry only.

**Memory:** ≥ 8.4 GiB (memory, `line`), ≥ 6.8 GiB (stage B), ≥ 6.4 GiB (stage B on a span checkpoint). Passes.

**Objections:**
- **EQ2-T1:** the interface items `mread_rest`, `wr.sing` and per-arm lr cells are not in v10.2. *Repair:* §1.4 items 11–13. EQ2 changes nothing.
- **EQ2-T2:** the span scale reads ‖ς‖∞ over the person's live writers. If `sing.apply` writes ς after the decay and before the sweep, the scale reads the current frame's ς, which is correct. If v10's order differs, the scale lags one frame. *Repair:* `ttt.span_scale_order` (phase 0b): the scale equals max ς over the writers that this frame's sweep fits.
- **EQ2-T3:** the `ttt.span_cond` assert (O-7). *Repair:* phase 0b only, log at run time.

**Price:** memory 25.45 + acts 8.5 net. Home on one footing: **4090 ≈ 31.6 + 11.4 = 43 h (1.8 days); 3090 ≈ 41.2 + 15.7 = 57 h (2.4 days)**. EQ2's own first-run figure (with R and tests) is 36.7 data-centre: 1.99 / 2.45 / 3.06 days at κ 1.3 / 1.6 / 2.0.

### 5.2 EQ3: Koopman, frozen

**Strongest form.**
- The gauge is stated per mode and tested on the right direction.
- The mask is scale-free per mode.
- The scan is over time, with tests a batch-axis bug cannot pass (`koop.scan_no_cross_stream`).
- `learned` is made separable by a structural test.
- g* is tied to g₀.
- It is still 285 / 364.
- It is the only family whose state update is one parallel scan, and the only one whose bulk is chunk-batched.

**Trains stably?** Yes:
- complex64 products of moduli ≤ 1;
- phase reduction in fp64;
- the phase-gradient stop;
- ν's lagged features computed without gradient (ŝ, |ε_{t−1}|), so the scan never reads h.

**Across gaps:** modes decay by the absence clock at learned rates. Under "only fades" the phase does not advance. Absences teach rhythms only of modes slower than twice the absence.

**Memory:** ≥ 11.0 GiB (scan saved), ≥ 13.5 GiB (recompute). Passes.

**Objections:**
- **EQ3-T1:** absence rows in the time axis (O-3). *Repair:* fold the gap into the next frame's coefficient; L stays 600; J-k1's prepass aligns.
- **EQ3-T2:** `cd_her` is code° here but None in EQ1 (O-6). *Repair:* `acts_allowed = False`.
- **EQ3-T3:** ν's head is computed at every level (≈ 0.13 M MAC live) so the live cost does not depend on the level. In training it is chunk-batched and negligible. *No repair needed.*
- **EQ3-T4:** the two-level scan halves traffic but adds 19 sequential block-carry steps, which are launch-bound. *Repair:* `torch.compile` or a single fused carry loop; phase 0a chooses by timing.

**Price:** lean 19.3 net. **4090 ≈ 31 h (1.3 days); 3090 ≈ 47 h (1.95 days)** on one footing (EQ3's own: 31.6 / 44.3). F1: ≈ 1.6–1.8 / 2.1–2.4 days. J-k1 +14.5 data-centre.

### 5.3 EQ4: contingency, frozen

**Strongest form.** The same 285 / 364, now with a three-layer bleed guard (V1 subtract, V2 whole-column removal, V3 a masked scorer), all fixed before training. The dead time is led by M2. J-ct-a is written at 638 / 717 with a one-way partition across frames. It is the cheapest per-frame family on the one footing (κ̂ 1.10 / 1.41).

**Trains stably?** Yes, as EP4:
- the fp64 table is tiny;
- L_pair sits at a fixed corner with no gradient to the contrast;
- C is checkpointed every 50 frames.

**Across gaps:** the table fades toward C₀ (pull on) or nothing (pull off); traces freeze.

**Memory:** ≥ 13 GiB (J-ct-a ≥ 12). Passes.

**Objections:**
- **EQ4-T1:** the debleed placement conflict with v10.2 (O-2). *Repair:* §1.4 item 4.
- **EQ4-T2:** V2 removes whole voice columns *per vendor*. A per-vendor pattern of always-invalid columns lets a decoder infer the vendor from validity alone. That is harmless for L_pred, but it confounds cross-vendor comparisons. *Repair:* print the kept-column table beside every per-vendor result, and add `data.vendor_from_validity` (a linear probe on validity bits; a log, read by nothing). If V2 removes a column on any vendor, the comparison cells report "voice columns differ by vendor".
- **EQ4-T3:** 8 windows per stream at 300 frames are 39 MB per step from the cache; fine with the prefetch one batch ahead. *No repair needed.*
- **EQ4-T4:** J-ct-a needs two MLP_c passes (h and h^χ) and stage B. Its adder of 7.95 net is on EP2's footing, re-priced, and plausible. *No repair needed.*

**Price:** lean 21.9 net. **4090 ≈ 24 h (1.0 day); 3090 ≈ 31 h (1.3 days)** (EQ4's own: 24 / 30). If V3 fires: +0.75. J-ct-a: +7.95.

### 5.4 EQ5: influence, frozen (see also §6)

**Strongest form.** It closes CCEP1's serious objection with one displayed solve: her keys are partialled out exactly on lived rows, and the prior's her entries are removed for her code's solve. A perturbation test (T1, T2) checks the property the guard is for, with a power check against the filed solve. The lineage guard is extended to B4, B4′ and B4″. The tick check is no longer circular, and the 8× tick saving is priced.

**Trains stably?** Mostly, with two numeric points:
- **EQ5-T1: the 10⁻⁵ tolerance is marginal on fp32-stored moments.** Ŝ_L is fp32, and the exact-range argument (B♭ in the range of A♭) holds only in exact arithmetic. My private check (random Gaussian keys with prior pseudo-rows, moments rounded to fp32, the solve in fp64; not evidence) gives his-column changes under T1 of ≈ 2–3·10⁻⁶ at 10–60 lived rows and **1.07·10⁻⁵ at 40 rows**, near the rank transition of her 48-wide block. The same check in fp64 gives ≤ 2·10⁻¹¹. *Repair (either):*
  - (a) store the her-indexed moment entries (S^{kk}_{∘·}, S^{y∘}; ≈ 259 k numbers per stream) in fp64. That costs ≈ +1.2 GiB checkpointed at B = 64, so headroom is ≥ 6.9 GiB;
  - (b) run the test at 10⁻⁴ with the power check at 10⁻². That still leaves two orders of separation.

  The tolerance is engineering, set before any run.
- **EQ5-T2: early-life emptiness.** Until a (bin, slot) cell has more lived writes than her block's rank (48), her keys can absorb every lived row, and Γ♭'s his columns rest on the prior pseudo-rows alone. In my check without a prior they are pure rounding noise divided by ρn. With 28 cells, sparsemax slots and bin 7 needing a minute to close, this lasts from seconds to minutes of a life. It is correct behaviour (her code holds the population's his-side maps until this partner is learned), but it should be labelled. *Repair:* label "her code's his-side maps are the population's until each cell has lived more writes than her key width". Log per cell the share of mass that is lived (1 − ζ̂/(ζ̂ + Ŝ_L[0,0])).
- **EQ5-T3: memory at the first gate.** The first gate runs at `tick = frame`, so the flat factors are formed every frame: ≈ 8.3× the 0.35 GiB EQ5 booked at three ticks per segment, ≈ 2.9 GiB. *Repair:* book it. Headroom at frame is ≈ 4 GiB (EP5's ≥ 6.9 minus ≈ 2.9), which still passes. The named fallback is 10-frame segments.
- **EQ5-T4:** the guard conflict with v10.2 (O-1). *Repair:* v10.3 item 1.

**Across gaps:** at pull off the moments decay by scale only, so Γ, Γ♭ and ν·n are exact across any absence and the tick stays exact. At pull on, ζ relaxes toward 1 (the prior).

**Price:** §6.

### 5.5 EQ6: timed contingency, final, with J-tc-inn

**Strongest form.**
- EP6's three lines, unchanged.
- The change detector's rate (ρ) and its live band (T_e) are both held per chunk, per input type and per decimation level.
- The fp64 cast comes before log S.
- L_pair is merged into the main loop in EP4's window form.
- J-tc-inn uses a compensator source that is unbiased under the null at any hazard. EQ6 shows algebraically that the positive-part form removes almost nothing at per-frame hazards.
- An equal-state comparison with EP4 at the same alphabet size.
- Still the cheapest family to train.

**Trains stably?** Yes once EQ6-T1 is fixed:
- both absorbing states and the empty band are unreachable by construction;
- the per-frame likelihood is exact;
- fp64 sits where the subtraction is.

**Across gaps:** ages reset at gaps; the table only fades; traces freeze.

**Objections:**
- **EQ6-T1 (implementability): a shape error in the forward pass.**
  - The state comment gives s as [B′, 2], so lines 10–12 (`lS0, lS1`, `na`, `s1`) run on all B′ = 8B rows.
  - lawp is `W.law(h)` on main rows only, so it is [B, …].
  - `logS(lawp, s)` therefore does not broadcast. Pair rows also have no law, so `na` is undefined there.

  *Repair:* compute the law, mark and clock lines on `[:B]`. Pair rows carry s ≡ 0 and na ≡ 0, so e on pair rows is the typed change only, which is what P needs. `tc.pair_rows_equal` should also check that pair rows never touch lawp. No line changes.
- **EQ6-T2: the 7·B extra rows exist "on window frames"**, but w₀ is per stream. A batch whose row count changes frame by frame breaks static shapes, and with them CUDA graphs and `torch.compile`. *Repair (either):*
  - (a) **chunk-aligned windows:** every stream's window occupies the same chunk frames (for example frames 300–599, with 7 warm-up frames before). A stream with a gap inside contributes no term in that chunk (masked; logged as a share). This gives a static two-phase loop and EQ6's half-chunk cost;
  - (b) the rows are always allocated and masked. E then runs on 8B rows for all 600 frames, which doubles the pair-row work and adds ≈ +0.35 GiB.

  (a) is cheaper and keeps EQ6's footing.
- **EQ6-T3: the +5 % for merged rows is low.**
  - Per window frame, the pair rows add E on 7 rows of one seat (≈ 7 × 0.055 M MAC) plus fp64 window counts for 8 candidates. That is ≈ +0.4 M MAC on a training step of ≈ 2–3 M MAC per stream, so ≈ +14–20 % on window frames and ≈ +7–10 % over the chunk.
  - In a launch-bound loop the extra rows mostly share kernels. The new kernels (cache-fed input build, `pair_accumulate` and its backward) add ≈ 15–20 % of launches on window frames.
  - *Repair:* price merged rows at +10 % (+5 to +15). One run is 3.52 (3.36–3.68). The lean is 15.7–16.4 net of 0b, +0.7 to +1.4 on EQ6's 14.96. `perf.block_profile` settles it.
- **EQ6-T4: the T_e cap at 4 is logged.** If the cap binds often, the band can thin again. *Repair:* pre-register "if the cap binds on more than 5 % of chunks after warm-up, report `tc.band_alive` per (ι, k) beside every L_time result". It is never adjusted by loss.
- **EQ6-T5: the debleed coefficient b̂ "from M1"** conflicts with EQ4's V1 (its own fit on listener-quiet spans). *Repair:* one V1 (EQ4's fit) for every family (§1.4 item 4). EQ6's pair-row voice rule uses the shared voice-masked cache. If masked readings are needed and no masked cache exists, it costs +0.75 data-centre GPU-h and ≈ 36 GB, not a share of the gate margin.

**Memory:** ≥ 11 GiB, and ≥ 10.6 GiB with (b). Passes.

**Price:** lean 14.96 net (one seed). **4090 ≈ 16.5 h (0.69 days); 3090 ≈ 23 h (0.96 days)** on one footing. At EQ6-T3's +10 %: ≈ 17.2 / 24.1 h. Two-seed: 18.32.

---

## 6. EQ5's fp64 cost and its 51.8 GPU-h: the FLOP-linear footing

**What EQ5 did.** It priced a run as 1.96 + 0.488·F hours, with F the forward M FLOP per frame (fp64 counted twice). This line was fitted through EP5's two filed leans (32.2 at 9.1 MF; 50.65 at 17.5 MF). EQ5's F ≈ 15.8 gives a run of 9.7 h (EP5 corrected: 6.96 h), and with the first gate at `frame` (23.2 h) the lean is 51.8.

**Objection (EQ5-P1): the footing is FLOP-linear, but EQ5's own κ table says 62 % of its time is launch-bound small solves.**
- Where time is set by launches, the flat solve adds kernels, not time in proportion to FLOPs.
- Per tick it adds ≈ 12 forward kernels: fp64 cast, potrf, two triangular solves, cast back, BᵀX, subtraction, fp32 potrf at 49, S♭^{y∘}X, the (Q♭)⁻¹ application. Backward adds ≈ 8, with X under stop-gradient.
- Per frame it adds ≈ 4 forward and ≈ 6 backward (Γ♭'s his columns on χ̄k; ν° on Q♭'s factor).
- Against EP5's ≈ 150–160 kernels per frame (forward and backward), that is ≈ +8 % per run at 1 s, and ≈ +15 % at `frame`.

*Repair (a range, not a replacement):*

| Footing | Run at 1 s (h) | Run at `frame` (h) | Lean (gross / net) | Gates only (net) |
|---|---|---|---|---|
| EQ5's FLOP-linear | 9.7 | 23.2 | 51.8 / 50.9 | 14.3 |
| launch (this file; private arithmetic) | ≈ 7.5 | ≈ 12.1 | **≈ 39.8 / 38.9** | **≈ 9.9** |

**`perf.flat48d` and `perf.chol97` in phase 0a decide.** Until then, sets should print both.

**The fp64 block on each card** (spec sheets from memory: A100 ≈ 9.7 TF fp64, 4090 ≈ 1.3, 3090 ≈ 0.56):
- per tick, 28 × (potrf 48 + solve with 49 columns) ≈ 7.35 M FLOP per stream, so ≈ 470 M FLOP at B = 64;
- forward only (X under sg), but recomputed once in the checkpointed backward;
- at 3 ticks per 25 frames that is 72 ticks, ≈ 68 G FLOP of fp64 per 64 × 600 step: ≈ 0.12 s on a 3090, ≈ 0.05 s on a 4090, and launch-limited at ≈ 10–20 ms on an A100;
- at `frame` (the first gate only) it is ≈ 1.0 s and ≈ 0.4 s per step.

So the fp64 share of home time is a few percent at 1 s, not the 9 % of a FLOP share. On one footing the block's κ̂ is ≈ 1.25 / 1.65 rather than 1.67 / 2.27.

*Repair:* price the first gate's fp64 at `frame` explicitly (≈ +0.6–1.5 home h on a 3090), and time `perf.flat48d` on both cards.

**Live on the Mac:** the fp64 block runs on the CPU, 7.4 M FLOP per second, with one ≈ 0.5-MB copy each way per tick on unified memory. That is negligible against the 100-ms frame.

**EQ5 per card on one footing:**
- lean 50.9 net (FLOP footing): **4090 ≈ 64 h (2.65 days); 3090 ≈ 84 h (3.5 days)**;
- launch footing (≈ 38.9): ≈ 49 / 64 h (2.0 / 2.7 days);
- gates only: 14.3 → 18 / 24 h; 9.9 → 12 / 16 h.

---

## 7. Most promising and boldest

- **Most promising (on this angle): EQ2.**
  - Its first home run is v10's map path with a hosted `second`, identical to the token.
  - Its `span` arm is reduced to two priced gate cells with a bound that holds at every level.
  - It needs the fewest new interface items (three hooks and two test names).
  - It fits the card with ≥ 6.4 GiB in every stage.
  - Its risks are all logged and pre-registered, none mid-run.
- **Boldest: EQ5.** A partialled, her-span-free solve inside her state, in fp64 on a tick, so that an act head can sit on an influence estimate that is provably free of what her own keys explain. Its risk is concentrated where this file puts it: the fp32-stored moments against a 10⁻⁵ tolerance (T1), and a price that is uncertain by ±25 % until `perf.flat48d` runs.
- **Beside them (a price fact, not a pick):** EQ6 is still the cheapest family per home day, once its shape error and its static rows are fixed.

---

## 8. Joins and special cases (each at most three equations)

| Join | Lines | Count | On this angle | Price adder (data-centre) |
|---|---|---|---|---|
| **J-tc-inn** (EQ6, compensator source) | 3 | 610; 630 / 713 | filed; no new state beyond C's 640 extra entries; c° from the fp64 log-survival | ≈ +0.68 (one gate cell) |
| **J-ct-a** (EQ4) | 3 | 638 / 717 | filed; needs `acts_allowed`, `reenter`, lineage, its own `read` | +7.95 |
| **J-ci′** (EQ5) | 3 | 399 / 478 | filed; EQ4's table on EQ5's her-span-free keys; carries EQ5's guards | +5.1 |
| **J-k1** (EQ3 as `second`) | 3 | 375 / 454 | filed; needs O-3's gap folding so that the prepass rows align with frames | +14.5 |
| **J-tc-inn-v** (proposed): J-tc-inn on EQ4's input stage (shared V1, V2, Q′, one δ, one voice-masked cache for both families' scorers) | 3 (where-list) | 713 | no line changes; the two contingency families then differ only in the operation, which makes EQ6 §9's equal-state comparison clean | ≈ 0 (shared phase 0a); +0.75 only if a voice rule fires |
| **Refused** | | | EQ5 hosted beside C (memory, ≈ 5.6 GiB over; five lines); EQ3's scan inside EQ6 (two states); EQ2's span on EQ6's table (no regression); an act head on any tc checkpoint (cd_her None; lineage) | — |

**Special cases:**
- EQ2 `line` ≡ EP2 `line`. EQ2 `span` at ς ≤ 1 ≡ EP2 `span`, bit for bit.
- EQ4 main ≡ EP4 ≡ EO5, token for token.
- EQ6 main ≡ EP6. J-tc-inn at `tc.source = main` ≡ EQ6 main.
- EQ5 at K_s = 1, pull off, floor none and keys raw is EK2's corner. At ε_A → ∞, Γ♭ → EP5's masked-key read.

---

## 9. The EP critics' home sets, re-summed with the EQ figures (none ranked)

Arithmetic in sets.py. U-labels are EQ1 B.1's. The per-card columns use §3's one footing (EQ5 at 1.25 / 1.65). Data-centre central; home days at κ 1.3 / 1.6 / 2.0.

| Set (critics who named it) | Blocks (EQ figures, net) | Data-centre | Home days at κ 1.3 / 1.6 / 2.0 | 4090: h; days | 3090: h; days |
|---|---|---|---|---|---|
| U1 (CCEP1 A; CCEP2 H1) | anchor, EN2, EQ2 memory 25.45 + acts 8.5 | **201.6** (EP: 201.0) | 10.92 / 13.44 / 16.80 | 281; 11.7 | 370; 15.4 |
| U2 (CCEP1 B) | U1 + EQ3 19.3 | **220.9** (220.2) | 11.97 / 14.73 / 18.41 | 312; 13.0 | 417; 17.4 |
| U3 (CCEP1 C) | U1 + EQ6 14.96 + cache | **217.31** (213.85) | 11.77 / 14.49 / 18.11 | 299; 12.5 | 395; 16.5 |
| U4 (CCEP2 H2) | anchor, EN2, EQ6 + cache | **183.36** (180.5) | 9.93 / 12.22 / 15.28 | 256; 10.7 | 338; 14.1 |
| U5 (CCEP2 H3) | anchor, EN2, EQ4 21.9 + cache | **190.3** (189.65) | 10.31 / 12.69 / 15.86 | 264; 11.0 | 346; 14.4 |
| U6 (CCEP2 H4) | anchor, EN2, EQ2 memory, EQ6 + cache | **208.81** (205.35) | 11.31 / 13.92 / 17.40 | 287; 12.0 | 380; 15.8 |
| U7 (CCEP3) | anchor, EN2, EQ6 + cache, g3 | **187.26** (184.4) | 10.14 / 12.48 / 15.61 | 261; 10.9 | 346; 14.4 |
| U8 (CCEP3 variant) | U7 + EQ5 gates 14.3 (≈ 9.9 on the launch footing) | **201.56** (≈ 197.2) (190.8) | 10.92 / 13.44 / 16.80 | 279; 11.6 | 369; 15.4 |
| U9 (CCEP3 variant) | anchor, EN2, EQ4 + cache, g3 | **194.2** (193.55) | 10.52 / 12.95 / 16.18 | 269; 11.2 | 353; 14.7 |
| U10 (CCEP3 variant) | U7 + EQ2 memory + acts | **221.21** (217.75) | 11.98 / 14.75 / 18.43 | 304; 12.7 | 403; 16.8 |
| for scale: U1 + EQ4 + cache | | 224.25 | 12.15 / 14.95 / 18.69 | 306; 12.8 | 403; 16.8 |
| for scale: U1 + EQ5 lean | 50.9 (≈ 38.9 launch) | 252.5 (≈ 240.5) | 13.68 / 16.83 / 21.04 | 345; 14.4 | 454; 18.9 |
| for scale: U4 + EQ4 (EQ6 borrows ctg L = 4, −0.6) | | 204.66 | 11.09 / 13.64 / 17.06 | ≈ 279; 11.6 | ≈ 368; 15.3 |

**Reading the table (facts, no ranking):**
- On the EQ figures the ten sets take **12.2–14.75 days at κ 1.6**, **10.7–13.0 days on a 4090** and **14.1–17.4 days on a 3090** (one footing).
- Under O-4's L-heavy sensitivity, the sets with EQ2 and/or EQ6 shorten by about 2–3 days on a 4090 and 4–6 days on a 3090. For example, U4 is ≈ 8.4 / 9.9 days and U1 ≈ 9.3 / 10.8 days. Phase 0a's profile decides.
- EQ6's static-row sensitivity (EQ6-T3) adds +0.7 to +1.4 data-centre GPU-h (≤ 0.1 day) to every set that holds it.
- U8 moves most (+10.8 on EP5's footing) because EQ5's gates now include the first gate at `frame` and B4″.

---

## 10. For the home desktop (proposed, not decided; the final training set is the operator's)

From all rounds since EA, on this angle (codable on v10.3 with the fewest new items, stable on 100-ms windows, and fitting the card in every stage), I propose that two EQ designs go forward on the shared base: **EQ2** (J-ta″ memory and acts, frozen at `line`) and **EQ6** (J-tc, with EQ6-T1 and T2 fixed). The base is the v10.x map family with EH2 (EQ1's anchor) plus EN2 lean. Each is priced as a set below. **None is ranked; which set is trained is the operator's.**

| Set (not a ranking) | Designs | Data-centre central | Home days at κ 1.3 / 1.6 / 2.0 | 4090 days (one footing; L-heavy) | 3090 days (one footing; L-heavy) |
|---|---|---|---|---|---|
| **K1** | base + EQ2 memory and acts | 201.6 | 10.92 / 13.44 / 16.80 | 11.7; 9.3 | 15.4; 10.8 |
| **K2** | base + EQ6 lean + cache | 183.36 (184.1–184.8 with EQ6-T3) | 9.93 / 12.22 / 15.28 | 10.7; 8.4 | 14.1; 9.9 |
| **K3** | base + EQ2 memory + EQ6 lean + cache | 208.81 | 11.31 / 13.92 / 17.40 | 12.0; 9.5 | 15.8; 11.2 |

- **Adders for anyone composing another set:**
  - EQ3 lean 19.3 (4090 1.3 / 3090 1.95 days);
  - EQ4 lean 21.9 (1.0 / 1.3);
  - EQ5 lean 50.9 or ≈ 38.9 (2.65 / 3.5 or 2.0 / 2.7);
  - EQ5 gates 14.3 or ≈ 9.9;
  - J-ct-a +7.95; J-tc-inn ≈ +0.68; J-k1 +14.5;
  - the voice-masked cache +0.75 if a voice rule fires.
- **What each prerequisite costs before any of these runs:** v10.3's items (§1.4). All are code and tests, inside H10's allowance, except the shared phase-0a input stage (≈ 0.2 data-centre-equivalent, mostly CPU).
- **What the first sets do not train:** EQ3's spectrum, EQ4's table (unless added), EQ5's full lean, ϑ_N (no site), the body variables.

---

## 11. Slots for round ER (a widening round: at least half the designers from new fields or viewpoints)

### Six designers (if ER starts before 2026-12-23 03:00 KST)

| Slot | Kind | Task |
|---|---|---|
| **ER1** | deepen EQ1 | **Code base v10.3 and harness v17:** §1.4's nineteen items as code and tests (the value-perturbation guard, lineage, `acts_allowed`, offline debleed, gap folding, `sch` constants, static pair rows, the per-family hooks, κ with an L-heavy column and size-class timing); B.1 at the EQ blocks with EQ5's two footings; none ranked |
| **ER2** | deepen, by the operator's choice among EQ2, EQ6 and EQ5 (else EQ6) | **The chosen line made run-ready on v10.3:** for EQ6, T1–T5 (the shape fix, chunk-aligned windows, the merged-row price, the cap rule, one V1); for EQ2, the three hooks and `ttt.span_scale_order`; for EQ5, fp64 her-block moments or the 10⁻⁴ tolerance, the early-life label, and `perf.flat48d` with a launch-footing price |
| **ER3** | **new field: statistical physics (modern Hopfield / energy-based associative memory)** | A three-line state whose write is one batched outer product and whose read is one softmax over stored patterns, trained by forecasting. The trainability question is whether it runs chunk-batched (tensor-bound) rather than per frame |
| **ER4** | **new field: macro-econometrics (state-dependent local projections)** | Influence at the seven bins estimated by direct projection regressions on lagged innovations, with no recursive solve. It is compared with EQ5 on what it identifies and on launch count |
| **ER5** | **new field: neuromorphic and continuous-time control (closed-form continuous-time / liquid time-constant cells)** | Exact Δt across gaps in one closed form per frame, scannable like EQ3. What it learns across gaps without an absence clock |
| **ER6** | **new field: cognitive science of relational binding (vector-symbolic / hyperdimensional binding)** | A fixed-width state that binds who-did-what-when by circular convolution, read by unbinding. Priced as a bandwidth-bound block, with a statement of what it can represent that a contingency table cannot |

Four of the six start from new fields (ER3–ER6).

### Two designers, one critic (if ER starts after 2026-12-23 03:00 KST)

| Slot | Kind | Task |
|---|---|---|
| **ER-a** | deepen EQ1 (plus the operator's chosen family, else EQ6) | v10.3 frozen for the first home run: §1.4's items that block phase 0a first (the guard, offline debleed, `qc.dead_time` without Q, gap folding, static pair rows); then the chosen family's run-ready repairs |
| **ER-b** | **new field: continuous-time control (closed-form continuous-time cells)**, or the operator's choice among ER3–ER6 | one new-field operation in three lines, written chunk-batched where possible and priced per card on §3's one footing |

The single critic covers mathematics, trainability and the standing checklist together.

---

No experiments, training or simulations were run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
