# Critic CCEY2, round EY: trainability and implementability on the home card

**Angle.** Can each design be coded, trained in one pass on Seamless's 100-ms windows, and paid for on one 24-GB card? This file deepens nothing and adds no display.

**Four results first.**
1. **EY6 is right about `takes_row_time`; EY1 is wrong.** EW3 main must have it `False`. As filed, v10.10 counts every absence of EW3 main twice (§2).
2. **All 20 items have a text, but v10.10 as filed is not enough.** EY2 to EY5 need calls EY1 does not have. §3 merges them into one list for v10.11, 0 display tokens.
3. **The four derived prices cannot be compared as printed.** Their shared host time runs from 0.53 to 6.75 h a run for the same work (§4). One timing in phase 0a settles most of it.
4. **EY6's walk is the right order, but nobody could follow it today:** the engine code it calls is not in the repository (§6).

Words: *GPU-h* = data-centre (A100-80G-class) hours. *Home days* = GPU-h × κ ÷ 24 at κ 1.3 / 1.6 / 2.0. "Host time" = everything in a training step outside the design's own state loop: encoder, read, decoder, optimiser, loader wait.

---

## 1. Counts, and longer or shorter than the parent

Binding footing (R written out, +103 per setting). I ran a copy of the count script on the displays in the six files. It reproduces the filed weak-footing counts of EY2 to EY5 and of EY6's B, J-iv-a and J-ta″ settings, and with the +103 their binding counts. EY1's 2,954 and EY6's setting A (541) are the designers' own figures.

| Design | Equations | Tokens | Parent | Longer or shorter |
|---|---|---|---|---|
| EY1, v10.10 | 3 per setting | 2,954 over 28 blocks (2,966 de-glued) | EX1, EX2 | **same** |
| EY2, reaction network (rn) | 3 | 287; joined with the body 587 | EX4, 291 | **shorter, −4** |
| EY3, exchange state (PH) | 3 | 457; unitary cell PH-u 505; joined 751 | EX3, 370 | **longer, +87** |
| EY4, neural field (J-nf) | 3 | 394; joined 694 | EX6, 394 | **same** |
| EY5, bound code | 3 | 343; rivals V-SSM 305, V-split 359 | EX5, 420 | **shorter, −77** |
| EY6, first wave | 3 per setting | A 541, B 749, J-iv-a 792, J-ta″ 723 | EW3 to EW6 | **same** |

EY3's extra length is honest: 37 tokens spell out two definitions EX3 kept in its where-list. The other 50 are the split step and its rate matrix. **No design is out.** Every objection below has a repair that keeps three equations.

---

## 2. EY1 line by line

**Strongest form.** One loop, one guard, one plan type and one shared step for 28 display blocks, with the twenty items answered item by item. It is the only file that makes the others runnable.

### 2.1 Ruling: `takes_row_time` for EW3 main

