# Critic CCEZ1, round EZ: mathematics and depth

Everything numerical here is token counts, one-step algebra, scalar roots or price sums. None of it is evidence about behaviour.

## 1. Equation counts

I recounted every display in EZ2–EZ6 and EZ1's five changed blocks with CCEH1's script, unchanged. R is counted either as a symbol (+20) or written out (+103); "weak" leaves R out. All designs keep at most three equations.

| Design | Equations | Weak / R symbol / R written | Against its parent | Did content or notation change? |
|---|---|---|---|---|
| EZ1, code base v10.11 | as each family, ≤ 3 | five blocks 78, 39, 104, 94, 156; base total **2,954**, de-glued **2,966** | **same** as EY1 | neither: all five blocks string-identical to EY1. The other 23 blocks are not reprinted; I counted them in EO1 and got 2,954 / 2,966 |
| EZ2, reaction network (rn) | 3 | 184 / 204 / **287** | **same** as EY2 | neither: all six blocks string-identical |
| EZ2, rn with body (as printed) | 3 | 457 / 504 / 587 | same | neither |
| EZ2, `free` | 3 | 193 / 213 / 296 | same | neither |
| EZ3, one row per person (rn2) | 3 | 197 / 217 / **300** | **longer** than EY2 by 13 | content grew: a second coupling and the row index. It is 2 below CCEY3's sketch |
| EZ3, rn2 with body | 3 | 477 / 524 / 607 | longer by 20 | content grew |
| EZ3, `pair` | 3 | 203 / 223 / 306 | longer by 19 | content grew |
| EZ4, exchange state (PH) | 3 | 354 / 374 / 457 | **same** as EY3 | neither. PH-u 402 / 422 / 505, also as filed |
| EZ4, neural field (nf) | 3 | 291 / 311 / 394 | **same** as EY4 | neither |
| EZ4, PH-short | 3 | 267 / 287 / 370 | shorter than PH by 87 | content shrank; its two changed lines are string-identical to EX3's |
| EZ5, rn·𝒮 | 3 | 450 / 497 / **580** | **shorter** by 7 | notation −19, **content +12** |
| EZ5, nf·𝒮 | 3 | 540 / 587 / **670** | **shorter** by 24 | notation −26, **content +2** |
| EZ5, ph·𝒮 | 3 | 611 / 658 / **741** | **shorter** by 10 | notation −12, **content +2** |
| EZ6, J-iv-a / J-ta″ / Z10 / J-iv-a⁺ | 3 each | R as displayed: 462 / 646 / 792 / 723 | **same** as EY6 | neither: all twelve blocks string-identical |

**Two readings.** No join became simpler this round: EZ5's three texts are shorter only because a shared name replaced repeated symbols. EZ3 is the only design whose operation grew.

**EZ5's shared parts hold as claimed.** The need-read line (129 tokens) is one string in all three joins. The body half of line (1) is one string in EZ5's three joins, EZ2's and EZ3's.

## 2. Rulings

| Design | Ruling | One line |
|---|---|---|
| EZ1 | keep, with interface repairs | the cut and the clock are right; four other files call it differently from how it is defined |
| EZ2 | keep; **most promising** | every threshold checks by hand; one label overstates; one floor bound can be widened |
| EZ3 | keep as a required cell beside rn | correct; `pair` loses less than the file says and is a serious rival |
| EZ4 PH | keep; repair PH-u's birth before any run | as born, PH-u cannot test its own question |
| EZ4 nf | keep; **boldest** | the grid rule is right; "peak" must be split into peak and stripe |
| EZ5 | keep; its need read becomes the text of record | the four faults are real; one of its rules would fail a working switch |
| EZ6 | keep | the path lists agree with the displays and with EQ5's listing |

**Nothing is out.** Every objection below has a repair at 0 tokens.

**Most promising: EZ2.** It has a proved threshold, a proved single rest below it, an exact adjoint and 287 tokens. **Boldest: EZ4's neural field.** It is the only state here that would hold a graded value by symmetry of its form, not by a tuned parameter.

**Text of record for rn·𝒮: EZ5's (580).**
- Its constant key entry, centred reading and scaling repair faults that EZ2's printed join (587) still has.
- Plain rn's third line stays EZ2's.
- EZ2 owns the step, plan, adjoint and birth of rn. EZ5 owns the need read of all joins.
- One consequence to print: at rn's birth its centred reading is near zero, so the need's path starts almost silent. Log its size (`port.y_rms`).

## 3. Design by design

### EZ1, code base

