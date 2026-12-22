# CCEX2: trainability and implementability on the home card, round EX

Critic CCEX2, 2026-12-22. Role: can it be coded directly, does it train on Seamless's 100-ms windows, what does it cost on a 24-GB card, and what must v10.10 still add. Prices are planning arithmetic, never measurements. Nothing here ranks a training set.

## 0. The table

Counts are the designers' own (weak / R sym. / R wr.). CCEX1 owns the recount; I did not recount. Every design has three display lines.

| Design | Count | Against its parent or nearest earlier line |
|---|---|---|
| **EX1** v10.9 + v23 | 2,954 over 28 blocks | **same** as EW1 (0) |
| **EX2** guards and rules | acts line 917 / 937 / 1,020; J-cat-b·n 714 / 793; J-sm·cat 622 / 701; `sg` arms now displayed | **same** as EW4, EW5, EW6 (0) |
| **EX3** port-Hamiltonian (PH) | 267 / 287 / 370 | **longer** than J-sm (209 / 229 / 312) by 58 |
| **EX4** reaction network | 188 / 208 / 291 | **shorter** than J-sm by 21 |
| **EX5** bound code | 317 / 337 / 420 | **longer** than J-sm by 108 and than EQ3 (285 / 364) by 52 / 56; shorter than EW3's particle line by 75 |
| **EX6** neural field (J-nf) | 291 / 311 / 394 | **longer** than J-sm by 82 |

**None is out.** Every objection below has a repair at 0 display tokens.

- **Most promising: EX4.** It is the shortest line, safe at any step size, has the fewest ticks, needs no snapshot, and states when it should be dropped. It needs two repairs before a run (§3.2).
- **Boldest: EX5.** It has the only joint state with a his-only drain by key, and it trains in one parallel scan. It is also the likeliest to hold nothing, because its gates start far too open (§3.3).

**The answers in short**
- **v10.9 does not yet admit every EW family as filed.** With EX2 beside it, all 24 items have text. The two files do not yet fit each other, and three EW families still call forms that v10.9 makes raise. §1.3 is the one list for v10.10 (20 items, 0 tokens).
- **The walk half of the body ladder can never fire in a gate run** of one pass over Seamless: about 150–300 steps are available and it needs 1,900 (§2.2).
- **EX2's three untested pieces are right by hand,** with three small repairs. None has been run under autograd.
- **All four new fields fit a 24-GB card by shapes.** EX5's margin is not shown. **None of the four prices is derived;** each borrows 13.5 GPU-h from EW2.
- **B.1's 49 set rows re-sum exactly.**

---

## 1. EX1: v10.9 and harness v23

**Strongest form.** Each shared piece has one text, one owner and one lint that reads the owner's signature. `psm_chunk` and `catz_prepass` are close to runnable: I read shapes, the one-tick shift for `z_prev`, keyed draws, segment cuts and the C-z sham line by line and found no defect. The memory sums (0.43 GB saved states; 0.27 GB per live segment) are right. The harness part is fair: it ranks nothing and prints the same label over every set.

### 1.1 Are the 24 items closed?

| Items | State |
|---|---|
| 1, 2, 4–8, 10, 11, 13–17, 20–24 | text in EX1. Items 1, 2, 7 and 8 need the extensions in §1.3 |
| 3, 9, 12, 18, 19 | EX1 defers to EX2 (X-1 to X-8, BL-12); EX2 supplies all of them |