- **What the loop does.** On a frame that ends an absence of D seconds, EY1 forms one `dur`. It hands that to the absence row (`gap_substep`) and then again to the real frame (`slot.step`).
- **EW3 main declares `gap_form = substep`.** The absence row has therefore already applied D.
- **With the flag `True`,** both calls hold D + 0.1. The total is **2D + 0.2 s**. It should be D + 0.1 (D through the operator's row, then 0.1 for the frame).
- **With EY6's restated step** (it picks its duration by `inp.absent`) and the flag still `True`, the total is D + 0.2 s. That is nearly right, and so easier to miss.
- **Ruling: `False`.** *Rule for v10.11:* only a family that folds the absence into its first real frame, in one row, may take `row_time`. In the record that is EX5/EY5 alone.
- **Why EY1's own test misses it.** `own_time.frame_unmoved` contains no absence. It would even pass if frames lasted 0 s.
- **Repair (0 tokens):** the flag; and **`own_time.gap_once`**: for every part of every family, the durations applied over one absence plus one frame sum to κ_u(D) + 0.1 on the clock, and to the operator's row's share of that on the flow. Host arithmetic, no model.

**The same hole elsewhere (serious; first-wave blocker).** EY1's table does not list EW5 B's fades of h and M. They read `own_time` on every frame. `own_time` now holds gap seconds only, so in session they would last 0 s and never fade. EY6 §2.3's line `Dc = d.clock + DT*bt.real` repairs it. C's `gap_substep` must go on reading `d.clock` alone. `gap_once` catches both errors.

### 2.2 `ring_push` (§5): right

- Row t goes to slot t mod δ and overwrites row t − δ. The slot returned, (t + 1) mod δ, holds row t + 1 − δ. Correct for δ = 1 too, where it returns the row just written.
- Members are read before the push: slot (n − λ) mod M holds row t − λ for 1 ≤ λ ≤ M.
- On an absence row nothing is written and `n` stands still. The write is out of place, so gradients and tangents pass.
- **Minor, with repairs:** `gap` must be [B], not [B, 1] (assert it). `ring_init` and `arange` need a device, and `zeros` a type. State whether a his-only drain also clears his entries still waiting in the ring, or they will land up to δ frames after the drain.

### 2.3 `step.py`: no defect found

- A stopped clock gives an identity tick. "Only fades" gives one tick with flow 0 and the whole clock. Pads keep state exactly.
- `grid_plan`'s ticks agree with both owners' tables: EX4 15 / 41 / 56 / 71; EX3 14 / 20 / 27.
- The single gather of the drive costs about 0.33 GB at 1,250 ticks. That is acceptable.

### 2.4 The loop, scheduler and guard: objections with repairs

| # | Objection | Weight | Repair (0 tokens) |
|---|---|---|---|
| Y1-a | **Events inside a chunk.** `W.drain` is called only in the per-frame loop. Families that own their tick plan return through `run_chunk` before it. EY2 to EY5's chunk listings and `Plan` carry no mid-chunk birth or drain. I searched EX1, EW1, EW2 and EY1 for a rule that cuts chunks at those events and found none; the text says only "reset only at a life's birth". | **serious until the iterator's rule is stated** | Either the iterator cuts every chunk at a birth or drain and pads, or `Plan` gains an event tick that sets state and window per stream. The first is simpler. Test: a birth at frame 300 equals two separate chunks |
| Y1-b | `slot.planner(gaps, L)` is too narrow: EY2 needs the floor rate and `rn.floor_at`; EY4 needs four time constants, a cap, the floor rate and placement. Their plans return different fields | serious for EY2, EY4 | `slot.planner(gaps, L, *, snap, rows)`; each family owns its plan type; the host checks only `src`, `pad`, `frame_tick` |
| Y1-c | `gap_substep` is not passed `dur`, but EY6's steps have a keyword-only `dur` | code raises | pass the g-row subset of `dur` |
| Y1-d | `OneCard.finish` trains straight to the gate's end and skips registered points. EY6's second read after a restart is then never recorded | serious for the first wave | `finish` stops at each registered point |
| Y1-e | EY6 calls `restart(only = with_body)`; `finish` asserts one outcome hash over the group. The assertion fails when the rule fires, and it contradicts EY6's text ("the whole group restarts") | code raises | restart the whole group, or hash per subgroup and say which |
| Y1-f | `leaf_scope` has two modes. EY2 and EY5 file a third: state equal bit for bit on trained copies, without the full untrained check. EY1 says owners may narrow, not widen | moderate | three named modes, each owner declaring one |
| Y1-g | EY1 credits the bound of about 55 GPU-h on EX6 to CCEX1. It is CCEX2's | wording | correct the credit |

### 2.5 The 20 items

With EY6 all 20 have a text. EY1 alone leaves three to it: the EW3/EW4 calls (3), the ladder rule (8) and two path lists (20). **"Closed" here means closed on paper:** no listing has been executed, and items 3 and 8 stay wrong until §2.1, Y1-c, Y1-d and Y1-e are applied.

**Does v10.10 admit every EY design as filed? No.** It admits EY6 with the fixes above. EY2, EY3, EY4 and EY5 each miss at least one call, listed next.

---

## 3. One list for v10.11 (0 display tokens)

| # | Change | Asked by |
|---|---|---|
| 1 | EW3 main's flag `False`; the one-row rule; `own_time.gap_once`; EW5's `Dc` line; `dur` into `gap_substep` | EY6, §2.1 |
| 2 | Events inside a chunk: one stated rule and test (Y1-a) | here |
| 3 | Wider planner signature; family-owned plan types; rows up to 4B | EY2, EY4 |
| 4 | EY4's snapshot of four time constants, taken **after** its α is clipped; an `after_step_project` hook for that clip | EY4 |
| 5 | An fp64 state leaf (EY2, EY3); a complex leaf stored as pairs (EY5) | EY2, EY3, EY5 |
| 6 | **One `GroupSpec`:** learning rate as a multiplier or absolute, weight decay, own clip. It holds EY2's Ã at ×10; EY3's g output at ×3; EY4's {α, κ̃} at 10⁻³ absolute; EY5's gates at 10⁻³ and ω's own clip; the body's ladder | all |
| 7 | EY3: a hook on gap gradients, its clip-share rule, an 8-frame port-shut counter over real frames, its alive bars | EY3 |
| 8 | **EY3's data-scaled start breaks `is_fresh()`,** which compares the weights' hash with `init(seed)`. Hash after the calibration batch, or run the guard before it | here |
| 9 | EY5: `W.step_time` = `row_time(own_time(…))` in fp64; class keys that can change inside a chunk (§5.4, T1); three seeds; the no-state corner | EY5 |
| 10 | EY5's rule that ends the whole line reads a loss. EY1 B.3 says no rule does. Register it as its own kind, "ends a design", which may touch no operator row | EY5, here |
| 11 | Three leaf-scope modes (Y1-f) | EY2, EY5 |
| 12 | `partner_drain` as an event reaching state and input window per seat | EY3, EY5 |
| 13 | Scheduler: stops at registered points; one restart rule (Y1-d, Y1-e) | EY6, here |
| 14 | Guard: callable stage counts; `life.sched.close_frame`; short closing ages; a `cancels` kind; J-iv-a's `max_delay` 640; `per_stream_grad`; the person/life units of §6 | EY6 |
| 15 | Routes O15-4, O16-4, both of EY5's O17 entries, O18-3; each file's row texts for the operator's table | EY2 to EY5 |
| 16 | Phase 0a: `perf.block_profile` prints **host seconds per step** apart from the state loop; EY4's `nf.synthetic_hold` | EY4, §4 |
| 17 | Names: EY2's listing uses the retired `bt.Delta`; the new name is `gap_s`. New-field cells and prices follow §4 | here |

---

## 4. The derived prices on one footing

**What is derived.** Each file counted its own kernels and ticks. That is real progress on round EX, when all four were borrowed. Nobody has timed a launch, a solve or a host step.

| | EY2 | EY3 | EY4 | EY5 |
|---|---|---|---|---|
| Printed, GPU-h per run | 1.5 (0.5–3.2) | 2.0 / 4.3 / 11.6 | 4.1 (**9.8 is the block**) | 7.3 |
| Derived | kernels per tick | kernels and solves per tick | kernels per tick; substeps per plan | the sweep, about 0.5 |
| Taken from the record | mean ticks | dyad-hours | dyad-hours | dyad-hours |
| Assumed | 8 µs a launch | launch and solve times | launch time | bandwidth and compute shares |
| **Host time per run** | **0.53 h, a guess** (0.25 s a step) | **0.64 h, assumed** (0.3 s a step) | **3.36 h, borrowed** (a whole EQ6 run) | **6.75 h, borrowed** (from J-sm's bound) |
| Steps | 7,600 | 7,622 | **3,640** | 7,600 |

**The shared host time is not counted the same way in any two files.**
- EY2 and EY3 guess it, at nearly the same value.
- EY4 borrows a run that already contains another family's own per-frame loop, so part is counted twice. It also takes one pass where the others take two.
- EY5 borrows a conservative bound: 6.75 of 7.3 is **92 %**.

**Same steps (7,600), same launch (10 µs), one host time for all.** Arithmetic, not evidence:

| GPU-h per run | EY2 | EY3 | EY4 | EY5 |
|---|---|---|---|---|
| State loop alone | 1.3 | 3.7 | 1.5 | 0.2–0.5 |
| Host at 0.63 h | 1.9 | 4.3 | 2.1 | 1.0 |
| Host at 3.36 h | 4.6 | 7.1 | 4.8 | 3.7 |
| Host at 6.75 h | 8.0 | 10.5 | 8.2 | 7.1 |

**Reading.** The order of the state loops is fairly safe: EY3 is dearest, by about 2.5 times over EY2 and EY4. The absolute prices are not: the host column moves them three- to sevenfold.

**κ̂ on CCEQ2's footing.** EY2, EY3 and EY4 are launch-bound loops: about 1.05–1.10 on a 4090, 1.45–1.50 on a 3090. EY5 applies 1.62 / 2.42, the type of a chunk-batched matrix scan. Its own field times imply about 1.33 / 1.58. *Repair:* apply that to its sweep and the host's own type to the host time.

**The filed blocks are on mixed footings too.** EY3 books its derived high figure (32.5), EY2 and EY4 the borrowed 13.5 a run (27.0; 32.4), EY5 7.3 a run (17.5). With 13.5 a run for all, and J-sm and a GRU inside each block:

| Base + block | Block | GPU-h | Home days |
|---|---|---|---|
| EY2 | 27.0 | 211.10 | 11.43 / 14.07 / 17.59 |
| EY3 (with J-sm added) | 40.5 | 224.60 | 12.17 / 14.97 / 18.72 |
| EY4 | 32.4 | 216.50 | 11.73 / 14.43 / 18.04 |
| EY5 | 32.4 | 216.50 | 11.73 / 14.43 / 18.04 |

EY5 as filed is 201.60, 10.92 / 13.44 / 16.80. EY1's four new-field rows are older than these files and should be marked superseded.

**Repair for v10.11:** book the borrowed 13.5 for all until phase 0a times host seconds per step, print the derived figure beside it, and fix one steps figure. The record has two dyad-hour figures, 4,016 (data-prep) and 4,065 (older file); use the data-prep one, state the passes, and print steps from the finished cache.

---

## 5. The four state designs

### 5.1 EY2, reaction network

**Strongest form.** Forty amounts convert into one another within eight fixed budgets. Ordered rates let a pool rest in two places. Long gaps are taken in ticks whose holding is proved, and the gradient is solved for directly, so it survives very long gaps in fp64.

- **Stable?** Yes. Amounts stay non-negative and each budget is conserved by construction. I checked `chain_solve` and the four-link adjoint by hand; both are right.
- **T1 (serious for the pull row, one line). The adjoint omits one gradient.** `tick_adjoint` returns gradients for the previous state, A and the rates, but not for c̄₀, although the right side holds (1 − f)·c̄₀. At pull on, c̄₀ is the learned c̃₀, so with a floor set c̃₀ learns only from births and never from the pull. *Repair:* also return (1 − f)·λ, summed over ticks, masked to pull-on streams. Add it to the one-tick gradient check.
- **T2. Can the switch be learned in one pass?** Possibly.
  - The threshold at 8 pools acting together is A = 0.25, against 0.125 at birth: 0.69 in log A.
  - The ×10 group can move about 1.25 in one gate at the lower learning rate, **if the gradient keeps its sign**. One full pass has five times that room.
  - The threshold assumes equal up and down rates. Unequal ones raise it by an amount the file leaves open. *Repair:* give the bound for unequal rates, or print the threshold at the trained rates.
- **T3. Does the 2–30 s objective give it a reason?** Weakly.
  - The training absences are synthetic. What predicts across them is mostly the pair's lasting habits, and these help mainly in the first 30 s or so after a gap.
  - Slow linear pools can already carry habits over most of the 10 s to 1 day law. So **N2 (A = 0) may tie**, and the file then says so correctly.
  - *Repair:* report N2 on the first 30 s after absences of at least 1 h (filed), and add the held side's agreement before and after each such absence.
- **Card.** Fits easily: about 0.11 GB of state history.

### 5.2 EY3, exchange state with an open port

**Strongest form.** The state exchanges between her seat and his through a learned, state-dependent, norm-keeping turn. A shut port passes gradient, both alive bars are set beforehand, and a port never opened is reported as "not tried".

- **Stable?** Yes: the state never leaves the unit ball. I checked the unitary form by hand.
- **T1. Can the port open in one pass?** It is reachable: at best about 174 steps to the threshold in the ×3 group, against 760–1,520 in a gate. That is a bound, not a forecast. Gradient noise alone would move it only about 0.02, so an open port would mean signal.
- **T2 (moderate). Does the objective need it?** Line (3) already reads both seats and both people's inputs. Nothing has to cross for the forecast, so **cells (a) and (e) may tie**. Both ties are handled honestly. *Repair:* add one evaluation in which the read of each person sees only that person's seat. It shows whether crossing carries anything, and costs no training.
- **T3.** Item 8 of §3: the data-scaled start fails EY1's fresh-weights check as written.
- **T4 (minor).** `zb` and `r_min` are unbound in the listing. The clip rule restarts a run and the restart is not priced. *Repair:* bind them; print one gate as the extra.
- **Price.** The dearest state loop, about 3.7 h.

### 5.3 EY4, neural field

**Strongest form.** EX6 with its plan and price made to agree. Each field gets its own substeps, and a rule says when standing peaks may be called learned rather than inherited from the start.

- **Stable?** Yes under the plan: it raises before a substep exceeds its bound.
- **T1 (a crash, one line).** Under `each`, the listing sets `dr = k*df` with k = D_clock/D_flow. Under "only fades" both `df` and D_flow are 0, so k is infinite and dr is undefined. *Repair:* when D_flow = 0, one tick with dr = D_clock.
- **T2. Is it learnable?** The 0a hold test and cell C-low answer that before a full run is bought: the best cheap test in the round. *Wording:* "25–100 s per pair" is by my sum the total for all six pairs, so 0.2 h is generous.
- **T3. Same weak reason as EY2.** A standing peak pays only where a categorical fact about the pair outlasts a long absence.
- **T4 (price).** One pass only, and a borrowed host run (§4).

### 5.4 EY5, bound code

**Strongest form.** The shortest version yet, and an honest one: it says the line adds no expressive power, displays its two rivals, and says in advance what result ends it.

- **Stable?** Yes, a diagonal recurrence. It has the cheapest state loop of the four.
- **T1 (moderate).** The class keys are drawn once per chunk (`U = F.keys(st.key)`). The key depends on the life and the drain count, so a birth or drain inside a chunk leaves the rest of that chunk under the old key. The file says drains sit in the host's events, but no host event reaches `run_chunk` (Y1-a). *Repair:* cut chunks there, or index U by frame.
- **T2.** V-SSM is 38 tokens shorter and can represent the same. The one reason left is a drain by class, a property and not a forecast gain.
- **I agree with its own view:** no more paper rounds for this line. It needs V-SSM and V-split run at gate scale, or closing.

---

## 6. EY6: the first wave, and whether a person could follow the walk

**Strongest form.** The only file that starts from "press go". Twelve steps, each with what it needs, what stops it and what is then known; memory given; what each set does not train is said. My re-sum of its eight totals agrees.

**Two code errors.**
- `cat_step`'s input line: `where(inp.absent, W.x_abs, …flatten(1))` puts a [B] mask against [B, 260] and does not broadcast. *Repair:* `inp.absent[:, None]`.
- The restart call against EY1's hash assertion (Y1-e).

**The ladder's independent units (serious for the rule, not the set).** The rule treats a batch slot as one unit. Over 100 steps, about 100 minutes per slot, a slot passes through several lives, and one person can appear in several slots. Units are then neither pure nor independent. *Repair:* accumulate gradients per life and merge lives that share a person. That gives perhaps 150–200 units and about 55 MB; more in the single-interaction stage. That stage covers the first 15 % and so most of the read window, as EY6 notes. *Also:* agreement can come from one shared push on θ̃ and T̃; print it with and without them.

**Can a person follow it on the home desktop? Not yet.** Missing:

| # | Missing | Repair for EZ |
|---|---|---|
| W1 | **The code.** The repository has data tools and four earlier experiment folders under `training/`, but none of the engine the walk calls. Its parts lie across many round files | a **step 0**: one map, "file to create ← round file, section", with owner and order, and the smallest set of modules for the set being trained |
| W2 | Commands: not one is given | one line per step, with its output file and what "pass" looks like |
| W3 | **The feature cache may not exist yet.** The loader reads shards made by a paid cloud job, which its README estimates at about 32 h on 12 pods and about $200. Only the operator can start it | say so before step 4, with the disk needed (about 0.33 TB) |
| W4 | Time and price of the input stage (V1, V2.pk-d, Q′), the body map's pre-fit and the 0a/0b tests | derive or mark "unknown, timed in step 3" |
| W5 | Gate criteria are "as filed" | one list: number, where read, pass value |
| W6 | Stopping and resuming on a desktop also used for other things: checkpoint interval, crash rule | one paragraph and one test (a resumed run equals an unbroken one, within the stated tolerance) |
| W7 | The base takes about 10–15 days before any need result, unless step 7 goes first. EY6 allows that but does not lay it out | print both orders with the day each result arrives; choose neither |
| W8 | The card type, on which κ and the headroom depend | step 3 reports it |

**One fact to keep beside the sets (EY6's own):** Z4, Z5 and Z6 hold B's memory **without its need**. The need-keyed B is compared at gate scale in Z1, Z10 and Z11, and trained in full only in Z11.

---

## 7. Home sets, re-summed; none ranked

Base = 146.9 + 20.75 + 15.7 + 0.75 = **184.10**. I re-added the twelve new-field rows of EY1's table by hand and the first-wave rows; all agree. I did not re-add every older row.

| Set | GPU-h | Home days, κ 1.3 / 1.6 / 2.0 |
|---|---|---|
| base | 184.10 | 9.97 / 12.27 / 15.34 |
| Z4: base + B | 193.77 | 10.50 / 12.92 / 16.15 |
| Z5: base + A + A-N + B | 208.77 | 11.31 / 13.92 / 17.40 |
| Z1: Z5 + V-N (B's need at gate scale) | 210.63 | 11.41 / 14.04 / 17.55 |
| Z6: Z5 + acts (coverage ≈ 1.2 beside) | 213.37 | 11.56 / 14.22 / 17.78 |
| base + EY2 block, at 13.5 a run | 211.10 | 11.43 / 14.07 / 17.59 |
| Z4 + EY2 block | 220.77 | 11.96 / 14.72 / 18.40 |
| Z5 + EY2 block | 235.77 | 12.77 / 15.72 / 19.65 |
| Z1 + EY2 block | 237.63 | 12.87 / 15.84 / 19.80 |

Order follows the sums, not a preference. The set to train is the operator's choice.

---

## 8. Picks, joins, special cases

- **Most promising: EY2.** Shorter than its parent, holding proved on every grid, a gradient that survives long gaps, a small state loop, and rules that withdraw its claim if the switch never forms. Its one real defect is a missing line.
- **Boldest: EY3.** A state-dependent, loss-free exchange between her state and her model of him is new in the record. It also has the dearest loop and the most ways to end unused.

**Joins, three equations each:** rn with the body, 587; the field with the body, 694; the exchange state with the body, 751. EY5 files none and I ask for none. **I would not join two of the new states:** each would hide whether the other was used.

**Special cases:**
- EY2 at A = 0 is a selective, linear, positive state model with fixed budgets.
- EY3 with ω and the port shut is two gated cells sharing one scalar room.
- EY4 is EX6's display with another plan.
- EY5 lies inside a diagonal state-space model with a free read.

---

## 9. Two to three designs for the home desktop

Proposals, not a set and not a ranking. All depend on W1.

| Design (all rounds since EA) | Added GPU-h | With the base | Home days | Why it is trainable |
|---|---|---|---|---|
| **EW5 A** with its sham A-N, as EY6 walks it | 15.00 | 199.10 | 10.78 / 13.27 / 16.59 | frozen, shares its body with B, ≥ 7.5 GiB headroom |
| **EW5 B** with V-N | 11.53 | 195.63 | 10.60 / 13.04 / 16.30 | frozen, ≥ 11.5 GiB headroom; its need is tested at gate scale only (full need-keyed run: +3.11) |
| **EY2**, after T1 and item 3 of §3 | 27.0 booked | 211.10 | 11.43 / 14.07 / 17.59 | small state, sound gradient; J-sm and a GRU sit inside its block |

If phase 0a finds a host step near 0.3 s, all three blocks and the base should be re-priced, not only the newest.

---

## 10. Slots for round EZ

**Six designers**

| Slot | Work |
|---|---|
| EZ1 | v10.11: §3's list, with `gap_once` and the chunk-event rule |
| EZ2 | Step 0 and phase 0a: the file map, a reduced module list, host seconds per step |
| EZ3 | EY2: the c̄₀ gradient, the threshold at unequal rates, rn·𝒮 ready to code |
| EZ4 | EY3: the per-seat read evaluation, its start and the hash, restart price, a cheaper tick |
| EZ5 | EY4: the "only fades" guard, the hold test, price on two passes and one host figure |
| EZ6 | First-wave walk: commands, gate criteria, both orders by day, resume. Also closes the bound-code line on paper or reduces it to its V-split comparison |

**Two designers, one critic**

| Slot | Work |
|---|---|
| EZ1 | v10.11 with the first-wave walk (EZ1 + EZ2 + EZ6) |
| EZ2 | EY2 with rn·𝒮 (EZ3) |
| Critic | reads the listings as code: durations, shapes, plans, events; then the prices |

EY3, EY4 and EY5 rest unchanged in the short version; none is out.

---

## 11. The designers' private scripts: any run over more than one step?

**None found.**

| Folder | What the files do | Over one step? |
|---|---|---|
| EY1 (asm, build, guard, host, loop, ring, run, sched, step, tol) | listings, assembly and sums | no |
| EY2 (onestep, build, art, write) | independent single solves and ticks, a one-tick Jacobian, 20,000 one-tick order pairs | no |
| EY3 (one, sums, eqs, build) | 400 independent single steps; the gap law's tick sums | no |
| EY4 (one, thr, two, ticks, grad) | single evaluations, schedule sums, one-tick gradients | no |
| EY5 (c, art, build) | listing and token counts. **The scripts for its closed-form sums are not in the folder**, so I cannot confirm those | none seen |
| EY6 (agree, build, displays) | the agreement statistic on four sets of Gaussian draws; no model | no |

---

## 12. What I read and did not read

- **Read in full:** my brief; all six EY files; the three EX critiques; Report 149; the operator decisions of 2026-12-13 and 2026-12-21.
- **In part:** brief.md (about its first 13,000 characters); report.md's summary and most of its open-questions list, some lines cut short; EX1, EX2, EW1 to EW6, EU4, EQ5, EQ6 and CCEQ2 by search; training/data/README.md's opening; loader.py by function names only; one line of research/data-prep/README.md.
- **Not read:** EX3 to EX6 and the EW files in full, the X-files, the papers cited. No web search. EY2's `write.py` and EY5's `build.py` only in part; long text templates in the others skimmed.
- **Private checks:** hand algebra; one run of a copied token counter; one script of sums. No listing was executed, and all code findings come from reading.
- **Open:** whether the iterator already cuts chunks at births and drains (Y1-a); every time, launch cost and κ̂.

No experiments, training or simulations were run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