**Strongest form.** Any absence is cut at every event inside it, and the per-day clock is charged piece by piece. By hand trace, `cut` is right for an event at a chunk's head, on a boundary, at a return, inside an absence, and for two events in one absence. The clock's pieces telescope exactly, so no second is counted twice.

| # | Objection | Weight | Repair |
|---|---|---|---|
| 1 | Cutting preserves the **seconds**, not the **state**. The second piece restarts its tick grid at 0.1 s. PH's result depends on the grid, and nf's `each` horizon is capped per piece. An event inside an absence can change where they end | medium | State it. Add a test: the same absence with and without an event that writes nothing. rn's sides beyond a mark must agree; for PH and nf print the difference |
| 2 | Four files disagree on interfaces: (a) the need-read module path (`engine/body` in EZ1, `engine/joins` in EZ5, a local function in EZ2); (b) EZ2 and EZ5 call `F.body.composed` where EZ1 requires `W.body_pair`, without which padding ages the body; (c) EZ2's `rn_plan` signature needs a wrapper for `slot.planner`; (d) the window reads "last rows" in EZ2 and EZ3 but "last real rows" in EZ1 | medium | One adapter table in the code base, with a test per row |
| 3 | Item 2(d) matters for EZ3: after a his-only drain, padding rows could replace her held row | medium | EZ1's rule everywhere, tested on a chunk ending in pads |
| 4 | EZ1 resets only the group's holders at a restart; EZ6 restarts the whole group. `restart` reads `out.group`, while EZ6 passes a dictionary | small | One sentence and one type |

### EZ2, reaction network ready to code

**Strongest form.** At floor 0 the forward rates cancel out of the resting condition, so where the state rests depends on the rate ratios alone. In balance, a second pair of rests exists only when a pool's summed coupling α exceeds 2. Below that, every history ends at the even split. This is a clean, falsifiable statement of when the state can hold anything.

**Checked by hand and right:** the threshold 2; the common-imbalance window; the lattice proof; the one-pool thresholds; `chain_solve`; the adjoint with its source term.

| Point I was asked to check | Finding |
|---|---|
| Threshold in balance | Right. At α = 2 the quadratic from the even split has its root exactly at the centre |
| 14 % common imbalance at α = 4 | Right: e^0.128 = 1.14. That is the up/down **ratio**, so about ±7 % each way. It is 2 % at α = 2.5, 28 % at 6 and 39 % at 8. It is exact only for a tilt common to all links with one α |
| Outward tilts | Right: thresholds 1.27, 0.77 and 2.86 re-derived; the ⅔ floor holds for even ramps with equal coupling up and down |
| Lattice proof | Right |
| New birth values | Right: own 1, others summing to 0.25, so every history ends at the middle in balance |
| CCEY1's ×16 at the old birth | Wrong. EZ2's ×23 is right |

| # | Objection | Weight | Repair |
|---|---|---|---|
| 1 | The summary label says three or more conditions that exclude one another **"cannot be held in this form"**. The lattice proof does not give that. They can be held; what cannot be avoided is one rest above them all and one below them all | medium | Say: "three or more exclusive conditions always come with an all-up and an all-down condition" |
| 2 | "×2.25" is the point where a lone pool leaves the middle with the others at **their** middle. For one pool to stand up while seven stand down, own coupling must reach about **2.33** (four up, four down: 2.32). At the old birth it is 3.13–3.14, not 2.875 | small | Print both numbers |
| 3 | Raising own couplings alone, the **collective** threshold comes first, at own 1.75. The first certified switch is therefore likely to be one shared either/or, even at the new birth | medium | Report collective and per-pool switches in separate columns. Claim several independent conditions only from the second |
| 4 | The safe floor is ½ for arbitrary ramps. A wider one holds | improvement | Section 4 |
| 5 | The joined text keeps EZ5's faults 1–3 | medium | Use EZ5's text |

**The main scientific doubt** is the imbalance window. Trained rates will not stay within ±7 % unless holding pays. EZ2 measures this and does not assume it, which is the right treatment.

### EZ3, one row per person

**Strongest form.** Each person has their own row, tied by one learned, signed coupling. During his absence her row runs on an unchanged clock and his drains, which one shared row cannot do.

| Point | Finding |
|---|---|
| "Tied, masked EY2" | Right as a form. Its hidden layer is two blocks of 128 = 256, wider than EY2's 128, so it is **not** nested in EY2 at filed sizes |
| Learned sign | Right. For a negative sign, renumbering his line restores the order, and ⌊±s⌋₊ keeps the order at every value |
| His-only drain | Exact. Her row's guarantee is right in the main form |
| Complete refill | Right: the drained state is squeezed onto one rest. That must be a rest of the **absent** input, and it holds only where the state "moves". The convergence is asymptotic, not finite |

