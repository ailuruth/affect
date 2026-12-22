# Critic CCET2, round ET: trainability and implementability on the home card

Critic CCET2, round ET, 2026-12-22. My angle is the CCET2 row of the brief's Critique table:
- whether ET1 (code base v10.5, harness v19) can be coded directly with every hosted setting and fits a 24-GB card with headroom;
- whether each ET operation trains stably on Seamless's 100-ms windows, what it learns across gaps, and what it costs in both hardware classes;
- whether ET1's harness part is sufficient, fair and consistent with the files as written.

**Read for this file:** op-round-ET/00-brief.md (its Critique section is my brief); problem-core-operation.md (the decision of 2026-12-21, last section); brief.md at the repository root (there is no research/mechanism/brief.md); the top of report.md (the summary, the open list with its context notes, Report 144); critic-CCES1.md, critic-CCES2.md and critic-CCES3.md; ET1–ET6 in every section that touches counts, interfaces, gaps, stability, memory and price; ES1–ES6 where an ET file points to them; critic-CCEQ2.md's κ table (for EQ4's and EQ2's act-head figures).

No data, loader output or data-prep file was opened. Shapes are the ones the ES and ET files quote, which CCER2 and CCES2 checked against loader.py's code.

**Terms (as CCES2):** *data-centre* = A100-80G-class GPU-h. *Home* = one 24-GB card; home h = data-centre GPU-h × κ at κ 1.3 / 1.6 / 2.0 (central 1.6); days = home h ÷ 24. The **4090 / 3090** columns use per-block κ̂ on **CCEQ2's one footing** (EQ1's type priors × each owner's time shares). Memory rule: headroom ≥ 1.8 GiB with a display, ≥ 2.0 headless, now read at device level (v10.5-15). **Sensitivities beside, not in, the central figure** (CCES2's and ET1's convention; §3 re-books ET4 on it).

My private arithmetic is in /tmp/claude-0/CCET2/: sets.py (sums), and a few lines of numpy for one initialisation norm. **None of it is evidence.**

---

## 0. Equation count first, and longer or shorter than the ES parent

Figures are the designers' own count tables on CCEH1's script; CCET1 owns the recount.

| Design | Lines | Main count (weak / R sym. / R wr.) | ES parent (same footing) | **Change** |
|---|---|---|---|---|
| **ET1** v10.5 + harness v19 | 3 per setting (2 in the chain primary) | **2,954** over 28 blocks, byte-identical | ES1 (v10.4) 2,954 | **same (0 %)** |
| **ET2** satiable body final, J-allo-a frozen | 3 | — / **468 / 547**; J-allo-a hosted 468 / 547 (525 / 604 with draws written) | ES2 468 / 547 | **same (0 %)**; every repair is in the backward, the storage layout, the harness or a label |
| **ET3** replay's need join final | 3 per setting | main **461 / 461**; **J-rp-hq·𝒮 749 / 828**; compact display or shared port 744 / 823 | ES5 main 461; ES5's J-rp-hq 698 / 777 | **main same; join longer +51 (+7.3 % / +6.6 %)**: 𝒮 defined once and called twice (+44), the per-window port (+7). CCES3's estimate was +20 |
| **ET4** J-tc-a-e frozen | 3 per setting | **E 1,156 / 1,176 / 1,259**; H 917 / 937 / 1,020; I 916 / 936 / 1,019; arm `perm` 1,248 / 1,268 / 1,351 | ES4 E 1,122 / 1,142 / 1,225; ES6 J-tc-a 942 / 962 / 1,045; ES4 I 889 / 909 / 992 | **E longer +34 (+3.0 %)**, still the longest main setting in the record; **H shorter −25 (−2.7 %)** than ES6's J-tc-a; I longer +27 (+3.0 %) |
| **ET5** turn-taking final | 3 | **J-vp 372 / 392 / 475**; **J-vp-n 645 / 665 / 748**; J-vp-tc·c 869 / 889 / 972 | ES3 372 / 392 / 475; CCES1's J-vp-n estimate ≈ 600 / 620 / 700 | **J-vp same (0 %)** (the centred clip reorders symbols at 0 tokens); J-vp-n is new and +45 over its estimate (𝒮 and ĝ displayed) |
| **ET6** act lines under one contract | 3 per line | **J-tc-a 942 / 962 / 1,045**; J-ct-ag 626 / 705; J-iv-a 713 / 792; J-ta″ 644 / 723; option `fd` +11 | ES6 and the EQ act lines, same footing | **same (0 %)** for every first-wave line |

