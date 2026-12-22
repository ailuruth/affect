# Critic CCEU2, round EU: trainability and implementability on the home card

Critic CCEU2, round EU, 2026-12-22. My angle is the CCEU2 row of the brief's Critique table:
- whether EU1 (code base v10.6, harness v20) can be coded directly with every hosted setting and fits a 24-GB card with headroom;
- whether each EU operation trains stably on Seamless's 100-ms windows, what it learns across gaps, and what it costs in both hardware classes;
- whether EU1's harness part is sufficient, fair and consistent with the files as written.

**Read for this file:**
- op-round-EU/00-brief.md (its Critique section is my brief);
- problem-core-operation.md (the decision of 2026-12-21, last section);
- brief.md at the repository root (there is no research/mechanism/brief.md);
- the top of report.md (the summary, the open list with its context notes, Report 145);
- critic-CCET1.md and critic-CCET3.md (counts, joins, picks, slots); critic-CCET2.md in full;
- EU1–EU6 in every section that touches counts, interfaces, gaps, stability, memory and price, and their ET parents (EU2, EU3) or named nearest lines (EU4: J-vp; EU5: v10's setting C, EQ6, EH2; EU6: EH2) where an EU file points to them;
- critic-CCEQ2.md §3 for the one κ footing (type priors T 1.6 / 2.6, W 2.0 / 2.1, L 0.9 / 1.1, D 0.8 / 1.0 for 4090 / 3090), and EQ6 §11 for the per-run footing of a launch-bound loop (3.36 per main run);
- one earlier harness file (EI3) for the gap law's shape (0 with p = 0.1, else log-uniform on 10 s – 1 day, between interactions of a chained life).

No data, loader output or data-prep file was opened. Shapes are the ones the EU and ET files quote, which CCER2 and CCES2 checked against loader.py's code.

**Terms (as CCET2):** *data-centre* = A100-80G-class GPU-h. *Home* = one 24-GB card; home h = data-centre GPU-h × κ at κ 1.3 / 1.6 / 2.0 (central 1.6); days = home h ÷ 24. The **4090 / 3090** columns use per-block κ̂ on **CCEQ2's one footing** (its type priors × each owner's time shares). Memory rule: headroom ≥ 1.8 GiB with a display, ≥ 2.0 headless, read at device level. **Sensitivities beside, not in, the central figure.**