| # | Objection | Weight | Repair |
|---|---|---|---|
| 1 | "One pool alone, α > 2, ×8" repeats the error EZ2 corrects. With the three other own-row pools at their middle, own must exceed 2 + 0.75 + 4\|s\| = **2.75 (×11)** at s = 0 | small | Correct the table |
| 2 | "\|s\| below 0.05: coupling not used" reads the sign variable alone. Its size trades off with the learned ramp | medium | Read \|s\| times the ramp's maximum, the largest entry of A′ |
| 3 | `pair` is said to lose "every input of his". While both inputs are constant, as in an absence, its rates are fixed, and the per-row statement and the refill guarantee still hold. Only the guarantee against his varying input **while present** is lost | medium | Make `pair` a required cell. It costs 6 tokens and removes the restriction that a person's rates cannot see the other |

**Expressive power:** none is added. What is bought is the separate drain, exchange symmetry and 9,267 fewer parameters.

### EZ4, exchange state

**Strongest form.** A step that never creates stored energy, with a proof that what it keeps is what a fixed set of directions keeps. The proof locates the old fault: it comes from **growing ticks** over an absence. That is right.

| # | Objection | Weight | Repair |
|---|---|---|---|
| 1 | **PH-u is born unable to hold.** Its birth leak is 0.01 s⁻¹ with zero source. After 60 s 55 % remains, after ten minutes 0.25 %. Training will first push the leak to zero, and the source's gradient is proportional to the leak, so it dies with it. The table would then print "shut by training: not needed" about a source that was never tried | **serious for this cell** | Birth leak about 1/86,400 s⁻¹ with its own clip; hold the leak's gradient until the source reaches a norm of 0.05; print "shut by training" only if it did, otherwise "closed before the source was tried" |
| 2 | PH-u against PH changes leak **and** source together | medium | Add a leak-only reading at the same birth, on the same checkpoint schedule |

### EZ4, neural field

**Strongest form.** Three wave modes on a torus, with a peak whose position is free by symmetry. The free-phase bound now holds on the grid itself. The onset is bracketed: none at width gain α ≤ 1.35, standing at α ≥ 1.39 (ρ = 1).

**Checked.**
- The grid rule in radians is right. It should be read as "24 is the smallest grid tried for which the **proved** bound passes": 22 was not tried, and 20 passes near the peak.
- Proposition D's repair is right.
- Proposition E is right **if** the peak's energy lies below that of the empty state, −log(1 + ρ). `grid.py` checks this, but the text does not state it as a condition.

| # | Objection | Weight | Repair |
|---|---|---|---|
| 1 | Every non-zero limit is called a peak. With unequal gains a **stripe** can stand: one mode alive, one position held, no place. Stripes first appear at α ≈ 1.58 (ρ = 0.25) and 1.73 (ρ = 0.5), inside the cap of 1.8 | medium | Add a third class, "stripe", when the smaller shift eigenvalue vanishes (`nf.shift_min`); count one held number for it, not two |
| 2 | Proposition E's condition is unstated | small | State it. A peak that stands but is not the lowest state gets no bound |

### EZ5, three body joins

**Strongest form.** The need sentence "a lack changes what the same state means" becomes true at all three joins through one repaired line. **All four faults are real:**
1. Without a constant key entry, the normalised need key has full length however small the lack.
2. An uncentred state let the need act when nothing was held.
3. The three states entered at different sizes: 0.40, 1.06 and 0.18.
4. The old sham could pair a body with itself.

| # | Objection | Weight | Repair |
|---|---|---|---|
| 1 | **`join.hold` fails a perfect switch.** It asks that a stream end nearer its own condition than another's in at least 90 % of comparisons. Streams settled in the **same** condition are coin flips. With K equally used conditions the ceiling is 1 − 1/(2K): 0.75 for two, 0.90 only from five. rn holding one either/or would be printed as grid-dependent, the opposite of its proof. The synthetic test checks a different reading and would not catch it | **serious** | Count only pairs whose filed ends differ, or count ties as own. Add a two-condition rn case that must pass |
| 2 | "After a long absence the lack no longer knows this life" is conditional. It holds only where the body "moves" and the same inputs follow, and at the slowest rate 37 % can remain after a day, the longest gap in training. Under "only fades" the lack keeps everything | medium | Put the three conditions in the headline |
| 3 | The step is called "shorter" | small | Print "notation −, content +" as in section 1 |