**Verdict on the count.** Every design stays at three lines per setting. Four of six main settings are unchanged to the token (ET1, ET2, ET5's J-vp, ET6). Two grew: ET3's join (+7.3 %) and ET4's E (+3.0 %). One setting got shorter: ET4's H (−2.7 % on ES6's J-tc-a, by the generic three-view form). **No repair in this file adds a line or a displayed token.**

**Out:** none. Every objection below has a repair that keeps its design at three lines, learned and unnamed.

---

## 1. ET1: code base v10.5 and harness v19

### 1.1 Strongest form

ET1 turns the round's thirty-odd ES objections into code, tests and labels with no display change. The parts that matter on this angle:
- **Value coverage beside tangent coverage**, with every threshold, comparison and selection forced through one registered module `num.hard`, and `guard.hard_exercised` failing loudly on a downstream hard site that no resample crossed. This closes CCES1's serious objection in the right way: a value test sees through hard steps, and the registry makes the set of hard steps finite and auditable.
- **The reference gap sub-step for act families** (the family's own `step` on an absence row, the draw re-formed, the tracker advanced, pair rows broadcast), with `gap_fold` on `run_chunk` too. This repairs CCES2's O-1 exactly as ES6 §7.1 wrote it.
- **The ghost tensor with the law per regime**, `SgT` with `generate_vmap_rule` and a non-view forward, `GroupSpec`, `inits` with `rp.body_grad_init_nonzero`, the `tc` family with aliases, the narrowed `rp.ctx_read_free` as a value test, `requires_cells`, and device-level memory.
- **V2.pk-d**: one leak rule, fixed once before R's pre-fit, with ES3's drift-robust stability and V2″ printed beside it.
- **B.1** reduces every ES critic's proposal to eleven sets X1–X11 and ten scale rows. I re-ran them: B.1 reproduces CCES2's arithmetic to the hundredth.

**For every EQ and ER family, v10.5 is codable as written**, subject to O-1 to O-3 below, which are code-level and 0 tokens.

### 1.2 Does v10.5 admit every ET family as filed? The reconciled interface list

ET2–ET6 filed their interface lists against v10.5 in parallel with ET1. I read them item by item against ET1's v10.5-1 to -19:
- ET2's I-1 to I-17 (I-4 the widened `own_cf`, I-5 value coverage, I-10 `draw_batch`, I-8 `GroupSpec`, I-17 `BodyLaw`);
- ET3's V-1 to V-11 (V-3 `nest.body_shared`, V-4 the pad-frame margin, V-6 `rp.ctx_read_free` and the `W.read` binding);
- ET4's I-1 to I-13 (the `tc` family with `tcae`/`tcah`, the [B, L, K + 2, 32] ghost tensor, the members ring);
- ET5's items 1–12 (the gap step in `run_chunk`, V2.pk with drift, `sets.requires_cells` for V-T / V-J / V-N, `vpn.ctx_read_free`);
- ET6's I-1 to I-12.

Key: "✓" = v10.5 has it as written; "≈" = present in another form or name; "✗" = absent or in conflict.

| Asked by | Item | v10.5 | **What v10.6 must still add** |
|---|---|---|---|
| ET4 I-2; ET6 I-2, AC-4 | **ghost slot layout** | **✗ (collision)** | v10.5-5 sets K_g = max(`ghost_k`, 2) + 1, puts the ghost bank at slot `ghost_k` and the lesion key at K_g − 1. **At every `ghost_k` ≥ 2 these are the same slot** (K = 4: K_g = 5, ghost bank = slot 4 = lesion slot 4). The ghost bank and `tc.draw_as_ghost` would then read one key. ET4's layout is collision-free: **K_g = `ghost_k` + 2**, slots 0…K − 1 the mean (slot 0 exchangeable), slot K the ghost bank, slot K + 1 the lesion key. ET6's "the last slot is the fresh key" holds under it; ET6's "ET4 may claim slot 1" does not (slot 1 is in the mean when K ≥ 2). O-1 |
| ET4 I-5; ET6 I-5; ET1's own class table | **`guard.leaf_pure` against the ghost rows' two classes and against mixed tables** | **✗ (conflict)** | v10.5-7's table lists ghost rows under both `source` (G_f acts on them) and `own_cf` (their route); ET4 and ET6 declare them so. `guard.leaf_pure` as worded raises on a stored leaf with two classes. It is also silent on granularity: C holds draw and ghost rows (`source`) and his rows (`realised`) in one tensor. O-2 |
| all act families; ET3's certificates | **determinism for every "bit for bit" test** | **✗** | value coverage ("any bit differs"), `gap_fold` "bit for bit", `allo.two_pass_equal` part 1, `acts.draw_batch_equal`, `body.law_shared`, `rp.ctx_read_free` all assume run-to-run determinism and shape-invariant kernels. O-3 |
| ET2 I-17; ET3 V-3; ET5 item 9 | **one body module** | **≈ (three names, two signatures)** | `BodyLaw` (ET2, ET5), `BodyS` (ET3), `body.shared_code` (ET1); tests `body.law_shared` (bit for bit, ET2, ET5) and `nest.body_shared` (10⁻⁶ on gap frames, ET3). §2.2 lists every difference; v10.6 fixes one class and one test |
| ET3 V-1; ET6 I-10 | **the gap hook's name** | **✗ (clash)** | v10.5-12 fixes `SecondBase.forget(st, *, gap, Delta, …)`. ET3 found that `forget` is already the per-frame decay inside `map_step` and names the gap hook `SecondBase.gap_substep`; ET6's EQ2 branch calls `forget` as the per-frame decay. Take ET3's: `forget` = per-frame decay, `gap_substep` = the gap hook |
| ET3 V-4 | **the iterator margin by moving chunk boundaries, with `inp.pad`** | **✗** | ET1 states the margin, not how. ET3 moves chunk ends and pads with `inp.pad` frames that every family must treat as the identity (no write, no loss, no tracker step, no draw, no clock advance). That is a protocol member of **every** family in a set holding [P-ET3], with `iter.pad_identity`; block scans (ET5) end their last block at the first pad |
| ET3 V-6 | `W.read` bound to the need-free read with `second = replay`; `after_read(Z, o0)` storing z_prev | ≈ | ET1's certificate names `kb` and `kp` legal context inputs; ET3's proof needs `kb` formed from the **need-free** read. Add the binding and the hook |
| ET3 V-8 | the **L-b** cell in `requires_cells` beside L-bχ | ✗ | one cell |
| ET2 §3.4, ET4, ET6 | **an absence row freezes every ring and FIFO** | ≈ | ET4 and ET6 freeze rings in their own absence steps. ET2's folded form writes only the real frame, but `allo_chunk` as written pushes a record on any row, so its own `step` on an absence row would shift the minute window by one slot and `gap_fold` would fail against the reference. v10.6: a protocol clause ("on an absence row no ring or FIFO is pushed; clock ages advance by Δ") and `slot.conform.absence_freezes_rings` |
| ET2 I-10 | counter-keyed VIB noise and dropout for the two-pass test | ✗ | the generator of `acts.ghost_replay_exact` applied to VIB noise (key: seed, stream, frame) |
| ET2 I-12 | route **O8-5** (the twin code, read only by the twin draw) | ✗ | registry row |
| ET4 I-1, I-10 | **alias `tcah`**; `tc.bank_form ∈ {tilt, perm}`; `tc.bank_read ∈ {centred, raw}`; registry entries Λ, `bank_form`, `bank_read`; nests `nest.es4_E`, `nest.tcah_tca` | ✗ | family flags and registry; `tc.swap_q_measurable` (ET1) and `et4.perm_exact` (ET4) are one test |
| ET4 I-7 | **members ring** [B, ≤ 34, K + 1, 8] fp32, frozen on gap sub-steps, emptied at birth and drains | ✗ | ring field (perm arm only) |
| ET4 I-8 | route **O10-7** (the perm bank) | ✗ | registry row, same never-list as O10-4 |
| ET5 items 6, 8 | **V-N** in `requires_cells`; **`sets.equal_state`** (traced numel); route **O9-7** | ✗ | set validator and registry |
| ET5 item 4 | B.12 field **`v2.phase_flagged_kept`** | ✗ | one field (ET1's B.12 has `phase_lock` and `v2pp_kept`, not this) |
| ET5 item 7 | value form of the source check for an acts-refused family (ŷ's majority bits, the keep flag) | ≈ | v10.5-1 runs value coverage only for families with an act form; ET5 asks the value form of `guard.act_reader_formed_with` also where `acts_forms = ∅` |
| ET6 I-3 | **ε_max = 3** | ≈ | v10.5-5 has the registry entry `acts.eps_max` with no value; fill it |
| ET6 I-4 | the `fd` hook | ≈ | ET1 names `acts.train_draw ∈ {implied, fresh}`; ET6 names `fd`, `fresh_flag` per interaction and `W.acts.complete(drw, fr, cfg, eps_src)`. One name |
| ET6 I-5, I-7, I-8, I-11 | **O5-10** (J-ct-ag's ghost rows); `ctg.c0_tie`, `ctg.draw_form`, `iv.prior_her_null`, GH constants; `ctg.draw_as_ghost`, `iv.prior_null_cost`; `nest.es6_tca`, `nest.eq4_ctga`, `nest.eq5_jiva`, `nest.fd_off`; `acts.head_same_form`, `acts.ghost_slots_disjoint`, `W.acts.null_act` | ✗ | registries, evaluations, nests, two tests and one member |
| ET6 AC-6 | `guard.act_reader` **v2** (ET6) / **v3** (ET1) | ≈ | one version name (v3) |
| ET2, ET4, ET5, ET6 forward passes | **raw comparisons in every filed `step`** | ✗ | `num.hard_registered` raises on them. O-4 |
| ET6 AC-1…AC-10 | **J-allo-a under the act contract** | ✗ | ET6's contract lists four lines; ET2's J-allo-a (twin at the same ε, like J-ta″) is a fifth act line in the record and is under none. §2.6 |
| all ET | **[P-ETn] rows** at CCET1's recounts; `nest.et_on_es` per owner; κ̂ and memory rows (§3) | by design | filled once booked |

**In short.** v10.5 admits every ES family once CCES2's twelve items are in, and is codable for them. **It admits no ET family as filed without at least one more item:**
- ET5 needs the fewest: V-N and `sets.equal_state`, O9-7, one B.12 field, `BodyLaw` unified, the value form for an acts-refused family.
- ET2 needs the absence-row ring clause, keyed VIB noise, O8-5, `BodyLaw` unified, and a place under the act contract.
- ET3 needs the gap hook's name, `inp.pad` in every family, the `W.read` binding, the L-b cell, `BodyLaw` unified.
- ET4 needs the ghost layout fixed, the class lattice (O-2), `tcah`, `bank_form`, `bank_read`, the members ring and O10-7.
- ET6 needs ε_max's value, the `fd` name, the ctg and iv registries, nests and evaluations, and the layout fix.

None of these changes a display line.

### 1.3 Objections to ET1, each with a repair

**O-1 (consistency; 0 tokens): the ghost slot layout collides for `ghost_k` ≥ 2.** Shown in §1.2. *Repair:* K_g = `ghost_k` + 2 (ET4's form). Slots 0…K − 1 the K-mean (slot 0 the exchangeable copy); slot K the ghost bank (O10-6); slot K + 1 `tc.draw_as_ghost`'s key. `acts.ghost_slots_disjoint` (ET6's test) asserts that no two claims share a slot at every K the registry allows. Memory: keys only, ≈ 0.5 MB per chunk at K = 4.

**O-2 (serious for implementability of every count-table act family; 0 tokens): `guard.leaf_pure` is undefined in granularity and contradicts the declared double class of ghost rows.**
- *The defect.* As worded, "a stored leaf whose value-coverage or tangent trace shows parts of two classes raises". (i) If a leaf is a stored tensor, then C (draw and ghost rows `source`, his rows `realised`) raises for J-tc-a, J-tc-a-e, J-tc-a-h and J-ct-ag, so none passes v3 at configuration. (ii) If a leaf is a declared slice, the ghost-row slices are declared both `source` and `own_cf` by ET1's own table and by ET4 and ET6, so they raise.
- *Repair.*
  1. A leaf is a **declared slice** `LeafSpec(tensor, index_set)`. Purity is checked **per element**: the value and tangent traces are read per element and mapped to the declared slice.
  2. Classes form a small lattice. `{source, own_cf}` on one slice is **allowed** and means "G_f acts on it as `source`; its route is the `own_cf` route" (the ghost rows). `realised` with any other class on one element is **forbidden**.
  3. What `leaf_pure` exists to catch is ES2's case, where lived ĝ and the share were summed into one element. That stays caught.
- Test: `guard.leaf_pure` on J-tc-a's C (passes), on ES2's filed record (raises), and on ET2's share field (passes).

**O-3 (serious for the conformance groups; 0 tokens): bit-for-bit tests on a GPU need determinism and shape-invariant kernels.**
- *The defect.* CUDA `scatter_add`, `index_add` and atomics-based reductions are not deterministic run to run. The families use them: ET3's `scatter` into u and its eviction, ET4's `pair_accumulate`, ring scatters. cuBLAS may also pick different tilings, so values can differ in low bits, for a batched GEMM over [B·L, d] against a per-frame [B, d]. Then:
  - value coverage ("any bit differs ⇒ must be typed") reports untouched leaves as moved, so every leaf must be typed and the guard fails;
  - `acts.draw_batch_equal` (`draw_batch` against per-frame `W.acts.draw`, bit for bit) and ET2's `allo.two_pass_equal` part 1 can fail for kernel reasons, not because of the design.
- *Repair.*
  1. Every guard and conformance run executes under `torch.use_deterministic_algorithms(True)` with a fixed cuBLAS workspace configuration, on synthetic tensors at B = 8. The cost is inside H10's allowance.
  2. Value coverage compares the resampled run against a **control re-run at the same ε** (difference of differences), never against a stored base run alone.
  3. Tests that compare different batch shapes (`draw_batch_equal`, `chunk_vs_step`, `two_pass_equal` part 2) assert to a stated tolerance (10⁻⁶ relative in fp32), or bit-for-bit in fp64 on the CPU. "Bit for bit" is kept only for same-shape, same-op-order comparisons.
- Label in B.8: "bit-equality claims are under deterministic kernels at equal shapes".

**O-4 (implementability; 0 tokens): `num.hard_registered` raises on every filed forward pass.** ET2–ET6's forward passes threshold with raw operators: ET4's `q.detach() >= 1` and `lS1 <= log(.05)`; ET5's `bin_mean() > 0.5` and the fast path's norm check; ET3's `d0 > 0`, `topR_softmax_null` and `evict`; ET2's `relu` (fine) and `where(gap, …)`. Some conditions are input-only: gap bits, Δ, pads. *Repair:*
- the families' hard ops are rewritten through `num.hard` (mechanical; owners' 0b items);
- the dispatch scan **exempts comparisons whose operands are all tagged schedule or input tensors** (the iterator tags them), and raises only where an operand derives from state or parameters. Otherwise gap masks would have to be routed through `num.hard` for no gain.

**O-5 (consistency): the [P-ETn] interface items in §1.2.** *Repair:* v10.6 takes §1.2's last column as one list (§1.4). Where two files name one thing differently, the name that is already in v10.5 wins, except the gap hook, where ET3's name avoids a real clash.

**O-6 (pricing footing): ET4 books its sensitivities in its central figures.** ET4's E adder 16.6 includes the `ghost_k` gate cell (0.93) and the saturation rerun (0.47). Its H adder 11.3 includes the `ghost_k` cell (0.92), and its I adder 13.4 includes the saturation rerun (0.38). ET1, CCES2 and every other owner book these beside the central figure. *Repair:* on one footing, **E 15.2, H 10.4, I 13.0**, with the cells beside as sensitivities (§3).

**O-7 (memory rule, EQ5's first gate):** see §2.6. *Repair:* allocator `expandable_segments` on in phase 0a; fallback step 2 fires automatically if device-level headroom reads below 2.5 GiB over the first 50 steps.

**Sufficient, fair, consistent?**
- **Sufficient** for the EQ, ER and ES families with O-1 to O-4 in. Not yet sufficient for any ET family as filed (§1.2).
- **Fair:** one input stage (V2.pk-d), one κ footing and the L-heavy column hold. The pad-frame margin is the one new fairness seam: it moves chunk boundaries, so it moves every family's truncation points. ET1's and ET3's comparability label covers it, and `fair.same_inputs` must hash the boundaries, not only the gap placement.
- **Consistent:** O-1 (slots), O-2 (classes), the gap hook's name, the body module's three names (§2.2).

### 1.4 What v10.6 / v20 must still add (one list; no display changes)

1. **Ghost layout** K_g = `ghost_k` + 2 with fixed slot claims; `acts.ghost_slots_disjoint` (O-1). [ET4, ET6]
2. **Leaf granularity and class lattice** for `guard.leaf_pure` (O-2). [ET2, ET4, ET6]
3. **Determinism and tolerance rules** for guards and conformance; value coverage against a same-ε control (O-3). [all]
4. **`num.hard` exemption** for schedule- and input-only conditions; owners route their hard ops (O-4). [ET2–ET6]
5. **One body module** `body.BodyLaw` with one signature, one gap composition, one test (§2.2). [ET2, ET3, ET5]
6. **Gap hook** `SecondBase.gap_substep` (ET3's name; `forget` stays the per-frame decay); **absence rows freeze rings and FIFOs**, with `slot.conform.absence_freezes_rings`. [ET2, ET3, ET6]
7. **`inp.pad`** as the identity in every family of a set holding [P-ET3]; `iter.pad_identity`; boundaries hashed in `fair.same_inputs`. [all]
8. **ET3's host items:** `W.read` → need-free read with `second = replay`; `after_read`; the L-b cell in `requires_cells`. [ET3]
9. **ET4's family items:** `tcah`, `bank_form`, `bank_read`, members ring, O10-7, registries, nests. [ET4]
10. **ET5's items:** V-N in `requires_cells`; `sets.equal_state`; O9-7; `v2.phase_flagged_kept`; the value-form source check for acts-refused families. [ET5]
11. **ET6's items:** ε_max = 3; the `fd` name; O5-10; ctg and iv registries, evaluations and nests; `acts.head_same_form`; `W.acts.null_act`; J-allo-a brought under AC-1 to AC-10. [ET6, ET2]
12. **ET2's items:** keyed VIB noise for the two-pass test; O8-5. [ET2]
13. **[P-ETn] rows** at CCET1's recounts, with §3's κ̂ and memory rows; ET4 re-booked on the sensitivity-beside footing (O-6); EQ5's allocator setting and automatic step 2 (O-7).

All of this is code and tests inside H10's allowance. No item needs data, and none adds a line.

---

## 2. Per design: stability on 100-ms windows, gaps, objections with repairs, memory

### 2.1 ET2: the satiable body final, J-allo-a frozen

**Strongest form.**
- CCES1's serious objection is answered in the backward pass, with the right diagnosis. ET2 shows that CCES2's quadratic backward alone fails the magnitude test CCES2 set: for a lone variable L⁴ is L², and ũσ decays like e^{−2βd} whatever the exponent. Temperature, not exponent, sets the reach.
- The repair is a **per-variable quadratic tail at its own temperature β_r = 10**. Its backward on satiated coordinates reads no other variable (P8, proved), it is continuous at the level, it leaves the deficit gradient exact away from the level, and it is written parenthesised so that the forward is bit-equal (82 % of fp32 states fail unparenthesised; ET2's check).
- The reach is restated with a number: **10⁻² of an unsatiated gradient up to d ≈ 0.185**, as a magnitude test with three conditions on the other variables.
- Further: the share is stored as its own ring field (so v10.5's `leaf_pure` and `theta_site_only` can freeze it alone); the corrected memory row is taken; `absence_code` re-forms the draw after a gap; the two-pass test has three parts, including keyed noise.
- **`BodyLaw`** is the first attempt in the record to make one body parametrisation a shared code object.

**Trains stably?** Yes. Four points.

- **ET2-T1: the reach is measured at the drive, not at the record.** The loss reaches θ_v only through s_i = Ψ(ĥ) − Ψ(𝒮_{τ_c}(ĥ; record)), a difference of two tails. ET2 prints the record-level median as a log, read by nothing. My algebra, not evidence: at d = 0.10 above the level, a record that moves the variable by 0.01 gets a tail gradient of about 0.0034ω². An unsatiated record that moves u by 0.01 gets about 0.02ω². The ratio is 0.17, well above the drive-level 4.2·10⁻². So the record level is not worse here, but it depends on how far a record moves the variable over τ_c. *Repair:* promote the record-level print to a second bar of `allo.surrogate_reach`: over satiated records with d ≤ 0.185, the median |∂s_i/∂θ_v| is at least 10⁻² of the unsatiated record median. Print A2 at both levels.
- **ET2-T2: Adam ε = 10⁻¹² turns a tiny but consistent tail gradient into a full-rate step on θ_v.** That is the intent (revival), but on a variable that sits far above its level on most frames, θ_v walks at about lr per step whenever the tail's sign is stable. *Repair (log only):* `allo.theta_walk`, the per-variable path length of θ̃_v per 1,000 steps against its net displacement, printed beside A5. A ratio near 1 means directed movement; near 0 means noise.
- **ET2-T3: the λ_b re-run** stays a sensitivity (+0.98), as ET2 books it.
- **ET2-T4 (code; §1.2):** `allo_chunk` pushes a ring record on every row. The reference absence row must push nothing (v10.6 item 6), or ET2's `absence_code` folded form fails `gap_fold` by one window slot. ET2's text already says "ring held, nothing written". The code must match it on the reference path.

**Across gaps.** Exact by construction: absence at x_∅, γ = 1, duration κ_u(Δ)(1 − held), then the real frame at γ = 0, composed into one affine pair. The ring is held. The draw is re-formed from `absence_code`. Absence-load response is learned on synthetic gaps only (labelled); rates slower than the five-minute window are set by initialisation (labelled).

**Memory.** Chunk-batched ≥ 7.5 GiB headroom at device level (CCES2's corrected row with the context taken off; the tail adds no saved tensor beyond the six counted). Per-frame acts ≥ 17 GiB; two-pass pass 2 ≥ 7.5 GiB. **Passes.**

**Price (one footing).** Lean 13.7 → 4090 22.9 h, 3090 29.5 h. Acts adder 4.6 (per-frame loop) → 5.9 / 7.7 h. κ̂ 1.67 / 2.15 chunk-batched; 1.29 / 1.67 per-frame acts loop.

### 2.2 Do ET2 and ET3 really share one `BodyLaw`? And what does training the body twice cost?

**They share one form on paper, not yet one code object.** Each difference is a 0-token fix, but as filed `body.law_shared` (bit for bit, ET2 and ET5) would fail against ET3:

| Item | ET2 (`BodyLaw`) | ET3 (`BodyS`) | ET5 | Fix for v10.6 |
|---|---|---|---|---|
| Class and test names | `BodyLaw`; `body.law_shared` | `BodyS`; `nest.body_shared` | `BodyLaw`; `body.law_shared` | one class `body.BodyLaw`, one test `body.law_shared` |
| Signature | `step(h, x, gap, Delta_clock, held, dt)` → affine pair (A, B) for a scan | `step(b, x, γ, Δ)` → new state | `S(b, x, gap=, dt=)` → new state | one primitive `coef(x, γ, Δ) → (A, B)`; `apply` = A·b + B; scan users use `coef`, sequential users call `apply` |
| Gap composition | absence and frame **composed into one pair** | **sequential** (absence in `gap_substep`, frame in `write`); `nest.body_shared` allows 10⁻⁶ on gap frames | sequential | both forms call `coef` in the same op order, so the composed pair is computed identically. `body.law_shared` is then bit for bit on gap frames too (under O-3's determinism) |
| `held` on the absence | in the duration | in the where-list, **missing in the code** (`d0 = kappa·flow_moves·gap`) | in the code | ET3's code multiplies by (1 − held) |
| Backward on a linear lack | σ(β_r z), **β_r = 10** (`BodyLaw` table) | σ(β_s u), **β_s = 20** | β_r = 10 | one constant (10) in `BodyLaw`; ET3's reach at β_s = 20 is half of ET5's |
| τ_a / T_a initialisation | ≈ 10 s (`logit(10/60)`) | §2.1's argument **assumes T_a = 30 s** (σ(0)·60) | — | one initial value; ET3 re-states its "d̂ ≠ 0 at init" argument at 10 s, where the anticipated level falls less below θ and fewer frames are active |
| Optimiser | λ_b = 1, ε 10⁻¹², re-run ×10 | ×10, ε 10⁻¹², re-run ×100 | ×1, ET2's re-run | the multiplier may differ per family (each body has its own signal), but **one ladder**, {base, ×10}, and no ×100: at ε = 10⁻¹², ×100 on a body whose rates are sigmoid-bounded pins rates at their bounds, which A3 then reports as a training artefact |

**What training the body twice (or three times) costs.** As filed, each family trains its own copy of one law (two in X8–X9 with ET3 main and ET2, three if J-vp-n joins).
- **Compute is small.** The body is two 260 → 128 → 8 MLPs per frame per seat (≈ 0.07 M MAC; ET5) against 1.5–2.5 M for J-vp and ≈ 2 M for replay. My estimate for one extra copy is 0.3–1.0 data-centre GPU-h: ET3's join adder 1.7 holds the body, the need-free read and the wider tag together, and ET5's V-N block is 1.86. That is under 0.1 home day. Planning prior, not measured.
- **The real costs are not hours.**
  1. Each copy must pass its own alive conditions. ET3's and ET5's bodies get gradient only through a read port, so they are likelier to fail A-body or `rp.need_active_share` than ET2's.
  2. Results across families are about two bodies, never one (ET3's and ET5's labels say so).
- **One option, priced and not chosen:** `body.init_from = [P-ET2] checkpoint`, a warm start of ET3's or ET5's body from ET2's trained body, then trained on. It costs a run-order dependency (ET2 first), saves no hours, and makes the alive risk ET2's. Rule A never chooses it; it is the owners' engineering, printed.

### 2.3 ET3: replay's need join final (J-rp-hq·𝒮)

**Strongest form.**
- The body is ES2's 𝒮, and the absence step is displayed on the absent frame (repairing CCES1's ES5-m3).
- (P-ctx) is **proved on the map host** by a data-flow table over `map_step`'s carried fields, with the binding that makes `kb` need-free, and certified by a **value** test (right: a jvp passes vacuously through top-R).
- ES5's L-bχ is **corrected**: it left the body in χ through the item's birth tag and through z. The repaired L-bχ and a new L-b, with Proposition 2′, make the lesion ladder honest.
- The iterator margin is achieved without touching the gap law (moving chunk ends with pad frames, ≈ 0.3 % padding).
- A **named profile plan** PF1–PF6 maps each factor of the 27–57 price band to one measurement, with a pre-registered replacement rule.
- Mattar and Daw are cited by page, and W_d's initialisation is pre-registered.

**Trains stably?** The write, yes (ES5's propositions hold). Three points.

- **ET3-T1: W_d's initial tilt is about 8× larger than stated in the worst case.** §2.1 says entries 𝒩(0, 1/8) give ‖W_{d,h}d̂‖ ≲ 0.9 "with d̂ ≤ 0.9 per coordinate". For W ∈ ℝ^{64×8}, E‖Wd̂‖² = 64·‖d̂‖²/8 = 8‖d̂‖². With all eight coordinates at 0.9 this is ≈ 7.2 (my numpy check: 7.16 mean over 2,000 draws). The figure 0.9 holds only for ‖d̂‖ ≈ 0.3, ET3's typical case at initialisation. Against a pre-norm query of norm ≈ 8, the worst case rotates the query by up to about 40° at birth. It is bounded (Proposition 4) and not divergent, but it is not "small". *Repair (either; engineering, never by loss):*
  - initialise at 𝒩(0, 1/(8·64)) = 𝒩(0, 1/512) (worst case ≈ 0.9; my check 0.90). Adam with ε = 10⁻¹² makes the body's first steps full-rate whatever W's scale, so the gradient-at-init purpose is kept; or
  - keep 1/8 and restate: "‖W_{d,h}d̂‖ ≈ √8‖d̂‖ at initialisation, up to ≈ 7 when every variable lacks".
  
  `rp.tilt_norm_init` prints the realised share. ET5's J-vp-n uses the same 𝒩(0, 1/8) on a 32 × 8 W_d (worst ≈ 5.1); the same repair, 𝒩(0, 1/(8·32)), applies.
- **ET3-T2: ×10 on the body with ε = 10⁻¹², and the ×100 re-run.** See §2.2. *Repair:* the ladder {×10, ×100} becomes {×10} with one re-run at ×1 if `rp.body_update_ratio` exceeds the read's by 10×, so that the measured quantity can move the multiplier either way, never by loss.
- **ET3-T3: the β_s = 20 ramp** gives the body half ET2's and ET5's reach (σ(−20d) against σ(−10d)). §2.2's fix makes it β_r = 10. `rp.surrogate_reach` prints it per variable.

**Across gaps.** The order is right for a non-affine family: map decay; one replay write within the budget; the body's absence step on x_∅; the store held; then the real frame at γ = 0. `rp.gap_real_frame_equal` (only b differs on the first real frame) is a good test. The body's absence response is learned on synthetic gaps only (labelled). **One code fix:** `held` in `d0` (§2.2).

**Memory.** ≈ 5.2–5.5 GiB headroom at device level. Passes; the thinnest new family after EQ5's first gate. PF6 measures it.

**Price (one footing).** Join lean 39.6 (27.2–57.0) → 4090 51.5 h, 3090 66.5 h (κ̂ 1.30 / 1.68). Main 33.1 → 43.0 / 55.3 h. +1.2 over ES5's join, for the new L-b cell (a correct booking: `requires_cells` must hold it).

### 2.4 ET4: J-tc-a-e frozen

**Strongest form.**
- ES6's three repairs are carried into the bank (the ghost law per regime, the prior tie, the K-mean).
- His mark is timed from his own view, and the table's rate reads his own view. That makes **Proposition C hold at every (pull, floor) cell** in scope, which ES6 had only at pull off.
- A **drift-only twin 𝓜⁰** gives rule (iii) a reference no restart mass shifts, and a **centred read** removes the lived-time clock from Π's input.
- The swap form is **written, generalised to all K ghosts and four lags, counted (1,248) and proved** as an exact live e-process under a measurability clause, with a leaky-q negative control. It is kept as an arm, with a clear reason it is not main (no validity on recorded data).
- **H** gives a bank-free acts line 25 tokens shorter than ES6's J-tc-a, with Proposition C at every cell. Its ghost layout (K + 2) is the one v10.6 should take (O-1).

**Trains stably?** As J-tc-a and ES4, which CCES2 found stable: C, 𝓜 and 𝓜⁰ in fp64; |g| < 8 nats per frame; a bounded gradient to the capped weight. The perm arm's increment is log((K + 1)q₀/Σq), bounded by log(K + 1) above, so it is no less stable than the tilt. Two points.

- **ET4-T1: the saturation rule's single fallback can still saturate.** On Seamless the slow bettors barely forget within a life (ã ≈ 1). In-sample growth on training streams is what ES4 already labelled. At an in-sample mean of 0.01 nat per frame over 4–40 interactions of ≈ 3,000 frames, 𝓜 − 𝓜⁰ can reach hundreds of nats, so a fixed 𝓜̄ = 30 still sits on tanh's flat part for the slow half. Planning arithmetic, not evidence. The decoder alone trains w_ω and W_ã, so where the read saturates they stay at initialisation. *Repair (engineering, pre-registered, by a measured quantity, never by loss):* set 𝓜̄ per forgetting scale (fast, slow) to the 0.9-quantile of |𝓜 − 𝓜⁰| on training streams at the 20 % gate, floored at 10. Print `es4.read_sat` at both the filed 10 and the measured value, and keep ET4's label where the measured share still exceeds 0.5. The cost is the same one rerun ET4 booked.
- **ET4-T2: perm arm memory and compute.** The members ring is ≤ 34 × (K + 1) × 8 fp32 per stream (≤ 5.4 KB at K = 4; < 0.01 GiB at B = 64 × 8 pair rows). Per frame the arm scores (K + 1) members × 4 lags × 64 bettors × 9 cells (≈ 11.5 k exponentials per stream-frame), inside the 1.06 run factor ET4 books. No memory objection. The arm needs the members ring and O10-7 in v10.6 (§1.2).

**Across gaps.** One absence step: no bet, ν = 0, ω added once to both 𝓜 and 𝓜⁰, rings and traces frozen, the tracker advanced, then the draw re-formed. Correct under v10.5-6. The run-length bound counts steps of a life, so an absence of any length costs one step (ES4's label, kept).

**Memory.** E ≥ 9.2 GiB, H ≥ 9.3, I ≥ 10 (𝓜⁰ and the members ring < 0.01 GiB). Pass.

**Price (one footing, O-6).** E adder **15.2** (owner 16.6 with two sensitivities inside) → 4090 17.9 h, 3090 25.2 h; H **10.4** → 12.3 / 17.3 h; I **13.0** → 14.3 / 20.0 h. Sensitivities beside: `ghost_k` cell +0.93, saturation rerun +0.47 (E) / +0.38 (I). κ̂: E and H 1.18 / 1.66 (H has no bank kernels; ≈ 1.17 / 1.64 on my shares, inside rounding), I 1.10 / 1.54.

### 2.5 ET5: the turn-taking projection final, with J-vp-n

**Strongest form.**
- J-vp is unchanged to the token, and **the clip is centred at 0 tokens** by moving M̄₀ outside it. No write moves the pull's destination, pull off is ES3 bit for bit, and the clip can bind only on a writing frame (`vap.no_write_no_clip`).
- The descent statement is restated at its true scope (a projected step on its own label's loss at the point where its gradient was taken), with exact σ_max giving a factor-2 margin.
- **The fast path is exact and partial:** the matrix form of a scalar-decay recurrence per block, a norm check per step, and sequential fallback only from the first binding step j\*, with a 10⁻⁵ margin for rounding. It comes with a three-variant timing plan and a booking rule that keeps the filed footing until the profile runs.
- **J-vp-n** is written, counted and booked with a sham-need cell at exactly equal state and parameters (a derangement of d̂ across rows), which is the cleanest equal-state control in the round. N1 and N2 prove that writes are need-blind and body-blind, and that satiation is exact with history, the latter by keeping W_d d̂ a separate product.
- Alive bars and per-vendor reporting are written out.

**Trains stably?** Yes. Three points.

- **ET5-T1: fallback share and the price.** With a per-write clip share p, about 1 − (1 − p)²¹ of blocks fall back (p = 0.01: 19 %; p = 0.1: 89 %). ET5's booking rule is right. *Addition:* `perf.block_profile` also times the fast path at the gate's measured `vap.clip_share` per (pull, floor) cell, because cells with a bound-dominated memory (A-bound failing) will run mostly sequential. The cell with the highest share sets the booked footing for the whole run.
- **ET5-T2: the fast path's check is a hard comparison** (O-4). It must be issued through `num.hard`. The norm itself is smooth, so value and tangent coverage are not affected (ET5 has no act form), but `num.hard_registered` would raise.
- **ET5-T3: W_d's initial scale** (§2.3).

**Across gaps.** h decays input-free, M relaxes toward M̄₀ inside the centred ball (a convex combination, so no clip), the code window and pending ring are cleared, the body (J-vp-n) takes 𝒮 at x_∅ for κ_u(Δ)(1 − held), and the real frame is stepped at γ = 0. Blocks split at gap frames. Learned on synthetic gaps only (labelled). With [P-ET3] in a set, the last block of a chunk ends at the first pad frame (v10.6 item 7).

**Memory.** J-vp ≥ 12 GiB; J-vp-n ≥ 11.5 GiB (ĝ 40 MB, two MLPs, a < 2 MB body scan). The fast path saves ≈ 8.6 MB per block, ≈ 0.25 GiB per chunk. Pass.

**Price (one footing).** J-vp with EQ6 9.67 filed (6.24 chunk-batched after the profile) → 11.2 / 16.2 h (9.5 / 13.6). V-N block 1.86 → 2.2 / 3.1 h; a J-vp-n main run +3.11 only under its admission rule. κ̂ 1.16 / 1.68 filed, 1.52 / 2.18 chunk-batched.

### 2.6 ET6: the act lines under one contract

**Strongest form.**
- **One contract (AC-1 to AC-10)** for four act lines: one head class, one draw record, **one noise bound with its value stated (ε_max = 3, argued from the train/live variance gap of 2.2 % and an 8.3 % per-frame clip share)**, one ghost tensor, one gap rule with Proposition C, one guard with value coverage, one route registry, one evaluation rule and one lineage rule.
- **AC-7 found a new inherited estimate:** EQ5's J-iv-a prior held the population's her → him regression in its cross-blocks. It is repaired by `iv.prior_her_null` (PSD, T3 kept), with an honest label where no repair exists (J-ta″'s W₀•).
- EQ2's act line gets the reference sub-step **on the map path** by running `map_step` itself on the absence row, so the past part is re-formed by construction.
- The `fd` arm is written as an option and kept out of the first wave.

**Trains stably?** As each host. Three points.

- **ET6-T1: an uncalibrated head early makes ε_max bind often.** In training, ε_t = clip((z^R − ẑ^act)/e^{ŝ/2}, ±3). If ŝ starts below the log-variance of her recorded residual, the implied ε sits at the bounds on many coordinates in the first steps. The ghost law (clipped normal) then does not match the implied draw, and the training-time placebo statements (exact only where `acts.implied_pit` passes) do not hold early. *Repair (engineering, before any run, never by loss):*
  - initialise ŝ's output bias at the log-variance of z^R's residual about its pre-fit mean, a phase-0a statistic of R's pre-fit;
  - print `en3.eps_clamp` per 1,000 steps;
  - report every training-time placebo print only after the clip share is within 2× of 0.27 % (`acts.placebo_after_calib`).
- **ET6-T2: EQ5's first gate is thin at device level.** 2.1–2.6 GiB against 1.8 with a display passes on arithmetic. Fragmentation of a cuSOLVER-heavy fp64 block can take a few hundred MB that the 1.15 reserved factor may not cover. *Repair (O-7):* `expandable_segments` on in phase 0a, and fallback step 2 (10-frame segments, values bit-equal, +8 % time) automatic when the device-level reading is < 2.5 GiB over the first 50 steps. Not chosen by loss; printed per card.
- **ET6-T3: two κ̂ quotes are off the one footing** (§3). J-ta″'s act adder uses EQ2's act-head κ̂ 1.34 / 1.85 (CCEQ2), not 1.25 / 1.63: 11.5 / 15.9 h, not 10.8 / 14.0. J-ct-ag runs on EQ4's body (1.10 / 1.41) with an act-head share of about 0.23, so ≈ 1.16 / 1.51: 9.2 / 12.0 h, not 9.1 / 12.8. All four adders with the contract: ≈ 39.7 / 53.9 h (owner: 38.9 / 52.8).

**J-allo-a and the contract.** ET2's J-allo-a draws with a twin at the same ε (like J-ta″) and re-forms its draw after gaps. It belongs under AC-1 to AC-10 (AC-7 is vacuous for it: no population point holds her-draw rows). *Repair:* ET6's successor (or v10.6) lists it as a fifth line, with `acts.head_same_form` covering its head.

**Across gaps.** AC-5 and Proposition C: the line's own step on an absence row, the tracker advanced, the past part re-formed, her pending act nulled. For EQ2, `map_step` on the absence row. Correct under v10.5-6.

**Memory.** J-tc-a ≥ 9.5 GiB; J-ct-ag ≥ 12; J-iv-a's first gate 2.1–2.6 (above), ≥ 8.1 at the 1-s tick; J-ta″ ≥ 6.4.

**Price.** As ET6 files it, with the two κ̂ corrections in §3.

---

## 3. κ̂ per card for every ET block, on CCEQ2's one footing

| Block | Shares / source | **4090 / 3090** | Data-centre (net; central) | Home h 4090 / 3090 |
|---|---|---|---|---|
| ET2 lean (chunk-batched) | T .40, W .45, L .10, D .05 | **1.67 / 2.15** | 13.7 | 22.9 / 29.5 |
| ET2 acts adder (J-allo-a, per-frame loop) | T .25, W .20, L .50, D .05 | **1.29 / 1.67** | 4.6 | 5.9 / 7.7 |
| ET3 main | L .50, T .25, W .20, other .05 | **1.30 / 1.67** | 33.1 | 43.0 / 55.3 |
| ET3 join J-rp-hq·𝒮 | L .50, T .26, W .19, other .05 | **1.30 / 1.68** | 39.6 | 51.5 / 66.5 |
| ET4 E (J-tc-a-e) | J-tc-a's + third view | **1.18 / 1.66** | **15.2** (owner 16.6, sensitivities inside) | 17.9 / 25.2 |
| ET4 H (J-tc-a-h) | as E without bank kernels | **1.18 / 1.66** (≈ 1.17 / 1.64) | **10.4** (owner 11.3) | 12.3 / 17.3 |
| ET4 I | EQ6's, two views stacked | **1.10 / 1.54** | **13.0** (owner 13.4) | 14.3 / 20.0 |
| ET5 J-vp, filed (launch-bound), with EQ6 | L .4, T .4, D .2 | **1.16 / 1.68** | 9.67 | 11.2 / 16.2 |
| ET5 J-vp, chunk-batched (after the profile) | T .6, W .2, D .2 | **1.52 / 2.18** | 6.24 | 9.5 / 13.6 |
| ET5 V-N block | as filed J-vp | **1.16 / 1.68** | 1.86 | 2.2 / 3.1 |
| ET6 J-tc-a | EQ6's + act head (.23) | **1.15 / 1.61** | 10.86 | 12.5 / 17.5 |
| ET6 J-ct-ag | EQ4 1.10 / 1.41 + act head .23 at 1.34 / 1.85 | **≈ 1.16 / 1.51** (owner assumed J-tc-a's) | 7.95 | 9.2 / 12.0 |
| ET6 J-iv-a | EQ5 at an fp64 time share ≈ .02 | **1.25 / 1.65** | 4.85 | 6.1 / 8.0 (+0.6–1.5 on a 3090 for the fp64 Cholesky) |
| ET6 J-ta″ | EQ2 act head | **1.34 / 1.85** (owner 1.25 / 1.63) | 8.6 | 11.5 / 15.9 |
| EQ6 lean | — | 1.10 / 1.54 | 15.7 | 17.3 / 24.2 |
| anchor, EN2, g3 | map family | 1.42 / 1.87 | 146.9 / 20.75 / 3.9 | — |

Phase 0a's `perf.block_profile` replaces every κ̂. The reference sub-step (≈ +2 % on per-frame blocks) sits inside each owner's run factor. Harness items (value coverage ≈ 0.1, V2.pk-d 0.1–0.3 CPU, determinism in guard runs) sit inside H10's allowance.

---

## 4. The critics' home sets (ET1's X1–X11), re-summed with the ET figures (none ranked)

Base = anchor 146.9 + EN2 lean 20.75 + EQ6 lean 15.7 + cache 0.75 = 184.10. CCES3's sets add g3 (3.9). Each ES block is replaced by the ET block that deepens it: ES2 → ET2 (13.7; acts 4.6), ES3 → ET5 (9.67 filed), ES4 I → ET4 I (13.0), ES5 main → ET3 main (33.1), J-rp-hq → ET3's join (39.6), ES6 → ET6's J-tc-a (10.86). The arithmetic is in sets.py.

**Label (CCEQ3's, kept):** "The cut order applies only inside a set the operator has chosen, on an overrun the operator has accepted. It never selects, ranks or proposes a set. The order of rows follows the critics' files, not any preference."

| Set (not a ranking) | Named by | Blocks | Data-centre | Home days at κ 1.3 / 1.6 / 2.0 | 4090: h; days | 3090: h; days | Δ vs ET1's B.1 |
|---|---|---|---|---|---|---|---|
| **X1** | CCES1 Q1 | base + ET2 + ET2 acts + ET4 I | **215.40** | 11.67 / 14.36 / 17.95 | 300; 12.5 | 397; 16.5 | +0.10 |
| **X2** | CCES1 Q2 = CCES2 M2 | base + ET2 + ET5 | **207.47** | 11.24 / 13.83 / 17.29 | 291; 12.1 | 385; 16.0 | 0 |
| **X3** | CCES1 Q3 | base + ET3 join | **223.70** | 12.12 / 14.91 / 18.64 | 308; 12.8 | 406; 16.9 | +1.20 |
| **X4** | CCES2 M1 | base + ET5 | **193.77** | 10.50 / 12.92 / 16.15 | 268; 11.2 | 356; 14.8 | 0 |
| **X5** | CCES2 M3 | base + ET2 + ET2 acts + ET5 | **212.07** | 11.49 / 14.14 / 17.67 | 297; 12.4 | 393; 16.4 | +0.10 |
| **X6** | CCES3 | base + g3 + ET2 | **201.70** | 10.93 / 13.45 / 16.81 | 285; 11.9 | 376; 15.7 | 0 |
| **X7** | CCES3 variant | X6 + ET2 acts | **206.30** | 11.17 / 13.75 / 17.19 | 291; 12.1 | 384; 16.0 | +0.10 |
| **X8** | CCES3 variant | X6 + ET3 main | **234.80** | 12.72 / 15.65 / 19.57 | 328; 13.7 | 431; 18.0 | 0 |
| **X9** | CCES3 variant | X7 + ET3 main | **239.40** | 12.97 / 15.96 / 19.95 | 334; 13.9 | 439; 18.3 | +0.10 |
| **X10** | CCES3 variant | base + g3 + ET3 join | **227.60** | 12.33 / 15.17 / 18.97 | 314; 13.1 | 413; 17.2 | +1.20 |
| **X11** | CCES3 variant | X7 + ET6 J-tc-a | **217.16** | 11.76 / 14.48 / 18.10 | 304; 12.6 | 401; 16.7 | +0.10 |
| *scale* | — | base + ET4 E | 199.30 | 10.80 / 13.29 / 16.61 | 275; 11.4 | 365; 15.2 | — |
| *scale* | — | base + ET4 H | 194.50 | 10.54 / 12.97 / 16.21 | 269; 11.2 | 357; 14.9 | — |
| *scale* | — | base + ET5 + V-N block | 195.63 | 10.60 / 13.04 / 16.30 | 270; 11.3 | 359; 15.0 | — |

**Reading the table (facts, no ranking).**
- On the ET figures the eleven sets take **12.92–15.96 days at κ 1.6, 11.2–13.9 days on a 4090 and 14.8–18.3 on a 3090**, within 0.1 day of ET1's B.1 except where the replay join is held (+1.2 data-centre GPU-h, ≈ +0.08 day, for the L-b cell).
- **Every ET block adds 0.4–0.8 day on a 4090 except replay** (main 1.8, join 2.1 days). The anchor still dominates every sum.
- **Not booked in any row** (sensitivities beside): ET2's λ_b re-run (+0.98); ET4's saturation rerun (+0.47 E, +0.38 I) and `ghost_k` cell (+0.93); ET6's `fd` gate cell (+0.88, option); the V2.pk-d CPU pass (0.1–0.3); J-vp-n's main run (+3.11, only under its rule).
- **Configurable only after v10.6:** every set holding an act head (X1, X5, X7, X9, X11) needs items 1–4, 6 and 11–12 of §1.4; every set holding ET3 needs items 5–8.

---

## 5. Most promising and boldest (on this angle)

- **Most promising: ET5 (J-vp, the turn-taking projection final).**
  - It needs the fewest v10.6 items of any ET family (§1.2).
  - Its write is a projected descent step for every parameter value, now with a factor-2 margin from exact σ_max, and its memory is bounded about the cell's own target for every life length.
  - Its fast path is exact, with a booking rule that cannot under-price.
  - It is the cheapest new block (9.67 filed, 6.24 after the profile), has ≥ 12 GiB headroom, and is unchanged in length.
  - J-vp-n gives the body a trained use at +1.86 with the cleanest equal-state control in the round.
- **Boldest: ET4 (J-tc-a-e frozen with the perm arm).**
  - It holds the record's longest main setting (1,259 written) and the first form here whose live guarantee needs **no model of him at all**: an exact e-process at any stopping time (Proposition X).
  - Beside it sit a growth proposition with ES6's tie and law, Proposition C at every (pull, floor) cell, and a drift-only twin.
  - It also carries the most new harness on this angle: the K + 2 ghost layout, a members ring, three stacked views, two fp64 recursions, a class lattice its declarations depend on (O-2), and a saturation rule that needs a measured scale (ET4-T1).
- **Beside them (facts, not picks):**
  - ET2 is now trainable to a measured reach (0.185) and is the only family that gives ϑ_N a site with an argument (with acts).
  - ET3 is the most carefully certified need join, at the widest price (27–57) and the thinnest headroom of the new families.
  - ET6 makes four act lines one contract and finds one more inherited estimate.
  - ET1 is codable for every EQ, ER and ES family once O-1 to O-4 are in.

---

## 6. Joins and special cases (each at most three equations)

| Join or nesting | Lines | Count | On this angle | Price adder (data-centre) |
|---|---|---|---|---|
| **J-vp-n** (ET5 on ET2's `BodyLaw`; filed) | 3 | 645 / 665 / 748 | trainable once `BodyLaw` is one code object (§2.2) and W_d's scale is fixed (§2.3); admitted only with V-N | V-N 1.86; main +3.11 under its rule |
| **J-rp-hq·𝒮** (ET3 on ET2's `BodyLaw`; filed) | 3 | 749 / 828 (compact 744 / 823, the same function) | as above; the gap composition must be ET2's op order | 39.6 (join lean) |
| **ET4 E ⊃ H ⊃ ET6's J-tc-a** (nestings, not new joins) | 3 | H 917 / 937 / 1,020 | H at `rate_view = her`, his mark from h^{χ∘}, χ• dropped, is ES6's / ET6's J-tc-a (`nest.tcah_tca`). One acts line can serve a set with and without the bank; whether H or ET6's J-tc-a is the line in a set is the owners' engineering, never Rule A | H 10.4 in place of 10.86 |
| **J-allo-a under ET6's contract** | 3 | 468 / 547 hosted (0 tokens) | a fifth act line under AC-1 to AC-10: one head class, one draw record, ε_max = 3, AC-5's gap rule | 4.6 (unchanged) |
| **J-tc-a-e with the perm bank** (arm) | 3 | 1,248 / 1,268 / 1,351 | the arm needs the members ring and O10-7; not main (no validity on recorded data) | inside E's arms |
| **J-vp-tc·c** (co-hosting) | 3 (tuple) | 869 / 889 / 972 | "independent components" (R-S1); V-T and V-J booked | V-J 2.12; main 3.53 under its rule |
| **Refused** | | | J-rp-hq·𝒮 with J-vp-n in one state (two write rules, replay's and the VAP write, would need a fourth line or a tuple of dependent recurrences); one body read by two families (a cross-family state read; the families stay separate, §2.2); a need-biased selection anywhere (ES5's and ET3's refusal stands) | — |

**Special cases (exact by flags):** ET2 at the tail off with ES2's surrogate is ES2 (`nest.allo_es2`, except on folded frames with acts); ET3 at W ≡ 0 and L-b is ES5 main; ET4 H as above, and ET4 E at K = 1, tie off, ghost truncated in both regimes and `bank_read = raw` is ES4's E (`nest.es4_E`); ET5 at pull off is ES3 (`nest.es3_pull_off`), and J-vp-n at W_d ≡ 0 is J-vp (`nest.vp_in_vpn`); ET6's lines equal their parents at their nests.

---

## 7. For the home desktop (proposed, not decided; the final training set is the operator's)

From all rounds since EA, on this angle, I propose three designs go forward on the shared base (the v10.x map family with EH2, plus EN2 lean):
- **EQ6** (J-tc, with the reference gap sub-step and stacked views);
- **ET5** (J-vp final, with ET5-T1 and the W_d scale fix if J-vp-n is added);
- **ET2** (the satiable body, lean, with the per-variable tail and ET2-T1's record-level bar).

The criteria are: codable on v10.6 with the fewest new items; stable on 100-ms windows with the repairs above; and fitting the card at every stage with ≥ 7.5 GiB headroom. These are the same three lines CCER2 and CCES2 proposed, now in their final ET forms. N3 adds ET2's acts (J-allo-a) for anyone who wants ϑ_N with an argument in the first wave. It needs §1.4 items 1–4, 6 and 11–12 first.

**None of the sets below is ranked. Which set is trained is the operator's.**

| Set (not a ranking) | Designs | Data-centre central | Home days at κ 1.3 / 1.6 / 2.0 | 4090 (one footing) | 3090 (one footing) |
|---|---|---|---|---|---|
| **N1** | base + EQ6 + cache + ET5 | 193.77 (190.34 chunk-batched) | 10.50 / 12.92 / 16.15 | 268 h; 11.2 d | 356 h; 14.8 d |
| **N2** | N1 + ET2 | 207.47 | 11.24 / 13.83 / 17.29 | 291 h; 12.1 d | 385 h; 16.0 d |
| **N3** | N2 + ET2 acts (J-allo-a) | 212.07 | 11.49 / 14.14 / 17.67 | 297 h; 12.4 d | 393 h; 16.4 d |
| *N2 + V-N (for scale)* | N2 + J-vp-n's equal-state block | 209.33 | 11.34 / 13.96 / 17.44 | 293 h; 12.2 d | 388 h; 16.2 d |

**Adders for anyone composing another set** (data-centre net; 4090 / 3090 h): ET4 E 15.2 (17.9 / 25.2); ET4 H 10.4 (12.3 / 17.3); ET4 I 13.0 (14.3 / 20.0); ET6 J-tc-a 10.86 (12.5 / 17.5); ET6 J-ct-ag 7.95 on EQ4 main 21.9 (9.2 / 12.0 + 24.1 / 30.9); ET6 J-iv-a 4.85 on EQ5 gates 10.4; ET6 J-ta″ 8.6 on EQ2 memory 25.45; ET3 main 33.1 (43.0 / 55.3); ET3 join 39.6 (51.5 / 66.5); g3 3.9.

**Prerequisites before any of these runs:** §1.4's v10.6 list (code and tests inside H10's allowance), the V2.pk-d CPU pass, and `perf.block_profile` with the fast-path timing at the gate's measured clip share.

**What N1–N2 do not train:** her acts (N3, or EQ2, J-ct-ag, J-iv-a, J-tc-a, ET4 E or H would), ϑ_N with an argument (N3), replay (ET3), and EQ3 or EQ5 beyond its gates.

---

## 8. Slots for round EU (a WIDENING round: at least half the designers start from new fields or viewpoints)

### Six designers (if EU starts before 2026-12-23 03:00 KST)

| Slot | Kind | Task |
|---|---|---|
| **EU1** | deepen ET1 | **v10.6 and harness v20:** §1.4's thirteen items as code and tests. The phase-0b blockers come first: the ghost layout (O-1), leaf granularity and the class lattice (O-2), determinism and tolerances (O-3), the `num.hard` exemption (O-4), one `BodyLaw`, the gap hook's name and frozen rings, `inp.pad`. Then the [P-ETn] rows at CCET1's recounts, `nest.et_on_es`, and the sets re-summed on one footing, none ranked |
| **EU2** | **new field: neural controlled differential equations and rough paths** | a short trained state driven by both people's input path, with gaps handled natively as path increments (log-signature over a window, the state as a learned vector field integrated along it). It is judged on what it learns across real and synthetic gaps without a separate absence step, against EQ6 and J-vp at equal state |
| **EU3** | **new field: differentiable sequential Monte Carlo** | her state as a small weighted particle set over unnamed latent causes of both people's next seconds, resampled by a differentiable or soft rule. It is trained on L_pred with the particle count as engineering. Its question is what a carried distribution (not a mean and variance) adds on Seamless's 100-ms windows, priced per card (resampling is launch-bound) |
| **EU4** | **new viewpoint: object-centric slots** (slot attention) | a fixed number of unnamed slots that compete for both people's channels each frame and persist across frames: one operation, three lines. Its question is whether competition between slots gives typed state without named categories, at equal state against v10's map |
| **EU5** | deepen ET2 + ET5 | the body line in one code object across its two cheapest hosts: ET2 lean and J-vp-n under one `BodyLaw` (§2.2's table closed), J-allo-a under the act contract, W_d's scale, the record-level reach bar, priced per card |
| **EU6** | deepen ET4 + ET6 | one acts line for sets with and without the bank: H against ET6's J-tc-a under the contract, the K + 2 ghost layout, the measured-scale saturation rule, ε_max's calibration-gated prints, and the J-ta″ / J-ct-ag κ̂ on one footing |

Three of six slots (EU2–EU4) start from fields or viewpoints not used since EA, which meets the widening rule.

### Two designers, one critic (if EU starts after 2026-12-23 03:00 KST; at least one from a new field)

| Slot | Kind | Task |
|---|---|---|
| **EU-a** | deepen ET1 | v10.6 / v20, phase-0b blockers first: the ghost layout, leaf granularity and the class lattice, determinism and tolerances, the `num.hard` exemption, one `BodyLaw`, the gap hook and frozen rings, `inp.pad`. Then the [P-ET5] and [P-ET2] rows filled |
| **EU-b** | **new field** (neural CDEs and rough paths, or the operator's choice among EU2–EU4; else neural CDEs) | one short trained state from that field, written to v10.6's slot contract, with its gap behaviour and its price per card on §3's footing |

The single critic covers mathematics, trainability and the standing checklist together.

---

No experiments, training or simulations were run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
