# Critique CCEZ2: trainability and implementability on the home card (round EZ)

Critic CCEZ2, round EZ, 2026-12-22. All six designs were read in full. All code was read as text and traced by hand. Nothing was executed as code of a design. "Correct" below means "correct by my reading".

**In short.** No design is out. The round moved the most from paper towards code so far, but none of the listings would run as printed. Five things must be fixed before anyone starts:

1. **EZ1 and EZ6 do not fit together.** EZ6's trainer calls the family's chunk directly and so skips EZ1's event step. Births and drains are then dead again, silently.
2. **EZ6's map points to the old loop** (EY1's), not to EZ1's. Two different files are also both called `harness/events.py`.
3. **EZ2's listing** stops in its constructor, stops on a live frame, and rounds slow floors by up to 8 % because one table is built in single precision.
4. **EZ3's listing** stacks the rates in one order and EZ2's kernel reads them in another. The shapes match, so nothing would raise.
5. **EZ5 assumes the read is told no duration. It is told:** κ_t holds the gap flag and log δt (EB6 §2.3).

And one point about learning: **nothing in the objective pushes EZ2's rates towards the balance its holding needs.** The likely first result is "one condition".

---

## 1. Counts

Tokens by CCEH1's script, labels included, R written out. I re-ran it on the displays of all six files. The figures agree with the files, except EZ1's 28-block total and PH-u, which I did not re-count.