My private arithmetic is in /tmp/claude-0/CCEU2/sets.py (κ̂ on the one footing, set sums, EU5's two-pass correction). **None of it is evidence.**

---

## 0. Equation count first, and longer or shorter than the parent

Figures are the designers' own count tables on CCEH1's script; CCEU1 owns the recount.

| Design | Lines | Main count (weak / R sym. / R wr.) | Parent or nearest earlier line (same footing) | **Change** |
|---|---|---|---|---|
| **EU1** v10.6 + harness v20 | 3 per setting (2 in the chain primary) | **2,954** over 28 blocks, byte-identical | ET1 (v10.5) 2,954 | **same (0 %)** |
| **EU2** need family, one body law | 3 per setting (A, B, C) | **A — / 462 / 541; B 619 / 666 / 749; C — / 744 / 823** | ET2 468 / 547; ET5's J-vp-n 618 / 665 / 748; ET3's join 749 / 828 (CCET1's bound compact form 744 / 823) | **A shorter −6 (−1.3 %)** (a display seam closed: the load the code computes); **B +1, a tokenizer correction, content identical**; **C shorter −5 (−0.7 %) against ET3 as filed, identical to the compact form CCET1 asked to bind** |
| **EU3** acts line of record | 3 per setting | **record line 917 / 937 / 1,020; E 1,156 / 1,176 / 1,259; perm 1,248 / 1,268 / 1,351** | ET4's H 917 / 937 / 1,020; ET6's J-tc-a 942 / 962 / 1,045; ET4's E and perm | **identical to ET4's H; shorter −25 (−2.7 %) than ET6's J-tc-a**; E and perm identical; every other act line identical |
| **EU4** slow manifold (J-sm), new field | 3 | **209 / 229 / 312** (state rules 1) | **J-vp (ET5 main) 372 / 392 / 475** (named); ET2's body 468 / 547; v10's S 273 | **shorter −163 (−43.8 % / −41.6 % / −34.3 %)**: no write rule, ring, projection or clip |
| **EU5** particle state, new field | 3 | **392 / 412 / 495** (state rules 2) | **v10's setting C 354** (weak), named as the closest kind; J-vp 372 / 392 / 475; EH2 292; EQ6 560 / 580 / 663 | **longer +38 (+10.7 %) than setting C**; +20 (+5.4 %) than J-vp; +100 (+34 %) than EH2; −168 (−30 %) than EQ6 |
| **EU6** unnamed categories, new field | 3 | **409 (R sym.) / 488 (R wr.)** (state rules 1) | **EH2 292** (named); ET2 468 / 547 | **longer +117 (+40.1 %) than EH2** (+59, +20.2 %, without x's definition); shorter −59 (−12.6 %) than ET2 |

**Verdict on the count.** Every design keeps three lines per setting. EU1 and EU3 are unchanged to the token. EU2 is shorter in A and C, and B moves by one token of tokenizer artifact. **No repair in this file adds a line or a displayed token** except where marked "display" (one optional `sg` in EU6's line (1), as an arm, §2.5), which CCEU1 would count.

**Out:** none. Every objection below has a repair that keeps its design at three lines, learned and unnamed.

---

## 1. EU1: code base v10.6 and harness v20

### 1.1 Strongest form

EU1 turns every code-base objection of round ET into code, tests and labels with no display change. The parts that matter on this angle:
- **Value coverage closed** (v10.6-1): `Family.max_delay` with a window of `max_delay + 20` and `guard.window_covers`; taint by tangent, value or forced flip to a fixed point; `hard.force` with a flip defined per op kind; natural flips demoted to a log; a same-key control run under deterministic kernels. This closes CCET1's serious objection in the right way: a site behind another site must now be exercised, and a kernel's nondeterminism can no longer pass as a dependence.
- **My four ET items in the form I asked** (v10.6-2 to -5): K_g = `ghost_k` + 2 with fixed claims; leaves as `LeafSpec` slices with a {source, own_cf, realised} lattice; `det_mode()` with tolerances; the tag-aware `num.hard` scan, now also catching `_local_scalar_dense`, `nonzero` and boolean masks.
- **One `BodyLaw`** with `coef` and `composed`, one temperature, one ladder, one horizon, and `body.law_shared` comparing forward and backward. **One `NeedPort`** with the corrected initialisation.
- **Two durations on the absence row, frozen rings, pads as the identity**, and the iterator margin.
- **A generic slot contract (A.11, N1–N18)** that a new field can file against: `gap_form ∈ {substep, native}`, `capacity`, `hard.sample`, deterministic substitutes, its route prefix.
- **B.1 re-sums seventeen sets and eight scale rows.** I re-ran them: B.1 reproduces CCET2's X1–X11 and N1–N3 to the hundredth, CCET1's H1 and H3, and CCET3's rows after the sensitivities-beside re-booking of ET4. The 4090 hours check on Y1 (293) to the hour.

**For every EQ, ER, ES and ET family, v10.6 is codable as written.** It fits the card: it adds no parameters, and coverage runs at B = 8 take < 1 GiB.

### 1.2 Does v10.6 admit every EU family as filed? The reconciled interface list

The EU owners filed against v10.5 or v10.6 in parallel with EU1. I read each list item by item against EU1's v10.6-1 to -19, A.10 and A.11:
- EU2's E-1 to E-16;
- EU3's I-1 to I-18 (§11);
- EU4's ten items (§11), with its nonlinear sequential scan type and a gap hook that runs the family's own line;
- EU5's U-1 to U-11;
- EU6's ten items (§10), with the O12- prefix and the [P-EU6] column.

Key: "✓" = v10.6 has it as written; "≈" = present in another form or name; "✗" = absent or in conflict.

| Asked by | Item | v10.6 | **What v10.7 must still add or settle** |
|---|---|---|---|
| EU2 E-1, E-13 | **who forms the absence flow** | **✗ (conflict)** | v10.6-6/-8: the host forms D_flow through `W.own_time` and passes it to `BodyLaw.composed(x, gap, D_flow, dt)`; "no family forms it". EU2's `BodyLaw.step(x, gap, D_clock, held, dt)` forms D_clock·(1 − held) inside the law, reading `rows.body_held(u)`. Two codes, one law, different call sites: `body.law_shared` cannot hold across them. **Take EU1's** (one place for `own.time`); `step` becomes an alias of `composed`; `rows.body_held` becomes an alias that reads `W.own_time` |
| EU2 E-1 | **the dead zone's backward implementation** | **✗ (conflict)** | EU1 codes `DeadZone` (a custom autograd function: backward g·σ(βz)). EU2 codes `ramp_st` (relu + softplus straight-through: backward computed as (g/β)·σ(βz)·β by autograd). The forwards are bit-equal; **the backwards round differently**, so `body.law_shared`'s backward clause fails between the two codes. One implementation (`DeadZone`, one kernel), `ramp_st` retired; ET2's Ψ-tail calls the same function |
| EU2 E-1, E-3 | **`run` / `run_fused`; FMA contraction** | ✗ | v10.6 has no runner. EU2 adds `run_fused` (one sequential kernel per chunk, FMA off), `rest`, `anticipated`; but its `run` *returns* `run_fused`, so `body.run_fused_bit` against `run` compares the kernel with itself (vacuous). Add **`run_ref`** (the Python loop of `apply`, unfused), the test fused-against-`run_ref` **bit for bit on the forward**, **to O-3's tolerance on the backward** (gradient accumulation order into b_t from the next step and from the read differs from autograd's); FMA contraction off is a `det_mode()` clause for this kernel (Triton fp-fusion off, or `__fmul_rn`/`__fadd_rn`) |
| EU2 E-1 | **parameter names** | ≈ | `MLPk`, `tau_a` (EU1) against `MLPi`, `T_a` (EU2): two state-dict layouts break `nest.bodylaw_et2`, `body.init_from` and checkpoint reuse. One layout (EU2's letters are the display's) |
| EU2 E-2 | **`need.port` signature and tests** | ≈ | EU1: `forward(base, d_hat, w) → (key, twin)`, one window per call; EU2: `key(base, dn, perm) → key`, all windows in one einsum, with `perm` for the sham derangement. Different shapes are not bit-equal (O-3). One class: all windows in one call, returns (key, twin), takes `perm`. One test namespace: EU1's `_twin_equal`, `_split_product`, `_write_blind`, `_inert_empty`, `_init_scale` plus EU2's **`port.surrogate_reach`** and **`port.sham_derangement`** (no fixed points), which v10.6 lacks |
| EU2 E-4 | **a value-neutral path choice** | ✗ | J-vp's fast-path norm check is `hard.cmp`. Its forced flip changes stored values only by rounding (fast path against fallback within the 10⁻⁵ margin), so forced coverage would mark every leaf as moved. Add the op kind **`hard.path`**: its forced flip is compared at O-3's tolerance, not bit for bit |
| EU2 E-5; EU1 v10.6-1 | **`max_delay` of A and of C** | ✗ (two values) | A: EU2 600, EU1 601 (the ring's lifetime + 1; take 601). **C: EU2 proposes the store's 99th-percentile age, declared in phase 0a; EU1 runs replay to the life's end.** A percentile is not an upper bound, so `guard.window_covers` would raise "declared delay too short" on any life where an item survives longer. Take EU1's (`None`: to the life's end) |
| EU2 E-8 | **the R-N cell** (sham need on C's port) | ✗ | `requires_cells` holds L-bχ, L-b, V-N, V-T, V-J but not R-N. Add it; +1.2 data-centre GPU-h on every set holding the join (§4) |
| EU2 E-12 | **the ladder's base for C** | ✗ (two values) | EU1: ET3's base ×10, rule moves either way. EU2: base ×1 in every family, rule "below 0.1 → ×10". The owner's base wins (engineering, the owner's); the downward clause of EU1's rule applies only from ×10 |
| EU2 E-9; §2.4; §2.2 | never-list additions; evaluation hooks | ≈ | add H_d, β_r, β_s, the ladder rule, T_a's and W_d's initialisations, `run_fused` against `lin_scan`, the one-sided tail, recompute-on-change for ϑ_N to B.6; add `body.copy_compare`, `port.need_active_share`, `port.body_grad_share` to v10.6-18 |
| EU2 E-14, E-15 | hosted rows; `nest.eu_on_et` | ≈ | [P-EU2] at A 462 / 541, B 619 / 666 / 749, C 744 / 823 (CCEU1's recount). C at ET3's flags is not bit for bit on gap frames (tolerance) and differs at `held` = 1 by ET3's coding omission; under v10.6-15's rule it supersedes ET3's join **by recount, not by nest** (label owed: ET3's filed numbers at β_s = 20 are not reproduced) |
| EU3 I-1 | **one bank flag** | ≈ | EU3: `tc.bank ∈ {off, tilt, perm}`; EU1: `tc.bank_form ∈ {tilt, perm}` with the bank's presence implied. Take EU3's single flag; `bank_form` an alias. Keep EU1's **`tc.mark_view`**: `nest.tcah_tca` to ET6's J-tc-a needs `mark_view = her_masked` |
| EU3 I-4; EU1 v10.6-1 | **`max_delay` of E** | ✗ (two values) | EU1: δ + max Λ + 1 (= δ + 31) for E and the perm arm; EU3: **δ + 2 for the record line and E**, δ + 31 for the perm arm only (the lags Λ exist only in the arm). EU3's is the owner's per-form declaration and `window_covers` checks it; EU1's row becomes the host default for an undeclared form |
| EU3 I-5, I-9 | **a crossing guard on the tilt bank; a registry blacklist** | ✗ | v10.6 has `guard.perm_no_crossing_reader` only. Add **`guard.bank_no_crossing_reader`** (tilt bank; a registered-hook list for rule (iii-b), offline only) and the rule that **no `num.hard` site may be registered on 𝓜, 𝓜 − 𝓜⁰, θ, g or E_{t,i}** (a blacklist the dispatch scan reads) |
| EU3 I-9; EU3 §10.3 | **guard version name** | ✗ | EU3 calls `guard.act_reader` "v3 (one name)" and lists tangent and value coverage only; v10.6 is **v4** (with forced flips). One name: v4. EU3's contract group runs v4 |
| EU3 I-11 | **the head start** | ≈ | v10.6-13 sets ŝ's bias from R's pre-fit; EU3 also sets **ẑ^act's bias** from it and adds `acts.head_init_matches_prefit`. Add both |
| EU3 I-10 | **Gauss–Hermite nodes** | ≈ | v10.6-13: 64 where `ctg.centre_scale` reports s > 4, "or 64 throughout; [P-EU3]'s to file". EU3 files 64 throughout. Take it; `ctg.gh_nodes_64` |
| EU3 I-16 | nests | ≈ | `nest.eu3_et4H`, `nest.er6_tca` as aliases of `nest.eu_on_et` and `nest.tcah_tca` |
| EU4 items 1, 2 | **a nonlinear sequential scan; a gap step that runs the family's own line n times** | ≈ | `family_loop` already runs any `step` per frame, and `gap_substep` may iterate internally, so J-sm is admissible as `gap_form = substep` with an internal loop. Add **`Family.scan_kind ∈ {affine, nonlinear_seq, per_frame}`** (read by `perf.block_profile` and the κ rows) and `sm.gap_is_line` to the conformance group |
| EU4 item 2; EU1 v10.6-8; EU2 E-1 | **which duration a "fades" decay reads** | **✗ (ambiguity)** | v10.6-8 gives "the **clock** Δ (ages, time stamps and every decay a family declares 'fades')" and "the flow D_flow = κ_u(Δ)·(1 − held)". EU4's floor fade reads **κ_u(Δ)** (so a stopped clock stops it); EU2 passes D_clock = κ_u(Δ). Raw Δ and κ_u(Δ) differ under the warped and stopped `absence_clock` rows. `W.own_time` must return **three** quantities: Δ_raw (ages and stamps), **D_clock = κ_u(Δ)** (every "fades" decay, the floor's included), D_flow = D_clock·(1 − 𝟙^held) |
| EU4 item 3 | **`num.hard` on a parameter-only comparison** | **✗** | J-sm's substep count n = min(⌈D_f/τ_∅⌉, 256) reads τ_∅, a parameter. v10.6-5 exempts only schedule- or input-tagged operands, so `ceil`, `clamp` and `int(n.max())` raise. Either a `param` tag in the scan, or (my repair, §2.3) **n from the schedule only**, which also removes a host sync per gap |
| EU4 item 4; EU5; EU6 §10 | **leaf classes for acts-refused families** | **✗** | The lattice is {source, own_cf, realised}, and any set holding `realised` with another class is forbidden. EU4 declares z "joint"; EU6 declares `joint (via R)`, `his via R`, `own`, `own output`, `population`. Read as lattice classes, every joint state element of an acts-refused family (moved by her recorded frames and by his) would be {source, realised} and raise. `realised` means "lived after her act"; with no act, nothing is realised. Rule: **for `acts_forms = ∅` every stored element is {source} for the value-form check;** the owners' descriptive tags are labels for drain scopes and routes, not lattice classes |
| EU4 item 9 | exact σ_max per optimiser step | ≈ | ET5's helper (v10.6-12) generalised to `num.sigma_exact`; computed as **√λ_max of the R × R Gram matrix UᵀU** (exact, cheap at R = 32, deterministic), gradient by the top eigenvector under stop-gradient |
| EU5 U-1 | **`hard.categorical`** | ≈ | v10.6-5 has `hard.sample(site, key)`. Add the categorical kind (inverse CDF on keyed uniforms; `cumsum`/`searchsorted` registered there) and its **flip for `hard.force`**: the adjacent bin in CDF order. v10.6-1 defines flips for step, topk, argmax and round only |
| EU5 U-2; v10.6-14 | **keyed streams in general** | ≈ | v10.6 keys VIB noise and acts draws. Generalise to `iter.keyed_stream(name, shape)` with EU5's `ps.eps`, `ps.u` and **per-particle VIB noise**; **keys indexed by the real-frame counter, never by chunk position**, or `iter.pad_identity` fails for every keyed family once pads move boundaries |
| EU5 U-3, U-4 | **a mixture read; `score` reading the horizon draws; a two-pass decode** | ✗ | A.11 has no member for a family whose read is a mixture of per-hypothesis decodes. Add `W.read_mixture` (the host's decoder on [B·N] rows, the moment-matched (μ, σ²) to L_pred, the components to `score`), `aux.horizons`, the two-pass exact mixture gradient with `ps.decode_microbatch`, `slot.conform.read` extended, `ps.mix_two_pass_equal` (tolerance) |
| EU5 U-5, U-6 | **a per-family schedule bit; log(1 + Δ) on the absence row** | ✗ | `sch.resample` (every k_r frames, never on gap or pad frames) as a schedule-tagged tensor **per stream**; the absence row carrying log(1 + Δ) as an input column for families that ask for it |
| EU4 §13; EU5 U-9; EU6 item 4 | **route prefixes** | **✗ (collision)** | EU1 reserves **O12- for [P-EU4], O13- for [P-EU5], O14- for [P-EU6]**. EU6 files O12-1…O12-4; EU4 files S-1…S-3; EU5 files PS1–PS5. Renumber: EU4's S-n → **O12-n**; EU5's PSn → **O13-n**; EU6's O12-n → **O14-n**. `names.aliases` maps the filed names |
| EU6 item 6 | **a his-half drain** | ✗ | form (ii) resets Y's his columns to Y₀'s. `drain(scope)` needs a declared **`DrainSpec`** (slices per scope) apart from `LeafSpec` |
| EU6 item 7 | **a shared evaluation** | ✗ | EG6's recurrence slice on frozen embeddings, identical for every entrant, as a harness evaluation (read by nothing) |
| EU6 §10 | **no ghost** | ≈ | EU6 writes `ghost_k = 0`, which is outside the registry (K_g = `ghost_k` + 2). Acts-refused families take **no ghost tensor** (`inp.ghost` absent; `ghost_k` n/a); `acts.ghost_slots_disjoint` skips them |
| EU4, EU5, EU6 | **equal state** | ✗ (three definitions) | EU4 counts numbers carried across a gap (windows cleared at gaps excluded); EU5 counts all carried numbers (1,040); EU6 counts Ξ only (813 per slot) against EH2, and its ring and buffer are cleared at gaps. `sets.equal_state` must state one: **numel carried across a gap**, with numel carried across a chunk printed beside |
| all EU | [P-EUn] rows, κ̂ and memory rows | by design | §3; EU5 and EU6 at CCEU1's count rulings (EU5's Sinkhorn arm) |

**In short.** v10.6 admits every ET family once its owners' 0b items are in. **It admits no EU family as filed without at least one more item:**
- **EU3** needs the fewest: one bank flag, E's `max_delay`, the tilt-bank guard and blacklist, the guard's version name, ẑ^act's head start, 64 GH nodes.
- **EU2** needs the absence-flow call site settled, one dead-zone backward, `run_ref` and the fused-kernel test, one port class and test set, `hard.path`, the two `max_delay` values, R-N, the ladder base.
- **EU6** needs its route prefix, the acts-refused lattice rule, `DrainSpec`, the shared slice, "no ghost", and the equal-state definition.
- **EU4** needs `scan_kind`, the three durations, a schedule-only substep count (or a `param` tag), the acts-refused lattice rule, `num.sigma_exact` and its route prefix.
- **EU5** needs the most: `hard.categorical` with its flip, keyed streams by real frame, the mixture read with its two-pass decode, a per-stream schedule bit, log(1 + Δ), its route prefix and the lattice rule.

None of these changes a display line.

### 1.3 Objections to EU1, each with a repair

**O-1 (consistency, 0 tokens): three durations, not two.** Shown in §1.2. *Repair:* `W.own_time(Δ, cfg) → (Δ_raw, D_clock, D_flow)`; every family's "fades" decay reads D_clock; ages and stamps read Δ_raw; `slot.conform.gap_fold` checks a stopped clock (D_clock = 0) leaves every "fades" decay at the identity.

**O-2 (serious for hosting any new field; 0 tokens): the class lattice is written for act families only.** Shown in §1.2. With it as worded, `guard.leaf_pure` raises on EU4's z, EU5's Z and ℓ, and EU6's Ξ the first time the value-form check runs, because each element moves under her recorded frames and under his. *Repair:* the acts-refused rule ({source} only; descriptive tags as labels). Test: `guard.leaf_pure` on J-sm's z passes; on ES2's filed record still raises.

**O-3 (consistency, 0 tokens): route prefixes collide.** Shown in §1.2. *Repair:* the renumbering, with `names.aliases` and `slot.conform.routes` checking that each family files only under its own prefix.

**O-4 (implementability, 0 tokens): the one body law has two codes.** EU1's §2.3 and EU2's §2.5 disagree in the D_flow call site, the dead-zone backward, the runner, and parameter names. *Repair:* §1.2's four rows; `body.law_shared` runs on the merged class only.

**O-5 (fairness): keyed draws must be indexed by real frame.** Moving chunk boundaries with pads (v10.6-9) shifts every chunk-position index. *Repair:* the key is (seed, stream, interaction, real-frame counter, site); `iter.pad_identity` runs on one keyed family (EU5 or J-allo-a) in phase 0a.

**O-6 (pricing footing):** EU1 books v10.6-1's coverage at ≈ 1.5 beside every set and prices nothing for the new fields (correct until filed). EU3's price table omits the coverage line, and EU5's and EU6's prices use other footings (§3). *Repair:* B.2's rows for [P-EU2]–[P-EU6] from §3's table, coverage beside.

**Sufficient, fair, consistent?**
- **Sufficient** for every ET family with the owners' 0b items, and for EU3 after its six items. **Not yet sufficient for EU2, EU4, EU5 or EU6 as filed** (§1.2).
- **Fair:** one input stage, one κ footing and one L-heavy column hold. Three seams: keys by real frame (O-5), one definition of equal state, and gap placement. EU4's batched substeps would argue for aligning gap frames across a batch (§2.3); if that is ever done, it moves every family's gap placement and must be hashed like the pads.
- **Consistent:** O-1 to O-4.

### 1.4 What v10.7 / harness v21 must still add (one list; no display changes)

1. **Three durations** from `W.own_time` (O-1). [EU2, EU4, every family]
2. **The acts-refused lattice rule** (O-2). [EU4, EU5, EU6]
3. **Route prefixes:** O12- EU4, O13- EU5, O14- EU6; aliases (O-3). [EU4, EU5, EU6]
4. **One `BodyLaw` code:** host-formed D_flow, `DeadZone` only, `run_ref` plus `run_fused` (forward bit, backward tolerance, FMA off), one parameter layout, `rest` and `anticipated` (O-4). [EU2]
5. **One `NeedPort`:** all windows in one call, (key, twin), `perm`; one test namespace including `surrogate_reach` and `sham_derangement`. [EU2]
6. **`num.hard` kinds:** `hard.path` (value-neutral, tolerance-compared), `hard.categorical` with its flip; a `param` tag or the schedule-only substep rule; the blacklist on bank quantities. [EU2, EU3, EU4, EU5]
7. **`max_delay` per form as the owners declare** (EU3's δ + 2 for E), host defaults only for undeclared forms; A 601; replay to the life's end. [EU2, EU3]
8. **Keyed streams by real frame**, including per-particle VIB noise (O-5). [EU5, every keyed family]
9. **A mixture read:** `W.read_mixture`, `aux.horizons`, two-pass decode, `ps.mix_two_pass_equal`. [EU5]
10. **Per-stream schedule bits** (`sch.resample`); log(1 + Δ) on the absence row on request. [EU5]
11. **`Family.scan_kind`**; `sm.gap_is_line`; `num.sigma_exact` by the Gram matrix. [EU4]
12. **`DrainSpec`**; the shared recurrence slice; "no ghost" for acts-refused families. [EU6]
13. **One `sets.equal_state` definition** (across a gap; across a chunk beside). [EU4, EU5, EU6]
14. **EU3's items:** one `tc.bank` flag with `mark_view` kept; `guard.bank_no_crossing_reader`; guard v4 by name; ẑ^act and ŝ head start with `acts.head_init_matches_prefit`; 64 GH nodes; nest aliases. [EU3]
15. **EU2's items:** R-N in `requires_cells`; C's ladder base ×1; never-list and evaluation hooks; [P-EU2] superseding ET3's join by recount, with its label. [EU2]
16. **[P-EUn] rows** at CCEU1's recounts, §3's κ̂ and memory rows, and the sets of §4. [all]

All of this is code and tests inside H10's allowance. No item needs data, and none adds a line.

---

## 2. Per design: stability on 100-ms windows, gaps, objections with repairs, memory

### 2.1 EU2: the need family in one file on one body law

**Strongest form.**
- Three need-bearing families, each a complete three-line operation, now on **one law in one alphabet**: the 𝒮 definition is the same byte string in all three displays, and d̂ the same in B and C.
- CCET2 §2.2's table is closed item by item: one class, one composition (`held` inside it), one backward temperature β_r = 10 wherever the lack has a dead zone, one starting horizon (≈ 10 s), one ladder {×1, ×10} with a measured rule, one optimiser group.
- **One need port** on two memories, initialised so that the worst tilt at birth is ≈ 0.9 at every key width (my check of the arithmetic agrees: E‖W_d d̂‖² = ‖d̂‖²/8). EU2 restates the gradient at birth honestly: at T_a = 10 s only ≈ 10 % of variables lack at the rest balance (33 % at 30 s), yet every variable gets body gradient from step 0 through the backward ramp (σ(−0.49) ≥ 0.38).
- **A display seam found and closed** (A showed ℓ(x, 𝟙^gap) where the code computes ℓ(x, 0)), and a tokenizer artifact found in ET5's count.
- U1–U4 hold for the whole family, with the input-stream clause stated (what U3 does not cover).

**Trains stably?** Yes, as ET2, ET3 and ET5 were found to. Four points.
- **EU2-T1: the fused runner "priced at 0" holds.** The rates read only x and γ, never b, so A and B are formed batched before the run. The run is one elementwise recurrence over [B, 8] per chunk: one launch forward, one backward, microseconds. Even the unfused fallback (`run_ref`: ≈ 1,800 launches per chunk, forward and backward) is a few per cent of a per-frame family's launches. On A's lean block that is ≤ 0.3 data-centre GPU-h, as a sensitivity beside, not booked. What is not priced is the engineering of a custom kernel with its backward. *Repair (code only):* §1.4 item 4 (`run_ref` as the reference; forward bit, backward to tolerance), so the test is not vacuous.
- **EU2-T2: Adam at ε = 10⁻¹² on three body copies.** EU2 keeps W_d small and relies on Adam to make the first steps full-rate. Full-rate steps from a small, noisy gradient are also full-rate random walks (CCET2's ET2-T2, now in three places). *Repair (log only):* `allo.theta_walk` extended to B's and C's bodies (`body.theta_walk` per copy), printed beside the ladder's ratio. The ladder rule reads the update ratio, which a walk inflates; print the walk's path/displacement ratio beside it so a walk is not read as learning.
- **EU2-T3: C's base moves from ×10 to ×1, and the starting active share falls from ≈ 33 % to ≈ 10 %.** Both slow C's W_d at birth (it gets gradient only where d̂ ≠ 0). This is safe (no divergence) and measured by the ladder. *Repair (label):* C's gate prints `port.need_active_share` at 1 %, 5 % and 20 % of the run, so a port that stays inert is seen before the main run.
- **EU2-T4: `max_delay` of C** must be "to the life's end" (§1.2), not a percentile.

**Across gaps.** One composition everywhere: the absence at the absent frame (γ = 1, D_flow), then the real frame (γ = 0), folded into one affine pair; the real frame never reads the gap flag. C's `gap_substep` decays the map, replays within the budget (reading the pre-gap body, as filed) and holds the store; the body moves only in the frame's composed pair. A learns the absence response on synthetic gaps only (labelled). Exact by construction under U1.

**Memory.** A ≥ 7.5 GiB (per-frame acts ≥ 17; two-pass pass 2 ≥ 7.5); B ≥ 11.5; **C ≈ 5.2–5.5, the thinnest family in the record** (PF6 measures it). The fused runner saves < 2 MB. Pass.

**Price (one footing).** A lean 13.7 → 4090 22.9 h / 3090 29.5 h; A acts 4.6 → 5.9 / 7.7; B: J-vp 9.67 → 11.2 / 16.2, V-N 1.86 → 2.2 / 3.1; **C 40.8 (ET3's 39.6 + R-N 1.2) → 53.0 / 68.5**. The whole family over a base that holds EQ6: 70.63 data-centre, ≈ 95 h (4.0 days) on a 4090 and ≈ 125 h (5.2 days) on a 3090, as EU2 files. The ladder re-runs are beside (0.98 / ≈ 0.9 / ≈ 1.2).

### 2.2 EU3: the acts line of record

**Strongest form.**
- One line of record (ET4's H under ET6's contract), **25 tokens shorter than ET6's J-tc-a**, with Proposition C at every (pull, floor) cell and every column, his mark included, from his own view.
- E and the perm arm hosted on it by one flag. The swap arm keeps its exact live validity with its own label and its guard, now also on the tilt bank.
- Every ET objection placed: the conditioning field F⁺ on her mask and presence; P narrowed; the measured-quantile saturation rule, two-sided; J-iv-a's Schur null (PSD, her columns born at 0); ε_max's calibrated head start; 64 GH nodes; `fd` left unbooked.
- A **30-line forward pass** on v10.6 for the record line, E and the arm on run-level flags, with every hard site named (`chg`, `mark`, `keep`) and the input-only comparisons exempt.

**Trains stably?** As ET4 and ET6, which CCET2 found stable (C, 𝓜, 𝓜⁰ in fp64; a bounded bet; a capped weight). The two ET stability repairs are in: the measured 𝓜̄ (ET4-T1) and the calibrated head (ET6-T1). Two points.
- **EU3-T1: the head start sets both biases.** ẑ^act's bias from R's pre-fit mean removes the early mean offset that would otherwise also drive ε to its ±3 bound. *Repair:* none needed beyond §1.4 item 14 (v10.7 must carry ẑ^act's bias, which v10.6-13 omits). `en3.eps_clamp` is printed from step 0.
- **EU3-T2: the coverage cost is missing from the price table.** EU3's contract group runs "v3 with tangent and value coverage"; on v10.6 it runs v4, with forced flips at `chg`, `mark` and `keep` and E's window at δ + 22. *Repair:* book v10.6-1's ≈ 1.5 beside (not in) EU3's block, as for every set holding an act line.

**Across gaps.** v10.6's per-frame reference sub-step: the line's own step on an absence row, the tracker advanced, the draw re-formed, her pending act nulled; ω added once to 𝓜 and 𝓜⁰; rings, traces and the members ring frozen. Correct under v10.6-8.

**Memory.** Record line ≥ 9.3 GiB, E ≥ 9.2, J-ct-ag ≥ 12, J-iv-a's first gate 2.1–2.6 (with the automatic step 2 below 2.5 GiB), ≥ 8.1 at the 1-s tick, J-ta″ ≥ 6.4. Pass.

**Price (one footing).** Record line 10.4 → 12.3 / 17.3 h (in place of J-tc-a's 10.86); E 15.2 → 17.9 / 25.2; I 13.0 → 14.3 / 20.0; J-ct-ag 7.95 → 9.2 / 12.0; J-iv-a 4.85 → 6.1 / 8.0; J-ta″ 8.6 → 11.5 / 15.9 (CCET2's κ̂ 1.34 / 1.85, which EU3 takes). Sensitivities beside: `ghost_k` cells +0.92 / +0.93; measured-𝓜̄ gates +0.47 (E) / +0.38 (I); coverage +1.5.

### 2.3 EU4: a low-rank recurrent state whose slow manifold is learned (J-sm)

**Strongest form.**
- **The shortest operation in the record (229 on R sym.)**, with one state rule and no write rule: persistence is carried by a learned flow of a rank-R rate network, as in the line-attractor work.
- Three guarantees that matter on this angle, each a short proof: **P1, a bounded state** (‖z‖ ≤ 1 for every input and step, with no ceiling constant); **P2, a non-expansive step at every step size**, so backpropagation through time cannot explode through z; **P3, the absence as the same line at an empty input**, a Krasnosel'skii–Mann iteration that settles onto the learned convex resting set.
- Inputs change which directions are slow (P5), which a diagonal SSM cannot do. The floor, the pull and `own.time` are placed exactly, including the fact that the pull cancels from the line at floor 0.
- 0.21 M parameters, 32 carried numbers, ≈ 0.27 M MAC per frame live, ≥ 12 GiB headroom.

**Trains stably?** In the state, yes, by P1–P2: this is the most stable new state in the round. Five points concern the code, the absence loop and the start.

- **EU4-T1 (serious for price and implementability; 0 tokens): the absence substeps, as coded, are batch-serial.** `sm_chunk` runs, at every frame where *any* stream has a gap, `int(n.max())` substeps for the whole batch, masked.
  - *The arithmetic (planning, not evidence).* The gap law puts a gap between interactions of ≈ 3,000 frames (0 with p = 0.1, else log-uniform on 10 s – 1 day). That is ≈ 0.18 gaps per stream per 600-frame chunk, so **≈ 11–12 gap frames per chunk at B = 64**, mostly at different frames. At birth τ_∅ ≈ 3.2 s, so n reaches the cap of 256 for any gap above ≈ 13.5 min (≈ 52 % of non-zero gaps) and averages ≈ 160. That is **≈ 1,800 extra sequential steps per chunk against 600 frame steps**, about 4× the loop's sequential length. At τ_∅ ≈ 30 s it is still ≈ 1,100.
  - The saved activations of every masked substep, p [64, N], are kept for all 64 rows: ≈ +0.8 GiB at N = 1,024, **≈ +3 GiB at V-SM-j's N = 4,096**, which §8's memory row omits.
  - n reads τ_∅ (a parameter), so v10.6-5 raises on it (§1.2), and `gap[:, t].any()` and `int(n.max())` are host syncs inside a launch-bound loop.
  - *Repair (engineering; no display change):*
    1. **n from the schedule only:** n = min(⌈D_f/τ_ref⌉, n_max) with a fixed τ_ref = 1 s, precomputed on the CPU per batch. It is exempt under v10.6-5 and graph-capturable. The substep's a = max(e^{−(D_f/n)/τ_∅}, a_min) still reads τ_∅, so P3's convergence argument and the horizon H_∅ are unchanged.
    2. **Compact the gap rows:** run substeps only on the streams in a gap (gather, step, scatter back, deterministic), which removes the 64-row saved activations.
    3. In the fused form, **one stream per thread block, each looping its own substeps**, so the chunk's time is the slowest stream's, not the sum over gap frames.
    4. Book `sm.substep_share` in `perf.block_profile`.
- **EU4-T2: the horizon binds often at birth.** H_∅ = n_max·τ_∅·ln(1/a_min) ≈ 590 τ_∅ ≈ 31 min at the initial τ_∅, so ≈ 42 % of the gap law's non-zero gaps hit it at birth (my arithmetic). The label is right, but it describes a common case, not a corner. *Repair (pre-registered, by a measured quantity, never by loss):* `sm.horizon_hit` is printed at the gate; if it exceeds 0.25, the n_max = 1,024 cell (EU4's own sensitivity) runs as a gate cell beside main (≈ +0.5 data-centre GPU-h, beside).
- **EU4-T3: the fused footing does not fit the cards as described.** "One persistent kernel per chunk holding Ũ, Ṽ in shared memory, ≈ 256 KB fp32" exceeds the shared memory per block on all three cards (≈ 99 KB on a 4090 or 3090, ≈ 163 KB on an A100; vendor figures from memory). *Repair:* Ũ and Ṽ read from L2 per step (512 KB at bf16 or 256 KB at fp32 fits the 4090's L2; on a 3090's 6 MB L2 it fits, contended), or split across a cooperative grid with a **fixed-order** reduction of Ṽᵀp (no atomics, so `det_mode` holds). The filed launch-bound price stays booked until `perf.block_profile` times either form, which EU4 already rules.
- **EU4-T4: σ_max and the normalisation.** The exact σ_max through `matrix_norm(ord=2)` is an SVD per optimiser step; its gradient direction is ill-defined when the top singular values are near-degenerate, which is where a many-directional slow manifold lives. *Repair:* `num.sigma_exact` as √λ_max of the 32 × 32 Gram matrix (exact, cheap, deterministic), the gradient by the top eigenvector under stop-gradient (ET5's estimator), and `sm.sigma_gap` = (σ₁ − σ₂)/σ₁ logged. At V-SM-j (R = 1,728) the Gram matrix is 1,728², still cheap per step. Weight decay stays on U and V, because a normalised weight's raw norm otherwise drifts upward under Adam and its effective learning rate falls (`sm.raw_norm` logged).
- **EU4-T5: the state starts small and the alive bar reads its scale.** At birth (U, V i.i.d. 𝒩(0, 1), overlaps ≈ 0), ‖T_ξ(z)‖ ≈ 0.07 by my arithmetic, against an encoder output of order 1 entering Π beside it. Bar (i), "spread of ‖z‖ > 0.05", can then fail for scale, not for use. *Repair (pre-registered):* bar (i) reads the **share of Π's pre-activation variance from z's columns** (> 5 %), which is scale-free. Optionally, Π's z-columns initialise at ×10 (engineering, by argument, never by loss).

**What it learns across gaps.** EU4 states it correctly. The absent flow is the same network at ξ = 0, so synthetic gaps teach only the operating point at ξ = 0 (through b) and τ_∅. What persists over a long absence is the learned resting set, fixed by geometry learned in sessions. The floor collapses that set to one point. Two limits apply: flow time beyond H_∅ is not advanced (T2), and chunks are 60 s with the state detached, so no gradient credits a direction for holding past the chunk boundary. The second limit is shared with every family and should be labelled beside the line-attractor score: "a slow direction is rewarded only by within-chunk and cross-gap losses".

**Memory.** Main ≥ 12 GiB as filed, minus ≈ 0.8 GiB for the masked substeps until T1's compaction; V-SM-j ≈ 0.6 + 3 GiB more. Pass in both, with a narrower margin at V-SM-j; `mem.reserved` before that cell.

**Price.** On the record's per-run footing (EQ6's 3.36 for a launch-bound per-frame main run), J-sm's in-session loop has fewer kernels per frame than EQ6's. With the substeps as coded it is ≈ 3–4 data-centre GPU-h per main run, by my planning arithmetic; after T1's repair it is lower. **EU4's 13.5 is therefore conservative, not under-booked; keep it booked until the profile.** κ̂: EU4 borrows ET3's shares (which include a W share for replay's store that J-sm does not have). On its own composition (L ≈ .5, T ≈ .25 for E and Π, D ≈ .25 for the decode) the one footing gives **1.05 / 1.45** (L-heavy 0.95 / 1.23). Block 22.95 (main 13.5 + V-SM 9.45) → **24.1 / 33.3 h** (owner's κ̂ 1.30 / 1.67: 29.8 / 38.3 h). Phase 0b 0.2.

### 2.4 EU5: her state as a weighted set of hypotheses

**Strongest form.**
- **The only design in the record that carries a distribution over whole hypotheses**, with a read that is a proper joint mixture of both people. That is the brief's question answered in equations: two incompatible branches give a two-humped forecast, and a frame that favours one resolves the read without travel.
- **Exact nestings:** a stochastic GRU at N = 1, SIS at ρ ≡ 0, X1's S6 replicas, an ensemble at β ≡ 0, multinomial resampling at α = 1, and **the FIVO objective at the exact cell**, with a proposition stated for it.
- **A decisive ablation written first:** moment-collapse at equal state (C2). If P1 fails, the claim is refuted.
- Keyed inverse-CDF ancestors, a two-pass exact mixture gradient that keeps peak memory at four decodes, the particle count as engineering, and acts refused.

**Trains stably?** The riskiest training problem of the round. Six points.

- **EU5-T1: the ESS bar can pass on a collapsed cloud.** Suppose the weights have collapsed (one particle w ≈ 1) before a resampling frame. Soft resampling at α = 0.5 then gives that particle q ≈ 0.53, so ≈ 8.5 slots copy it at corrected weight ≈ 1/0.53 each, and the rest copy others at ≈ 0 weight. ESS/N ≈ 0.53 sits inside the bar [0.1, 0.9] while **one hypothesis carries all the weight** and the copies differ only by the move's noise (spread 0.1 at birth). With evidence clipped at ±8 nats per frame and resampling every 5 frames, a 40-nat separation between resamplings is possible once β sharpens. *Repair (pre-registered bars, read by nothing else):* ESS/N measured on λ **before** resampling; **`ps.distinct_anc`**, the number of distinct ancestors among slots with corrected weight > 1/(4N), with a bar (median ≥ 3 at N = 16); `ps.anc` flip share as filed.
- **EU5-T2: path degeneracy in the gradient.** The reparameterised gradient reaches early frames only along surviving lineages. After many resamplings within a 600-frame chunk, all slots share few ancestors, so the gradient to early inputs flows through one or two paths (high variance). The dropped score-function term adds bias (labelled by EU5). *Repair (pre-registered rule, by a measured quantity):* log `ps.lineage_depth` (distinct ancestors at lags 50 and 600) and `ps.grad_snr` per parameter group at the gate. If the median distinct-ancestor count at lag 50 is 1, the `ps.resample = sg` arm (already booked) is printed beside main at the full run's scale (+2.16 beside). Never chosen by loss.
- **EU5-T3: the move noise is unbounded.** s_φ is a free linear map, and a GRU passes z through (1 − u)z, so z is bounded only by the relaxation γ. At floor 0, r_z → −∞ gives γ → 1 and a random walk over a life of 40 interactions. *Repair (engineering):* clamp s_φ's output to [log 10⁻⁴, 0] (as G_ψ's log-variance is clamped), registered in `sing.bounds` with its bite printed; `ps.cloud_norm` logged.
- **EU5-T4 (code; 0 tokens): the forward pass branches on per-stream conditions for the whole batch.** `if inp.gap and cfg.absence_flow == 'only_fades'` applies the "only fades" move to every stream when any is in a gap (and a [B] tensor in `if` is either an error or a host sync). `sch.resample` likewise must be skipped only for the streams on a gap frame. *Repair:* `where(gap[:, None, None], …)` and a per-stream resampling mask (§1.4 item 10). Without host syncs the 5-frame block is graph-capturable, which is EU5's stated lever.
- **EU5-T4′ (determinism):** "gathers, not scatters" holds in the forward. **Each gather's backward is a scatter-add**, made deterministic by `det_mode()` (PyTorch's deterministic gather backward) and nondeterministic in training. That is correct as long as no bit-equality claim is made outside `det_mode()`.
- **EU5-T5 (price): the two-pass decode costs one more forward of every decode.** §6.1 prices the decode ×16 for one pass. Pass 1 (no gradient) adds ≈ ⅓ of the decode's forward-plus-backward cost. At a decode share of 0.5 that is +⅙ on every cell that decodes 16 particles: main ≈ 12.6 (not 10.8), and **lean net ≈ 36.3 (not 31.58)**, by my arithmetic. *Repair:* book 36.3 (planning) or have the profile time pass 1; either way the filed figure is low by ≈ 15 %.

**What a carried distribution adds on 100-ms windows (my angle):** the read is computed on [B·N] rows after the scan, so the per-frame loop is cheap. The cost is in the decode (16 × at training, 16–32 M MAC live), which the card holds. Whether the extra shape is learned at 10 Hz depends on T1 and T2. If the cloud collapses to one lineage, EU5 is a stochastic GRU at 16× the decode cost, and C1 and C2 will show it.

**Across gaps.** On the absence row there is no evidence (k = 0) and no resampling; the weights fade on the clock. Under "moves", the GRU reads log(1 + Δ) and the spread is learned in Δ. Under "only fades", an OU relaxation in law toward the population cloud. This needs per-stream masking (T4).

**Memory.** ≈ 9–14 GiB allocated, ≥ 8 GiB headroom with `ps.decode_microbatch = 4`. Pass. Per-particle VIB noise needs its own keyed stream (§1.4 item 8).

**Price (one footing).** EU5 used EQ6's own type priors (launch 1.1 / 1.2, bf16 1.6 / 2.5, decode 1.0 / 1.3), not CCEQ2's one footing. On the one footing with EU5's own shares (L .22, T .28, D .50) κ̂ is **1.05 / 1.47**. With T5's correction (decode share ≈ .55) it is ≈ **1.02 / 1.42**, L-heavy 0.85 / 1.05. Lean net 36.3 → **36.9 / 51.4 h** (filed 31.58 on the one footing: 33.2 / 46.4 h). At N = 8 (priced only), ≈ 23.5 corrected.

### 2.5 EU6: a growing set of unnamed categories

**Strongest form.**
- **The first trained state in the record whose number of used entities grows**: K = 64 static slots with a validity mask (A.11's N5 met), a scale-free learned birth term against a population base, births and deaths as masked writes, and placement from the present only.
- A read that forecasts from each category's lived outcomes at 1, 5 and 15 s and from their disagreement.
- **L_pred only**: no clustering, balance, entropy or birth term, so what survives is what forecasts both people.
- The exact special case is stated (linear attention with births off and ρ = 1), the near-special case (EH2) honestly, and four ablations are written before any run, the two-dimensional one included.

**Trains stably?** Plausibly, with three points at the slots.

- **EU6-T1: low-mass categories can explode the gradient through time.** For a category of mass n ≈ n_min, ∂(U/n)/∂U = 1/n ≤ 2, and the score's gradient λ‖e − U/n‖ is of order 5 for LN'd embeddings (‖e‖ ≈ √32) at λ's initial ≈ 0.7. The next frame writes q·e (‖e‖ ≈ 5.7) back into U. The loop gain ∂U_t/∂U_{t−1} along a young category can then exceed 1 by a wide margin, while old categories (large n) are damped. Over 600 frames that is an explosion path, which the global clip at 1.0 would hide by shrinking every other gradient. *Repair (pre-registered, by a measured quantity, never by loss):* log `cat.grad_norm_by_age` (the gradient norm through Ξ split by category age) at the gate. If the through-state share exceeds 10× the direct path's, the arm **`cat.state_grad = sg`** (stop-gradient on U/n and log n inside line (1)'s scores, an online-EM reading; **display +~8 tokens, CCEU1 to count**) becomes the run. The filed full gradient stays main otherwise.
- **EU6-T2: n_min = 0.5 gives no hysteresis, so slots churn.** A single frame with q ≥ 0.5 on the free slot births a category at n ≈ 0.5. Any fading on the next frame puts it below n_min, which frees the slot, and the next birth reuses it with the remnant. At 10 Hz this can churn slots every few frames (`cat.remnant_share` would show it). *Repair (pre-registered rule):* print `cat.median_lifetime`; if it is below 10 frames (1 s) at the gate, n_min = 0.1 for the run (engineering, measured, never by loss; `cat.capacity_share` printed at both).
- **EU6-T3: no stable identity across checkpoints is not a training problem, but four facts follow.** (a) LeafSpec and `requires_cells` need no identity. (b) Any evaluation that follows a category across checkpoints (O14-4's probes) needs a matching step (Hungarian on prototypes, evaluation only, labelled "a matched index, not an identity"). (c) The K₀ = 16 population slots are parameters and keep their indices, but they can fade, free their index and be reborn as this-life categories at the same index within a life. *Label:* "a slot's index can change meaning within a life"; `cat.index_reuse` logged. (d) Nothing reaches Claude, so no naming question arises from this.

**Code notes (0 tokens):** `put_at` at index k* is a scatter with unique indices (deterministic, backward a gather), so "dense einsums only" is not exact; it is still deterministic. "Tolerance 0 in fp32" holds only at equal shapes and op order (O-3); `chunk_vs_step` takes the stated tolerance. `first_false` is an argmax-kind `hard` site.

**Across gaps.** "Only fades" only: Ξ relaxes toward πΞ₀ over κ_u(Δ) at a learned rate, the ring and the convolution buffer are zeroed, and no placement is paired with an outcome across a gap. The rate is learned on synthetic gaps only (labelled). "Moves" is n.r. and not drawn.

**Memory.** Main: Ξ 16 MB per batch, ≈ 2 GB per recomputed 50-frame segment. Pass with wide margin. **The equal-state cell against EH2 (K = 306)** holds ≈ 3 GB of Y per 50-frame segment before intermediates. Run it at `ckpt_every = 25` and read `mem.reserved` first.

**Price (one footing).** EU6's shares (L .50, T .30, W .15, other .05) give **1.28 / 1.70** on the one footing (owner 1.30 / 1.67). Total 21.1 → **27.0 / 35.9 h**. Like EU4's, the per-run figure (11.0 per main) is above the record's per-run footing for a per-frame family (EQ6's 3.36), even allowing ≈ 1.5–2× EQ6's kernels per frame and the recompute. It is conservative, not under-booked.

---

## 3. κ̂ per card for every EU block, on CCEQ2's one footing

| Block | Shares / source | **4090 / 3090** | Data-centre (net; central) | Home h 4090 / 3090 |
|---|---|---|---|---|
| EU1 coverage v10.6-1 (beside every set) | guard runs, launch-bound, `det_mode` | ≈ 0.9 / 1.1 (L) | ≈ 1.5 | 1.4 / 1.7 |
| EU2 A lean (chunk-batched; fused runner) | T .40, W .45, L .10, D .05 | **1.67 / 2.15** | 13.7 | 22.9 / 29.5 |
| EU2 A acts (per-frame loop) | T .25, W .20, L .50, D .05 | **1.29 / 1.67** | 4.6 | 5.9 / 7.7 |
| EU2 B: J-vp with EQ6 (filed, launch-bound) | L .4, T .4, D .2 | **1.16 / 1.68** | 9.67 (6.24 chunk-batched after the profile, 1.52 / 2.18) | 11.2 / 16.2 |
| EU2 B: V-N block | as J-vp | **1.16 / 1.68** | 1.86 | 2.2 / 3.1 |
| EU2 C: J-rp-hq·𝒮 with R-N | L .50, T .26, W .19, other .05 | **1.30 / 1.68** | **40.8** | 53.0 / 68.5 |
| EU2 phase 0b | — | — | 0.55 | — |
| EU3 record line (J-tc-a·h) | as ET4 H | **1.18 / 1.66** | 10.4 | 12.3 / 17.3 |
| EU3 E on it | J-tc-a's + third view | **1.18 / 1.66** | 15.2 | 17.9 / 25.2 |
| EU3 I (hosted) | EQ6's, two views | **1.10 / 1.54** | 13.0 | 14.3 / 20.0 |
| EU3 J-ct-ag (on EQ4 main) | EQ4 + act head .23 | **≈ 1.16 / 1.51** | 7.95 | 9.2 / 12.0 |
| EU3 J-iv-a (on EQ5 gates) | EQ5, fp64 ≈ .02 | **1.25 / 1.65** | 4.85 | 6.1 / 8.0 |
| EU3 J-ta″ (on EQ2 memory) | EQ2 act head | **1.34 / 1.85** | 8.6 | 11.5 / 15.9 |
| **EU4 J-sm block** (main + V-SM) | **own composition L .5, T .25, D .25** (owner borrowed ET3's: 1.30 / 1.67) | **1.05 / 1.45** (L-heavy 0.95 / 1.23) | 22.95 (13.5 + 9.45; conservative, §2.3) | **24.1 / 33.3** (owner's κ̂: 29.8 / 38.3) |
| EU4 fused (only after the profile) | D .8, T .2 (fp32 scan in one kernel) | ≈ 0.96 / 1.32 (owner 1.52 / 2.18) | ≈ 7.0 per main (owner's) | — |
| **EU5 lean** (N = 16) | owner's shares L .22, T .28, D .50 on the one footing; **with the two-pass decode** ≈ L .20, T .25, D .55 | **1.05 / 1.47 → 1.02 / 1.42** (owner, on EQ6's priors: 1.19 / 1.61) | **36.3** corrected (31.58 filed) | **36.9 / 51.4** (filed: 33.2 / 46.4) |
| **EU6 total** | L .50, T .30, W .15, other .05 | **1.28 / 1.70** (owner 1.30 / 1.67) | 21.1 | **27.0 / 35.9** |
| EQ6 lean; anchor, EN2, g3; cache | — | 1.10 / 1.54; 1.42 / 1.87; 1.80 / 2.35 | 15.7; 146.9 / 20.75 / 3.9; 0.75 | — |

Phase 0a's `perf.block_profile` replaces every κ̂. None is measured. Across the record's blocks, the 3090/4090 ratio on the one footing stays inside 1.28–1.49, which is CCEQ2's band.

---

## 4. The critics' home sets (EU1's Y1–Y17), re-summed with the EU figures (none ranked)

Base = anchor 146.9 + EN2 lean 20.75 + EQ6 lean 15.7 + cache 0.75 = 184.10; sets that add g3 add 3.9. Each ET block is replaced by the EU block that deepens it:
- ET2 → EU2 A (13.7; acts 4.6, unchanged);
- ET5 → EU2 B (9.67; V-N 1.86, unchanged);
- **ET3's join → EU2 C (40.8, with R-N)**; ET3 main (33.1, unchanged; no port, so no R-N);
- ET4 E, H, I → EU3's E (15.2), record line (10.4), I (13.0), unchanged;
- **ET6's J-tc-a → EU3's record line (10.4, in place of 10.86).**

The arithmetic is in sets.py.

**Label (CCEQ3's, kept):** "The cut order applies only inside a set the operator has chosen, on an overrun the operator has accepted. It never selects, ranks or proposes a set. The order of rows follows the critics' files, not any preference."

| Set (not a ranking) | EU1 row | Blocks (EU) | Data-centre | Home days at κ 1.3 / 1.6 / 2.0 | 4090: h; days | 3090: h; days | Δ vs EU1's B.1 |
|---|---|---|---|---|---|---|---|
| Z1 | Y1 | base + A + B + V-N | **209.33** | 11.34 / 13.96 / 17.44 | 293; 12.2 | 388; 16.2 | 0 |
| Z2 | Y2 | base + A + A acts + E | **217.60** | 11.79 / 14.51 / 18.13 | 303; 12.6 | 402; 16.7 | 0 |
| Z3 | Y3 | base + C (with R-N) | **224.90** | 12.18 / 14.99 / 18.74 | 310; 12.9 | 408; 17.0 | **+1.20** (R-N) |
| Z4 | Y4 | base + B | **193.77** | 10.50 / 12.92 / 16.15 | 268; 11.2 | 356; 14.8 | 0 |
| Z5 | Y5 | base + A + B | **207.47** | 11.24 / 13.83 / 17.29 | 291; 12.1 | 385; 16.0 | 0 |
| Z6 | Y6 | base + A + A acts + B | **212.07** | 11.49 / 14.14 / 17.67 | 297; 12.4 | 393; 16.4 | 0 |
| Z7 | Y7 | base + A + A acts + I | **215.40** | 11.67 / 14.36 / 17.95 | 300; 12.5 | 397; 16.5 | 0 |
| Z8 | Y8 | base + g3 + A | **201.70** | 10.93 / 13.45 / 16.81 | 285; 11.9 | 376; 15.7 | 0 |
| Z9 | Y9 | base + g3 + A + A acts | **206.30** | 11.17 / 13.75 / 17.19 | 291; 12.1 | 384; 16.0 | 0 |
| Z10 | Y10 | Z9 + B + V-N | **217.83** | 11.80 / 14.52 / 18.15 | 304; 12.7 | 403; 16.8 | 0 |
| Z11 | Y11 | Z10 + J-vp-n main (only under its rule) | **220.94** | 11.97 / 14.73 / 18.41 | 308; 12.8 | 408; 17.0 | 0 |
| **Z12** | **Y12 and Y17** | Z9 + EU3's record line | **216.70** | 11.74 / 14.45 / 18.06 | 303; 12.6 | 401; 16.7 | Y12 0; **Y17 −0.46** |
| Z13 | Y13 | Z9 + C (with R-N) | **247.10** | 13.38 / 16.47 / 20.59 | 344; 14.3 | 452; 18.9 | **+1.20** |
| Z14 | Y14 | Z8 + ET3 main | **234.80** | 12.72 / 15.65 / 19.57 | 328; 13.7 | 431; 18.0 | 0 |
| Z15 | Y15 | Z9 + ET3 main | **239.40** | 12.97 / 15.96 / 19.95 | 334; 13.9 | 439; 18.3 | 0 |
| Z16 | Y16 | base + g3 + C (with R-N) | **228.80** | 12.39 / 15.25 / 19.07 | 315; 13.1 | 415; 17.3 | **+1.20** |
| *scale* | — | base + EU4 block | 207.05 | 11.22 / 13.80 / 17.25 | 281; 11.7 | 373; 15.5 | new |
| *scale* | — | base + EU5 lean (corrected) | 220.30 (215.68 filed) | 11.93 / 14.69 / 18.36 | 294; 12.2 | 391; 16.3 | new |
| *scale* | — | base + EU6 total | 205.20 | 11.12 / 13.68 / 17.10 | 284; 11.8 | 375; 15.6 | new |

**Reading the table (facts, no ranking).**
- **Under EU3, Y12 and Y17 become one set**: the record line is ET4's H, so "Z9 + ET4 H" and "Z9 + the act line J-tc-a" coincide. EU1's seventeen sets are **sixteen distinct sets** on the EU figures.
- On the EU figures they take **12.92–16.47 days at κ 1.6, 11.2–14.3 days on a 4090 and 14.8–18.9 on a 3090.** Only the three sets holding the replay join move (+1.2 data-centre GPU-h for R-N, ≈ +0.08 day at κ 1.6), plus the merged act-line set (−0.46).
- The anchor still dominates every sum. Every EU block adds 0.1–1.1 days on a 4090 except replay's join (2.2 days) and EU5 (1.5 days corrected).
- **Not booked in any row** (sensitivities beside): v10.6-1's coverage (≈ +1.5 in every row); the body ladder's re-runs (+0.98 / ≈ 0.9 / ≈ 1.2); ET4's saturation reruns (+0.47 E / +0.38 I) and `ghost_k` cells (+0.92 / +0.93); `fd` (+0.88, an option); V2.pk-d's CPU pass (0.1–0.3); EU4's n_max = 1,024 cell (≈ +0.5, if its rule fires); EU5's `sg` arm at full scale (+2.16, if its rule fires); the unfused body runner (≤ 0.3).
- **Configurable only after v10.7:** every set holding EU2's blocks needs §1.4 items 1, 4–8 and 15; every set holding EU3's needs items 6, 7 and 14; a set with a new field needs items 1–3, 13 and that field's own items.

---

## 5. Most promising and boldest (on this angle)

- **Most promising: EU2 (the need family on one body law).**
  - It is the one file that turns a shared law on paper into one code object: one class, one composition, one temperature, one ladder, one port, with tests that compare forward and backward.
  - It carries the record's most trainable new block: J-vp (setting B), unchanged, with a factor-2 descent margin, an exact fast path and ≥ 11.5 GiB headroom.
  - It carries the body with a measured reach, and it got shorter.
  - Its open items are all code (§1.2), and none touches stability.
- **Boldest: EU5 (differentiable SMC).**
  - It is the first state in the record that is a weighted set of whole hypotheses, with a joint mixture read of both people.
  - It is also the most demanding to train: weight collapse at 10 Hz, path degeneracy, a biased gradient, unbounded move noise and 16 decodes per frame.
  - It needs the most new harness: a categorical hard kind, keyed streams by real frame, a mixture read with a two-pass decode, and per-stream schedule bits.
  - It is the only new field whose filed price is low rather than conservative (§2.4 T5).
- **Beside them (facts, not picks):**
  - EU4 is the most stable state by construction (P1–P2) and the cheapest new field in compute. Its absence loop needs one code repair (§2.3 T1) to be cheap in practice.
  - EU3 needs the fewest v10.7 items of any EU file.
  - EU6 is the first growing state, with slot churn and young-category gradients to watch.
  - EU1 is codable for every ET family and for EU3 after six items.

---

## 6. Joins and special cases (each at most three equations)

| Join or nesting | Lines | On this angle | Price adder (data-centre) |
|---|---|---|---|
| **J-sm·𝒮** (EU4 with EU2's body: (1) becomes the tuple (population, body) with 𝒮 on her seat; (2) unchanged; (3) reads [z; ξ°; ξ•; 𝟏_r] with the need port on Π's pre-activation, base formed apart, W_d d̂ its own product) | 3 (tuple flagged "independent components", R-S1) | the body through `BodyLaw`, the port through `need.port`; satiation exact (d̂ = +0 ⇒ the read is J-sm's bit for bit); a sham-need cell at equal state like V-N; J-sm's P1–P3 untouched (the body does not enter z) | ≈ J-sm main + 0.3–1.0 for the body copy, + a sham cell at gate scale (≈ 0.5) |
| **J-ps·sm** (EU5 with J-sm as its proposal: GRU_φ replaced by the step T_ξ of (1)–(2) applied per particle) | 3 | **bounds each particle's mean** (P1) and makes the proposal non-expansive (P2). The move noise still needs T3's clamp. It costs N × J-sm's scan per frame, so it is launch-bound like EU5 | ≈ EU5's lean at N = 16 |
| **J-allo-a under the act contract** (EU3's fifth line) | 3 | as CCET2 §2.6; now written by EU3 and EU1 | 4.6 (unchanged) |
| **EU3's E ⊃ record line = ET4's H ⊃ ET6's J-tc-a** (nestings) | 3 | one acts line serves sets with and without the bank; Y12 = Y17 (§4) | record line 10.4 |
| **Refused** | | EU6 reading EU2's body h° beside x (four lines as EU6 writes it; a three-line form would merge (1) into (2), not written); J-rp-hq·𝒮 with J-vp-n in one state (two write rules, upheld); one body read by two families (upheld); EU5's particles as EU6's categories (two selection rules, resampling and birth, in one state) | — |

**Special cases (exact by flags):**
- EU2: A at the tail off with ES2's surrogate is ES2; B at W_d ≡ 0 is J-vp; C at W ≡ 0 with L-b is ES5 main.
- EU3: at `bank = off` the line is ET4's H (`nest.eu3_et4H`).
- EU4: at rank 0 the read sees ξ alone; with tanh → identity it is a rank-R linear SSM with a zero-order hold (X3-A2's generator, restricted).
- EU5: at N = 1 a stochastic GRU, at ρ ≡ 0 SIS, at the exact cell FIVO.
- EU6: with births off, U frozen, ρ = 1 and κ₀ = 0, normalised linear attention over K fixed keys; near-special case of EH2.

---

## 7. For the home desktop (proposed, not decided; the final training set is the operator's)

From all rounds since EA, on this angle, I propose the same three lines as CCER2, CCES2 and CCET2, now in their EU forms, on the shared base (the v10.x map family with EH2, plus EN2 lean):
- **EQ6** (J-tc, with the reference gap sub-step and stacked views);
- **EU2 setting B** (J-vp final, ET5's line hosted in EU2, with V-N if the port is wanted);
- **EU2 setting A** (the satiable body, lean, on the one `BodyLaw`).

The criteria are: codable on v10.7 with the fewest new items; stable on 100-ms windows with the repairs above; fitting the card at every stage with ≥ 7.5 GiB headroom; no new field yet. Each new field is one gate run from knowing whether its state is alive (EU4: z used; EU5: the cloud not collapsed to one lineage; EU6: slots not churning), and none of those runs exists. Q3 adds the body's acts (J-allo-a under the contract) for anyone who wants ϑ_N with an argument in the first wave.

**None of the sets below is ranked. Which set is trained is the operator's.**

| Set (not a ranking) | Designs | Data-centre central | Home days at κ 1.3 / 1.6 / 2.0 | 4090 (one footing) | 3090 (one footing) |
|---|---|---|---|---|---|
| **Q1** | base + EQ6 + cache + EU2 B | 193.77 (190.34 chunk-batched) | 10.50 / 12.92 / 16.15 | 268 h; 11.2 d | 356 h; 14.8 d |
| **Q2** | Q1 + EU2 A | 207.47 | 11.24 / 13.83 / 17.29 | 291 h; 12.1 d | 385 h; 16.0 d |
| **Q3** | Q2 + EU2 A acts (J-allo-a) | 212.07 | 11.49 / 14.14 / 17.67 | 297 h; 12.4 d | 393 h; 16.4 d |
| *Q2 + V-N (for scale)* | Q2 + J-vp-n's equal-state block | 209.33 | 11.34 / 13.96 / 17.44 | 293 h; 12.2 d | 388 h; 16.2 d |
| *Q2 + EU4 (for scale)* | Q2 + J-sm block | 230.42 | 12.48 / 15.36 / 19.20 | 315 h; 13.1 d | 418 h; 17.4 d |

**Adders for anyone composing another set** (data-centre net; 4090 / 3090 h): EU3 record line 10.4 (12.3 / 17.3); EU3 E 15.2 (17.9 / 25.2); I 13.0 (14.3 / 20.0); EU2 C 40.8 (53.0 / 68.5); ET3 main 33.1 (43.0 / 55.3); EU4 22.95 (24.1 / 33.3); EU5 36.3 corrected (36.9 / 51.4); EU6 21.1 (27.0 / 35.9); J-ct-ag 7.95 on EQ4 main 21.9; J-iv-a 4.85 on EQ5 gates 10.4; J-ta″ 8.6 on EQ2 memory 25.45; g3 3.9.

**Prerequisites before any of these runs:** §1.4's v10.7 list for the blocks held (Q1–Q2: items 1, 4–5, 8, 13, 15, 16; Q3 also item 14), the V2.pk-d CPU pass, and `perf.block_profile` with J-vp's fast path at the gate's measured clip share.

**What Q1–Q2 do not train:** her acts (Q3, or any EU3 line), ϑ_N with an argument (Q3), replay (EU2 C), and every new field (EU4–EU6).

---

## 8. Slots for round EV (a DEEPENING round; it may deepen the new-field lines)

### Six designers (if EV starts before 2026-12-23 03:00 KST)

| Slot | Kind | Task |
|---|---|---|
| **EV1** | deepen EU1 | **v10.7 and harness v21:** §1.4's sixteen items as code and tests. Start with the three durations, the acts-refused lattice rule, the route prefixes and one `BodyLaw`/`NeedPort` code. Then the [P-EUn] rows at CCEU1's recounts, the EU critics' sets re-summed on one footing (none ranked, with the cut-order label), and Y12 = Y17 merged |
| **EV2** | deepen EU2 | **The need family frozen on v10.7:** one body code (host-formed D_flow, `DeadZone`, `run_ref`/`run_fused` with the forward-bit and backward-tolerance test, one parameter layout); one port class and test set; C's `max_delay` to the life's end; R-N booked; `body.theta_walk` per copy; `port.need_active_share` at three gate points |
| **EV3** | deepen EU3 | **The acts line of record frozen on v10.7:** one `tc.bank` flag with `mark_view`; E's `max_delay` δ + 2 proved; the tilt-bank guard and the registry blacklist; ẑ^act's head start; guard v4 by name; coverage priced beside |
| **EV4** | deepen EU4 | **J-sm run-ready:** n from the schedule; gap-row compaction; a per-stream fused or cooperative kernel with a fixed-order reduction; σ_max by the Gram matrix; a scale-free alive bar; the horizon cell's rule; κ̂ on its own shares; **J-sm·𝒮** written and counted (§6) |
| **EV5** | deepen EU5 | **The particle state run-ready:** distinct-ancestor and pre-resampling ESS bars; the lineage-depth rule for the `sg` arm; s_φ's clamp; per-stream gap and resampling masks; the two-pass decode priced; κ̂ on one footing; the OT arm's count ruling; optionally **J-ps·sm** |
| **EV6** | deepen EU6 | **The categories run-ready:** `cat.grad_norm_by_age` with the `sg` arm and its rule (counted); `cat.median_lifetime` with the n_min rule; routes under O14-; the acts-refused lattice and `DrainSpec`; one equal-state definition against EH2; a three-line form reading EU2's body beside x, if one exists |

### Two designers and one critic (if EV starts after 2026-12-23 03:00 KST)

| Slot | Kind | Task |
|---|---|---|
| **EV1** | deepen EU1 | **v10.7 and harness v21** with §1.4's list, admitting EU2–EU6 as filed, and the owners' code-level repairs of this file placed as [P-EUn] requirements (EU2's body code, EU3's flags, EU4's substep rule, EU5's masks and decode, EU6's prefix and lattice). Sets re-summed, none ranked |
| **EV2** | deepen one new field | **EU4 run-ready, with J-sm·𝒮** (§2.3's repairs and the join in three lines). On this angle it is the new field closest to a first gate: the most stable state, the fewest new harness members, and the cheapest compute. **EU5** in its place is the alternative, if the operator prefers the field that answers the brief's distribution question; that choice is the operator's or the coordinator's, not this file's |

---

No experiments, training or simulations were run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
