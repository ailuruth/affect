# Critic CCER2, round ER: trainability and implementability on the home card

Critic CCER2, round ER, 2026-12-22. My angle (the brief's CCER2 row): whether ER5 (code base v10.3, harness v17) can be coded directly with every hosted setting and fits a 24-GB card with headroom; whether each ER operation trains stably on Seamless's 100-ms windows, what it learns across gaps, and what it costs in both hardware classes; whether ER5's harness is sufficient, fair and consistent with the files as written.

**Read for this file:** op-round-ER/00-brief.md (its Critique section); problem-core-operation.md (the operator decision of 2026-12-21); brief.md at the repository root (there is no research/mechanism/brief.md); the top of report.md (summary, the open list with its context notes, Report 142); critic-CCEQ1.md, critic-CCEQ2.md and critic-CCEQ3.md; ER1–ER6 in full or in every section that touches code, price, memory, gaps and training; EQ2, EQ4 and EQ6 where an ER file points to them (the gap step). For shapes only: training/data/README.md, training/data/loader.py, training/data/words.py (the `speech` and `turns` functions), research/data-prep/README.md §2 and seamless-spec.md (the VAD rows). **No data was opened.**

**Terms** (as CCEQ2): *data-centre* = A100-80G-class GPU-h. *Home* = one 24-GB card. Home h = data-centre GPU-h × κ, at 1.3 / 1.6 / 2.0 (central 1.6); days = home h ÷ 24. **4090 and 3090** columns use per-block κ̂ on CCEQ2's one footing (EQ1's type priors, central T 1.6 / 2.6, W 2.0 / 2.1, L 0.9 / 1.1, D 0.8 / 1.0, F 7 / 10, applied to each owner's own time shares), with CCEQ2's L-heavy column beside. Memory rule: headroom ≥ 1.8 GiB with a display, ≥ 2.0 GiB headless, reserved = allocated × 1.15. None of this is measured. My private arithmetic is in /tmp/claude-0/CCER2/sets.py. **None of it is evidence.**

---

## 0. Equation count first, and longer or shorter than the parent or the nearest earlier line

I reproduced each designer's figures from its own count table. Recounting tokens is CCER1's angle; I did not rerun the script.

| Design | Lines | Main count (R symbolic / R written; weak where given) | Compared with (same footing) | Change |
|---|---|---|---|---|
| **ER1** satiable body (new field) | 3 | **447 / 526** | nearest earlier line named: EN4's J-b1 strong, 358 / 437 | **longer +89 (+24.9 % / +20.4 %)** |
| **ER2** voice-activity projection (new field) | 3 | weak **361**; strong **381 / 464** | nearest earlier line named: EQ6 main, 560; 580 / 663 | **shorter −199 (−35.5 % weak; −30.0 % R written)**; against the events line EK3 (268) longer +93 |
| **ER3** e-process of contingency (new field) | 3 | weak **838**; strong **858 / 941** | nearest earlier line named: J-tc-inn, 610; 630 / 713 | **longer +228 (+37.4 % / +36.2 % / +32.0 %)** |
| **ER4** replay as the write (new field) | 3 | **461 / 461** (R not displayed); 477 with π_j written out | nearest earlier line named: EQ2 memory `line`, 385 filed, 419 with o displayed | **longer +76 (+19.7 %) on the filed figure; +42 (+10.0 %) on one footing** |
| **ER5** code base v10.3 + harness v17 | 3 per setting; 2 in the chain primary | **2,954** over 28 blocks, byte-identical | EQ1 (v10.2) 2,954 | **same (0 %)** |
| **ER6** guards; J-tc-a | 3 per setting | EQ4 285 / 364, EQ5 539 / 618, EQ6 560; 580 / 663 **unchanged**; **J-tc-a 935 / 955; 1,038** (new setting) | parents EQ4, EQ5, EQ6; J-tc-a against EQ6 main | parents **same (0 %)**; J-tc-a **longer +375 (+67 % / +65 %; +57 % written)**, the longest setting in the record |

**Verdict on the count.** Every design stays at three lines per setting. **One got shorter (ER2, a third under its nearest line).** ER5 and ER6's parents are unchanged to the token. ER1, ER3, ER4 and J-tc-a got longer, each by displayed state-dependent terms. No repair in this file adds a line or a displayed token.

---

## 1. ER5: code base v10.3 and harness v17

### 1.1 Strongest form

ER5 turns all nineteen of CCEQ2's items and CCEQ1's EQ1-m1 to m7 into code, tests and labels, with no display change (its §1 table, 35 rows). The parts that matter most on this angle:
- **one act-reader contract** (invariance under the family's her-span group) with two certificates, the derivative taken through every stop-gradient (`num.sg_transparent`), a per-state tolerance and a power check against the unguarded reference (v10.3-1, §2.5). This is the repair of last round's serious objection, and it is right;
- a typed door (`ActReadable`), `acts_forms`/`acts_allowed`, lineage as a union record;
- the act-draw record `ActDraw` formed after t − 1 and read at t, with `inp.eps` from it;
- one offline input stage before R's pre-fit, decided once for every set, with the kept-column table and `p3.debleed_bound`;
- `qc_clock_lag = absent` (I re-checked qc.py's claim through CCEQ2 §4 and loader.py; nothing in the loader reads an A/B lag);
- static, chunk-aligned pair rows; the schedule slice; buffers frozen at freeze 2; the κ tag map, size-class timing and the L-heavy column;
- B.1 re-summed on CCEQ2's footing: I reproduce V1–V9 to the hour (my sets.py, EQ6 at 14.96).

**As a code base for the EQ families it is codable**, with the three exceptions in §1.3 (the gap fold for per-frame families, the implied draw against `guard.act_draw_no_future`, and a freeze clause that the ER files already break).

### 1.2 Does v10.3 admit EQ2–EQ6 and the ER families? (the audit)

"✓" = v10.3 has it as written; "≈" = present in words or under another member; "✗" = absent.

| Asked by | Item | v10.3 | Note |
|---|---|---|---|
| EQ2 | `mread_rest`, `wr.sing`, `gate.lr_per_arm`, `ruleA.cellwise`, `ruleA.k4_flip`, `ttt.span_scale_order` | ✓ | v10.3-11 |
| EQ3 | `acts_forms = ∅` with code° exported; gap folded into the next frame (affine) | ✓ | v10.3-2, -6; exact for a diagonal scan |
| EQ4 | offline stage, V3 cache on demand, `negatives_count = 8`, J-ct-a as `ctg.source = draw` | ✓ | v10.3-4, -8, -17 |
| EQ5 | certificate (b), `iv.flat_dtype`, per-state tol, `num.envelope_grad`, `iv.flat_dof`, lineage taints, `drain` | ✓ | v10.3-1, -9, -10, -15 |
| EQ6 | `[:B]` law/mark/clock, chunk-aligned 7·B rows, `sch` constants, `tc.inn_null` | ✓ | v10.3-7, -8, -15 |
| **EQ2, EQ4, EQ5, EQ6 (per-frame)** | **their gap is "one absence step"** (EQ6 l. 63; EQ4 l. 103; EQ2 l. 375: g_t = 1, no write, Δt = κ_u(Δ)) | **≈ (conflict)** | v10.3-6 says per-frame families "already read gaps this way". They do not: each treats the gap as its own row. With absence rows gone, the gap flag lands on the first real frame after the gap, whose input and write their code then drops, and `slot.conform.gap_fold` (folded = unfolded) fails as written. See O-1 |
| map path (anchor) | `map_step` (v10.1, unchanged) with a folded gap | ≈ | the same question for the anchor; ER5 does not say which form v10.1's step takes |
| ER6 / EN3 | `ActDraw.ε` in training = EN3's implied draw, clip((z^R_t − ẑ)/e^{ŝ/2}) | **≈ (conflict)** | z^R_t is **frame t's** reading. `guard.act_draw_no_future` requires the record for t to be unchanged by any perturbation of frames ≥ t. In training the record reads frame t by design. See O-2 |
| **ER1** | **twin hook:** her act and its need-free twin from **one** draw (`a_tw` beside `a`), the twin's reader typed | **✗** | `ActDraw` has one reader and one `a`. ER1's ϑ_N site has no argument without it (ER1 §8 item 1 sets `acts` to raise until it exists) |
| ER1 | ϑ_N's slot of u readable on the ring-write path only (`rows.u`) | ≈ | the row exists; the read restriction is a test to add |
| ER1 | `acts_forms` and certificate for the `allo` reader (cd_her from a ring of joint records) | ✗ | not declared by ER1 or ER5 |
| **ER2** | `Family.run_chunk` as a **21-frame block scan** (29 blocks per chunk) | ✓ | `slot.run_chunk` is overridable |
| ER2 | the keep flag of moment s inside a block run (the write at s + 21 needs n_s) | ≈ | `family_loop` computes the flag per frame; a block run needs `W.keep.flags_block(aux_block, trk)` with the tracker scanned over the block |
| ER2 | `carry_out` of the last 20 projections (≈ 1.3 MB per batch) | ✓ | v10.2's `carry_out` |
| ER2 | V2′ (10-ms, native arrays) offered to the one stage | ≈ (choice owed) | §2.6 runs ER6's 100-ms rule; one rule must be fixed before R's pre-fit (O-5) |
| **ER3** | a **second MLP_c pass** (null view h^χ), `aux_fields` g, ν, c, o_him, routes TC9–TC11, fp64 bank | ≈ | no protocol change needed; `kappa_shares` should declare it launch-bound (O-6); the gap is "one absence step" (O-1) |
| **ER4** | **`gap_replay`** | **≈ (wrong protocol)** | v10.3-6 adds `Family.gap_replay`. ER4 is a `SecondBase` (`second = replay`) and runs gap replay inside `SecondBase.forget`; the Family hook is never called |
| ER4 | `wr.z` (code° at each writer's birth, 60-s fp16 ring) | ✗ | v10.3 has `wr.sing` only |
| ER4 | **12 MB per stream store** (4,096 × 3,061 B; 0.75 GiB at B = 64) and its recompute under checkpoints | ≈ | memory booked; the checkpoint recompute of a store that changes every frame is not (O-3, §5.4) |
| ER4 | `floor_reach` u coordinate; absence flow tied to the `gap_replay` budget on this host | ✗ | v17 draws the absence flow once per life for every carried state; ER4 needs a joint draw with the budget (its raising cells not drawn) |
| **ER6** | **ghost draw** `W.ghost(stream, frame)`, a counter-keyed truncated normal, never rendered | **✗** | not in `ActDraw` nor in the iterator |
| ER6 | J-tc-a's `act_reader('draw')`, taints, routes O7-9…O7-11 | ≈ | reserved as [P-ER6]; fill owed |
| ER6 | EQ5 fp64 her block at `tick = frame`, ≈ 2.8 GiB headroom | ✓ | v10.3-15, -16 (§5.6 adds the Z factor) |
| all ER | [P-ERn] rows: count, κ shares, B.2 block, memory row, routes | ✗ | by design (placeholders); filled in §1.4 from the owners' files |

**In short:** v10.3 admits every EQ family except for one shared seam (the gap step of the per-frame families). It admits none of the four new ER families as filed: ER2 and ER3 need only small code (block flags; gap form), ER1 and ER6 need a second draw in the act record (twin; ghost), and ER4 needs three host items and a recompute plan.

### 1.3 Objections to ER5, each with a repair

**O-1 (implementability; serious for the conformance group, not for the design): the gap fold is exact only for affine-scan states.**
- v10.3-6 composes two applications of a diagonal affine step into one. That holds for EQ3 and ER1. EQ2, EQ4, EQ5, EQ6, ER2, ER3 and J-tc-a write the gap as its own row ("a gap is one absence step"). With the iterator no longer inserting it, their `step` treats the first real frame after a gap as the absence step: its input is zeroed (`(1 − g)` gates), its write is dropped, its clock reset. That loses one real frame per gap (small) and fails `slot.conform.gap_fold` as written (not small: phase 0b would block every per-frame family).
- *Repair (no line change):* for per-frame families, `step` runs **a gap sub-step then the frame step** on a frame with `inp.gap = 1`, under a **host branch on `sch.any_gap[t]`** (a host integer, allowed by v10.2's branch rule). Only frames where some stream in the batch has a gap pay it. At B = 64 and interactions of a few minutes, about 2 % of frames (my arithmetic: 64 streams ÷ ≈ 3,000 frames between gaps); ≈ +2 % launches. The fold test then compares against the two-step sequence for every family. The map path (v10.1's `map_step`) states which form it uses, under `nest.v10_0a`.

**O-2 (consistency): `guard.act_draw_no_future` contradicts the training draw.**
- EN3's implied draw, which EQ4's J-ct-a, EQ5's J-iv-a and ER6's J-tc-a train on, reads her recorded reading at frame t. It is teacher forcing by design, not a leak.
- *Repair:* split the record. (q̂, ẑ^act, ŝ) depend on frames < t only and keep `guard.act_draw_no_future`. ε in training reads **her** frame-t reading only: a new test `acts.implied_eps_scope` (perturbing his frame t, or any of her channels other than her reading at t, leaves ε bit-identical). Live ε is a random draw and passes the original test.

**O-3 (consistency): "v17 frozen; the harness changes only by a [P-ERn] fill or phase 0a's measurements, never by a new protocol member".** The ER files already need new members: the twin draw (ER1), the ghost draw (ER6), `wr.z`, `floor_reach` and a joint (absence flow, `gap_replay`) draw (ER4), a block keep flag (ER2), the gap sub-step (O-1).
- *Repair:* keep v17 frozen **for the EQ families and the first home run**, and file the ER items as **v17.1, an interface patch** with one acceptance test: `nest.v17_1` (with no ER family configured, v17.1 equals v17 bit for bit on every EQ setting). Then no ER fill can move an EQ result.

**O-4: `Family.gap_replay` sits on the wrong protocol.** ER4 is a `SecondBase`. *Repair:* move the hook to `SecondBase.forget(…, gap, Delta, dt_clock)` (ER4's own signature), keep `Family.gap_replay` optional for a future family, and draw `gap_replay` only where an owner declares a drawn form (as v17 says).

**O-5 (engineering choice owed, not an operator switch): two V2 criteria for one stage.** ER6 §3.2 (100-ms frames, lag signature at ô ± 1 against 3–10 frames, placebo) and ER2 §4.3's V2′ (10-ms native arrays, L1 at |ℓ| ≤ 50 ms in his-only spans, L2 pitch identity, L3 gate step, placebo). v10.3-4 requires one rule, fixed before R's pre-fit.
- On this angle: ô is itself unmeasured whenever M2 fails (δ = 3 fallback), and at 100 ms a leak (< 50 ms) and the fastest human responses (150–250 ms) sit one to two frames apart, inside ER6's "near" window. V2′ separates them by construction and its inputs exist (loader.py `native=True` carries the 100-Hz voice arrays, `vad` among them; `speech` per person exists).
- *Repair:* pre-register **one** removal rule in [P-ER6]'s fill before any run, and print the other's statistics beside the kept-column table (read by nothing). I would take V2′ as the removal rule and ER6's Σ_c with its placebo as the printed diagnostic, because V2′ needs no ô. Either is engineering; neither is a switch. Cost: one CPU pass over the dev split with native arrays (≈ 0.1–0.3 data-centre-equivalent; no GPU).

**O-6 (price footing): a per-frame MLP pass is launch-bound, not tensor-bound.** ER3 raises EQ6's κ̂ toward T for its second MLP_c pass; ER6 does the same for J-tc-a. Under CCEQ2 O-4 the extra pass adds launches, not tensor time. *Repair:* v17.1's tag map books a second view of a shared MLP as L unless it is **stacked into one call on 2B rows** (ER3's two views share every weight; masked LayerNorm takes a per-row mask). Stacking removes the extra launches (§5.3).

**O-7 (memory rows):** v10.3-16 has no ER rows. The owners' rows, with my corrections, are in §1.4 item 11.

**Sufficient, fair, consistent?**
- **Sufficient** for the EQ families once O-1 and O-2 are repaired; not yet for any ER family (§1.4).
- **Fair:** `fair.same_inputs` hashes one input stage for every family, so the new families compare on the same cleaned voice. Fair on κ: the one-footing column now exists; O-6 is the one footing slip. ER1 prices its lean including phase 0b (13.1) where every other block is net (12.7); I use 12.7 below.
- **Consistent:** O-1 (EQ files against v10.3-6), O-2 (EN3 against the new guard), O-3 (the freeze clause).

### 1.4 The reconciled list: what remains for v10.3.1 / v17.1 (no display changes)

1. **Gap sub-step for per-frame families** under a host branch on `sch.any_gap`; `slot.conform.gap_fold` for every family; the map path's form stated (O-1). [EQ2, EQ4, EQ5, EQ6, ER2, ER3, ER6]
2. **`ActDraw` split:** past-only head fields under `guard.act_draw_no_future`; the training ε under `acts.implied_eps_scope` (O-2). [EN3, EQ4, EQ5, ER6]
3. **Twin draw:** `ActDraw.a_tw` from a second typed reader (`form = 'need_free_twin'`) at the same ε, the twin's code built by the family (ER1's `cd_her_tw`, the read with every s ≡ 0). `W.acts.draw` runs EN3's head twice per frame (≈ +0.7 M MAC). Test `acts.twin_same_draw`. [ER1]
4. **Ghost draw:** `inp.ghost` [B, L, d_z], a truncated normal at ±ε_max from a counter-keyed generator in the iterator (Philox keyed by (seed, stream, interaction, frame); host-side, ≈ 0.1 MB per chunk), never rendered. Tests: `acts.ghost_iid` (independent of the past, the draw and the frame content) and `acts.ghost_replay_exact`. [ER6]
5. **`acts_forms` and certificates for ER1** (`allo`: cd_her reads ring records of joint moments; certificate (a) with "her-source leaves" = her act rows, or no acts) and **J-tc-a** (`draw`, certificate (a), as ER6 §5.2). [ER1, ER6]
6. **`W.keep.flags_block`** (the keep tracker scanned over a block of aux) for block-scanned families; `slot.conform.keep_flag_family` covers it. [ER2]
7. **ER4's host items:** `wr.z`; `SecondBase.forget` with gap arguments (O-4); `floor_reach` in the u map with "map only" as the only value until v17.1 draws it; a **joint draw of (absence flow, `gap_replay`)** for streams of a set holding ER4, with ER4's raising cells excluded and the restriction printed beside both rows (no default, no level chosen); the store's checkpoint log (§5.4). [ER4]
8. **One V2 removal rule fixed before R's pre-fit**, the other printed (O-5). [ER2, ER6]
9. **κ tag map** with O-6's rule; stacked two-view MLP calls as a timing-chosen variant. [ER3, ER6]
10. **Registries:** routes VP1–VP6 (ER2), TC9–TC11 (ER3), RP1–RP5 (ER4), O7-9…O7-11 (ER6), ER1's under a reserved prefix; engineering lists (ER1's r_lo, r_b, ξ_max, ε_g; ER2's H, bins, λ_r; ER3's J, bet cap, probe level; ER4's N, R, γ_u). [all ER]
11. **Memory rows** (reserved headroom with a display; owners' figures, my corrections in brackets):

    | Setting | Headroom (GiB) |
    |---|---|
    | ER1 chunk-batched | ≥ 12.9 (with acts, a per-frame loop: not given by the owner; `mem.reserved` before the acts gate) |
    | ER2 | ≥ 12 |
    | ER3 | ≥ 10 |
    | ER4 | ≥ 7.7 [≈ 5.9 with the store's checkpoint log, §5.4] |
    | J-tc-a | ≥ 9.5 |
    | EQ5 at `frame`, fp64 her block | ≈ 2.8 [≈ 2.5–2.7 if Z is saved per segment, §5.6]; passes |

12. **The [P-ERn] rows filled** from §0 and §3 of this file once each owner's 0b group passes; `nest.v17_1`.

Everything here is code and tests inside H10's allowance, except the native-array pass of item 8 (CPU).

---

## 2. Footing for prices

Set blocks net of phase 0, with R, H\*_gate and the readings cache booked once (v15's footing). Anchor 146.9; EN2 lean 20.75; g3 3.9; cache 0.75. **Updated EQ blocks from ER6:** EQ6 lean **15.7** (at +10 % for merged rows), EQ5 lean **40.8** net on the launch footing (53.4 on EQ5's FLOP footing), EQ5 gates **10.4**. EQ2 25.45 + 8.5, EQ3 19.3, EQ4 21.9 unchanged.

| ER block | Data-centre, net (central; owner's range) | Source |
|---|---|---|
| ER1 lean (no acts) | **12.7** (9.3–17.3) | ER1 §9 less 0b 0.4 |
| ER1 acts adder (J-allo-a) | 4.2 (3.0–6.0) | ER1 §9; needs item 3 |
| ER2 lean, stand-alone | **10.26** (7.7–15.0) | ER2 §7.3 |
| ER2 with EQ6 in the set (EQ6's cells borrowed) | **8.90** | ER2 §7.3 |
| ER3 adder on a set holding EQ6 | **10.4** (8–13.5); **≈ 9.5 with stacked views** (§5.3) | ER3 §10.3; this file |
| ER3 stand-alone lean | 14.35 | ER3 §10.3 |
| ER4 lean | **31.9** (20.3–51.0) | ER4 §10.3 |
| J-tc-a adder on EQ6 | **10.3** (7.5–13.9); one-seed 5.7 | ER6 §5.5 |

---

## 3. κ̂ per card for every ER block, on CCEQ2's one footing

| Block | Owner's shares | **One footing (4090 / 3090)** | L-heavy sensitivity | Note |
|---|---|---|---|---|
| ER1, chunk-batched | T 0.40, W 0.45, L 0.10, D 0.05 | **1.67 / 2.15** (reproduced) | 1.55 / 1.95 | the first new family since EQ3 whose bulk is chunk-batched; the ring read and the drive reductions are matmuls |
| ER1 with acts (per-frame loop) | T 0.25, W 0.20, L 0.50, D 0.05 | **1.29 / 1.67** (reproduced) | ≈ 1.10 / 1.30 | |
| ER2 | L 0.4, T 0.4, D 0.2 | **1.16 / 1.68** (reproduced) | ≈ 0.95 / 1.23 (L 0.7) | the block scan makes it **more** tensor-bound than filed: at T 0.6, W 0.2, D 0.2 it is ≈ 1.52 / 2.18, but then its 2.9-h run (priced from EQ6's launch-bound loop) is too high. Home hours move little either way; phase 0a decides |
| ER3 | EQ6's, raised for the second pass | filed 1.15 / 1.62; **1.10 / 1.54 on O-6's rule** | 0.97 / 1.17 | |
| ER4 | L 0.53, T 0.25, W 0.17, other 0.05 | **1.26 / 1.64** (reproduced) | 1.11 / 1.31 | |
| J-tc-a | EQ6's + act head | filed 1.15 / 1.55; **≈ 1.15 / 1.61** (EQ6's body at 1.10 / 1.54, the act head at EQ2's 1.34 / 1.85, share ≈ 0.23) | ≈ 1.00 / 1.22 | |
| EQ5 (ER6) | fp64 at its time share | 1.25 / 1.65 | 1.11 / 1.36 | |
| EQ6 (ER6) | — | 1.10 / 1.54 | 0.97 / 1.17 | |

**Home hours per block (one footing):** ER1 12.7 → 21.2 h (0.88 d) on a 4090, 27.3 h (1.14 d) on a 3090; acts adder 5.4 / 7.0 h. ER2 10.26 → 11.9 / 17.2 h (8.90 → 10.3 / 15.0 h). ER3 adder 10.4 → 11.4 / 16.0 h (≈ 9.5 → 10.5 / 14.6 h). ER4 31.9 → 40.2 h (1.68 d) / 52.3 h (2.18 d). J-tc-a 10.3 → 11.8 / 16.6 h. EQ5 lean 40.8 → 51.0 / 67.3 h; gates 10.4 → 13.0 / 17.2 h. EQ6 15.7 → 17.3 / 24.2 h. **Phase 0a's `perf.block_profile` replaces every figure.**

---

## 4. ER2's inputs are present in the data (verified from the code; no data opened)

| ER2 needs | In the data? | Where (code only) |
|---|---|---|
| live voice activity as an input | **yes**: `voice[:, 3]` = `vad_live`, the live energy VAD share per 100-ms bin | loader.py `VOICE_COLS`; `participant()` bins `v["vad"]` from the 100-Hz voice arrays |
| per-person speech target | **yes**: `speech[N]` = released VAD ∪ timed words (D154), boolean per frame; `vad[N]` released VAD only | loader.py `participant()`; words.py `speech_frames` |
| native 100-Hz arrays for V2′ | **yes**, with `native=True`: every 100-Hz voice array per window (`energy_db`, `vad`, `voiced`, `f0_semitones`, BU, r, q, BRE, a_on), SwiftF0 frames, words | loader.py `_slice_native` |
| `turns` (never read by ER2) | present, pair-level (who, floor, silence_kind, bc_a, bc_b) | words.py `turns`; ER2's `vap.no_turn_fields` keeps them out |

**Three facts that bear on training (each with a repair):**
- **The live VAD agrees with Silero 0.79–0.91 per file** (research/data-prep/README.md §2). The target is VAD ∪ words, the input the energy VAD, as the spec's M5 advises. *Label:* bin-level L_VAP has an input-label disagreement floor; print L_read's balanced accuracy per vendor as an alive check.
- **Empty transcripts on 0–14 % of files by vendor** (same table): there `speech` is the released VAD alone. *Repair:* stratify L_VAP reports by `has_words`.
- **V2 can remove `vad_live` on a vendor** (it is one of the nine voice columns). On that vendor ER2's voice-activity input reaches the state only through what R reads from the remaining channels. *Repair:* print "`vad_live` removed" per vendor beside every L_VAP result, and report L_VAP per vendor never pooled across a removal; the target is untouched (labels are not features).

Under `strong`, ER2's realised outcome ŷ is **her reading**, σ(w_vᵀx) on R's 49-d code, not the raw VAD. Whether R's frozen body map keeps a 1-bit voice activity per frame is not known before phase 0a. *Repair:* a pre-registered alive condition: if L_read's balanced accuracy on dev is below a fixed bar (say 0.75), the memory's writes are labelled "written from a weak reading" and the no-memory corner is the reported result.

---

## 5. Per design: stability on 100-ms windows, gaps, objections with repairs, price per card

### 5.1 ER1: a satiable body whose satisfiers are learned

**Strongest form.** Eight bounded variables per seat on a positive-rate diagonal scan (Mamba's zero-order hold with A = −(k + ℓ)), one intake map used both to fill the body and to price every remembered moment, and a read whose bias toward any record is provably in [0, Ψ(ĥ)], concave and saturating in the outcome, and **exactly zero at satiation for every parameter value** (P0–P5). ϑ_N gets a site by construction. On this angle it is the cheapest new state to train per GPU-hour of content: chunk-batched, ≥ 12.9 GiB headroom, a lean of 12.7.

**Trains stably on 100-ms windows?** The body yes (convex combination; h ∈ (0, 1) for any Δt; fp32 with TF32 off; compensated adds). The drive needs three repairs:
- **ER1-T1: the drive's gradient at exact satiation.** Ψ = (Σ_v (ω_v u_v)⁴)^{1/2}. If written with an explicit square root, autograd gives ∞ · 0 = NaN at Σ = 0, which is exactly the state P1 is about (every coordinate past its level). *Repair (value unchanged, P1 kept bit for bit):* a zero-safe form, `Ψ = where(S > 0, sqrt(where(S > 0, S, 1)), 0)` with S = Σ(ωu)⁴, for both Ψ terms; test `allo.psi_grad_finite` at satiated and near-satiated states in fp32.
- **ER1-T2: the gradient leak cannot revive a satiated variable.** ∂Ψ/∂u_v = 2ω_v⁴u_v³/Ψ, which is 0 at u_v = 0. The leak ε_g on [·]₊'s backward multiplies that zero, so a variable that sits above θ_v on every frame gets **no** gradient to θ_v, ω_v, τ_{a,v}, τ_{c,v} or to its rows of MLP_k and MLP_ℓ through s. (h feeds nothing but s.) ER1's alive check would print "always satiated" but nothing could move it back. *Repair (a training device; values unchanged):* a straight-through surrogate in the backward only, replacing u_v by softplus_β(θ_v − ĥ_v)/β inside ∂Ψ/∂ĥ (β pre-registered, say 20), so a variable near its level still feels the drive's slope. Test: `allo.surrogate_forward_equal` (forward bit-equal) and the drift of θ − ĥ printed (as ER1 already plans).
- **ER1-T3: a small-signal start.** At initialisation β_j = 0.1 and Ψ ≤ ‖ω ⊙ θ‖₄² = 0.45² · √8 ≈ 0.57, so the need bias moves a logit by at most ≈ 0.06. Every body parameter learns only through β·∂s, about ten times slower than the read. *Repair (engineering, pre-registered, never by loss):* a per-group learning-rate multiplier for {MLP_k, MLP_ℓ, θ̃, ω̃, τ̃} (×10), or β initialised at 1; check `allo.body_grad_share` (the body's share of the global gradient norm, logged) at the gate.

**Across gaps.** Exact by construction: the step is affine in h, so ER5's fold composes it (`allo.clock_row`). Under "moves" the body relaxes toward the gap's h*; under "only fades" it is held. MLP_ℓ reads the gap flag, so what an absence does to load is learned only on synthetic gaps (label carried). Rates slower than the 5-minute window are set by initialisation and the rate bound (ER1's own label).

**Memory.** ≥ 12.9 GiB (chunk-batched). With acts the family runs as a per-frame loop at L = 1 with `ckpt_every = 50`; the 601-record read and drive reductions per frame are then saved per segment. *Repair:* `mem.reserved` before the acts gate; named fallback 25-frame segments.

**Objection ER1-T4 (implementability): the acts path needs v17.1's twin draw** (§1.4 item 3). Until then ϑ_N has a site with an identically zero argument (ER1 says so).

**Price.** Lean 12.7 net: **4090 ≈ 21 h (0.9 day); 3090 ≈ 27 h (1.1 days)**; at κ 1.3 / 1.6 / 2.0, 0.69 / 0.85 / 1.06 days. Acts adder 4.2 (5.4 / 7.0 h). The per-frame acts loop is priced like EQ6's run (≈ 3.5 h per full run), which is plausible.

### 5.2 ER2: voice-activity projection as her timing state

**Strongest form.** The field's own self-supervised objective (a 256-way joint projection of both persons' voice activity over four bins in the next 2 s) on a gated linear recurrence, plus a dyad fast weight written by exactly one cross-entropy gradient step at the moment the label exists (21 frames later). It is the shortest new line in the round, the only one shorter than its nearest line, its inputs and targets exist (§4), and its training graph is two linear recurrences and batched heads: 29 block steps per chunk instead of 600 frame steps.

**Trains stably?** Mostly; the 256-way softmax in fp32 with a population head is the field's standard setting. Two points:
- **ER2-T1: the write's step size is unbounded through U_r.** The write is −m_s ∇_M CE. A fixed-step gradient on cross-entropy is stable only while m_s · ‖k‖² · λ_max(U_rᵀU_r) · ½ stays below about 2 (the CE Hessian in the logits is at most ½). ‖k‖ = 1 and m_s ≤ ς, but U_r (50 × 256, tied to the read) is unconstrained, so a growing class embedding turns the fast weight into an oscillating one across writes. *Repair (where-list, parameter-only):* column-normalise U_r, or scale the write by 1/max(1, ‖U_r‖₂²) (a parameter-only factor); test `vap.write_stable` (on random states, the tilt's CE after a write never exceeds its CE before by more than tolerance when ŷ is fixed).
- **ER2-T2: the gap step** (O-1). ER2's step zeroes the input on a gap-flagged frame (`live = (1 − sch.gap)`), which under folding is a real frame. *Repair:* the gap sub-step (decay of h by e^{−κ_u(Δ)·softplus(b_a)}, M's decay, ring frozen), then the frame step; `slot.conform.gap_fold`.

**The block scan is correct.** The write at t uses π_s, k_s, m_s with s = t − 21, all from the previous block; the realised class ŷ_s needs her readings over s + 1 … t − 1, which depend on inputs only (w_v on x), so they are computed for the whole chunk up front; h is one scan over the chunk because a reads inputs only. Per block: M's scan stores 21 × [B, 32, 50] ≈ 8.6 MB. The one missing piece is the keep flag inside the block run (§1.4 item 6).

**Across gaps.** h and M decay by the clocked rate; no outcome is ever paired across a gap (pending windows dropped). The rate is learned on synthetic gaps only (label). With the floor at none and the pull off, the tilt returns to the population head's projection.

**Memory.** ≥ 12 GiB (logits and softmax ≈ 0.12 GB with backward; E's windows ≈ 0.2 GB). Passes.

**Objection ER2-T3: V2 against the projection's input** (§4): print `vad_live` removals per vendor; never pool L_VAP across them.

**Price.** Lean 10.26 net (8.90 with EQ6 in the set): **4090 ≈ 12 h (0.5 day); 3090 ≈ 17 h (0.7 day)**. Its run of 2.9 is EQ6's launch-bound run less 5 %; with the block scan it is likely lower, and its κ̂ higher (§3). Phase 0a decides; the home hours are robust to the swap.

### 5.3 ER3: an e-process of contingency

**Strongest form.** EQ6's table and clocks, plus a bank of 64 log-wealths whose increments are exponential-tilt likelihood ratios of his next outcome against his **null** law, formed from a view of the table with her actual-change entries masked. Validity (E[e^𝓜] bounded under H₀) holds **for every parameter value, every keep weight and every (pull, floor) cell**, which closes EQ6-m2 by construction. The bank is 64 fp64 numbers per stream and costs ≈ 3.5 k MAC per frame.

**Trains stably?** The bank's recursion is benign: ∂𝓜_t/∂𝓜_{t−1} = ã e^𝓜/(ω + ã e^𝓜) ∈ (0, 1), so the gradient through the decayed Shiryaev–Roberts sum never explodes; the increment is bounded (|g| < 8 nats); fp64 `logaddexp`. The learned null law is trained by EQ6's exact per-frame likelihood on h^χ, which is the right term. Three points:
- **ER3-T1: the decoder reads raw log-wealth.** Under an alternative, 𝓜 grows roughly linearly until the forgetting balances it. The slow bettors start at a 3-day half-life, which Seamless's minutes-long interactions cannot teach (ã ≈ 1 on every lived frame), so a slow log-wealth reaches values live (months) far outside its training range: an input-scale shift on Π. *Repair (validity untouched; read only):* Π reads a bounded transform of the bank, e.g. tanh(𝓜/m₀) with m₀ fixed (say 10 nats), or a LayerNorm over the 64 entries; label "the slow bettors' forgetting is set by initialisation on Seamless".
- **ER3-T2: the second MLP_c pass** (O-6). The two views share every weight. *Repair:* one call on 2B rows with a per-row mask in mLN. That removes most of the ×1.20 run factor: ≈ ×1.08, so a run is ≈ 3.8 h (not 4.2) and the adder ≈ 9.5 (not 10.4). `slot.conform.two_view_stack` checks the outputs equal the two-call form.
- **ER3-T3: in-sample optimism, stated by the owner,** has a training consequence: the decoder learns to read a bank whose growth on training streams is biased upward. *Repair:* the null-drift probe (ER3 §4) also run on **training** streams and printed beside dev, so the train/dev gap of the bank's growth is visible.

**Across gaps.** The table fades as EQ6's; the bank fades toward log ω (a fresh start), no bet on gap frames. The gap is "one absence step" (O-1 repair applies).

**Memory.** ≥ 10 GiB (J-tc-inn's peak + 0.4 GiB for the second view). Passes.

**Price.** Adder 10.4 on a set holding EQ6 (≈ 9.5 stacked): **4090 ≈ 11 h; 3090 ≈ 16 h** (≈ 0.5 / 0.7 day). Stand-alone lean 14.35.

### 5.4 ER4: replay as the write

**Strongest form.** One write path, and it is replay: every frame, a learned query plus a learned state tag selects up to 16 items (living is replay at age 0) and writes a χ-weighted delta step into a linear map per person, provably non-expansive at every level (`rp.contraction`); the store keeps what keeps being replayed. It is the only state in the record that trains replay and makes S6's tag lesion a booked contrast.

**Trains stably?** The write, yes (Σχ ≤ ρ ≤ 1, η < 1; eigenvalues of I − P in [0, 1]). Three points:
- **ER4-T1: stored latents are encoded under an earlier θ.** Each item keeps c^w (the host context at birth) and z (code° at birth) from the θ of its birth; only the projections Θ_K, W_τ, Θ_φ are re-applied per chunk. A training life spans many chunks (4–40 interactions), so a replayed item may be hundreds of optimiser steps old, and its key is the current projection of a stale representation, while the query comes from the current host. Early in training, with the host moving fast, this mismatches keys and queries systematically. *Repair (a training device, engineering, pre-registered):* warm-start the host from the anchor checkpoint and hold its context network at a reduced learning rate (e.g. ×0.1) for ER4's gate and run; log `rp.key_drift` (cosine between an item's key from its stored latent and from a recomputed latent, on a probe set of items whose inputs are kept). Live, θ is frozen and the issue does not arise (label beside §17's).
- **ER4-T2: the store under activation checkpointing.** The store changes every frame (insertions, evictions, use). Recomputing a 25-frame segment needs the store **as it was at the segment's start**; with eviction in place, the overwritten items are gone. ER4 says "the store is not differentiated across checkpoints", which keeps gradients right but does not say how the forward is replayed. *Repair:* a per-chunk **overwrite log** (≤ 14 slots × 3,061 B per frame per stream: ≈ 25.7 MB per stream per chunk, ≈ 1.6 GiB reserved at B = 64), or an append-only buffer of N + 8,400 slots compacted once per chunk. Headroom 7.7 → **≈ 5.9 GiB**; still passes. Test `rp.recompute_equal` (segment recompute equals the forward bit for bit).
- **ER4-T3: per-frame hard selection.** top-R over N + 14 items and top^u_N eviction each frame are launch-bound (`topk` on [64, 4,110]); gradient only through the 16 selected. That is standard (prioritised replay); the risk is the price, which is wide: 20.3–51.0.

**Across gaps.** The map decays exactly in Δt; the store is held; replay over the absence only at a `gap_replay` budget above 0, its amount learned on synthetic gaps only (ER4's labels). Under folding, steps 1–3 run at the start of the first post-gap frame (ER4 states this correctly; it needs the `SecondBase` hook of O-4).

**Implementability.** Three host items and a joint row draw (§1.4 item 7).

**Price.** Lean 31.9: **4090 ≈ 40 h (1.7 days); 3090 ≈ 52 h (2.2 days)**; L-heavy 35 / 42 h. The basis (EO2's line-only memory × a step ratio of 0.9–1.25) is the least certain of the round; `perf.block_profile` on a 64 × 600 chunk with N = 4,096 should run before any set holds it.

### 5.5 ER5: see §1.

### 5.6 ER6: one guard, three files, and J-tc-a

**Strongest form.** EQ5 closed: the population prior partialled by its Schur complement (T3 exact; the private check moves Γ♭ by 3·10⁻¹⁵ against 0.94), the fp64 her block with tol₀ = 10⁻⁵, the exact envelope gradient whose derivative is the same with the stop-gradient honoured or transparent (so the training gradient and the guard's JVP agree), and a launch-footing price (40.8 net). EQ4 closed with V1's fit spans, a placebo-backed V2 and the bound test. EQ6 closed with the `[:B]` fix and chunk-aligned windows. J-tc-a: a draw row and a **ghost** row of identical law, one-way by an eight-step induction, so its contrast is null-centred under randomisation with no calibration assumption.

**Trains stably?**
- **EQ5 at `frame` with the fp64 her block:** ≈ 2.8 GiB headroom passes, but it is three uncertain subtractions deep (6.9 − 2.9 − 1.2). ER6's Z factor (fp64, 28 × 96 × 48 per tick) adds ≈ 66 MB per tick per batch; if saved per 25-frame segment, ≈ 0.1–0.3 GiB: **≈ 2.5–2.7 GiB**, still above 1.8. ER6's pre-registered order (10-frame segments, then fp32 at 10⁻⁴) is the right fallback; keep it. On a 3090 the fp64 potrf at `frame` is ≈ 1 s per 64 × 600 step (CCEQ2 §6), so the first gate is slower there; price it (+0.6–1.5 home h).
- **ER6-T1 (training against live in J-tc-a).** In training, ε is EN3's implied draw (her recorded deviation), so the draw rows carry her recorded changes; the ghost rows are noise. Live, the draw is randomised. His law (read from h, which reads 𝓗) is therefore trained on draw rows that are informative and served draw rows that are placebo-like. *Repair:* an evaluation lesion `tc.draw_as_ghost` (his forecast with the draw rows replaced by ghost rows on dev, read by nothing) printed beside every J-tc-a result: it measures how much his forecast leans on the training-time draw rows. Label: "on Seamless the draw rows are her recorded changes through the act head; live they are randomised".
- **ER6-T2 (implementability):** the ghost needs v17.1's counter-keyed generator (§1.4 item 4); `W.ghost` inside the step would need a per-element keyed RNG on GPU, which the host-side precompute avoids.
- **ER6-T3:** O-2's split of `guard.act_draw_no_future` is needed for J-tc-a's draw in training.

**Across gaps.** J-tc-a: EQ6's (only fades; ages reset; no draw on gap frames); the gap step needs O-1's sub-step.

**Memory.** J-tc-a ≥ 9.5 GiB; EQ6 ≥ 11 with chunk-aligned rows; EQ4 ≥ 13; EQ5 above.

**Price.** EQ6 15.7 (17.3 / 24.2 h); J-tc-a adder 10.3 (11.8 / 16.6 h); EQ5 lean 40.8 (51 / 67 h), gates 10.4 (13 / 17 h); EQ4 21.9 unchanged.

---

## 6. Most promising and boldest (on this angle)

- **Most promising: ER2.** It is the only design this round that got shorter (−35.5 % against EQ6). Its objective is the field's own and is known to train in that field, and its inputs and targets exist in the loader as filed (§4). Its training graph is two linear recurrences and batched heads (a 21-frame block scan), it fits with ≥ 12 GiB, and it costs 8.9–10.3 data-centre GPU-h. Its two stability items (U_r's step bound; the gap sub-step) are one-line code repairs, and its one data risk (V2 removing `vad_live` on a vendor) is printable.
- **Boldest: ER4.** Replay as the only write, retention by use alone, a 12-MB store per stream whose items were encoded under earlier parameters, hard per-frame selection, and the widest price in the round (20–51). If it trains, it is the only state that makes S6's claim measurable; it also carries the most implementation risk (§5.4).
- **Beside them (price facts, not picks):** ER1 is the cheapest per unit of new Principle (Principle 6 and ϑ_N's site for 12.7, chunk-batched), once its zero-safe drive and backward surrogate are in. ER3 and J-tc-a are cheap adders on any set holding EQ6.

---

## 7. Joins and special cases (each at most three equations)

| Join | Lines | Count | On this angle | Price adder (data-centre) |
|---|---|---|---|---|
| **J-rb (ER4 ⊕ ER1's body): need-weighted replay.** (1) ER1's body (1·h); (2) one tuple: ER4's store and replay write, with β·s_{j,t} (ER1's incentive of item j, P2-bounded) added inside χ's logit; (3) ER4's read | 3 | ≈ 760 R sym. (my estimate; for CCER1) | the body is a chunk prepass (its rates read x only); s per candidate is ≈ 0.07 M MAC per frame on 4,110 items × 8; selection stays per-frame. Satiation then makes replay need-free exactly (P1). Gives replay a "need" term without a value (Mattar and Daw's need, satiable) | ≈ ER4 + 3–5 |
| **J-tc-ae (ER3's bank on J-tc-a's rows).** The increment compares his outcome's likelihood under the draw trace and the ghost trace: g = log(2q(o•|draw)/(q(o•|draw) + q(o•|ghost))). Under randomisation the two traces are exchangeable given the past and his outcome, so E[e^g] = 1 exactly, **with no null law to calibrate** | 3 | ≈ 1,150 R wr. (estimate) | adds 64 fp64 numbers and ≈ 4 k MAC per frame to J-tc-a; validity holds live only (in training the draw is implied, ER6-T1), label | ≈ J-tc-a + 1 |
| **J-vp-v (ER2 on the shared stage, V2′ as its removal rule)** | 3 (no line change) | 464 | as J-tc-inn-v last round: one input stage for every family | ≈ 0 (CPU stage) |
| **J-allo-a (ER1 with acts)** | 3 (no line change; â − â^tw takes a value) | 447 / 526 | needs §1.4 item 3; per-frame loop | +4.2 |
| **Refused** | | | ER2's M as a second state beside EQ6's table (two states, four lines); ER4's store under EQ2's span step (two write rules); ER3's bank on EQ4's table (EQ4 has no per-person law, so the bank has no null to centre on: not valid); ER1's body inside J-tc-a (four lines) | — |

**Special cases:**
- ER2 at M ≡ M₀ (no write) is a VAP head on a gated linear recurrence (its decisive corner).
- ER1 at β ≡ 0 is the need-free twin, **and its body then receives no gradient at all** (h feeds only s): label beside the twin baseline that its body is untrained there.
- ER3 with λ_G = 0 and the bank unread is J-tc-inn with the table's decay read from h^χ (not identical to EQ6's J-tc-inn).
- ER4's age-0 corner is a per-frame delta-rule (LMS) linear map.
- ER6's EQ4, EQ5, EQ6 equal their EQ forms token for token; J-tc-a with the draw rows zeroed is EQ6 main on a 27-row table with the marks timed by S^χ.

---

## 8. The EQ critics' home sets, re-summed with the ER figures (none ranked)

Arithmetic in sets.py. V-labels are ER5 B.1's. **Changes from B.1:** EQ6 at ER6's 15.7 (was 14.96); EQ5's gates at ER6's 10.4 on the launch footing (was 14.3 on EQ5's FLOP footing). Per-card columns on §3's one footing. Data-centre central; home days at κ 1.3 / 1.6 / 2.0.

| Set (critics who named it) | Blocks | Data-centre | Home days at κ 1.3 / 1.6 / 2.0 | 4090: h; days | 3090: h; days | L-heavy days 4090 / 3090 |
|---|---|---|---|---|---|---|
| V1 (CCEQ1 P1; CCEQ2 K1) | anchor, EN2, EQ2 memory + acts | **201.60** | 10.92 / 13.44 / 16.80 | 281; 11.7 | 370; 15.4 | 9.3 / 10.8 |
| V2 (CCEQ1 P2) | V1 + EQ6 + cache | **218.05** | 11.81 / 14.54 / 18.17 | 300; 12.5 | 396; 16.5 | 9.9 / 11.7 |
| V3 (CCEQ1 P3) | V1 + EQ3 | **220.90** | 11.97 / 14.73 / 18.41 | 312; 13.0 | 417; 17.4 | 10.5 / 12.6 |
| V4 (CCEQ2 K2) | anchor, EN2, EQ6 + cache | **184.10** | 9.97 / 12.27 / 15.34 | 257; 10.7 | 339; 14.1 | 8.4 / 9.9 |
| V5 (CCEQ2 K3) | anchor, EN2, EQ2 memory, EQ6 + cache | **209.55** | 11.35 / 13.97 / 17.46 | 288; 12.0 | 381; 15.9 | 9.6 / 11.2 |
| V6 (CCEQ3) | anchor, EN2, EQ6 + cache, g3 | **188.00** | 10.18 / 12.53 / 15.67 | 262; 10.9 | 347; 14.4 | 8.6 / 10.1 |
| V7 (CCEQ3 variant) | V6 + EQ5 gates (launch) | **198.40** | 10.75 / 13.23 / 16.53 | 275; 11.5 | 364; 15.2 | 9.1 / 10.7 |
| V8 (CCEQ3 variant) | anchor, EN2, EQ4 + cache, g3 | **194.20** | 10.52 / 12.95 / 16.18 | 269; 11.2 | 353; 14.7 | 8.9 / 10.5 |
| V9 (CCEQ3 variant) | V6 + EQ2 memory + acts | **221.95** | 12.02 / 14.80 / 18.50 | 305; 12.7 | 404; 16.8 | 10.1 / 11.9 |

**Each ER block added to the smallest set holding what it needs** (prices beside, not proposals):

| Set | Data-centre | Home days at κ 1.3 / 1.6 / 2.0 | 4090: h; days | 3090: h; days |
|---|---|---|---|---|
| V4 + ER1 | 196.80 | 10.66 / 13.12 / 16.40 | 278; 11.6 | 367; 15.3 |
| V4 + ER2 (EQ6's cells borrowed) | 193.00 | 10.45 / 12.87 / 16.08 | 267; 11.1 | 354; 14.8 |
| V4 + ER3 | 194.50 | 10.54 / 12.97 / 16.21 | 268; 11.2 | 355; 14.8 |
| V4 + J-tc-a | 194.40 | 10.53 / 12.96 / 16.20 | 269; 11.2 | 356; 14.8 |
| anchor + EN2 + ER4 | 199.55 | 10.81 / 13.30 / 16.63 | 278; 11.6 | 366; 15.2 |
| V4 + ER4 | 216.00 | 11.70 / 14.40 / 18.00 | 297; 12.4 | 392; 16.3 |

**Reading the tables (facts, no ranking):**
- The nine critics' sets take **12.27–14.80 days at κ 1.6**, **10.7–13.0 days on a 4090** and **14.1–17.4 days on a 3090** on the one footing; under the L-heavy sensitivity 8.4–10.5 and 9.9–12.6 days.
- ER6's EQ6 figure adds +0.74 to every set holding EQ6 (≤ 0.05 day); its launch-footing EQ5 gates take 3.9 off V7.
- **Each ER block adds 0.5–0.9 day on a 4090 except ER4 (1.7 days).** The anchor still dominates every sum.
- The O-1 gap sub-step adds ≈ 2 % to per-frame blocks (≤ 0.1 day per set); ER4's store log and ER3's stacked views move their own blocks only (§5).

---

## 9. For the home desktop (proposed, not decided; the final training set is the operator's)

From all rounds since EA, on this angle (codable on v10.3 / v17.1 with the fewest new items, stable on 100-ms windows once the repairs above are in, fitting the card in every stage), I propose three designs go forward on the shared base (the v10.x map family with EH2 plus EN2 lean): **EQ6** (J-tc, with J-tc-inn's gate cell; ER6's fixes), **ER2** (J-vp, with ER2-T1 and the gap sub-step), and **ER1** (the satiable body without acts, with ER1-T1 to T3). EQ6 is the cheapest per-frame family and ER2 borrows its equal-state cells; ER1 is chunk-batched and is the first state of the form Principles 2 and 6 ask for. Each set below is priced; **none is ranked; which set is trained is the operator's.**

| Set (not a ranking) | Designs | Data-centre central | Home days at κ 1.3 / 1.6 / 2.0 | 4090 days (one footing; L-heavy) | 3090 days (one footing; L-heavy) |
|---|---|---|---|---|---|
| **L1** | base + EQ6 + cache + ER2 | 193.00 | 10.45 / 12.87 / 16.08 | 11.1; 8.8 | 14.8; 10.4 |
| **L2** | base + EQ6 + cache + ER1 | 196.80 | 10.66 / 13.12 / 16.40 | 11.6; 9.3 | 15.3; 11.0 |
| **L3** | base + EQ6 + cache + ER1 + ER2 | 205.70 | 11.14 / 13.71 / 17.14 | 12.0; 9.6 | 15.9; 11.4 |

- **Adders for anyone composing another set** (data-centre net; 4090 / 3090 hours): EQ2 memory 25.45 and acts 8.5 (31.6 + 11.4 / 41.2 + 15.7); EQ3 19.3 (31 / 47); EQ4 21.9 (24 / 31); EQ5 lean 40.8 (51 / 67) or gates 10.4 (13 / 17); ER1 acts 4.2 (5.4 / 7.0, needs v17.1's twin); ER3 10.4 (≈ 9.5 stacked) (11.4 / 16.0); J-tc-a 10.3 (11.8 / 16.6); ER4 31.9 (40 / 52); g3 3.9; the voice-masked cache +0.75 if a voice rule fires.
- **What each prerequisite costs before any of these runs:** v10.3's items as filed, plus §1.4's v17.1 list (code and tests inside H10's allowance) and the native-array CPU pass for the V2 rule (≈ 0.1–0.3 data-centre-equivalent, no GPU).
- **What these sets do not train:** her acts (EQ2, J-ct-a, J-tc-a or J-allo-a would); ϑ_N with an argument (needs J-allo-a); replay (ER4); EQ3's spectrum; EQ5 beyond its gates.

---

## 10. Slots for round ES (a deepening round)

### Six designers (if ES starts before 2026-12-23 03:00 KST)

| Slot | Deepens | Task |
|---|---|---|
| **ES1** | ER5 | **v10.3.1 and harness v17.1:** §1.4's twelve items as code and tests (gap sub-step for per-frame families and the map path's stated form; the `ActDraw` split; twin and ghost draws; block keep flags; ER4's host items and joint row draw; one V2 rule fixed; the κ rule for second views); [P-ER1]–[P-ER4] and [P-ER6] filled from the owners' files; `nest.v17_1`; the critics' sets re-summed with ER blocks, none ranked |
| **ES2** | ER1 | **The satiable body, run-ready:** the zero-safe drive, the backward surrogate for satiated variables, the body's learning-rate group, J-allo-a written and counted on v17.1's twin draw, its per-frame memory row; the alive conditions pre-registered per variable |
| **ES3** | ER2 | **J-vp, run-ready:** U_r's step bound, the gap sub-step, the block keep flag, the alive condition on her reading, `vad_live` removal per vendor; the block scan priced on a chunk-batched footing beside the filed one |
| **ES4** | ER3 + ER6 | **The bank, run-ready, and J-tc-ae:** the bounded read of the bank, stacked views, the training-stream null-drift probe; J-tc-ae (the draw-against-ghost e-process) in three lines, counted and priced, with what its live-only validity means on Seamless |
| **ES5** | ER4 | **Replay, run-ready:** the store's overwrite log and recompute test, the stale-latent repair and `rp.key_drift`, a narrowed price from a stated basis; J-rb (need-weighted replay) in three lines, counted |
| **ES6** | ER6 (EQ5, EQ6, J-tc-a) | **The guarded acts line, run-ready:** J-tc-a's training-against-live lesion, the ghost from the iterator, EQ5's first gate memory plan on both cards with the Z factor, EQ6's gap sub-step |

### Two designers, one critic (if ES starts after 2026-12-23 03:00 KST)

| Slot | Kind | Task |
|---|---|---|
| **ES-a** | deepen ER5 | v10.3.1 / v17.1: §1.4's items that block phase 0b first (the gap sub-step, the `ActDraw` split, one V2 rule), then the twin and ghost draws, then [P-ER1] and [P-ER2] filled |
| **ES-b** | deepen ER2, or the operator's choice among ER1–ER4 (else ER2) | the chosen line made run-ready on v17.1, with its stability repairs from this file, priced per card on §3's footing |

The single critic covers mathematics, trainability and the standing checklist together.

---

No experiments, training or simulations were run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