| Design | Equations | Tokens | Against its parent |
|---|---|---|---|
| **EZ1**, v10.11 + harness v25 | 3 per setting | 2,954 over 28 blocks as filed; its five printed blocks 78, 39, 104, 94, 156 | **same** as EY1 |
| **EZ2**, rn | 3 | 287; cell `free` 296; rn·𝒮 587 | **same** as EY2 |
| **EZ3**, rn2 | 3 | 300; `pair` 306; rn2·𝒮 607 | **longer:** +13 on EY2; +20 for the join (−2 on CCEY3's sketch of 302) |
| **EZ4**, PH | 3 | 457; PH-u 505 as filed | **same** as EY3 |
| EZ4, PH's shorter line (offered) | 3 | 370; 407 with its two functions written out | shorter, used only if its cell ties |
| **EZ4**, J-nf | 3 | 394 | **same** as EY4 |
| **EZ5**, rn·𝒮; nf·𝒮; ph·𝒮 | 3 each | 580; 670; 741 | **shorter:** −7; −24; −10. All of it is notation; the content grew by 12, 2 and 2 |
| **EZ6**, A; B; J-iv-a; J-ta″ | 3 each | 541 as filed (462 displayed); 749; 792; 723 | **same** as EY6 |

---

## 2. Strongest form of each design

- **EZ1.** One rule for births and drains: they happen only at the head of a chunk, so every family gets them without knowing about them. The three faults it found by itself are real: padding that ages the body, an encoder window that holds padding, and a warped clock whose pieces do not add up.
- **EZ2.** The shortest state. It says how strong the couplings must be, how even the rates must be, and prints which of the two failed.
- **EZ3.** Conditions of hers that stand whatever his row does, and an exact drain of his row, for 13 tokens.
- **EZ4.** The two states whose hold can be tested on the home card before any training, in minutes.
- **EZ5.** One text for the need's read, one sham, one hold test. Its new control asks the right hard question: is this a need or a clock?
- **EZ6.** The first file that says which command to type, what it writes, what counts as a pass, and how to stop and resume.

---

## 3. EZ1: code base v10.11

### 3.1 CCEY2's 17 rows

| Row | Verdict |
|---|---|
| 1 absences counted once | closed in text. `own_time.gap_once` fails correct nf code (Z1-6) |
| 2 events inside a chunk | closed **only if** the trainer goes through `family_loop` (Z1-1) |
| 3 planner signature; own plan types; 4B rows | half closed: `gaps` and `rows` have no stated type (Z1-8) |
| 4 snapshot after α is clipped | closed, if `after_step` runs (Z1-1) |
| 5 fp64 and complex leaves | closed |
| 6 one `GroupSpec` | closed; one comparison mixes tensors and scalars (Z1-7) |
| 7, 8 EY3's hook, counter and start; `is_fresh` | closed; EZ4's exemption list and 100-s cap to add |
| 9, 10 EY5's keys; its own rule kind | closed. EZ4 §3 needs a similar kind |
| 11 leaf scopes | closed |
| 12 `partner_drain` as an event | closed, if row 2 is |
| 13 scheduler | open against EZ6: two different `OneCard` restarts (§8) |
| 14 guard | closed in text; the third outcome and 642 to be confirmed with EZ6 |
| 15 routes | closed for EY's; EZ3's and EZ6's to add |
| 16 host seconds apart; synthetic hold | closed |
| 17 retired names | closed in EZ1 |

### 3.2 The chunk-head rule

**Right, and the simplest of the options filed.** I traced `cut()` for a birth at frame 300, an event on a chunk's boundary, one at a return, and one inside an absence. All four come out right. Real rows stay contiguous, because a row that carries only absence is always the last row before the padding.

**Cost.** By my sums, padding is 11.8 % of rows while lives are single interactions, 0.6 % once they are chained, and about 2.3 % over a run. EZ1's figures agree.

### 3.3 Objections

| # | Weight | Objection | Repair (0 tokens) |
|---|---|---|---|
| **Z1-1** | **serious** | **The rule holds only if `family_loop` is the caller.** EZ6's `train_to` calls `S.family.run_chunk(...)`, and EZ2's `train_step` calls `rn_loss` → `rn_chunk`. Both skip `apply_events`. Both also skip `after_step` (moving average, projection, snapshot) | One public entry point; the family's chunk function private. New control: a trainer that calls it directly must fail |
| **Z1-2** | medium | **A new fault.** A birth or full drain resets the act and the keep trackers, but not `act_draw`. `family_loop` reads it on the next line, so an act drawn in the last life crosses the birth | Clear it there; test with a marker value |
| Z1-3 | medium | **The dead-drain controls are not matched to tests.** If `on_event` changes nothing, `event.two_chunks` passes (both sides are equally dead) and `event.count` still counts. Only `drain.blind_after` catches it | A table: this control must fail this test. Add three controls: undrained waiting rows, `act_draw`, a direct caller |
| Z1-4 | medium | `drain.blind_after` demands bit equality after a full drain. In a body join the body drains by its own row, so correct code would fail | Copy the declared remainder in the full case too |
| Z1-5 | minor | `FORMS` has no "none", though a partner change may carry none | The scheduler emits no event then |
| Z1-6 | medium | `own_time.gap_once` expects the whole flow share. The field stops at its horizon (512 ticks), so nf fails. An absence cut in two also gives it that horizon twice | Expect min(D, horizon); carry the used horizon across the cut |
| Z1-7 | minor | The group builder compares a number of tensors with `n_params`, elsewhere a count of scalars | Name them apart |
| **Z1-8** | **serious** | **The planner fits neither owner.** EZ1 calls `slot.planner(gaps, L, snap=…, rows=…)`. EZ2 defines `rn_plan(gaps, events, real, L, r, floor_at)`. EZ4 reads `gaps.flow[m,g]`, `gaps.clock` and `rows.n_cap`, but EZ1's `gaps` is a list of dictionaries | Two small types, `Gaps` and `Rows`, printed in v10.12; each owner adapts |
| Z1-9 | minor | EZ1 §B names the loader's `Windows` as its input. `Windows` yields separate windows and drops the last partial one | EZ6 is right: a new iterator over `loader.interaction()` |
| Z1-10 | minor | The stated test case "an absence cut by a chunk's end" cannot come from `cut()` | Build that input by hand, or drop the case |

**Can it be coded directly?** Host rules, yes, after Z1-1 and Z1-8. The per-family code still has to come from the owners' files. EZ1's claim of at least 10 GiB headroom rests on shapes. I did not re-derive it, and `mem.reserved` must confirm it.

---

## 4. EZ2: the reaction network

### 4.1 The listing, line by line

**Correct:** the tridiagonal solve; the tick; all four gradients of the adjoint, the one to c̄₀ included; the order and shapes of the scan's arguments; the ordered couplings; the lookups in `rn_chunk`; `targets` (its indices stay inside the 300 frames of look-ahead); the decoder's shapes; the tick counts.

| # | Weight | Defect | Repair (0 tokens) |
|---|---|---|---|
| Z2-1 | **serious** | `RN.__init__` never calls `super().__init__()`. It then writes into parameters in place (`K2.bias.copy_`, `Pi.weight[:, :40] *= 10`), which PyTorch refuses on a leaf that takes gradients | Call it first; do the writes under `no_grad` |
| Z2-2 | **serious** | `s.body` exists only with a body, and `rn_chunk` asks `F.body is not None` in every case | Set it to None |
| Z2-3 | **serious** | In `E`, `zeros_like(seg[:, :7])` has only L columns when L < 7. A live chunk has L = 1 | `seg.new_zeros(B, 7)` |
| **Z2-4** | **serious** | **The plan is built in single precision and converted afterwards.** On a live frame the fade is then wrong by +8.1 % at a floor of 1/week and −2.2 % at 1/day (−0.006 % at 1/hour). φ and f no longer match, which the proof "on every grid" needs | Build with `dtype=float64`; the same for `tensor([f])` in `run` |
| Z2-5 | **serious** | The certificate starts from `eye(5)` in single precision and multiplies by double-precision A: it raises. This is the print that may withdraw the claim | Double precision throughout |
| Z2-6 | medium | `alone` is called even when there is one rest. By rounding it could then answer "alone". `end` is not checked for having settled | Call it only on `at least two`; test the last move |
| Z2-7 | medium | `E` hands on the last seven *rows* as the next window. After a cut those are padding | The last real rows, as EZ1 states |
| Z2-8 | medium | Beside v10.11, `ev` and `W.body_event` would apply an event twice. The body call lacks EZ1's `body_pair` and `since` | Remove the first two; use the last two |
| Z2-9 | minor | `MLP`, `other_params` and `F.readings` are not defined. L_pred adds the two seats while the bottleneck term averages them | Define them; state which of the two EB6 means |
| Z2-10 | minor | Its own `need_read` (587) and EZ5's (580) are now two texts | EZ5's is the one text |

After these it is close to typeable: they are all one-line changes.

### 4.2 Would training keep the rates balanced enough to hold anything?

**Holding needs two things: strong couplings (α above 2) and nearly equal up and down rates at the absent input.** EZ2's own table gives the tolerated tilt: 0.024 at α 2.5, 0.058 at 3, 0.128 at 4, 0.244 at 6. This condition is sufficient, not necessary.

**What pushes towards balance: nothing.** No loss term reads a tilt, and weight decay on that bias is negligible. Birth is exactly balanced, but the rates at the absent input share weights with every live frame, which pull them for their own reasons.

**How far might they wander?** A planning sum, not evidence: Adam-sized steps of random sign over 7,600 steps with cosine decay.

| Learning rate | Typical tilt of one link | Largest of 32 links | α then needed for the guaranteed window |
|---|---|---|---|
| 3·10⁻⁴ | 0.024 | ≈ 0.05 | ≈ 2.9 |
| 10⁻³ | 0.078 | ≈ 0.17 | ≈ 4.7 |

A steady pull would move a bias much further, up to 1.25 or 4.2.

**Does the forecast push α up?** Only part of the way. Near balance the slowest motion relaxes in proportion to 1 − α/2, so a larger α buys longer memory, up to about 2. Slow pools already give long memory more cheaply. Nothing of first order pushes past 2. **I expect N2 (no couplings) to tie.** That would be an honest result, and the withdrawal rule already covers it.

**Repairs, none of them an equation:**
- **A diagnostic cell with up and down rates tied at the absent input only** (one gate, 2.7 GPU-h, booked beside). Run it only if the print says "strength was reached; balance was not". It tells "cannot learn it" from "was knocked out of it".
- Print tilt and α per link at every gate stop.
- **No loss on tilt.** It would put the claim in by hand.

### 4.3 Across gaps, and cost

Absences in training are synthetic. What it learns is how to carry one pair's habits across them, not what a real month apart does. State loop 1.3 GPU-h per run, host time unknown, 13.5 booked.

---

## 5. EZ3: one row of pools per person

| # | Weight | Objection | Repair (0 tokens) |
|---|---|---|---|
| **Z3-1** | **serious** | **A silent layout error.** Rates and couplings are stacked as her up, her down, his up, his down (16 each). EZ2's kernel reads the first 32 as *up for all pools*. Shapes match. Her downward rates would drive his upward moves, and the order the proof needs is lost. Its private one-step check used its own layout, so it could not see this | One stated permutation, [0–15, 32–47, 16–31, 48–63], on both; `rn2.nest_ey2` run against the real kernel |
| Z3-2 | medium | `C[:, -1]` is carried to the next chunk without `detach` | Detach |
| Z3-3 | minor | `E.window` must mean the last real rows; with EZ1's rule `rs` is not needed | Drop `rs` |
| Z3-4 | medium | Its birth differs from EZ2's new one (one pool alone: × 8 against × 2.25). The two would then differ in start as well as in form | One birth for both, or a cell with EZ2's |
| Z3-5 | medium | §4.2's finding applies here too | The same tied-rate cell; the same prints |

**Trainability.** Same kernel, same price of state (1.3). Its real test is `pair`: does losing the joint rates cost forecast? Its block is booked at 32.4 GPU-h, or as one extra gate (2.7) beside EZ2's block.

---

## 6. EZ4: exchange state and neural field

| # | Weight | Objection | Repair (0 tokens) |
|---|---|---|---|
| Z4-1 | **serious** | In PH's step, `norm(x)/norm(y)` as written is one norm over the whole batch (`norm` is not defined there; this is PyTorch's meaning). If other streams are taking content in on that tick, a stream in an absence is shrunk by their growth | A norm per stream, with a test that changes one stream only |
| Z4-2 | medium | `st.x` is not detached between chunks | Detach |
| Z4-3 | medium | "The read is not told how long the absence was": κ_t tells it, on the frame that carries the gap (§7.1) | Correct the label |
| Z4-4 | medium | Its planner reads `Gaps` and `Rows` fields that EZ1 does not have | Z1-8 |

