# CCEY1: mathematics and depth, round EY

**Verdict in short.** No design is out. Most promising: **EY2**. Boldest: **EY4**. All displays recount as filed. The proofs of EY2 and EY3 hold; EY4's symmetry proof has one gap with a short repair. Three things must be fixed before code is written:

1. **EY1:** `takes_row_time = True` for EW3 main counts every absence twice.
2. **EY6:** two rows of J-iv-a's path list disagree with its displays and would fail correct code; its test window is declared too short; one row of J-ta″'s list needs renaming.
3. **EY4:** the rule that makes 24 "the smallest grid" compares two different units.

"Right" below means re-derived by me by hand. Nothing here is evidence that any of these operations trains.

---

## 1. Counts

Convention: CCEH1's script, labels included. Weak / R as a symbol / R written out (+20, then +83). De-glued figures are given where they differ (a LaTeX spacing command fused with the next letter).

| Design | Equations | My recount | As filed? | Against its parent |
|---|---|---|---|---|
| EY1, code base v10.10 | 3 per setting | 2,954; de-glued 2,966 (EO1's 28 blocks). Its 5 printed blocks: 78, 39, 104, 94, 156 (last one 158 de-glued) | yes | EX1: **same (0)**, all 5 blocks string-equal |
| EY2, reaction network | 3 (56 + 71 + 57) | 184 / 204 / 287 | yes | EX4 (188): **shorter by 4** |
| EY2 with a body, rn·𝒮 | 3 (276 + 71 + 137) | 457 / 504 / 587 | yes | new join |
| EY3, exchange state | 3 (180 + 117 + 57) | 354 / 374 / 457 | yes | EX3 (267): **longer by 87** |
| EY3, own source | 3 (180 + 165 + 57) | 402 / 422 / 505 | yes | longer by 48 than EY3's main |
| EY3 with a body, ph·𝒮 | 3 (394 + 117 + 137) | 621 / 668 / 751 | yes | new join |
| EY4, neural field | 3 (117 + 117 + 57) | 291 / 311 / 394 | yes | EX6: **same (0)**, 3 of 3 blocks string-equal |
| EY4 with a body, nf·𝒮 | 3 (337 + 117 + 137) | 564 / 611 / 694 | yes | new join |
| EY5, bound code | 3 (92 + 76 + 72) | 240 / 260 / 343; de-glued 241 | yes | EX5 (317): **shorter by 77** |
| EY5's rival V-SSM | 3 (91 + 53 + 58) | 202 weak, 305 written out | yes | new display |
| EY5's rival V-split | 3 (101 + 82 + 73) | 256 weak, 359 written out; de-glued 257 / 360 | yes | new display |
| EY6, A (J-allo-a) | 3 (219 + 123 + 120) | 462 displayed; **541 by EW5's convention**, which I did not re-derive | displayed: yes | EW5: **same** |
| EY6, B (J-vp-n) | 3 (365 + 167 + 114) | 646 displayed; 749 | yes | EW5: **same** |
| EY6, J-iv-a | 3 (266 + 91 + 435) | 792; de-glued 793 | yes | EQ5: **same** |
| EY6, J-ta″ | 3 (161 + 163 + 399) | 723; de-glued 725 | yes | EQ2: **same** |

- All twelve of EY6's displays are string-equal to a block in EW5, EQ5 or EQ2.
- The body half of the three new joins' first lines is string-equal to EW2's J-sm·𝒮. Their third lines are EW2's with the state's letter changed (none changed in EY4).
- For the joins, "weak" is the displayed count less 27.

---

## 2. EY1: code base v10.10

**Strongest form.** One place where time enters, one window ring, one loop and one tolerance form, with every family's call written against it. The ring's index, the members' lags, the tick counts and the end checks in `gated_bound` are right by hand. This is what lets the other five be compared at all.

| # | Weight | Objection | Repair (0 tokens each) |
|---|---|---|---|
| EY1-1 | **serious** | **EW3 main is declared `takes_row_time = True`.** `family_loop` builds `dur` once, applies `row_time` once, and hands the same object to the absence row and to the real frame after it. EW3 main has its own absence row, so both rows get D + 0.1 s. Its weights fade over the gap twice, and its flow column reads the gap twice | `False`, with EY6's test `own_time.gap_once` (clock seconds over both rows sum to κ_u(D) + 0.1). Rule: only a family that folds the absence into its first real frame may take `row_time`; in this round's files that is EX5/EY5. EY6 §2.1 is right |
| EY1-2 | minor | Y-6 gives EY2 an own-source term; the own source is EY3's | rename |
| EY1-3 | minor | It was written beside the EY fields, so its columns, planner and prices are the EX ones | v10.11, list below |

**What v10.11 must take in**

| From | Item |
|---|---|
| EY6 | stage counts that can be functions; `close_frame`; the group kind `cancels`; `per_stream_grad`; J-iv-a's corrected list and window (§7) |
| EY4 | rows with M = 4B; a snapshot of four floats; `after_step_project`; floor rates handed to the planner; its own optimiser and clip group for {α, κ̃}; the synthetic-hold stage; the new switch rows |
| EY3 | the hook on the gap's gradient; a window drain and frame counter per seat; the start scaled from data |
| EY2 | both floor placements in the planner; an optimiser group for ã |
| EY5 | one name for the time call (`W.step_time` in EY5 is `W.row_time(W.own_time(...))`); the re-key event |
| all | columns for EY2 to EY6, with EY's prices in place of EX's |

---

## 3. EY2: the reaction network

**Strongest form.** In every pool, content moves only between neighbours of a fixed order, at rates that rise with content already near the ends of the other pools. The implicit step is one tridiagonal solve. That gives, for **every tick length, any number of quantities and all pools at once**, a map that keeps order: more on the upper side now means more later. From this and one more argument, the designer proves how many conditions it can hold without mentioning the tick. No other field in the record has a proof that is free of the grid.

**What I re-derived**

| Claim | Ruling |
|---|---|
| Totals and positivity kept; the rest equation is exact | right |
| The lagged step never runs ahead of the flow | right. A mode's factor e^{−x}/(1 + φλ) is at least e^{−x−λd}, because φ ≤ d. It corrects CCEX1's note on cost |
| **The ordered form holds on every grid** | **right**, for any number of quantities and all pools together. In tail sums the matrix has diagonal 1 + φ(up + down) and non-positive off-diagonals, so its inverse is non-negative; the rates' contribution is non-negative too. It needs equal input and equal rest target in the two runs compared |
| **EX4's free form can cycle** | **right.** At the symmetric rest the relevant real part is 1.5(α − β), positive exactly when a > 9h; the discrete factor 0.955 at the filed point is right; that this is the only rest is right |
| How long a floor lets a condition live | both identities right; the test contains no tick length. Scope: constant input and a floor of 0 or inside the solve. It does not cover the last fade when the floor is applied at the end of the row |
| Worked three-quantity pool: rests 0.0955, 0.25, 0.6545 at a = 4; held iff r_min < k(a/3 − 1) | right. The text omits that c₁c₃ > 0; it holds, since c₂ > 1/(a + 3) |
| Thresholds 0.25 at 8 pools of 5; birth value 0.125 | right: a > 6/(G(S − 2)); 0.031 × 4 = 0.125 |
| The adjoint, for differences of the output | right |

| # | Weight | Objection | Repair |
|---|---|---|---|
| EY2-1 | **main** | **"Within a factor of 2 of a switch" is about one collective bit.** The threshold 0.25 is for all eight pools tipping together. A condition held inside one pool, independent of the rest, still needs 2: a factor of 16 from birth. So nearness at birth says nothing about holding several separate conditions | Say so. Print the per-pool threshold beside `rn.n_rests`, and report how many pools hold a condition alone. 0 tokens |
| EY2-2 | **main** | **Order buys the proof and costs a kind of memory (new; two lines).** Take any two rests. Their pool-wise upper envelope is a state the map can only raise, and their lower envelope one it can only lower. So there is always a rest above both and one below both. Conditions come as a lattice. Two opposites are possible, by relabelling a pool. **Three or more mutually exclusive conditions, with nothing above or below them, are not** | State it as the form's limit. The `free` cell prices it: if `free` wins, this is the first explanation to test. 0 tokens |
| EY2-3 | minor | Two thresholds for three quantities appear, 3 and 6. Both are right, but for different couplings (only the end quantity acts, against an even ramp) | Name the coupling beside each |
| EY2-4 | minor | "The cycle survives small rates elsewhere" is argued in the plane, but a five-quantity pool has four dimensions | Claim it on the attracting two-dimensional surface, or label it unproved |
| EY2-5 | minor | `rn.n_rests` counts "not settled" as one rest: safe in direction, invisible in print | Print a third outcome |
| EY2-6 | minor | Two price footings are printed: its own derived one and the borrowed 27.0 | Use 27.0 in any set until phase 0a, as its designer says |

---

## 4. EY3: the exchange state with an open port

**Strongest form.** Two seats, his and hers. Content inside a seat turns without loss, content between seats passes through a port, and every loss is written down. The new step (a Cayley turn, then a contracting step) keeps the state in the unit ball at any tick length, and he can be cleared from his own seat exactly.

- **Unit-ball proof: right.** The Cayley factor of a skew matrix keeps length. What follows is a convex mix of that and an input of length at most one.
- **Unitary form, the 9/θ bound, and the own-source variant's ball: right.** The adjoint for the turn is consistent.
- **The port's straight-through gradient: right only as worded in one sense.** The derivative used is that of the unthresholded value. The file's "at ω = 0" needs that wording.

| # | Weight | Objection | Repair |
|---|---|---|---|
| EY3-1 | **main** | **What it keeps over an absence depends on the grid.** When rate × tick is much larger than 1, the Cayley turn tends to half a turn whatever the rate, so its angle no longer follows the flow; and content the true flow would lose is kept. The file says this (§2.5), but the 5 % reading on held content could pass for that reason alone | The claim "it holds" stands only if it passes at tick growth 2 **and** at 1.25. 0 tokens |
| EY3-2 | **main** | **Are 87 more tokens earned?** About 37 define things EX3 left out of its display, so on equal terms the growth is about 50. They buy an exact account of loss and a turn that keeps its size. But over a long absence the angle runs on by up to half a turn per doubling, and the read is not told the duration, so mostly the **size** of a turning pair is usable | **Earned in form, not yet in use.** Its own cell (g) decides; on a tie, go back to the shorter line |
| EY3-3 | minor | The straight-through gradient also moves values deep in the closed zone, so `open_share` can be met by chatter at the edge | Make `port_moves` the bar; keep `open_share` as a print |
| EY3-4 | minor | When the turn depends on the state, only total size is conserved, not each pair's | One label |

---

## 5. EY4: the neural field

**Strongest form.** Four rings of units, each coupled by one learned cosine profile. A peak can stand anywhere on a ring, so a graded value is held by symmetry, not by one attractor per value. It is the shortest of the three new fields to state (one profile weight κ̃, one gain α), its three lines did not grow, and its own correction of EX6's floor claim is right.

- **Comparison map and Proposition D: right, with one gap (EY4-1).** The even cover, the monotonicity in α, and items 2 to 4 are right.
- **Aliasing at 24, 20 and 16 units: 4.0·10⁻⁵, 0.021, 4.9.** Right.
- **The 0.577 threshold, the 3α² gain bound and the 2.2 / 2.7 pair: right.**
- **The `each` floor: right.** 0.0895 × 1,000 s × 512 ≈ 12.7 h. Proposition L′, h̃ ≤ 0.809 and 0.028 are right.

| # | Weight | Objection | Repair |
|---|---|---|---|
| EY4-1 | medium | Item 1 of Proposition D is proved for the map's own phase, but the bound on the mode's **size** needs any phase | Put a free phase χ in the observable. The sums-of-squares argument does not use the special phase, so it goes through unchanged. 0 tokens |
| EY4-2 | **main** | **The grid rule.** It passes by 3,277 × 7·10⁻⁶ ≈ 0.023 (file: 0.024) against 0.026. The left side is an error in state units, the right side an angle in radians. An angle error is the state error **divided by the mode's amplitude**; dividing can break so narrow a pass. The worst case also borrows a denominator that belongs to states near "nothing". Near a peak, 24 passes by three orders of magnitude and 20 passes as well. "24 is the smallest grid" is therefore a result of the rule its designer chose | Print both rules (worst case; near a peak), divide by amplitude in each, and add n = 20 to part B of `nf.synthetic_hold`. Keep 24 meanwhile. 0 tokens |
| EY4-3 | medium | Beyond the horizon neither the flow nor the fade advances, so under `each` the floor stops acting after about 410 time constants | One label beside the permanence floor's row |
| EY4-4 | minor | Position drifts: along the ring nothing restores it. The synthetic hold measures this but no bound is claimed | Keep it as an open item; never write "holds a position" without a duration |

---

## 6. EY5: the bound code, judged

**Strongest form.** The file argues against its own line, prints the two rivals that could replace it, and fixes beforehand the rule that would end it. The displayed form is a quarter shorter than EX5's. Load figures (0.174 at 33, 0.301 at 11; 1,215 against 3.3) are right.

**The two arguments for ending the line**

| Argument | Ruling |
|---|---|
| **The two-factor read never gets going.** At birth the signal is 4.0·s against a threshold of 2.9, so the similarity s must already exceed 0.72 | **Right at birth values.** I add that the sweep's own gain is about 0.5·s, below 1, so more sweeps do not rescue it. It ends the two-factor form only; the single-codebook form is untouched |
| **The learned write weights only even out noise, so they buy nothing** | **The identity is right; the conclusion does not follow.** It is about mean noise **variance**. Where error is convex in noise, evening it out lowers mean error (Jensen). This alone does not end the line |

| # | Weight | Objection | Repair |
|---|---|---|---|
| EY5-1 | medium | The verdict rests partly on the second argument | Rest it on two facts that hold: the state is a diagonal linear state-space model with a free read, and V-split drains his part exactly while the bound code cannot. The rule table stands. 0 tokens |
| EY5-2 | medium | The certificate that the read carries no key has a gap: m₀ is learned and not multiplied by a key, so his and the crossed read contain ū ⊙ m₀, which does depend on the key | Assign m₀ to her class (factor 1), and count it as crosstalk elsewhere. The rest (chain rule, half a nat, 1.4·10⁻⁵, 0.014) is right. 0 tokens |

**Ruling: not out.** The test at 17.5 GPU-h is a fair last question. It needs no slot in EZ.

---

## 7. EY6: the first wave made ready

**Strongest form.** For every quantity in two act lines, the file says by which route her draw reaches it and at which first frame. A guard can then fail wrong code and, just as important, not fail right code. It also finds two errors in the code base.

I checked both lists against the displays and against `iv_step` (EQ5 §12). J-ta″'s I checked against its display and EQ2's class only; `map_step`, which hosts it, was not opened.

**Agree:** ε, u∘, k, the forecast, β, r̂, his key entries, ν∘, his lags, S's rows for her keys and her outcomes, his rows on his keys, the slot mass, and the `cancels` row. In J-ta″ all rows but one.

| # | Weight | Objection | Repair (0 tokens each) |
|---|---|---|---|
| EY6-1 | **serious** | **J-iv-a, row "Γ♭, Q♭, ι∘, his block": floor s + 1 + n_b is too late for Γ♭ and ι∘.** Γ♭ maps his keys to **both** people's outcomes. Her outcome rows of S move at s + 1 by the file's own row, and nothing cancels them: the certificate covers only shifts that her past keys explain, and her outcome at s is not one. So the columns of his keys, in her outcome rows, move at s + 1 on every bin. The guard would fail correct code | Split the row. **Her outcome rows of Γ♭ and ι∘'s blocks for her as target: s + 1**, gates (–, 1), `ω_any`, `tick`. His outcome rows, Q♭ and ν∘'s matrix: s + 1 + n_b as filed. The row for r̂ keeps s + 2 |
| EY6-2 | **serious** | **J-iv-a, row "act head, a_t": s + 1.** The display has a_t = Σ q̂ G(ẑ + e^{ŝ/2} ⊙ ε_t), so a_s moves at s | The row is for (q̂, ẑ, ŝ), formed from t − 1. Put a_s with ε_s. Rename J-ta″'s row the same way; its a_s is already listed at s |
| EY6-3 | medium | **`max_delay` 640 follows her key rows only.** If sparsemax first opens a second slot at s + 32 (lag 31), β's route is written 600 frames later and solved up to 9 after that: s + 641. His key entries follow at about s + 642. β also reads the context, which may carry the draw longer than 31 frames; then the schedule gives no bound | Declare at least 642 (the 660-frame test window already covers it), and add a third outcome, "gate did not open inside the window", which is neither pass nor fail |
| EY6-4 | minor | In the p-value ladder, p > 0.01 fires whenever agreement is not shown, so a weakly driven body fires by default | State it beside the ladder. Mainly CCEY2's matter |

**Two rulings for EY6 against EY1:** `takes_row_time = False` is right (§2). Its sentence about her draw reaching his key entries through β is right as mathematics.

---

## 8. What each new field holds that the others cannot, at equal state (32 free numbers)

| | Holds, and the others cannot | Does not hold |
|---|---|---|
| **EY2** | one of several separate conditions, **proved on every tick grid**; a small push is undone; totals fixed | graded values in general; three or more mutually exclusive conditions; draining only his part |
| **EY3** | graded content along learned directions, in two seats; **exact draining of his seat**; exchange with every loss accounted | anything after a push, since nothing pulls it back; a duration-free angle; growth during absence |
| **EY4** | **a graded value held by symmetry** on each of four rings, each with an on/off fact; the shape of a peak is restored | the position itself, which drifts; anything past its horizon without a label; draining only his part |

They answer different questions: *which condition*, *how much and whose*, and *where on a scale*. A comparison by one loss alone would hide this. Each one's own hold test should be printed for all three.

---

## 9. Expressivity and originality

| Against | What the new fields add | What they give up |
|---|---|---|
| **Attention** | constant state over a life; a condition that lasts with no token kept | recall of a particular moment by similarity. Attention wins wherever the answer is "what happened then" |
| **Diagonal and selective SSMs** | EY2 and EY4 have several rests under one input; an SSM that is linear in its state has one. EY3's turn is a unitary SSM once its port and gates are constant | parallel scans; long linear memories at low cost |
| **Linear attention, fast weights** | a bounded, restored state rather than a sum that fills up | capacity: 32 numbers against a matrix. EY5 is the round's member of this class and shows its crosstalk |
| **Gated cells (GRU, LSTM)** | a GRU can also have several rests, but with no proof that holds on every tick, and no meaning for an absence's length | freedom: a gated cell can move any content anywhere. It is the fairest rival and must stay in every gate |
| **Memory networks** | no slots, no addressing, nothing to name | separate items |
| **Kalman fast weights** | several conditions; a linear-Gaussian filter has one mode | calibrated uncertainty: none of the three has any |

**Special cases**
- EY2 with coupling 0 is a hidden Markov predictor without evidence reweighting; with two quantities per pool and coupling 0 it contains EW5's body law.
- EY3 with no turn and no conductance is two gated cells joined through one scalar. Its cell (c) is linear only on ticks without input.
- EY4 with α < 0.577 is a contracting cell with one rest.
- EY5 lies inside a diagonal SSM with a free read.
- EY2, EY3 and EY4 are not special cases of one another. EY2 is not a case of EW2: its rates are bilinear and its totals are fixed.

**Originality (from memory; I made no web search).** The parts are known: ordered chains and monotone systems (Hirsch, Smith), stable elimination on Markov chains (Grassmann, Taksar and Heyman), Cayley steps in unitary recurrent networks, port-Hamiltonian networks, and ring attractors (Amari; Ben-Yishai and colleagues). New to my knowledge:
- **EY2:** a learned recurrent cell whose count of conditions is proved on every tick grid. The most distinct of the three.
- **EY4:** a comparison bound for a ring on a finite grid, used to size a learned layer.
- **EY3:** an exactly accounted port between two **people's** seats, though not a new integrator.

---

## 10. Most promising, boldest, joins

**Most promising: EY2.** It is the only new field that got shorter while its proofs got stronger. Its claims do not depend on the grid, its limits can be stated exactly (EY2-1, EY2-2), and its rival `free` tests the one that matters.

**Boldest: EY4.** It bets that part of how she is lies on a graded scale kept by symmetry. If that is wrong, nothing in the form rescues it.

**Joins, each at three equations**

| Join | Written out | Ruling |
|---|---|---|
| rn·𝒮 (EY2 with the body) | 587 | first to try: the shortest of the three, and the body is EW2's text unchanged |
| nf·𝒮 (EY4 with the body) | 694 | sound; the body's level enters as input, so it can start or stop a peak but not place it by itself |
| ph·𝒮 (EY3 with the body) | 751 | sound; the only one where the body can be tied to her seat alone. Try only after cell (g) |

- **Not proposed:** any two of EY2, EY3 and EY4 together. Two update laws do not fit in line (2) without a longer display, and no result says both are needed.
- Every join needs a cell without the body and one with a sham body.

---

## 11. For the home desktop

**Prices only, not ranked. The final training set is the operator's.** Base: 184.10 GPU-h. Home days = GPU-h × κ / 24.

| Proposal | What it tests | Data-centre GPU-h | κ 1.3 | κ 1.6 | κ 2.0 |
|---|---|---|---|---|---|
| **EW2** with its body join, on the first-wave base (Z22) | does a slow learned state use an absence, and does a need change it | 244.30 | 13.23 | 16.29 | 20.36 |
| **EY2** beside EW2's block | does a proved set of conditions beat a slow state | 234.05 | 12.68 | 15.60 | 19.50 |
| EY2 as above, plus rn·𝒮 | the same, with a need | 254.85 | 13.80 | 16.99 | 21.24 |
| **EY4** beside EW2's block | does a graded value held by symmetry beat a slow state | 236.75 | 12.82 | 15.78 | 19.73 |

- EY2's and EY4's blocks each share one J-sm cell with EW2's (2.7 GPU-h saved). Their sums: 209.75 + 24.3; + 20.8 for the join; 209.75 + 27.0.
- **The footings differ.** Most blocks are booked at a borrowed 13.5 GPU-h per full run; EY3 uses its own derived high figure. Differences of a few GPU-h between rows mean nothing until phase 0a has timed them.
- Alone on the base:

| | GPU-h | κ 1.3 | κ 1.6 | κ 2.0 |
|---|---|---|---|---|
| EY2 | 211.10 | 11.43 | 14.07 | 17.59 |
| EY3 | 216.6 | 11.7 | 14.4 | 18.1 |
| EY4 | 216.50 | 11.73 | 14.43 | 18.04 |
| EY5's test | 201.60 | 10.92 | 13.44 | 16.80 |

- **Before any first gate:** EY1-1 for whichever set holds EW3; EY2-1's print for EY2; EY4-2's amplitude for EY4; EY6-1 to EY6-3 for any set with J-iv-a.

---

## 12. Slots for round EZ (deepening)

**Six designers (if EZ starts before 2026-12-23 03:00 KST)**

| Slot | Deepens | Task |
|---|---|---|
| EZ1 | EY1, EY6 | v10.11: §2's list; `takes_row_time` corrected; one time call; columns and prices of EY2 to EY5 |
| EZ2 | EY2 | the lattice limit stated and weighed against `free`; the threshold for one pool alone, and a birth value nearer to it; what lies between the lower and upper marks |
| EZ3 | EY3 | holding that does not depend on the grid, or a stated horizon; whether the read should be told the duration; the shorter line if (g) ties |
| EZ4 | EY4 | both grid rules divided by amplitude; a drift bound; the free-phase proof; rings of unequal strength |
| EZ5 | EY2, EY3, EY4 with EW5 | rn·𝒮, nf·𝒮 and ph·𝒮 on one interface, one sham and one hold test for all three |
| EZ6 | EY6 | both corrected lists checked line by line against the owners' and the host's code; the first wave's run order and stopping rules |

EY5's line gets no slot: its test is written, and its rule decides.

**Two designers and one critic (if EZ starts after 2026-12-23 03:00 KST)**

| Slot | Deepens | Task |
|---|---|---|
| EZ1 | EY1, EY6 | v10.11 for the first wave: EW3's duration, J-iv-a's list and window, then EY2's column; the other columns if there is room |
| EZ2 | EY2 | EZ2 above, with rn·𝒮; EY4's hold test used as the comparison |

The critic takes, in order: the recount; the corrected path lists; the per-pool threshold; the standing checklist.

---

## 13. Private scripts of the designers

**I found no run of any operation over more than one step.** I executed none of them. The `len.py` in the folders of EY1, EY2, EY3, EY5 and EY6 is byte-identical to CCEH1's; EY4's folder has none.

| Folder | Files | Found |
|---|---|---|
| EY1 | asm, build | assembly of the document |
| | guard, host, ring, run, step, tol, loop | listings for the file, none of them a run (`run.py` is the guard's text) |
| | sched | sums over a schedule |
| EY2 | onestep | one solve, one adjoint and one-step order checks on 20,000 independent draws; the Jacobian of one tick at four lengths |
| | build; write | assembly; `write` was only searched, not read through |
| EY3 | one | one step on 400 independent draws, never fed back |
| | sums; eqs, build | sums over a schedule; text |
| EY4 | one, thr, two, grad | single evaluations per point or draw |
| | ticks | the schedule's law only |
| EY5 | c | a listing, parsed and not run |
| | art; build | token count; `build` was only searched |
| EY6 | agree | its agreement function called four times on random draws |
| | displays, build | text |

`sched.py` and `sums.py` loop over a **schedule**, not over a state. That is within the rule.

---

## 14. What I read and did not read

**Read in full:** the round's brief; EY1 to EY6; the three EX critiques (CCEX3 in two cuts; a few bytes near its §13 may be missing); problem-core-operation.md from the 2026-12-13 decision to its end.

**Read in part:**
- brief.md: about the first 29 KB.
- report.md: the summary with long lines cut, Report 149 to its §5, and the open list from its start to round CI and from round EU to EX, with long lines cut. **The context notes of rounds CI to ET were not read.**
- EQ5: its three displays, the certificate, and `iv_step`. EQ2: its class and selected lines. EW3 and EX1: the lines on time.

**Not read:** the EX designs and the EW parents in full (known through their critics, the EY files, their displays and counts); `map_step`; training/data/README.md, loader.py and research/data-prep. No data was opened. No web search was made.

**Not checked:**
- the 69,024 total, EY6's run-order totals and its floating-point cost;
- EY1's coverage figures and its host's memory claims;
- J-ta″ against its host's code;
- the 541 convention of setting A;
- any price from first principles.

**Seen of my fellow critics:** a search of the round's folder returned some lines of CCEY2 and CCEY3, including CCEY2's ruling on EW3's duration. My ruling had been reached before that. Their files were not otherwise read.

**My own scripts:** one token count and string comparison in /tmp/claude-0/CCEY1/. No operation was evaluated, not even for one step.

---

No experiments, training or simulations were run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
