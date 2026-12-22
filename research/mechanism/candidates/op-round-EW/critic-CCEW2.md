# Critic CCEW2, round EW: trainability and implementability on the home card (EW1–EW6)

**What this file rests on.** The six EW files, the round's brief, the project brief, CCEV2's critique and the summary and Report 147 of the record. I did not re-read CCEV1's or CCEV3's EV files this round; where they are cited, it is through the EW files or Report 147. The data README and the loader were not needed. Every price, κ̂ and memory figure is planning arithmetic, not a measurement. Private arithmetic only: the sets (`/tmp/claude-0/CCEW2/s.py`, CCEV2's script with the EW rows added) and a ten-line control-flow check of EW6's guard (`gb.py`, synthetic booleans). None of it is evidence.

---

## 0. Counts, and longer or shorter

Counts are the designers' own (weak / strong with R symbolic / strong with R written; one number where the file gives one). CCEW1 owns the recount.

| Design | Equations | Tokens | Against its EV parent |
|---|---|---|---|
| **EW1** code base v10.8, harness v22 | 3 per setting | 2,954 over the hosted blocks (2,956 de-glued) | **same (0 %)** |
| **EW2** slow manifold; J-sm·𝒮 | 3 | 209 / 229 / 312 (hard-tanh 219 / 239 / 322); J-sm·𝒮 482 / 529 / 612 | **same.** New settings are longer: J-sm·𝒮·h 491 / 538 / 621 (+9), J-sm-b 500 / 547 / 630 (+18) |
| **EW3** particle state; J-ps·sm | 3 | 392 / 412 / 495; `ot` 419 / 439 / 522; J-ps·sm 440 / 460 / 543 | **same.** `ps.grad = sg` arm 397 / 417 / 500 (+5) |
| **EW4** categories | 3 | 467 / 546; `sg` 493 / 572; J-cat-b 625 / 704 | **same.** New settings are longer: J-cat-b·n 714 / 793 (+89 on J-cat-b), J-sm·cat 622 / 701 (+155 on the main line) |
| **EW5** need family | 3 per setting | A 462 / 541; B 619 / 666 / 749; C 744 / 823 | **same** |
| **EW6** acts line | 3 | record line 917 / 937 / 1,020; E 1,156 / 1,176 / 1,259; swap arm 1,248 / 1,268 / 1,351; J-ct-ag·h 646 / 725 | **same** |

**None is out.** Every defect below has a repair that keeps three equations, learned and unnamed. No inherited line got longer; the round's only growth is in four new joins.

**The answers in short.**
- **v10.8 does not yet admit every EW family as filed.** §1.2 lists 24 items for v10.9. None adds a display token. Most are two files, written in parallel, naming one thing differently.
- **W-1 to W-28 all appear in EW1.** 23 are settled; W-10, W-11, W-16, W-18 and W-27 are settled in substance but contradict the owners' filed names or forms.
- **Four code defects would stop or spoil a run,** all with 0-token repairs: J-sm-b's first backward pass is NaN; the body module's `composed` does not broadcast on the shapes EW5 states; EW6's coverage guard raises `NameError` and keeps only one draw's bound; EW2's snapshot does not exist at step 0.
- **The flush-to-zero question is answered** (§1.4): under Triton the relevant option is on by default and has to be switched off by name.
- **All hosted blocks still fit a 24-GB card.** EW prices equal EV prices, so EW1's 25 sets reproduce to the hundredth.

---

## 1. EW1: v10.8 and harness v22 against the EW files

**Strongest form.** One text of the body, owned by one file, with a lint over every call site instead of a promise; a per-stream tick plan that takes a chunk from about 2,400 sequential steps to about 1,246 (planning arithmetic); a declared snapshot for anything that sets a loop length; tolerances that grow with the recurrence; and a table of sets that ranks nothing. As a base for the first wave (map family, EQ6, EW5's A and B) it can be coded now, once items 1–5 of §1.2 are in. The new-field settings need the rest.

### 1.1 Interface lists reconciled

**EW3's S-1 to S-9 against EW2's filed `sm.Step`**

| Item | Met by EW2's file? | What is missing | Repair (0 tokens) |
|---|---|---|---|
| S-1 constructor | partly | EW2's is `Step(N, R, *, act)`; no drive or τ input widths | EW3 owns W, b, w_τ, b_τ, as EW2 does for its own |
| S-2 step form | partly | the exact pad form is there; the name is `forward`, the durations `df`, `dr`, rows are [M, R] only, `r_min` and `zb` must be per row | EW3 restates its call |
| S-3 `drive`, `tau` | **no** | only the module function `tau_of(u)` | EW3 computes u and calls `tau_of` |
| S-4 σ_max | yes | EW3's `normalised()` is EW2's `norm(snap)` | rename |
| S-5 snapshot of τ | in substance | EW2 takes `tau0` from the caller | EW3 passes τ(E_φ(x_∅)) with the log(1 + D) column at 0 |
| S-6 tick plan | in substance | `plan(...)` and `Plan.rows(n)`; a tick's kind has to be derived | derive "real" as `src < L & ~pad` |
| S-7 fixed-order reverse with segments | **no** | no segment argument; the fused path is off whenever `frame_hook` is set, so J-ps·sm always runs unfused | see below |
| S-8 clip share | **no** | `forward` does not return p | an optional `return_p` used in validation only |
| S-9 constants and logs on [B·N] rows | partly | constants yes; the three logs are not filed as callables | file them as functions of (Z, plan) |

EW3 states that the owner's text governs, so this costs a restatement of its §9.2, not a design change. **J-ps·sm should loop over `Step.forward` itself in checkpointed segments of about 50–64 ticks, not call `scan`.** `scan` wants the drive at every source slot, [1,024, 601, 1,024] in fp32, about 2.5 GB; and `frame_hook(z, k)` can carry the log-weights only through a mutable closure, which a checkpoint's recomputation would advance twice.

**The other lists.** EW2's E-1 to E-15: E-1, E-2, E-5, E-7, E-8, E-11, E-12 and E-14 are met by EW1; E-3, E-4, E-6, E-9, E-10, E-13 and E-15 need the items below. EW3's V-1 to V-20: open are V-6, V-9, V-11, V-15, V-16, V-17, V-19. EW4's 18: open are 1, 3, 4, 7, 8, 9, 10, 12. EW5's N-1 to N-20: open are N-3, N-4, N-5, N-6, N-14, N-17. EW6's I-1 to I-18: open are I-5, I-9, I-10, I-16, I-17, I-18.

### 1.2 The one list for v10.9

| # | Item | Who disagrees | Repair |
|---|---|---|---|
| 1 | **The tick planner** | EW1's `W.tick_plan` returns (kind, src, dt_f, dt_c); EW2's `sm.plan` returns `Plan(src, df, dr, pad, frame_tick)` | the host calls the owner's `plan`; `W.tick_plan` becomes its host-side wrapper, with `frame_tick` and the capped duration |
| 2 | **`W.own_time`'s return** | a tuple is unpacked in EW5; `.flow` and `.clock` are attributes in EW2, EW3 and N-20; `W.own_time.flow(inp, part=…)` is a method in EW1 and EW4; `.gaps` only in EW2 | one named tuple (raw, clock, flow) plus `W.own_time.gaps`; the method form dropped; `part` optional for one-part families |
| 3 | **Shapes of durations and masks** | §2.5, EW5-T1 | a shape contract, tested |
| 4 | **`body.call_sites` rejects three valid calls** | it wants `D_flow` and `perm` "rooted" in `W.own_time` or `need.derange` inside the same function; EW4 passes `u.perm_d`; EW2 passes `pBL`, arithmetic on a permutation inside a conditional | follow data flow through locals, conditionals and index arithmetic; accept a value carrying a provenance tag set by `need.derange` |
| 5 | **`gap_form` names** | the same body form is `substep` in EW1, `fold` in EW2, `gap_fold` in EW4 | one enumeration: `substep`, `fold`, `own_line`, `only_fades` |
| 6 | **`sm.Step`'s registered signature** | EW1 registers "drive as argument"; two σ_max forms, ‖U v₁‖ (EW2) and √(vᵀUᵀU v) (EW1) | register EW2's text; `num.sigma_exact_forms` compares the two at tolerance |
| 7 | **The snapshot's life cycle** | §2.2, EW2-T2 | build at init, checkpoint load and every weight swap |
| 8 | **One tolerance rule** | the constant is ⌈log₂N⌉ + 2 (EW1), log₂N (EW2), log₂K (EW4), 2⌈log₂n⌉ + 2 (EW5's scan) and log₂ of the width (EW6); two backward forms | `num.tol(L, n_red, u, kind)` with c = ⌈log₂ n_red⌉ + 2; the owner declares n_red; EW5's backward form is the general one because it has a subnormal floor |
| 9 | **The body ladder** | EW5's `ladder_rule` in law.py; EW1's `ladder.body_alive`; thresholds 0.1 in EW4 and EW2, 2ρ_null in EW5 | the host object is law.py's; add the raw-gradient hook, the path sums, one walk statistic per family, and §2.5's repairs |
| 10 | **Aliases that raise** | EW1 covers `step` only; N-3 lists four names | add `port.key`, `ramp_st`, `run_fused` |
| 11 | **Compile flags** | EW1's clause covers flush-to-zero, not contraction, and names no Triton option | §1.4 |
| 12 | **Coverage on sparse lives** | EW1's `Family.gate_events` prints but does not assert; EW6 files `Family.first_effect_paths` and an asserted bound | adopt EW6's member and guard, repaired as in §2.6; `gate_events` is then derivable and is dropped |
| 13 | **Coverage price** | 2.1 (EW1), 3.74 central (EW6) | 3.74 (3.08–5.38) beside every set holding an act line |
| 14 | **EW3's flags** | `ps.grad` split with its alias, `ps.exact_cell`, a second column [P-EW3·sm] | register |
| 15 | **The gap stance** | EW3 draws it per gap; EW1, EW5 and N-15 per stream per life | §2.3, EW3-T2 |
| 16 | **Input provenance** | EW1's tag lacks EW3's `site` and `iter.synthetic` | add both; check on the CPU, once per chunk |
| 17 | **EW4's four settings** | v10.8 reserves columns for three of them | register [P-EW4], ·b, ·bn, ·z; the two-pass scan form; the empty-placement step kind; `hard.force` to the fp64 run's branch; cells V-N-cat, L-z, C-z; routes O14-6, O14-7 |
| 18 | **Rule registry** | none in v10.8 | an ordered registry (R1, R2, R3) with read points and pooling |
| 19 | **EW2's new cells and rows** | v10.8 has neither | L-b, S-b, `max_delay` 1 for J-sm-b, route O12-5, `rows.pull_floor0_equal`, `BodyLaw.rest()` in the module contract |
| 20 | **EW5's first-wave tables** | not a section of v22 | host §9 of EW5 as a section, with the cut-order label |
| 21 | **Body tests** | `body.lam_ref`, `body.forward_ftz_invariant`, the contraction canary, comparisons that first map −0.0 to +0.0 | register |
| 22 | **EW6's names** | `iter.interaction_end`, `ctg.count_null_cells`, `tc.count_null_cells`, `nest.c0_one_object`, `tc.long_gap_no_subnormal`, the three-statistic list | register, old names as aliases |
| 23 | **Memory sentence in B.2** | "every hosted EV family ≥ 6 GiB, the tightest J-ps·sm" stands under a row giving C ≈ 5.2–5.5; EW3 files J-ps·sm at ≥ 5.5; EW6 files J-iv-a at 2.1–2.6 | "tightest: J-iv-a's first gate 2.1–2.6 (its automatic step 2 follows), then C 5.2–5.5 and J-ps·sm 5.5"; all pass 1.8 with a display and 2.0 headless |
| 24 | **Raising stubs for retired columns** | [P-EV2] to [P-EV6] and [P-EW2] to [P-EW6] | an EV column that is asked for raises and names its successor |

### 1.3 W-1 to W-28

| State in v10.8 | Items |
|---|---|
| **Covered and consistent with the owners** | W-1 to W-9, W-12 to W-15, W-17 (price superseded, item 13), W-19 to W-26, W-28 |
| **Covered, but contradicts the owner's filed text** | **W-10** (kind present, life cycle missing: 7); **W-11** (two planners: 1); **W-16** (`sm.Step` named, signature not EW2's: 6); **W-18** (prints only, no assertion: 12); **W-27** (three names for one form: 5) |
| **Missing** | none |

W-5 is covered in intent only; §1.4 supplies what it left "from memory".

### 1.4 Flush-to-zero and contraction: what the primary sources say

| Toolchain | Found | Consequence |
|---|---|---|
| **CUDA C++** | The CUDA Programming Guide recommends the defaults, `-ftz=false`, `-prec-div=true`, `-prec-sqrt=true`, and says `-ftz=true` is included in `--use_fast_math`. `__fmul_rn` and `__fadd_rn` map to operations "that the compiler never merges" into a fused multiply-add. Single-precision atomic adds on **global memory always flush**, whatever the flag [S1] | EW5's `RunFused` is right as designed. No fp32 atomic add on global memory may appear in a kernel with a bit or subnormal test. I did not reach the nvcc manual's own row for `-fmad`; the guide says contraction is allowed by default, so kernels without the intrinsics (EW2's) need `-fmad=false` for a bit claim, or the tolerance they already use |
| **Triton, NVIDIA backend (main branch)** | The options class holds **`enable_reflect_ftz: bool = True`**, commented "ftz in libdevice"; when set it adds the module flag `nvvm-reflect-ftz` = 1, which selects flushing variants inside math-library calls. `enable_fp_fusion` is `False` in the class, can be changed by a global knob, and when off passes `--fmad=false` to the assembler [S2, S3] | **Triton's math calls (exp, tanh) flush by default.** Pass `enable_reflect_ftz=False` and `enable_fp_fusion=False` by name. EW2's tanh kernel is touched; EW5's, which only multiplies and adds, should not be (my inference: I found no other flush or denormal setting in Triton's LLVM wrapper [S4]) |
| **PyTorch eager** | `torch.set_flush_denormal` is documented for x86 with SSE3 and for AArch64, i.e. CPU only [S5]. The deterministic-algorithms page lists CUDA `gather` and `index_select` (when differentiated) and `index_add` as acting deterministically under the switch [S6] | EW1's CPU call does nothing for the GPU; the GPU side is the compile flag. EW2's "gather, never `index_add_`" is safe either way |

**Repair to EW1's clause (0 tokens).** `det_mode()` names four switches: no `-ftz=true` and no fast-math under CUDA; `enable_reflect_ftz=False` and `enable_fp_fusion=False` under Triton. The read-back is a scan of the emitted PTX for `.ftz` and `fma`, stored with the kernel's hash, because defaults differ between versions and a flag that was passed is not proof of what was emitted. These are the main branch's names; the pinned release has to be checked for them when it is coded. If a platform cannot comply, EW5's Proposition D keeps the forward bit claim and its floor keeps the backward test, so only the printed flag fails.

Sources: [S1] [CUDA Programming Guide, floating-point computation](https://docs.nvidia.com/cuda/cuda-programming-guide/05-appendices/mathematical-functions.html); [S2] [Triton, NVIDIA backend compiler.py](https://raw.githubusercontent.com/triton-lang/triton/main/third_party/nvidia/backend/compiler.py); [S3] [Triton, triton_nvidia.cc](https://raw.githubusercontent.com/triton-lang/triton/main/third_party/nvidia/triton_nvidia.cc); [S4] [Triton, llvm.cc](https://raw.githubusercontent.com/triton-lang/triton/main/python/src/llvm.cc); [S5] [torch.set_flush_denormal](https://docs.pytorch.org/docs/2.16/generated/torch.set_flush_denormal.html); [S6] [torch.use_deterministic_algorithms](https://docs.pytorch.org/docs/2.16/generated/torch.use_deterministic_algorithms.html).

### 1.5 Is the harness sufficient, fair and consistent?
- **Sufficient** for the first wave once items 1–5, 8, 9 and 11 are in. For the acts line, only with item 12.
- **Fair.** Same inputs, equal carried state, paired streams, required control cells per family. One gap: J-sm-b, J-cat-b·n and J-sm·cat have their lesions in their own files but not in `sets.requires_cells`, so a set could be booked without them (17, 19).
- **Consistent**, except where two files name one thing twice. The remedy is a rule as well as a list: **v10.9 should hold no signature that an owner also writes.** It imports the owner's file and tests it.

---

## 2. The designs: strongest form, objections with repairs, stability, gaps

### 2.1 EW1
Covered in §1. No objection to an equation. **Verdict: in.** Main objection: items 1–5, five names or shapes that raise on the first batch.

### 2.2 EW2, the slow manifold

**Strongest form.** The most stable state in the round. Each tick is a convex step inside a bounded set, the rank-64 map is scaled by its exact largest singular value, the substep share is capped at 0.8, and pads return the state exactly. It fits with at least 11 GiB to spare. I checked its written adjoint by hand line by line and it is correct. One module now serves five settings.

**On 100-ms windows.** The reverse pass's two matrix products need δ and p at every tick: about 406 MiB each at 64 rows and 1,624 ticks. That is comfortable. A gradient back through a gap shrinks by the same share as the state, so nothing grows.

**Across gaps.** What it learns is how fast to forget (τ at the absent input) and where to come to rest. The gaps are synthetic, so only the carry is learned from data.

| # | Objection | Repair |
|---|---|---|
| **EW2-T1 (serious for J-sm-b only)** | **The first backward pass is NaN.** `lv` subtracts `BodyLaw.rest()`, which is `coef(..., D=inf)[1]`. The forward is right, but the derivative of exp(−∞·r) is −∞·0. It enters both rate networks even though W_b starts at 0, since 0·∞ is also NaN | `rest()` returns i/(i + l) directly (the same value, as the exponential is 0), one line in EW5's module; test `body.rest_grad_finite`. The other settings are safe because births carry no gradient |
| **EW2-T2** | The snapshot is built only in `slot.after_backward`, so it is absent at step 0 and stale after a checkpoint load or a swap to averaged weights | also build at init, load and swap; `sm.snapshot_fresh` compares its hash with the live parameters |
| **EW2-T3** | The unfused `scan` indexes `C[r, j]` every tick. The backward of each index allocates a gradient the size of the whole drive, about 157 MB at 64 rows, up to 1,624 times per chunk. This is memory traffic, not peak memory; it slows V-SM-j and every reference run | gather once to [M, K, N] and unbind, or form the drive per tick |
| **EW2-T4** | The scan that forbids `1 − df/tau` outside the module also hits tests/sm_ref.py, which must restate it | exempt the reference, as EW5 does for the body |
| **EW2-T5** | The join's ladder quotes a walk threshold of 0.1 | EW2 defers to EW5's text; adopt 2ρ_null |

**Verdict: in.** J-sm, its arm, J-sm·𝒮 and J-sm·𝒮·h can be coded after T2; J-sm-b after T1.

### 2.3 EW3, the particle state

**Strongest form.** The only state that holds several readings of the same moment at once, with an unbiased likelihood estimate at any resampling strength and bars that say when the cloud has collapsed. On EW2's step it inherits bounded motion and exact pads.

**On 100-ms windows.** Main: 16 particles, no substep plan, stable. J-ps·sm has 1,024 rows. A full reverse pass would hold δ and p at about **6.8 GB each, 13.6 GB together** (the brief's 6.8 GB counts one of the two). With 64-tick segments that is about 0.27 GB each. The booked footing is the unfused loop with p recomputed, about 0.42 GB of saved state and at least 5.5 GiB headroom. **It fits, provided the loop is segmented.**

**Across gaps.** Under "only fades" the cloud neither moves nor gains noise. Under "moves" it follows the learned rate. With no floor a long absence still collapses it to one hypothesis, which EW3 labels.

| # | Objection | Repair |
|---|---|---|
| **EW3-T1** | §9.2 calls `normalised()`, `drive()`, `tau()` and `step(…, dt_flow=)`, none of which exists in EW2's file, so J-ps·sm raises on its first tick | restate on `norm(snap)`, `tau_of`, `forward` (§1.1); 0 tokens |
| **EW3-T2** | The stance is drawn ½ per stream **per gap**; the host and EW5 fix one stance per stream per life. Under per-gap draws a single state mixes both rules, and the per-stance bars no longer have a definite population | draw once per stream per life, ½ each |
| **EW3-T3** | A provenance check that raises inside each step forces a device read every tick if the tag is on the GPU | keep tags on the CPU; check once per chunk before launch |
| **EW3-T4** | The segment boundary must not split a real frame's resampling from its weight update, or recomputation redraws | cut segments only after the weight update; draws are keyed by real frame, so recomputation is then exact |

**Verdict: in.** The main line can be coded now. J-ps·sm waits for T1, T2 and T4.

### 2.4 EW4, the unnamed categories

**Strongest form.** A slot is either a held category or exactly zero. Births take one frame, deaths need a lower threshold, and nothing of a dead category survives. The three rules are now ordered before training, so a remedy cannot trigger the next rule by surprise.

**On 100-ms windows.** The risk is the gradient through a slot about to die: 1/n_die is 10, or 50 once the churn rule fires. EW4 answers it by tying that rule to the stop-gradient arm, whose Jacobian does not expand. **The order R1, R2, R3 is right.** The capacity guard (no slot is written when k* = −1) is right.

**Across gaps.** Categories only fade; the ring is cleared; a slot can die on the absence row and is then gone whole. The fade rate is learned on synthetic gaps.

| # | Objection | Repair |
|---|---|---|
| **EW4-T1** | R1 reads the median life of categories **that have died**. Early in a run the long-lived ones have not died yet, so the median is biased low and R1 can fire on a healthy bank, committing the run to `sg` and restarting the gate | a Kaplan–Meier median with living categories censored at the life's end, or a skip when fewer than half have died; print both counts |
| **EW4-T2** | On an all-empty row the forward is guarded, but softmax's own backward still yields NaN. `where(born, s, −inf)` blocks it for the held slots; whether it reaches the new-category score depends on how `put_at` applies `valid` | set `lg` to 0 on such rows before the softmax and mask afterwards; let `put_at` choose by `where`, not by multiplication; extend `cat.no_nan` to the backward |
| **EW4-T3** | R3's walk threshold of 0.1 lies below what pure noise gives under Adam (0.138 at 1,000 steps, 0.097 at 2,000), so an inert body passes | EW5's 2ρ_null, with §2.5's minimum window |
| **EW4-T4** | `perm=u.perm_d` fails v10.8's lint | item 4 |
| **EW4-T5** | J-sm·cat's price uses the categories' κ̂ for the slow state's share too | split: two thirds at 1.28 / 1.70 and one third at EW2's 1.05 / 1.45 gives about 1.20 / 1.62, or 23.8 / 32.0 h against 25.3 / 33.7 as filed. §3 keeps the filed figure |

J-sm·cat needs per-frame adjoints injected into EW2's kernel. That already works: `scan` returns the state at every tick, so autograd supplies them. **Verdict: in.**

### 2.5 EW5, the need family

**Strongest form.** The one part of the competition that is close to being code. One module; an independent reference; error bounds derived before any test; a proof that the forward pass does not depend on how subnormals are treated; stages, cuts and controls fixed in advance.

**On 100-ms windows.** b stays in (0, 1) and every step is a contraction, so rounding errors add but never grow. The body runs in one launch per chunk except with acts.

**Across gaps.** It drains over an absence under "moves" and holds under "only fades". Rates slower than the five-minute window are set by initialisation, not data, which EW5 labels.

| # | Objection | Repair |
|---|---|---|
| **EW5-T1 (the first thing to fix)** | **`composed` does not broadcast on the stated shapes.** x is [B, L, S, 260] and D_flow is [B, L, 8], so the γ column is [B, L, 1] and its concatenation with x raises. The shape of `gap` is filed nowhere; if it is [B, L], `where(gap, ag, 1.)` against [..., 8] raises too, in EW2's and EW4's joins as well | contract: gap [..., 1], and D_flow carrying x's leading dimensions (the caller inserts the seat axis); one assertion and `body.shape_contract`; 0 tokens |
| **EW5-T2** | `ladder_rule(share5, walk20, n_w)` needs both readings, so it cannot fire at 5 %, where its first test is meant to | two functions, or let `walk20` be None |
| **EW5-T3** | With a short window 2ρ_null is large (0.50 at 300 steps), so a healthy body reads as inert | read the walk only when n_w ≥ 1,900 (2ρ_null ≤ 0.20); below that, read the share only and print why |
| **EW5-T4** | A parameter that a setting never reads has walk 0/0 | define it as "unread", excluded from the median and listed by name |
| **EW5-T5** | J-allo-a's first-effect paths are not filed | EW6's stage lists for that adder; until then the dense-only label |

**Verdict: in.** Five engineering repairs, no equation touched.

### 2.6 EW6, the acts line

**Strongest form.** The record of what her acts do to him, with no effect estimate reaching her code. Its new part is a guard that turns "late effects are not checked" into an asserted bound on every synthetic life. Tables and banks work in the log domain, so long gaps never form a subnormal.

**On 100-ms windows.** Counts and banks in fp64, a bounded window, at least 9 GiB headroom. Stable. **Across gaps** it only fades; rings are frozen.

| # | Objection | Repair |
|---|---|---|
| **EW6-T1** | **The filed `guard_gated` does not run.** The window line uses `s` outside the comprehension that defines it (`NameError`), and the bound dictionary is keyed by element only, so it keeps the last draw's bound and would misjudge the others. The text of §5.4 is right; the code is not | key by (element, draw): `W = max(max_delay, max over (e, s) of B[e, s] − s) + 20`, and compare each draw with its own bound |
| **EW6-T2** | An **exact** stage counts calendar frames (T + 1), but the members' ring advances on real frames only. If an absence starts between a lag's landing and its reading, and the frozen ring is still read on the next real frame, the effect lands although the path is declared cut. When every lag is cut, the guard then raises "undeclared path" on a correct kernel. EW6 does not say which happens | count exact stages on a declared clock (here: real frames), or state that the read is skipped after an absence; add that case to `tc.paths_dense_equal`'s companions |
| **EW6-T3** | The coverage run lengthens the longest window to about 122 frames | booked: 3.74 central, beside; < 1 GiB |
| **EW6-T4** | Its three-pass form (tangent, value, forced) on J-allo-a needs per-frame acts and `max_delay` 601 | file it as its own line, never inside 3.74 |

**Verdict: in.**

---

## 3. κ̂ and memory on one footing (CCEQ2's), every EW block

κ̂ is the ratio of home-card hours to data-centre (A100-80G-class) hours. It is a planning prior; `perf.block_profile` replaces it.

| Block | Data-centre GPU-h | κ̂ 4090 / 3090 | Home h 4090 / 3090 | Headroom, 24 GB with display | Beside, not in |
|---|---|---|---|---|---|
| EW1: nothing of its own | 0 | — | — | — | coverage |
| Map family (anchor 146.9 + EN2 20.75) | 167.65 | 1.42 / 1.87 | 238.1 / 313.5 | as v10.7 | |
| EQ6; cache | 15.7; 0.75 | 1.10 / 1.54; 1.80 / 2.35 | 17.3 / 24.2; 1.4 / 1.8 | as v10.7 | |
| **EW2** J-sm block (main, V-SM cells, hard-tanh cell) | **25.65** | 1.05 / 1.45 | 26.9 / 37.2 | ≥ 11 (V-SM-j ≥ 9) | n_cap +1.5; host eigh +0.3–0.6 |
| EW2 J-sm·𝒮 adder | 19.55 | 1.08 / 1.48 | 21.1 / 28.9 | ≥ 11 | ladder +2.83 |
| EW2 J-sm-b with S-b | 5.66 | 1.08 / 1.48 | 6.1 / 8.4 | ≥ 11 | |
| **EW3** main | **38.79** | 1.02 / 1.42 | 39.6 / 55.1 | ≥ 8 | `sg` +12.6; 0b 0.47 |
| EW3 J-ps·sm (gate cell) | 3.6 | 1.00 / 1.36 | 3.6 / 4.9 | ≥ 5.5, segmented | |
| **EW4** main slot | **21.1** | 1.28 / 1.70 | 27.0 / 35.9 | wide (EH2 cell ≈ 9 GB used) | |
| EW4 J-cat-b beside main | 13.8 | 1.28 / 1.70 | 17.7 / 23.5 | wide | alone 26.1 |
| EW4 J-cat-b·n beside J-cat-b | 14.0 | 1.28 / 1.70 | 17.9 / 23.8 | wide | |
| EW4 J-sm·cat beside main | 19.8 | 1.28 / 1.70 as filed; ≈ 1.20 / 1.62 split | 25.3 / 33.7; 23.8 / 32.0 | wide | |
| **EW5** A; A-N | **13.7**; 1.3 | 1.67 / 2.15 | 22.9 / 29.5; 2.2 / 2.8 | ≥ 7.5 | ladder +0.98 |
| EW5 A's acts | 4.6 | 1.29 / 1.67 | 5.9 / 7.7 | ≥ 17 | |
| EW5 B; V-N; J-vp-n | 9.67; 1.86; 3.11 | 1.16 / 1.68 | 11.2 / 16.2; 2.2 / 3.1; 3.6 / 5.2 | ≥ 11.5 | ladder ≈ +0.9 |
| EW5 C | 40.8 | 1.30 / 1.68 | 53.0 / 68.5 | ≈ 5.2–5.5 | ladder ≈ +1.2 |
| **EW6** record line; E | **10.4**; 15.2 | 1.18 / 1.66 | 12.3 / 17.3; 17.9 / 25.2 | ≥ 9.3; ≥ 9.2 | **coverage 3.74 (3.08–5.38), 3.4 / 4.1 h** |
| EW6 J-ct-ag·h (needs EQ4 main) | 8.8 | 1.16 / 1.51 | 10.2 / 13.3 | ≥ 11.5 | |
| EW6 J-iv-a; J-ta″ | 4.85; 8.6 | 1.25 / 1.65; 1.34 / 1.85 | 6.1 / 8.0; 11.5 / 15.9 | **2.1–2.6**; ≥ 6.4 | step 2 +8 % |

Every row passes the rule (1.8 GiB with a display, 2.0 headless), one stage at a time. J-iv-a's first gate is the only one near it. No EW figure differs from its EV figure; only the coverage line moved, from 2.1 to 3.74.

---

## 4. The critics' home sets, re-summed; none ranked

**The cut order applies only inside a set the operator has chosen, on an overrun the operator has accepted. It never selects, ranks or proposes a set. The order of rows follows the critics' files, not any preference.**

Base = map family + EQ6 + cache = 184.10. A set with an act line also carries 3.74 beside it (about +0.20 / +0.25 / +0.31 days). My re-summation reproduces EW1's **25 distinct sets** and its twelve scale rows to the hundredth.

| Set | Blocks | Data-centre GPU-h | Home days, κ 1.3 / 1.6 / 2.0 | 4090 h; days | 3090 h; days |
|---|---|---|---|---|---|
| Z1 | base + A + A-N + B + V-N | 210.63 | 11.41 / 14.04 / 17.55 | 295; 12.3 | 391; 16.3 |
| Z2 | base + A + A-N + acts + E | 218.90 | 11.86 / 14.59 / 18.24 | 306; 12.7 | 405; 16.9 |
| Z3 | base + C | 224.90 | 12.18 / 14.99 / 18.74 | 310; 12.9 | 408; 17.0 |
| Z4 | base + B | 193.77 | 10.50 / 12.92 / 16.15 | 268; 11.2 | 356; 14.8 |
| Z5 | base + A + A-N + B | 208.77 | 11.31 / 13.92 / 17.40 | 293; 12.2 | 388; 16.2 |
| Z6 | Z5 + acts | 213.37 | 11.56 / 14.22 / 17.78 | 299; 12.5 | 396; 16.5 |
| Z7 | base + A + A-N + acts + I | 216.70 | 11.74 / 14.45 / 18.06 | 302; 12.6 | 399; 16.6 |
| Z8 | base + g3 + A + A-N | 203.00 | 11.00 / 13.53 / 16.92 | 287; 12.0 | 379; 15.8 |
| Z9 | Z8 + acts | 207.60 | 11.24 / 13.84 / 17.30 | 293; 12.2 | 387; 16.1 |
| Z10 | Z9 + B + V-N | 219.13 | 11.87 / 14.61 / 18.26 | 307; 12.8 | 406; 16.9 |
| Z11 | Z10 + J-vp-n | 222.24 | 12.04 / 14.82 / 18.52 | 310; 12.9 | 411; 17.1 |
| Z12 | Z9 + EW6 record line | 218.00 | 11.81 / 14.53 / 18.17 | 305; 12.7 | 404; 16.8 |
| Z13 | Z9 + C | 248.40 | 13.46 / 16.56 / 20.70 | 346; 14.4 | 455; 19.0 |
| Z14 | Z8 + ET3 | 236.10 | 12.79 / 15.74 / 19.68 | 330; 13.8 | 434; 18.1 |
| Z15 | Z9 + ET3 | 240.70 | 13.04 / 16.05 / 20.06 | 336; 14.0 | 442; 18.4 |
| Z16 | base + g3 + C | 228.80 | 12.39 / 15.25 / 19.07 | 315; 13.1 | 415; 17.3 |
| Z17=Z18 | base + A + A-N + EW2 block | 224.75 | 12.17 / 14.98 / 18.73 | 309; 12.9 | 409; 17.0 |
| Z19 | base + B + EW3 | 232.56 | 12.60 / 15.50 / 19.38 | 307; 12.8 | 411; 17.1 |
| Z20 | Z10 + EW4 main | 240.23 | 13.01 / 16.02 / 20.02 | 334; 13.9 | 442; 18.4 |
| Z21 | Z9 + EW4 main | 228.70 | 12.39 / 15.25 / 19.06 | 320; 13.3 | 423; 17.6 |
| Z22 | Z17 + J-sm·𝒮 | 244.30 | 13.23 / 16.29 / 20.36 | 330; 13.7 | 438; 18.2 |
| Z23 | base + B + V-N + EW3 | 234.42 | 12.70 / 15.63 / 19.54 | 310; 12.9 | 414; 17.2 |
| Z24 | base + A + A-N + EW4 main + J-cat-b | 234.00 | 12.67 / 15.60 / 19.50 | 326; 13.6 | 431; 18.0 |
| Z25 | Z10 + J-cat-b alone (26.1) | 245.23 | 13.28 / 16.35 / 20.44 | 340; 14.2 | 450; 18.8 |
| Z26 | Z9 + J-cat-b alone (26.1) | 233.70 | 12.66 / 15.58 / 19.48 | 327; 13.6 | 431; 18.0 |

**EW1's scale rows**

| Set | Blocks | Data-centre GPU-h | Home days, κ 1.3 / 1.6 / 2.0 | 4090 h; days | 3090 h; days |
|---|---|---|---|---|---|
| s1 | base + EW2 block | 209.75 | 11.36 / 13.98 / 17.48 | 284; 11.8 | 377; 15.7 |
| s2 | base + EW3 | 222.89 | 12.07 / 14.86 / 18.57 | 296; 12.3 | 395; 16.4 |
| s3 | base + EW4 main | 205.20 | 11.12 / 13.68 / 17.10 | 284; 11.8 | 375; 15.6 |
| s4 | Z5 + EW2 block | 234.42 | 12.70 / 15.63 / 19.54 | 320; 13.3 | 425; 17.7 |
| s5 | Z10 + EW2 block | 244.78 | 13.26 / 16.32 / 20.40 | 334; 13.9 | 443; 18.5 |
| s6 | Z10 + EW6 record line | 229.53 | 12.43 / 15.30 / 19.13 | 319; 13.3 | 423; 17.6 |
| s7 | Z10 + EW3 | 257.92 | 13.97 / 17.19 / 21.49 | 346; 14.4 | 461; 19.2 |
| s8 | base + EW2 block + J-sm·𝒮 | 229.30 | 12.42 / 15.29 / 19.11 | 305; 12.7 | 406; 16.9 |
| s9 | Z5 + EW2 block + J-sm·𝒮 | 253.97 | 13.76 / 16.93 / 21.16 | 341; 14.2 | 454; 18.9 |
| s10 | base + EW4 main + J-cat-b | 219.00 | 11.86 / 14.60 / 18.25 | 301; 12.6 | 399; 16.6 |
| s11 | Z10 + EW4 main + J-cat-b | 254.03 | 13.76 / 16.94 / 21.17 | 351; 14.6 | 465; 19.4 |
| s12 | Z10 + EW2 block + J-sm·𝒮 | 264.33 | 14.32 / 17.62 / 22.03 | 355; 14.8 | 472; 19.7 |

**Scale rows for the EW joins (new here, not proposals)**

| Set | Blocks | Data-centre GPU-h | Home days, κ 1.3 / 1.6 / 2.0 | 4090 h; days | 3090 h; days |
|---|---|---|---|---|---|
| n1 | base + EW3 + J-ps·sm | 226.49 | 12.27 / 15.10 / 18.87 | 300; 12.5 | 399; 16.6 |
| n2 | base + EW2 block + EW3 + J-ps·sm | 252.14 | 13.66 / 16.81 / 21.01 | 327; 13.6 | 437; 18.2 |
| n3 | base + EW4 main + J-cat-b + J-cat-b·n | 233.00 | 12.62 / 15.53 / 19.42 | 319; 13.3 | 423; 17.6 |
| n4 | base + EW4 main + J-sm·cat | 225.00 | 12.19 / 15.00 / 18.75 | 309; 12.9 | 409; 17.0 |
| n5 | base + EW2 block + EW4 main + J-sm·cat | 250.65 | 13.58 / 16.71 / 20.89 | 336; 14.0 | 446; 18.6 |
| n6 | base + EW6 record line | 194.50 | 10.54 / 12.97 / 16.21 | 269; 11.2 | 357; 14.9 |
| n7 | base + B + EW2 block | 219.42 | 11.89 / 14.63 / 18.29 | 295; 12.3 | 393; 16.4 |

EW2 quotes 243.00 for its set with the body; that omits A-N, and Z22 with it is 244.30. Across the 25 sets a 4090 takes 11.2–14.4 days and a 3090 takes 14.8–19.0.

---

## 5. ONE most promising, ONE boldest

- **Most promising: EW5, the need family.** It is the design with the least left between the text and a trained run. Its body is a contraction, its tolerances are derived, its stages and controls are fixed, and its B setting is the cheapest addition in the competition (9.67). My objections to it are shapes and two function signatures. Principle 6 is also decided here: whether a need that is met stops pulling is a bit-level test in this design.
- **Boldest: EW4 with its two new joins.** It claims that kinds of state appear, die and leave nothing behind, with no name given to any of them, and that a need can choose which kinds are read. It also carries the hardest training risk of the round, the gradient through a dying slot, and now has an ordered plan for it.

(EW3 is the other bold candidate. I place EW4 first because its next failure would be measured by rules already written, while J-ps·sm still calls a module that does not exist under those names.)

---

## 6. Joins and special cases (each three equations or refused)

| Join | Tokens (strong, R written) | Reduces to | State |
|---|---|---|---|
| J-sm·𝒮 (EW2 + EW5's body) | 612 | J-sm at Π_d = 0 | codable after EW5-T1 |
| J-sm·𝒮·h (hard-tanh) | 621 | — | as above |
| J-sm-b (the level writes the slow state) | 630 | L-b = J-sm·𝒮, bit for bit | after EW2-T1 |
| J-ps·sm (particles on EW2's step) | 543 | J-sm's step at one particle without noise | after EW3-T1, T2, T4 |
| J-cat-b (categories + body) | 704 | EW4 main at L-b | codable after EW5-T1 and the lint fix |
| J-cat-b·n (+ need port on the read) | 793 | J-cat-b at W_d = 0 | as above |
| J-sm·cat (categories over the slow state) | 701 | EW4 main at L-z | needs the two-pass scan form |
| J-ct-ag·h (contingency at his own rate) | 725 | J-ct-ag with the rate from her view | after EW6-T1 |

- **Special cases, not new designs:** EW2's step is one module under five settings. EW5's `RunFused` is the linear, diagonal case of the same reverse recurrence, so both kernels can share one test harness (`tests/` only, never one module).
- **Worth writing in EX, if three lines hold:** particles read by J-sm·cat's categories. I estimate over 850 tokens and expect it to be refused on length; I do not propose it.
- **Refused:** one body copy shared by two families (one owner's ladder would change the other's body), and body + slow state + categories in one setting (not three lines).

---

## 7. Two or three designs for the home desktop (all rounds since EA)

**Proposed, not decided; the final training set is the operator's.** From all rounds since EA, on the map family as the common base:

1. **EQ6** (inside the base), the baseline every later comparison needs.
2. **EW5 B, the need-keyed turn-taking read.** Cheapest informative addition; one body, one launch per chunk.
3. **EW5 A lean with its sham control A-N**, the satiable body; its acts as an extension.

| | Set | Data-centre GPU-h | Home days, κ 1.3 / 1.6 / 2.0 | 4090 | 3090 |
|---|---|---|---|---|---|
| **Q1** | base + B (Z4) | **193.77** | 10.50 / 12.92 / 16.15 | 268 h, 11.2 d | 356 h, 14.8 d |
| **Q2** | Q1 + A + A-N (Z5) | **208.77** | 11.31 / 13.92 / 17.40 | 293 h, 12.2 d | 388 h, 16.2 d |
| **Q3** | Q2 + A's acts (Z6) | **213.37** | 11.56 / 14.22 / 17.78 | 299 h, 12.5 d | 396 h, 16.5 d |

These are CCEV2's three, unchanged, because nothing in EW moved a price or removed a reason. V-N (+1.86, about 0.12 days at κ 1.6) is the sham control for B and is **not** in Q1–Q3; without it a gain from B cannot be credited to the need. If a new field is wanted beside them, EW2 is the nearest to a first gate: Q1 + EW2's block is 219.42 (row n7).

---

## 8. Slots for round EX (a widening round)

"New" means a field for which I found no hit in any design file from EA to EW: a word search over those files for mass action, stoichiometry and reaction networks; for motor synergies and movement primitives; and for wavelets, lifting and multigrid. It is a search, not a proof. Neighbours to stay distinct from are named in each slot.

### Six designers (if EX starts before 2026-12-23 03:00 KST)

| Slot | Kind | Task |
|---|---|---|
| **EX1** | deepen EW1 | **v10.9:** §1.2's 24 items, with one rule: the host holds no signature that an owner also writes. The four compile switches with the PTX read-back. EW5-T1's shape contract first |
| **EX2** | deepen EW2, EW3, EW5 | **The step and body modules closed together:** EW2-T1 to T3, the snapshot's life cycle, J-ps·sm restated on `Step.forward` with segments cut after the weight update, the split ladder rule. No new setting |
| **EX3** | deepen EW4, EW6 | **The run-time rules:** the censored median, the all-empty backward, the walk threshold; EW6's guard keyed per draw with exact stages on a declared clock, and J-allo-a's stage lists |
| **EX4** | **new field: reaction networks** | A positive state of unnamed quantities that turn into one another at learned rates set by both people's windows. Conserved totals bound it; saturating rates would make satiation a property of the form. Must differ from EW5's body (independent variables, no conversion). Needs a step that stays positive at 100 ms and over gaps |
| **EX5** | **new field: motor synergies** | The state is which few learned movement patterns are under way, for her and, through her own body map, for him, and how far along each is. Must differ from EI3's coupling state and ER2's turn-taking read. Phase and amplitude learned, no pattern named |
| **EX6** | **new field: multiresolution analysis** | The state is the detail at each time scale of a learned filter bank, from 100 ms to days, with each scale's carry over a gap exact. Linear in the state, so it should train as a parallel scan. Must differ from EI6 (persistence across time scales) and from a diagonal state-space model |

### Two designers and one critic (if EX starts at or after 2026-12-23 03:00 KST; then one round a day at 14:00 KST)

| Slot | Kind | Task |
|---|---|---|
| **EX1** | deepen | **v10.9 with every owner repair of §2 placed as a requirement,** in this order: the first wave's (EW5-T1 to T4, compile switches, items 1–5), then the acts guard (EW6-T1, T2), then the new fields' |
| **EX2** | **new field** | **Reaction networks** (EX4 above). Of the three it is the one that could make satiation follow from the form of the state, which Principle 6 asks for. **Multiresolution analysis** is the alternative if the shortest route to a trainable block matters more; that choice is the coordinator's or the operator's |

The single critic should cover the recount, one hand-checked adjoint or stability bound for the new field, and the never-list, in that order.

---

## 9. Left open
1. Triton's option names are the main branch's; the pinned release is not checked, nor is the nvcc manual's own default for `-fmad`.
2. The tick counts (about 1,246 mean, 1,624 at the 95th percentile) are EV2's planning arithmetic, and every kernel price rests on them.
3. Whether EW4's `put_at` stops the NaN of EW4-T2 depends on code not yet written.
4. Whether EW6's ring is read after an absence (EW6-T2) is EW6's to say.
5. No new field has had a single gate run, so "stable" here means bounded by its form, not shown to learn.

No experiments, training or simulations were run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