- **Correct:** PH's turn and contraction in complex form; the guard at zero flow; the exemption of λ and u from the gap weights.
- **`nf.synthetic_hold`:** no defect found by reading. The listing equals the private file. About 270,000 ticks in its longest part; 0.2 h is generous. **It is still the best cheap test in the record.**

**Did the stand-in run really take one tick per row? Yes.** `/tmp/claude-0/EZ4/onetick.py` calls part A/B with a horizon of 1 and part C with 1, and `settle` then advances each row exactly once. Two remarks:
- The safety wrapper `run`, which would cap the count, is defined but never installed. The limit came only from the arguments.
- `over` evaluates the map once more on the size of the one-tick output. No state was advanced twice, but "nothing was fed back" is not strictly true.

Part D and `main` were not called.

---

## 7. EZ5: the three body joins

### 7.1 κ_t carries duration

EB6 §2.3 lists its 14 numbers, and EJ6 §3.5 repeats them. The last two are the **gap flag** and **log δt, the time since the last processed frame**. So EZ5's assumption is wrong on the first frame after an absence. κ_t also holds "seconds since `floor_live` changed"; whether that number runs on through an absence is not stated.

**What it means.** The read learns the length of an absence for one frame. Later frames do not see it unless the state kept it. So the clock doubt is smaller on that first frame and unchanged afterwards. **V-T is still needed.**