**Closed on paper: 24 of 24. Working as one code base: not yet.** EX1's file leaves the acts lines, EW4's four settings, every setting that holds a body, and the ladder raising or idle until EX2 is imported. The first wave (EW5's A and B) is among them.

### 1.2 EX1 against EW3 to EW6, checked against those files

| Family | Prices and memory | Interface |
|---|---|---|
| **EW3** | 38.79; 3.6; κ̂ 1.02 / 1.42 and 1.00 / 1.36; headroom 8 and 5.5: **equal** | J-ps·sm restated correctly. **EW3 main is not:** its step calls `W.own_time.clock(inp)` and `.flow(inp)`, which v10.9 makes raise. `ps.stance` is keyed per gap in EW3 and per life in v10.9 |
| **EW4** | 21.1; 13.8; 14.0; 19.8; 1.28 / 1.70: **equal** (68.7 together) | `cat_step` calls `W.own_time.flow(inp, part='body')` in both body joins: **raises**. R1's statistic is EX2's now, not EW4's median |
| **EW5** | 13.7; 1.3; 4.6; 9.67; 1.86; 3.11; all κ̂ and the eight totals: **equal** | tuple unpacking works with the named triple. Body shapes come from EX2's contract. EW5's one-piece `ladder_rule` is replaced by EX2's pair |
| **EW6** | 10.4; 15.2; 13.0; 8.8; 4.85; 8.6; κ̂: **equal** | paths come from EX2. EW6's flags `tc.mark_view`, `tc.bank` and the `tcah` / `tcae` aliases (its I-1) are named in neither v10.8 nor v10.9 |

**EW2 also has one open point that nobody has listed.** `sm.lip = free` is a booked cell (inside the V-SM block, 9.45 GPU-h) and is EX6's C-free. The filed `Step.norm` always clamps both matrices, and `Step` has no such switch. v10.9's lint accepts `UV` only from `.norm`, so raw matrices cannot be passed around it. *Repair:* a constructor flag `lip ∈ {one, free}` read in `norm`; under `free`, the `trajectory` and `backward` tolerances are refused.

### 1.3 The one list for v10.10 (all 0 display tokens)

| # | Item | Repair |
|---|---|---|
| 1 | **Guard order.** EX1's `run_guard` makes the leaf records first and calls `G.check(slot, lives, traced)`. EX2 needs the window before the records and calls `check(slot, form, lives, first, log)` | `window` per life, then records at that window, then `check` per form |
| 2 | **Host members EX2 reads and EX1 lacks** | `Family.element_groups`, `draw_gate`, `dense_life`; `life.calendar`, `life.gates`, `life.draws`; the change-dense and mark-dense lives; the ring length as an argument (J-allo-a at N = 40) |
| 3 | **Retired duration calls** in EW3 main, EW4's two body joins, and EX5 | restate as `W.own_time(Δ, cfg, part).clock` and `.flow` |
| 4 | **Durations on real frames.** `OwnTime` multiplies whatever Δ it gets by the clock factor and the stance. EW3 main, EX3 and EX5 want one tensor with 0.1 s on real frames plus the gap. If Δ holds the 0.1 s, "only fades" stops her inside a session too; if it holds the gap only, real frames last 0 s | the host puts gap seconds only through `OwnTime` and adds 0.1 s to clock and flow afterwards. Test: under "only fades" and "stopped", in-session frames equal those under "moves" |
| 5 | **Warped clock.** v10.7 has a function κ_u(Δ); v10.9 has one factor per stream | a registered monotone κ_u with κ_u(0) = 0; the constant factor is one level |
| 6 | **Compared groups.** EX1 has one pooling key; EX2 has one shared outcome per group | EX2's registry with an outcome hash |
| 7 | **Group rules on one card.** `group_rules` waits for every member at 5, 10 and 20 % of the gate. Runs done one after another would wait for ever | a scheduler: run each member to the read point, checkpoint, read, then resume all |
| 8 | **Ladder pointer** | the host object is the pair `ladder_share`, `ladder_walk`; `ladder_rule` raises. See §2.2 for the walk |
| 9 | **`rest()` (BL-12)** in the module | EX2's text; J-sm-b stops raising |
| 10 | **Coverage price** | EX2's 3.58 (2.99–5.06) beside any set with a tc or ctg line; ≈ 1.2 (0.6–2.4) beside any set with J-allo-a's acts. **Only the acts adder, so ≈ 1.2 and not 3.74:** Z6, Z9, Z10, Z11, Z13, Z15, Z20, Z21, Z25, Z26, s5, s7, s11, s12, c1–c5. Both: Z2, Z12, s6, and Z7 if block I runs the tc check (its file does not say). Only the larger: n6 |
| 11 | **Backward tolerance for matrix recurrences.** `tol('backward')` uses k = 4, right for EW5's diagonal law. EW2's step has two reductions (32 and 1,024), so c = 17, and B.4 sends `sm.kernel_vs_loop` through it | a matrix form L·c·u·S for non-expansive steps |
| 12 | **`trajectory` assumes errors do not grow.** That fails for EX3 (∂A/∂x), EX4 (A > 0), EX6 and `sm.lip = free` | these declare one-step tests only. EX3 and EX4 still ask for loop comparisons that could fail correct code |
| 13 | **`W.tick_plan` always calls EW2's planner** | dispatch to `slot.planner`: EX3's doubling grid, EX4's ×1.25 grid (duration only), EX6's use of EW2's `plan` without its `Step` |
| 14 | **`sm.lip`** | §1.2 |
| 15 | **Owner kernels in `det_mode` and the compile read-back** | EX3's batched solve with its adjoint; EX4's `elim_plus`, with `torch.linalg.solve` refused there |
| 16 | **Complex state (EX5)** | a complex leaf in snapshots, seals, `num.tol` and the leaf check; keyed codes per life with a drain counter; a re-key event as a drain form |
| 17 | **Floor and pull-off point owned by the family** | the floor passed into EX4's step, with its even split as pull-off point; `nf.floor_at` (EX6) as a labelled reading with no default |
| 18 | **`sets.equal_state` with two figures** | EX4: 40 stored, 32 free. EX5: 1,040. EX3 and EX6: 32 |
| 19 | **Filings that EX1 §4.2 asks for and some owners omit** | EX3, EX4 and EX5: `leaf_scope` and the rooted-keyword table; EX4 and EX5: route prefixes (O16, O17 are free). EX6 filed these |
| 20 | **Registry fill** | the [P-EX3] to [P-EX6] columns, required cells, never-list entries and prices; path lists for J-iv-a and J-ta″; EW6's flags; EX-block rows in B.1 on common baselines (§4) |

---

## 2. EX2: run-time rules and guards

**Strongest form.** It turns a coverage promise into a per-draw equality on dense lives, with planted faults that must fail. R1 becomes one censored survival number. All members of a comparison run under one rule outcome. It adds no token, parameter or state.

### 2.1 The code, line by line

| Piece | Verdict | Repair |
|---|---|---|
| `gated_bound` | logic right; an "exact" stage cuts and a "wait" stage scans | a gate can be read at T > `end`, and `window` can index the calendar past the end. Return INF right after `T += d` and after `T += post` when T > `end` |
| `check` | right, including INF = INF for groups with no path | on non-dense lives, a finite bound with **no** movement passes silently. Print "missing: listed, never moved" |
| `rest()` | **right by hand.** i/(i + l) is bit-equal to the old value (1 − 0 = 1), the gradient is finite because both rates are at least r_lo, and the old form gives NaN even for a zero cotangent (0 · ∞) | `ones(1)` needs the module's device and type: `x_abs.new_ones(1)` |
| all-empty `cat.place` | **right by hand:** the mask acts before the softmax, so no NaN enters the backward. I also checked the next place a NaN could arise, the read's q·log q: EW4 clamps q at 10⁻¹² inside the log, so it is finite at q = 0 | keep that clamp under `cat.no_nan` |
| `km`, `pooled` | right | none |
| `ladder_walk` | right as code | §2.2 |
| coverage arithmetic | 3.58 / 2.99 / 5.06 reproduce | none |

**Still untested, as EX2 says:** `rest()` and the all-empty backward have not run under any autograd library. They belong first in phase 0b.

EX2 ran its guard and rule code on synthetic Boolean schedules. That exercises harness logic, not a state's dynamics.

### 2.2 Objections

**(a) Serious: the walk read never happens.** `ladder_walk` returns "not read" below 1,900 steps, and it is read at 20 % of the gate.
- The record's figure of 4,065 h of Seamless gives about 1.46·10⁸ frames. At 64 × 600 frames per step, one pass is ≈ 3,800 steps, or ≈ 7,600 if each person takes the "her" seat.
- The gate is 20 % of a run: ≈ 760–1,520 steps. At 20 % of the gate only **≈ 150–300 steps** exist.
- So a body that gets a normal gradient share but only wanders is never caught. The rule EW5 added for that case is dead in every gate, and EX1's B.4 and B.2a do not say so.
- *Repair:* print the walk at the end of the full run, where 1,900 steps exist, as an alive report that fires nothing. State that inside the gate only the share rule acts. If an active check is wanted, compare the body's walk with a same-shaped group fed shuffled gradients over the same steps.

**(b) R1 is read very early.** 5 % of the gate is ≈ 40–75 steps, so R1 judges churn in an almost untrained embedding, and it changes n_die for the whole group. *Repair:* express every read point in optimiser steps with a stated minimum (engineering, fixed before any run), and print the step count beside each firing.

**(c) The barrier cost.** The ≤ 3.2 GPU-h for repeated work assumes a checkpoint at each read point. Item 7 supplies it.

---

## 3. The four new fields

### 3.1 EX3, port-Hamiltonian

**Strongest form.** ‖x‖ ≤ 1 for any weights, an exact account of what is stored, a his-only drain that exists because the seats are separate blocks, and an absence with no horizon. I checked by hand the skewness of J, the swap symmetry, the ball at h = 0.1 and the tick counts (14 / 20 / 27).

**On 100-ms windows.** The forward cannot diverge. The gradient can grow through ∂A/∂x (conceded and printed). Gap solves in fp64 at 32 × 32 are fine. Across gaps it can learn which directions to hold, because the closed set passes gradient 1.

| Objection | Repair (0 tokens) |
|---|---|
| **Serious: the lossless exchange may never open.** ω = shr(g − g′) is exactly 0 for \|g − g′\| < 1. The file starts g small and gives a backward surrogate for ρ only. Then ω = 0 with zero gradient on every frame. Cells (a), (e) and (f) would tie for a reason unrelated to the idea | the same smooth surrogate on both edges of `shr`, and an alive bar: the share of frames with ω ≠ 0. A tie in (e) counts only when the bar is met |
| The listing loops over `gap_plan(t)` for the whole batch, so every stream waits for every other stream's gap | per-stream ticks, as its own X-2 asks |
| `step(x, 0, …)` passes a scalar where a tensor is concatenated | pass zeros of ξ's shape |
| The price takes 1.1 × J-sm, but no fused solve is filed and small batched solves have a high fixed cost | time one tick (forward and adjoint) in phase 0a before booking. Until then call 14.9 a guess |

### 3.2 EX4, reaction network

**Strongest form.** Positive and conserved for every step size, input and weight; resting mixtures exact at any step; tick count set by duration alone (≈ 667 per chunk against J-sm's 1,246); EW5's body law as a corner. If R-1 ties, the field is dropped.

**On 100-ms windows.** The forward is safe. Once a switch is held firmly, no gradient passes through it (conceded; `rn.n_rests`).

| Objection | Repair (0 tokens) |
|---|---|
| **Serious: fp32 gradients on long gap ticks are rounding noise.** The gradient to a rate is Δ·c_i·(λ_j − λ_i). When Δ·K is 10⁶–10⁷ the λ's are nearly equal, and their fp32 error (6·10⁻⁸) times 10⁷ is of order 1. The file's fp32 check covers the forward only | run gap ticks and their adjoint in fp64 (5 × 5 systems, cheap), or solve the adjoint for the differences λ_j − λ_i. Test the adjoint at Δ·K = 10⁷ against fp64 |
| **Serious: the switch may be out of reach in one pass.** A starts near 0.3 on a sigmoid with ceiling 16, so log A moves about one learning rate per step at most. Over ≈ 3,800 cosine-scheduled steps, always pushed the same way, it reaches ≈ 0.6 at lr 3·10⁻⁴ and ≈ 2.4 at 10⁻³. The file's own switch example uses 4. A tie with "no catalysis" would then say nothing about catalysis. (With ≈ 7,600 steps: ≈ 1.1, and past 4) | a separate parameter group for A, or softplus, set before the gate; `rn.n_rests` read as a condition of R-1's verdict |
| No kernel for `elim_plus` is filed; "fewer ticks, more kernels" is assumed to cancel | time it in phase 0a |
| No his-only drain (joint state) | label n.r., as filed |

### 3.3 EX5, bound code

**Strongest form.** The scan is linear with modulus ≤ 1, log-depth, exact across a gap in one step; no substep, snapshot or horizon. It says plainly that it computes nothing a diagonal state-space model with a free read cannot, and it books that model as a cell.

**On 100-ms windows.** Gradients through the state cannot grow. The trouble is what is written and how time enters.

| Objection | Repair (0 tokens) |
|---|---|
| **Serious: overloaded at birth.** Gates start at bias −3 (0.047), with six terms per frame at 10 Hz. By the file's P3, 600 unrelated frames give noise √(3,600 / 1,040) ≈ 1.9 times one item. Repeated content softens this, but nothing except the forecast pushes gates towards zero | pre-register a bar on `ex5.load`, a lower starting bias, and "overloaded" as a printed outcome separate from "refuted" |
| **ω over gaps.** ∂/∂ω grows with the gap (≈ 10⁵ for a day), so one slow coordinate can own the gradient clip. In fp32 the phase of a fast coordinate is off by ≈ 0.02 rad after a day and ≈ 0.5 rad after a month | reduce ω·Δ mod 2π in fp64; put ω in its own clip group |
| **Memory margin not shown.** One [B, L, H, N] complex tensor is ≈ 0.96 GB. Sweeps 7.7 GB plus the question, code, normaliser and strength come to ≈ 12 GB before the read and optimiser, so "10 GiB headroom" does not follow | checkpoint each sweep; then the margin is real |
| **κ̂ is the wrong type.** 1.08 / 1.48 is for launch-bound loops. This block has none | §4 |
| β has no starting value | state it |
| Calls the retired clock form | list item 3 |

### 3.4 EX6, neural field

**Strongest form.** An energy that falls on every absent tick for every weight, a held position that comes from the form, and one cell (C-weak) that can refute it. The adjoint is written out; I re-derived it and it is right. It filed most of what EX1 asks of a new field; the other three left more open.

**On 100-ms windows.** It can hold across gaps with gradient 1 along two directions per field. Near a boundary one frame can expand a difference (up to 3.4 times by its own bound), and it has a clip rule set in advance.

| Objection | Repair (0 tokens) |
|---|---|
| **Serious: the tick plan and the price do not match.** The plan uses the fastest field's τ, 1 s at birth, for all four. J-sm's is ≈ 3.5 s. Gaps need up to 3.5 times as many substeps, and in training the flow stops after 0.8 · 512 · 1 ≈ **410 s**, against ≈ 1,430 s for J-sm, and all four fields freeze together. Ticks and memory were taken from J-sm | one plan per field (fields do not interact inside the step, so four rows per stream suffice), or a birth τ of at least 3.5 s. Then re-count |
| **Grid 24 and cap 1.8 are unsupported.** Whether peaks drift on the grid is open, and the test for it (`nf.synthetic_hold`) has not run | run that test on the home card before the gate, as filed, and book its cost |
| α = 1.7 of 1.8 sits where the sigmoid passes ≈ 6 % | own parameter group. Minor: over one pass at 10⁻³ it can still move |
| The code omits the 64-tick segments that the memory line needs | add them |
| C-free needs `sm.lip = free` | list item 14 |

### 3.5 Claims resting on iterated dynamics

- **EX3** ran one small private rollout, **EX4** small rollouts and **EX6** small iterations. Each says so and has removed the numbers. EX3 still quotes "2,000 random steps, largest norm below 1". That bound is proved in the text and does not need the check.
- I found no surviving claim that openly rests on them. EX6's grid and cap have no support left in the file.
- EX4's tick means come from sampled gap lengths, with no state computed.
- EX5 and EX2 report none.

---

## 4. Prices on one footing

**Footing:** CCEQ2's type priors. A Python loop of small kernels is launch-bound (4090 / 3090 ≈ 1.05–1.10 / 1.45–1.50). Chunk-batched matrix work is not; the closest priced block is EQ3 at 1.62 / 2.42.

| Block | Filed GPU-h | Home h filed, 4090 / 3090 | My reading |
|---|---|---|---|
| EX3 | 35.5 | 37.3 / 51.5 | κ̂ type right. The 14.9 per run is a guess until one solve is timed. Per-stream ticks assumed |
| EX4 | 24.3 | 26.7 / 36.5 | κ̂ type right. Fewer ticks; fp64 gap ticks are few |
| EX5 | 27.0 | 29.2 / 40.0 | **≈ 43.7 / 65.3 at EQ3's κ̂.** But the 13.5 per run is a loop's price and this block has no loop. By my count of its tensors the field itself should need of order one hour per pass on an A100, so the GPU-h are probably too high and the κ̂ too low. Derive both |
| EX6 | 27.0 | 28.4 / 39.2 | with the shared 1-s plan, main can reach 2.3 times J-sm's ticks, so the block's upper bound is **≈ 55** (57.8 / 79.8 h). With one plan per field, the filed figure stands |

**Fair comparison.** The blocks book different rivals. With J-sm and a GRU at gate scale in each (2.7 each), the blocks are **EX3 38.2, EX4 29.7, EX5 32.4, EX6 29.7** (EX5's GRU at 1,040 numbers). A set that already holds EW2's block saves its J-sm cell.

**Base + block** (base 184.10):

| Set, not ranked | GPU-h | Home days, κ 1.3 / 1.6 / 2.0 | 4090 h | 3090 h |
|---|---|---|---|---|
| + EX3 | 219.60 | 11.90 / 14.64 / 18.30 | 294 | 391 |
| + EX4 | 208.40 | 11.29 / 13.89 / 17.37 | 283 | 376 |
| + EX5 (filed κ̂; EQ3's κ̂) | 211.10 | 11.43 / 14.07 / 17.59 | 286; 300 | 379; 405 |
| + EX6 (filed; upper bound 239.15) | 211.10 | 11.43 / 14.07 / 17.59 | 285; 315 | 379; 419 |
| + EX6 + EW2's J-sm block (two cells shared) | 231.35 | 12.53 / 15.42 / 19.28 | 306 | 408 |

**EX1's B.1:** I re-summed all 49 rows from their blocks. GPU-h and days agree to the hundredth.

**Memory:** EX3, EX4 and EX6 fit with 10 GiB or more by shapes. EX5 fits only with checkpointed sweeps before its margin can be claimed. The tightest hosted block stays J-iv-a (2.1–2.6 GiB).

---

## 5. Joins and special cases

**Joins (each at most three lines; my estimates, not displayed or counted; none booked):**
- **EX4 + EW5's body with the need-keyed read:** ≈ 591 R wr. The join pattern is J-sm·𝒮's, since both share J-sm's line (3).
- **EX3 + the same body and port:** ≈ 670. Only this one keeps a his-only drain.
- **EX6 + the same body and port:** ≈ 694. EX6 serves no satiable need alone, as it says; this supplies one.
- **Refused for now:** EX5 + body (the read has no matching slot; nobody has written it) and any two new fields together, because neither would have a lesion of its own.

**Special cases:**
- EX4 with two quantities per pool, no catalysis and large h is EW5's body law, though not its step.
- EX3 with state-blind gates is a selective linear state-space model.
- EX5 is a diagonal complex state-space model with a multiplicative, nonlinear read.
- EX6 is a low-rank network with tied factors, softmax units and no spectral bound.

---

## 6. For the home desktop

Three proposals, all from earlier rounds plus this round's harness. **They are not ranked, and the training set is the operator's.** Each needs v10.10 first.

| Set | Holds | GPU-h | Home days, κ 1.3 / 1.6 / 2.0 | 4090 h | 3090 h | Beside |
|---|---|---|---|---|---|---|
| **Q1** | base (v10 map family, EN2, EQ6, cache) + EW5 B | 193.77 | 10.50 / 12.92 / 16.15 | 268 | 356 | — |
| **Q2** | Q1 + EW5 A + its sham A-N | 208.77 | 11.31 / 13.92 / 17.40 | 293 | 388 | — |
| **Q3** | Q2 + EW5's acts | 213.37 | 11.56 / 14.22 / 17.78 | 299 | 396 | coverage ≈ 1.2 (EX2) |

- B's own sham V-N (+1.86) is in none of them; without it, a gain from the need key on B cannot be claimed.
- **If the operator wants a new field beside Q1:** + EX4's block is 218.07 (11.81 / 14.54 / 18.17 days; 295 / 392 h). This is a price. EX4 is not ready until §3.2's first two repairs are in.

---

## 7. Slots for round EY (a deepening round)

**Six designers**

| Slot | Work |
|---|---|
| EY1 | v10.10: EX1 and EX2 as one host file, §1.3's 20 items, read points in steps, the walk moved out of the gate |
| EY2 | EX4: fp64 or differenced adjoint, a reachable catalysis, the elimination kernel, a derived price |
| EY3 | EX3: the opening of the lossless port, per-stream ticks, the solve and its adjoint |
| EY4 | EX5: load at birth, phase over gaps, checkpointed sweeps, GPU-h and κ̂ derived from tensors |
| EY5 | EX6: one plan per field, grid and cap argued by hand, `nf.synthetic_hold` specified and priced |
| EY6 | the body and need-keyed read on one of EX3, EX4 or EX6, displayed and counted, with its sham |

**Two designers, one critic** (if EY starts after 2026-12-23 03:00 KST)

| Slot | Work |
|---|---|
| EY1 | v10.10, as above. It unblocks every hosted family |
| EY2 | EX4, as above, with its J-sm and GRU cells booked |
| Critic | one recount, the adjoint checked by hand at large Δ·K, and the host list ticked off item by item |

---

## 8. What I read and did not read

- **In full:** my instructions, the EX brief, the problem file, all six EX files, the three EW critiques.
- **In part:** EW1 (searches of its interface lines); EW2 (step module, planner, kernel, joins, forward pass, price, interface list); EW3 (where-list, provenance, code, training, price, interface list); EW4 (where-list through code and price, interface list); EW5 (module, ladder, code, freeze, price, interface list); EW6 (coverage, code, price, interface list); CCEQ2 (§3); brief.md (most of Foundations); report.md (summary, Report 148, the open list's notes to the start of EV); training/data/README.md.
- **Not read:** loader.py; research/data-prep beyond a search; the EW round's context note in report.md; EW2 to EW6 settings tables; any cited paper. I searched nothing on the web.
- **Checked by script:** only sums (B.1's rows, home hours and days, step counts), in /tmp/claude-0/CCEX2/. By hand: the algebra stated above. I iterated no design's dynamics.
- **Taken from the record, not verified:** the 4,065 h behind §2.2 and §3.2 (an older design file's figure), all token counts, all κ̂ priors.

No experiments, training or simulations were run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