The blind-body control and the stage order are good and should stay.

### EZ6, first wave

**Strongest form.** Each design carries the list of what may touch each output, checked mechanically before any run.

I followed J-iv-a's list through the displays and EQ5's listing. **It is right.** The draw acts at s, the act head and her-target rows at s + 1, his targets later by the bin's width. The forecast that forms the key reads bin 1 only (the listing indexes bin 0 of the array), so s + 641 suffices and 642 is safe.

| # | Objection | Weight | Repair |
|---|---|---|---|
| 1 | J-ta″'s list and rename are still unchecked against host code by anyone, including me | medium | One named reader before that rung is built |
| 2 | The admission rule exists in two forms, and neither states a seed spread | medium | One rule, with the spread printed beside every margin |

## 4. One new result: a wider safe floor for rn

**Claim.** Take any ordered ramps, any number of pools and different up and down couplings. With five quantities per pool, there is one rest and every history reaches it if

α_up/√(1 + α_up) + α_dn/√(1 + α_dn) ≤ 1.

For equal couplings that is α ≤ (1 + √17)/8 ≈ **0.640**, in place of EZ2's 0.5.

**Why.**
1. The slope of log(1 + αu) in the state is bounded by α·√(θ(1−θ))/(1 + αθ), by Cauchy–Schwarz over the ramp's differences.
2. That is largest at θ = 1/(2 + α), where it equals α/(2√(1 + α)).
3. The largest change over four links gives the stated sum. For S quantities the condition for equal couplings is (S − 1)α/(2√(1 + α)) ≤ 1.

It needs a second reader before use. EZ2's ⅔ bound for **even** ramps stays the better one there.

## 5. Against what exists

| Design | Nearest known form | What is really different |
|---|---|---|
| rn, rn2 | gated cells hold through a gate near 1, so their holding fades at any finite gate; Schlögl-type bistable chemistry; attractor networks | holding by catalysis with saturation, at any clock, with a proved threshold and an implicit step stable at any gap. With the coupling at 0 it is a linear selective state-space model |
| PH | unitary and antisymmetric recurrent cells; port-Hamiltonian networks | the input-chosen loss beside a conserving exchange. With gates blind to the state it is a selective linear model |
| nf | continuous attractor networks and neural fields (Amari 1977) | training through the field on three modes with a grid rule. Below α = 0.577 it is a leaky cell |
| need read | keyed read of a small map; fast weights with a decaying key | the key comes from a bodily lack, and there is a derangement sham |
| EZ6's maps | online ridge regression, Kalman fast weights, linear attention | the partialled-out solve that keeps her influence out of her own code |

**Against attention and memory networks.** All five recurrent states hold a few numbers, not a retrievable record. On recall tasks they should lose. Their claim is only the condition that persists across absences, so the comparison cell must be a gated cell at equal state **over gaps**, not on average forecast loss.

**Special cases of our own line.** rn2 is EY2's form with a mask; PH-u with zero leak is PH; an EZ5 join with a zero need map is the plain state. No form that I can recognise under another name fails the originality test, but I checked no primary source this round.

## 6. Joins

| Join | R written | Status |
|---|---|---|
| rn·𝒮 (EZ5) | 580 | text of record |
| nf·𝒮 / ph·𝒮 (EZ5) | 670 / 741 | ready, after the `join.hold` repair |
| rn2·𝒮 on EZ5's need read (new) | **602** (607 as filed) | counted by me: 278 + 92 + 129 |
| `pair`·𝒮 on EZ5's need read (new) | **608** | counted by me |
| EZ1's event rule + EZ2's plan | 0 tokens | one adapter; rn's ends beyond a mark are safe under the cut |
| EZ5's holding test + EZ4's peak/stripe classes | 0 tokens | one report of "how many numbers survive the gap" for all three states |

**Do not join two self-sustaining states** in one model. Each would mask whether the other holds.

## 7. For the home desktop (proposed, not decided, not ranked)

Planning arithmetic over the record's base of 184.10 GPU-h. The 13.5 GPU-h per run is a booking, not a measurement.