*Repairs (0 tokens):* correct §4.2 and the "left out" item in EZ5, and the same sentence in EZ4; EZ1 prints κ_t's 14 entries and says what the since-change number does over a gap; one evaluation with the two time entries masked, for joins and controls alike.

### 7.2 V-T

**A good and necessary control.** One problem: V-T's body has little to learn from, so it could fire the ladder. Under J-7 that restarts the whole group, stage A included. *Repair:* V-T takes the group's outcome and never votes.

### 7.3 Stage A's price

**4 gates × 2.83 = 11.32 GPU-h is summed correctly** (0.61 / 0.75 / 0.94 home days). But it is not the time to a first answer.

| From an empty card | GPU-h | κ 1.3 | κ 1.6 | κ 2.0 |
|---|---|---|---|---|
| Stage A alone | 11.32 | 0.61 | 0.75 | 0.94 |
| with EZ6's preparation steps (≈ 7.0) | ≈ 18.3 | 0.99 | 1.22 | 1.53 |
| and one ladder restart (≈ 2.26) | ≈ 20.6 | 1.12 | 1.37 | 1.72 |
| Stages A to D | 36.40 | 1.97 | 2.43 | 3.03 |

### 7.4 The listing

`NeedRead`'s shapes and `join_hold` are correct. Defects:

| # | Weight | Defect | Repair (0 tokens) |
|---|---|---|---|
| Z5-1 | medium | The sham takes the same row of another stream. After a cut that row may be padding with a stale lack (≈ 2.3 % of rows, ≈ 12 % early), so the sham is weaker than it looks | The donor's last real row |
| Z5-2 | medium | `derange` stops the run if one person's group fills more than half the batch | Fall back, and print the share |
| Z5-3 | medium | The body goes through `composed`, not `W.body_pair` | Use it |
| Z5-4 | minor | rn's output is double precision; `join_hold` can divide by zero for equal pairs | `.float()`; a clamp |
| Z5-5 | minor | Two paths for one text: `engine/joins/need_read.py` here, `engine/body/need_read.py` in EZ1 | One path |

---

## 8. EZ6: the first wave

### 8.1 The map against EZ1

| # | Weight | Finding | Repair (0 tokens) |
|---|---|---|---|
| **Z6-1** | **serious** | F5, F6 and F13 name EY1 §3.1, §5, §6 and §10 as sources. EZ1 replaces them. **Followed to the letter, the map builds the old loop, whose drains are dead** | Re-point to EZ1's sections |
| **Z6-2** | **serious** | `harness/events.py` is EZ1's file for births and drains, and F24's event head | Rename one, e.g. `event_head.py` |
| Z6-3 | medium | Missing rows: EZ1's event module, `harness/rules.py`, `engine/hosted/`, the need-read module. The iterator has two paths | Add them; one path |
| **Z6-4** | **serious** | `OneCard`: EZ6 passes `dict(rung=…)`, calls `finish(outcome)`, and restarts the **whole** group. EZ1's reads `out.group`, takes no argument, and restarts only members that hold the group | One text. EZ1's is cheaper and just as fair: a member without the ladder's group would only repeat itself, provided runs are reproducible (`resume.equal` tests that) |
| Z6-5 | **serious** | `train_to` shows no `zero_grad`, no clipping (its recipe asks for 1.0) and no `after_step`, and calls the family directly | Z1-1's single entry point |
| Z6-6 | minor | Steps per pass: 3,765 here, 3,640 or 7,280 in EZ1, 7,600 elsewhere | One figure, from the finished cache |

`unit_rows` and `agree_p` read as correct.

### 8.2 Is about 14,600 lines plausible?

**Yes for code, too low for tests.** The rows add to 14,630.
- The repository's own tests are about 30 % of its engine, evaluation and tool code. EZ6 allows 1,500 lines. By the same share it would be nearer 4,000, so **the total is nearer 17,000**.
- The map family is guessed at 4,400 lines. The eleven round files behind it hold only about 800 non-blank lines of listing. **Most of it has to be written from prose.** This is the largest unknown in the build.

### 8.3 Do the smallest module sets suffice?

**Not as listed.** The guard sits only in T4 (A with acts), but the walk's first checks call it for every set. T0 also lacks EZ1's event module. *Repair:* split F17 into guard (T0) and acts (T4), and add the event module to T0. T3 and T5 also need the need-read module once EZ5's text is the text of record.

### 8.4 Can a person now follow the walk?

**Nearly.** Commands, output files, pass values, both orders, and stop and resume are there. Not yet, because of:
1. the re-pointing above;
2. `map_step`, which still has to be flattened from eleven files into one (EZ6 says so itself);
3. three open rulings that belong to the design files, not to the operator: whether B's stage really needs the base, which admission rule holds (ET5's or EV5's), and whose seed spread is used.