| Option | Data-centre GPU-h | Home days at κ 1.3 / 1.6 / 2.0 | What it answers |
|---|---|---|---|
| EW2's slow manifold with its body join | 244.30 | 13.23 / 16.29 / 20.36 | can a slow, unforced state carry a condition, and does the body matter to it? |
| rn + rn·𝒮 (EZ2 with EZ5's need read) | 231.90 | 12.56 / 15.46 / 19.32 | does a state with a proved threshold cross it in training, and does a lack change its meaning? |
| rn + one row per person at gate scale | 213.80 | 11.58 / 14.25 / 17.82 | does a separate row per person earn its place? `pair` as a further gate cell adds about 2.7 GPU-h by analogy, not derived |

For comparison: base + rn alone is 211.10 (11.43 / 14.07 / 17.59), and base + nf is 216.50 (11.73 / 14.43 / 18.04).

## 8. Round FA (widening)

From a text search over designers' files from EA to EZ, I found **no** use of Potts models, belief propagation, tensor networks, heteroclinic (winnerless) dynamics or game theory. Path signatures (EL5), point processes (EO3) and error-correcting codes were already used. A search for words can miss a field under another name.

**Six designers**

| Slot | Field | What it should bring that the record lacks |
|---|---|---|
| 1 (new) | Potts-type or clustered constraint models | several exclusive conditions **without** the forced all-up and all-down pair that rn's lattice proof implies |
| 2 (new) | tensor networks, or products of non-commuting rotations | a bounded state in which the **order** of two events is kept across a gap |
| 3 (new) | heteroclinic dynamics | conditions that follow one another by themselves, with stay times that depend on input. Must state how it differs from EW2 |
| 4 | EZ2 + EZ5 + `pair` | one rn package: 580-token text, the corrected label, two-column switch report, `join.hold` repair, the 0.640 bound checked |
| 5 | EZ4 repaired | PH-u's birth, stripe class, Proposition E's condition, nf·𝒮's holding test |
| 6 | EZ1 + EZ6 | one flattened code base with the adapter table and the event-inside-an-absence test, first wave ready to run |

**Two designers and one critic** (if FA starts after 2026-12-23 03:00 KST; rounds then run once a day at 14:00 KST)

| Slot | Content |
|---|---|
| 1 (new field) | exclusive conditions without an all-up/all-down pair (Potts-type), in at most three equations |
| 2 | the rn package of slot 4, plus the adapter table |
| Critic | checks both, and the 0.640 bound; carries EZ4's repairs as a list |

## 9. The designers' private scripts

The rule is: no design's operation over more than one step. I read the script texts and ran none of them except the counting script.

| Folder | Finding |
|---|---|
| EZ1 | listings, sums, assembly. Nothing evaluates an operation |
| EZ2 | one tick and its adjoint on 60 independent draws; scalar threshold functions. Within the rule |
| EZ3 | single ticks on independent draws; scalar thresholds. Within the rule |
| EZ4 | single evaluations, energies and means, **with one borderline case.** `onetick.py` caps each loop at one tick, but the `over` line in `part_AB` then evaluates the map again on that tick's output. That is a second evaluation on a fed-back state. It is printed and no claim rests on it, but "Nothing was fed back" is not literally true. Repair: say so, or drop the line |
| EZ5 | index permutations, sums, token counts. Within the rule |
| EZ6 | sums, text checks, grouping lists. Within the rule |

I found no other run over more than one step.

**My own script** (`/tmp/claude-0/CCEZ1/c.py`): token counts, string comparisons, scalar roots, single-mode energies and price sums. **One line crossed the same kind of border.** For PH-u's birth leak it multiplied the per-tick loss factors over the tick lists of a one-hour and a one-day absence. That is a pure decay product, but it is still a quantity over many ticks. I do not use its output: section 3 cites only the closed form e^(−0.01·t) at 60 s and 600 s.

## 10. What I read and did not read

**Read in full:** the instruction file, round EZ's brief, EZ1–EZ6, critics CCEY1–CCEY3, and the core problem statement.

**Read in part:** `brief.md` (about the first 28,000 bytes); `report.md` (the summary and the notes on rounds EX's end and EY); EQ5 (its displays, path notes and `iv_step`); the training-data README (its opening, for shapes).

**Not read:**
- `report.md` between rounds CF and EX.
- EY1–EY6, except their display blocks by string comparison and a few lines.
- EW5 beyond single lines; EQ2's host code; `loader.py`; `research/data-prep/`.
- The X-files and every cited paper. No web search was made.
- A few private files: EZ1's `p1`–`p3` and `eq`, EZ2's separate listings, EZ5's `eqs.json` and `tmpl.md`, EZ6's `tpl.md`. Of EZ3's `displays.py` I read the first 30 lines. Long lines in the scripts I read were cut at about 250 characters.

**Not checked:** J-ta″ against host code; EZ1's 23 blocks against v10.11's code; any price's 13.5 GPU-h booking. No data were opened.

No experiments, training or simulations were run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