A shorter start exists and is not a preference: any stage that needs no map family (EZ6 §5's "blocks first") avoids item 2.

---

## 9. One list for v10.12 (0 display tokens)

| # | Change | From |
|---|---|---|
| 1 | **One entry point:** `family_loop` alone calls a family; `after_step` alone ends a step; clipping and `zero_grad` in it | Z1-1; EZ2 §6.5; EZ6 §8 |
| 2 | Events only at a chunk's head. Owners drop `ev`, `rs`, `since` and `body_event`, or leave them at 0 | EZ2 2; EZ3 2; EZ4 2; EZ5 J-2; EZ6 2 |
| 3 | Clear `act_draw`; no event for "none"; remainder copied in full drains; a control-to-test table | Z1-2 to Z1-5 |
| 4 | Types `Gaps` and `Rows` printed, with floor, `floor_at` (no default; raises if missing), pull bit, `n_cap`; plans built in fp64 | EZ2 1, 3; EZ3 1, 6; EZ4 1, 9; EZ5 J-3 |
| 5 | `E.window` and the sham's donor row: last **real** rows; per-seat cuts | EZ1 §3; EZ2; EZ3 3; EZ5 |
| 6 | `W.body_pair` with `since` in every chunk-wise body call | EZ1 §3; EZ2; EZ5 J-4 |
| 7 | `gap_once` expects min(D, horizon); the used horizon crosses a cut | Z1-6 |
| 8 | **κ_t's 14 entries printed. It carries the gap flag and log δt.** The since-change number over a gap defined; an evaluation with time masked | §7.1; EB6 §2.3 |
| 9 | `F.state.scan(s, xi, plan, rows)` as one interface for rn, rn2, PH, nf and the GRU | EZ5 J-1 |
| 10 | One need read, EZ5's, at one path | EZ2 6; EZ5 J-5 |
| 11 | One reaction-network kernel with a stated layout; EZ3 uses its permutation; one birth | EZ3 7; Z3-1, Z3-4 |
| 12 | fp64 state leaves; one-step tolerances only | EZ2 4; EZ3 8; EZ4 3; EZ5 J-12 |
| 13 | `GroupSpec` entries for ã; {ã, ã′, s}; g, {λ̃, u}, {α, κ̃}; w₀ | EZ2 5; EZ3 9; EZ4 4; EZ5 J-12 |
| 14 | Gap-gradient hook with an exemption list and the 100-s cap; an 8-real-frame counter | EZ4 5, 7; EZ3 4 |
| 15 | `is_fresh` after the start's calibration; snapshot after α is clipped | EZ4 6, 8; EZ5 J-10 |
| 16 | `OneCard`: one signature; the outcome is the group's, and members without the ladder's group keep their checkpoint; stops at 20 / 50 / 100 %; later members take the outcome; V-T never votes | EZ5 J-7; EZ6 4; §7.2 |
| 17 | The curriculum's 15 % counted on the gate's steps, as an option per group | EZ5 J-8 |
| 18 | `need.derange` with `person_unit`; a fallback for large groups | EZ5 J-6 |
| 19 | Life ids, all people per life, a plan readable 100 steps ahead; `W.body.unit_grads` | EZ6 5, 6 |
| 20 | Guard: callable stage counts, `cancels` printing names only, third outcome, `max_delay` 642; the guard part in T0 | EZ6 7; §8.3 |
| 21 | `run.state_dict()` per family; `resume.equal` in phase 0b | EZ6 8 |
| 22 | Leaf scopes: rn, nf state bits on any copy; PH and **rn2** untrained copies only | EZ2 9; EZ3 11; EZ4 14; EZ5 J-10 |
| 23 | Routes: O15 to O18 as filed; a new prefix for rn2; `rn2.reach_in_hers` for her row only | EZ3 12, 13; EZ4 15; EZ5 J-14 |
| 24 | EZ4 §3's rule reads a loss: its own kind, touching no operator row | EZ4 17 |
| 25 | `nf.synthetic_hold` and `rn.hold_synthetic` as phase 0a stages; host seconds apart from the state loop | EZ2; EZ4 10, 11; EZ6 9 |
| 26 | Map: package root, renamed identifiers, event-file names, `engine/body/law.py`'s path; one figure for steps per pass | EZ6 10; §8.1 |
| 27 | One flattened `map_step`; which admission rule is in force | EZ6 11, 12 |

**Real conflicts among the requests, only three:** per-chunk events against events inside the plan (item 2: the chunk head wins, and all four owners say either works); whether members without the ladder's group restart too (item 16); EZ5's κ_t (item 8). `leaf_scope` differs between rn and rn2 on purpose.

---

## 10. Most promising, boldest, joins and special cases

**Most promising: EZ2.** The cheapest state loop, shared with rn2 (1.3 GPU-h a run, against 1.5 for nf and 3.7 for PH), the shortest text, one-line repairs, and prints that say *why* it failed if it does. I expect its strong claim to be hard to earn. It is still the best use of a first gate among the new fields, because a tie is readable.

**Boldest: EZ3.** It bets that two separate rows, joined only through couplings, forecast as well as a joint state. If so, she can have conditions of her own and his part can be cleared exactly.

**Joins, each three equations**

| Join | Tokens | Verdict |
|---|---|---|
| rn·𝒮 | 580 (EZ5's text) | the first to code; it needs §4.1's repairs |
| nf·𝒮 | 670 | sound; do the synthetic hold first |
| ph·𝒮 | 741 | sound; the heaviest loop (3.7) |
| rn2·𝒮 | 607 | sound; put it on EZ5's read and its `state.scan`, so that one sham and one hold test serve it as well |

Not proposed: two of these states together, or a body on `free`.

**Special cases:** rn2 is rn with a mask on the inputs of its rates and tied weights; `pair` undoes the mask. rn with A = 0 is a selective linear model with positive state. PH-u at λ = 0 is PH. Every join with W_d = 0 is its plain state. nf below α = 0.577 has one rest.

---

## 11. For the home desktop

Three designs from all rounds since EA. **They are listed, not ranked. The final training set is the operator's.** Home days = GPU-h × κ / 24. The base is 184.10.

| Design | Adds | With the base | κ 1.3 | κ 1.6 | κ 2.0 |
|---|---|---|---|---|---|
| **EW5's A** with A-N: a body with satiable needs, and its control | 15.00 | 199.10 | 10.78 | 13.27 | 16.59 |
| **EW5's B** with V-N: a need-keyed read of what followed what, and its sham | 11.53 | 195.63 | 10.60 | 13.04 | 16.30 |
| **EZ2's rn** with its cells: held conditions, unnamed | 27.00 | 211.10 | 11.43 | 14.07 | 17.59 |
| All three | 53.53 | 237.63 | 12.87 | 15.84 | 19.80 |
| *beside:* EZ5's stage A, the three joins and a GRU at gate scale | 11.32 | 195.42 | 10.59 | 13.03 | 16.29 |

**The sets, summed again.** All match the files.

| Set | GPU-h | κ 1.3 / 1.6 / 2.0 |
|---|---|---|
| Z4 | 193.77 | 10.50 / 12.92 / 16.15 |
| Z5 | 208.77 | 11.31 / 13.92 / 17.40 |
| Z1 | 210.63 | 11.41 / 14.04 / 17.55 |
| Z6 | 213.37 | 11.56 / 14.22 / 17.78 |
| Z8 | 203.00 | 11.00 / 13.53 / 16.92 |
| Z9 | 207.60 | 11.24 / 13.84 / 17.30 |
| Z10 | 219.13 | 11.87 / 14.61 / 18.26 |
| Z11 | 222.24 | 12.04 / 14.82 / 18.52 |
| base + EZ4's PH | 224.60 | 12.17 / 14.97 / 18.72 |
| base + J-nf, or + rn2 (32.4 each) | 216.50 | 11.73 / 14.43 / 18.04 |
| base + rn + rn·𝒮 (20.8, without V-T) | 231.90 | 12.56 / 15.46 / 19.32 |
| base + EZ5's stages A to D | 220.50 | 11.94 / 14.70 / 18.38 |
| Z4 + rn | 220.77 | 11.96 / 14.72 / 18.40 |
| Z5 + rn | 235.77 | 12.77 / 15.72 / 19.65 |

**State loop and host time apart.** Every new block above is booked at 13.5 GPU-h per run, a borrowed figure.

| Per full run | rn | rn2 | nf | PH | Host (encoder, read, decoder, loader) |
|---|---|---|---|---|---|
| GPU-h | 1.3 | 1.3 | 1.5 | 3.7 | **unknown:** 0.53 to 6.75 across the files |

So the booking may be several times too high. Differences of a few GPU-h between rows mean nothing until `perf.block_profile` has run on the home card.

---

## 12. Slots for round FA (widening)

"New" means that a word search over the files of rounds EA to EZ found the field only as an unused proposal.

**Six designers, three critics (before 2026-12-23 03:00 KST)**

| Slot | Kind | Task |
|---|---|---|
| FA1 | **new: motor synergies** | The state is which few learned movement patterns are under way in both people and how far along each is; learned and unnamed. It must differ from EI3's coupling state and ER2's turn-taking read |
| FA2 | **new: multiresolution analysis** | The state is the detail at each time scale of a learned filter bank, from 100 ms to days, with an exact carry over an absence. It must differ from EI6 and from a diagonal state-space model |
| FA3 | **new: music cognition** (metre, expectancy, entrainment) | A learned state of when something is due between two people, with a moment that passes. `omission.stings` stays a row without a level |
| FA4 | deepen EZ1 | v10.12: §9's list, starting with the single entry point, the two types and the control-to-test table |
| FA5 | deepen EZ2, EZ3 | One kernel, one layout and one birth for rn and rn2, with §4.1's repairs; what a trained balance would take, with the tied-rate cell |
| FA6 | deepen EZ6, EZ5 | The map re-pointed to EZ1; `map_step` flattened or its absence priced; stage A written as steps of the walk |

**Two designers, one critic (after 2026-12-23 03:00 KST)**

| Slot | Kind | Task |
|---|---|---|
| FA1 | **new: motor synergies** | as above. It is the closest to what she shows, because the data are faces, heads and voices |
| FA2 | deepen EZ1 with EZ6 and EZ2 | v10.12 for the first wave and rn only: §9 items 1 to 8, 11, 16, 20 and 26 |

The critic checks the entry point and the listings first, then the new field's step, then the standing checklist. EZ4 needs no slot: its synthetic hold waits for the card, not for paper.

---

## 13. The designers' private scripts

**I found no run of any operation over more than one step.** I read them; I ran none, except the token counter.

| Folder | Files | Found |
|---|---|---|
| EZ1 | build, sums, parentsets, rows; events.py_, groups.py_, loop.py_, time.py_ | assembly, sums of prices, listings as text. None |
| EZ2 | check | one tick and its gradients on 60 sets of independent draws; nothing fed back |
| | thr, thr2 | closed formulas on a grid of ratios, and a bisection on a threshold. No state is advanced |
| | art, build, fix, fix2, len; seven listings | tokens and text. The listings of the tick, scan, plan, chunk and certificate are the file's own text. `cert_listing` holds a 200-tick loop; I found no script that calls it |
| EZ3 | build, displays, onestep, thr | one tick on independent draws; closed formulas. None |
| EZ4 | onetick, shim | one tick per row (§6, with two remarks) |
| | checks, grid, build, len, listing | single evaluations; text. None |
| EZ5 | build, count, der, eqs, sums | text, sums, arithmetic on permutations. None |
| EZ6 | displays, fix, names, sums, units | text, sums, grouping of names. None |

Long lines were cut in my reading of these scripts. A script deleted before I looked would not show.

---

## 14. What I read and did not read

**In full:** the round's brief; all six EZ files; the three EY critiques; brief.md; problem-core-operation.md; Report 150; EB6 §2.3; EJ6 §3.5; everything in /tmp/claude-0/EZ4/; training/data/loader.py from its `interaction` function on.

**In part:** report.md (summary and the start of the open list, long lines cut; **the context notes of older rounds were not read whole**); EW5 (its module, its chunk listing, its tables; not its other sections); EX2 (its `rest` section only, so EX2's shape contract for `composed` is known through EZ1 and EZ5); training/data/README.md (its first 80 lines); the other designers' scripts, with long lines cut.

**Not read:** EY1 to EY6 as files (known through the EZ files, the three EY critiques and quotations); research/data-prep; the X-files; the map family's eleven source files (I only counted their listing lines); my fellow critics' files of this round. No data was opened. No web search was made.

**Not checked:** the proofs of EZ2 and EZ3 beyond what §4.2 uses (CCEZ1's angle); any price from first principles; memory claims; EZ1's 28-block total, PH-u's 505, and the 541 convention of setting A.

**My own checks:** sums of prices, padding and lines; rounding of a few constants in single precision; the planning sum of §4.2; token counts. No design's operation was evaluated, not even for one step.

---

No experiments, training or simulations were run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
