# Critic CCEX1, round EX: mathematics and depth

**Read in full:** the round's brief; the operator decision (last section of problem-core-operation.md); `brief.md` (at the repository root); the three EW critiques; all six EX files; EW2.
**Read in part:** report.md (summary, Report 148 and its EX plan in full; the open-questions list only by the first line of each entry, in truncated form); EW3 §9.1–9.2; EW4's `cat_step`; EW5's `coef` / `composed` / `rest`; EW6's displays, where-list, §5; EV6's masks; EO1's and EQ3's display blocks.
**Not read:** the rest of those files; EW1 beyond its displays; the X-files; training/data/README.md, the loader and research/data-prep. Of the other two EX critiques I saw only the opening lines of CCEX3's, and used nothing from either. No web search was made: remarks on literature are from memory or from the designers' source lists.
**Checked by hand** unless marked "script". Scripts did four things: token counts, string comparison of displays, set prices, and single closed-form evaluations. No design's dynamics were iterated. No listing in any EX file was executed, by its designer or by me, except EX2's guard and lemma checks on synthetic Boolean schedules.

---

## 0. Counts first

Every display was recounted with CCEH1's script, labels included. Footings: weak / R sym. / R wr.

| Design | Eqs | Lines | Tokens | Against its parent or nearest earlier line | Serious | Out |
|---|---|---|---|---|---|---|
| **EX1** v10.9 + harness v23 | 3 per setting | 78, 39, 104, 94, 156 reprinted; 28 blocks | **2,954**; de-glued **2,966, not 2,956** (below) | EW1: **same (0)**; the five reprinted blocks are string-equal | 0 | no |
| **EX2** rules and guards | 3 per setting | acts 180/254/483; J-cat-b·n 357/165/192; J-sm·cat 247/267/108; A 219/123/120 | 1,020; 793; 701; 541 | EW6, EW4, EW5: **same (0)**, string-equal | 0 | no |
| — J-cat-b·n `sg` | 3 | 376/172/192 | — / 740 / **819** | EW4 gave it as arithmetic: **same**; now displayed | | |
| — J-sm·cat `sg` | 3 | 266/274/108 | — / 648 / **727** | **same**; now displayed | | |
| — J-cat-b `sg` | 3 | 376/172/103 | — / 651 / **730** | first count | | |
| **EX3** port state | 3 | 130/80/57 | 267 / 287 / **370** | EW2 J-sm (312): **longer, +58** | 1 | no |
| **EX4** reaction network | 3 | 65/66/57 | 188 / 208 / **291** | EW2 J-sm: **shorter, −21** | 0 | no |
| **EX5** bound code | 3 | 92/129/96 | 317 / 337 / **420** | EQ3 (364): **longer, +56** (+52 on R sym.); J-sm +108; EW3 −75 | 0 | no |
| **EX6** neural field | 3 | 117/117/57 | 291 / 311 / **394** | EW2 J-sm: **longer, +82** | 0 | no |

- **All 28 of EO1's blocks recounted (script): 2,954.** The record's de-glued figure, 2,956, corrects line (3) only. The same thin-space artefact sits in (3·v) +2, (3·t) +1, (3·tC) +1, (3·tA) +1, (3·k) +2 and (3·i) +3. Over 28 blocks the de-glued sum is **2,966**. This error is older than EX1 and was passed by earlier critics, my predecessor included. *Repair:* print 2,966, or say "2,956 with line (3) alone corrected". The binding figure does not move.
- EX2's three `sg` lines carry exactly EV4's substitutions and no other change (script).
- No glue in EX3–EX6. **None is out.** Every design keeps three assignments, learned and unnamed.

---

## 1. The checks asked for

| Question | Finding |
|---|---|
| **S-1: one step, one planner, one lint?** | **Closed on paper.** EX1's two restated chunks bind to EW2's filed `forward`, `scan`, `norm`, `Plan.rows` and constructor; one planner wrapper; one lint. **Two leftovers**, both loud (§2): the retired duration form survives in EW3 §9.1 and EW4's `cat_step`; the step's text of record is now a file plus amendments elsewhere |
| **EX2's lemma against CCEW1's counterexample** | **Holds.** (1) floor 34, and both 36 and ∞ exceed it. (2) makes no claim, since a waiting gate precedes an exact stage. On the real-frame clock the case cannot be written |
| **EX2's three new defects in EW6** | **All three confirmed from EW6's own displays** (§3) |
| **`rest()` = ι/(ι+ℓ)** | **Right.** Same value, since exp(−∞) = 0. Gradients ℓ/(ι+ℓ)² and −ι/(ι+ℓ)² are finite, because both rates are at least r_lo > 0. The old form gives 0·∞ in the backward pass even at zero cotangent. This unblocks J-sm-b |
| **EX3's identity, ball, held states** | All exact. The ball bound is tight at h = 0.1 s and s = 1 |
| **EX3's gap grid** | 14 / 20 / 27 steps and 0.41 against 0.37 are right. The tail at λD = 10 depends on where the last step is cut, so 5·10⁻³ is one duration's value |
| **EX3 against EW2** | **Neither contains the other** (§4) |
| **EX4's positivity, totals, saturation** | All hold at any step size |
| **EX5 inside a diagonal state-space model** | **True**, also with the keys as an extra input. So V-SSM is the judge |
| **EX5's crosstalk and drain** | Both right. The drain proof needs one more condition (§6) |
| **EX6's hand proofs** | Bistability, floor survival, aliasing: all hold and none rests on an iteration |
| **Claims resting on withdrawn iterations** | **None found.** EX3, EX4 and EX6 say they ran such iterations and removed the numbers. What remains is derived by hand, or is a single-step or schedule check. EX2's 20,000 random schedules test gates and indices, not a state |

---

## 2. EX1: code base v10.9 and harness v23

**Strongest form.** The host no longer writes any signature that an owner also writes. The lint reads the owner's module and binds every call against it, so a wrong call fails before a run. J-ps·sm is looped tick by tick, with segments cut only after a weight update and draws keyed by real frame, so recomputation repeats the same draws. The leaf check cannot run on a trained particle state, because freshness is a hash and not a flag.

**Serious objections: none.**

| # | Objection | Repair (0 tokens each) |
|---|---|---|
| EX1-m1 | **The retired duration form is still in owners' code that EX1 calls "unchanged".** Item 2 makes `W.own_time.flow(inp, part=)` and `.clock(inp)` raise. EW4's `cat_step` calls the first in its body branch, so J-cat-b and J-cat-b·n raise on the first row. EW3 §9.1 calls both. I found no restated text of either | one line each: `d = W.own_time(Delta, cfg, part='body')`, then `d.flow`; for EW3 `d = W.own_time(Delta, cfg)`, then `d.clock` and `d.flow`. Run `owner_call_sites` on `own_time` too |
| EX1-m2 | The step is EW2's listing plus A-1 and A-2, which are prose in another file. No text exists whose hash could be "the one in the run header" | print step.py whole, once, as amended |
| EX1-m3 | `run_guard` makes the leaf records before the bound is known. EX2 needs `window` first, since it sets how long the records run. So "the registry's table changes and nothing else does" is not right | EX2's stated order: window, records, check. Coverage 3.58 in place of 3.74 |
| EX1-m4 | The lint tests `c.member` against the module's names, but EX1 itself calls the step as `F.sm(...)` | resolve a call on the instance to `forward`, with a negative control |
| EX1-m5 | De-glued total (§0) | 2,966 |

**Expressivity.** None is added. **Special case:** none; it hosts.

---

## 3. EX2: the run-time rules and guards

**Strongest form.** The guard now asserts what a proof supports: a floor for every landing, an order only where it is true, and an upper bound on the tangent run. Its lists follow the displays' own indices, and the dense lives assert **equality**, which is what catches an index error. It also files the list for the body with acts.

**The three new defects, re-derived.**
- **One frame off.** b_t holds draws through t − δ. (3·r) reads b_{t+1}, so views move first at s + δ − 1. (2·r) writes b_{t−1}, so the table moves at s + δ + 1. The tilt reads b_t: s + δ. The arm reads X_{t−λ}: s + λ. EW6's table is one frame late in each row. On an exact stage that asks the gate at the wrong frame.
- **The draw's own threshold.** ê(ε) puts the draw inside ε°, so nothing enters a trace unless the commanded frame crosses. That gate was missing.
- **A path where the masks forbid one.** χ∘ zeroes the draw and ghost rows of the counts and traces, so h^{χ∘} has no path. EW6 listed one. A leak into her own view would have passed as declared. **This is the most valuable finding of the round's two deepening files.**

Also re-derived: S ≤ e^{−4} = 0.018 on the mark-dense life; the price 2.1 × (0.5 + 0.5 × 2.41) = 3.58; the censored median; the walk 2ρ_null = 0.20 at 1,900 steps; the all-empty softmax repair, forward and backward.

**Serious objections: none.**

| # | Objection | Repair |
|---|---|---|
| EX2-m1 | `gated_bound` tests `T > end` only inside the waiting loop. A fixed delay or an exact stage can return a frame past the life's end as a finite bound | return INF when T > end at any stage, or assert T ≤ end |
| EX2-m2 | J-iv-a and J-ta″ still have no list, so their late effects are uncertified on sparse lives | file both; until then the label stays |
| EX2-m3 | Everything hangs on `ring_push` handing over row t + 1 − δ, whose body no file shows | EX2's own `tc.ring_index` first; add the body of `ring_push` to the next code base |

---

## 4. EX3: the two-seat port state

**Strongest form.** One learned matrix, dependent on the state, whose skew part moves content and whose loss part removes it. For any weights it is bounded, and the account of what it holds is an identity, not an inequality. It gives each person a seat, so his part can be drained. No earlier line can turn an exchange between two people on and off and say exactly how much crossed.

**Verified.** From x_t − x_{t−1} = hAx_t + h·room·v the identity follows with ½‖Δx‖² exact. (I − hA)⁻¹ is non-expansive when the symmetric part is not positive. s + 5h(1 − s²) ≤ 1 iff 5h(1 + s) ≤ 1. Exactly held states need Sx° = Sx• = 0, ω = 0 and ρ = 0. The step commutes with swapping the seats. 92,160 parameters.

**Serious objection EX3-S1: the lossless exchange may never open, and the refuting cells would then misread it.** ω = shr(g − g) is exactly 0 while the difference is below 1, and its derivative there is 0. Only ρ is given a dead-zone surrogate. The file starts (g, k) small, "so the exchange starts closed". So at birth the output weights of g receive no gradient at all. The trunk shared with k may move g past the threshold by accident; nothing trains it to. If it stays shut, cell (e) ties and "lossless exchange is not needed" is recorded about something that was never tried. Cell (a) then tests only the lossy exchange. The file prints the share of ticks with ω = 0 but attaches no rule to it.
*Repair (0 tokens):* give shr the surrogate ρ already has, or start g so that |g − g| > 1 on a stated share of frames. Pre-register an alive bar on the share of ticks with ω ≠ 0. If the bar fails, (e) is not read.

| # | Objection | Repair |
|---|---|---|
| EX3-m1 | **"Moves content without loss" is true of J, not of the step over an absence.** Backward Euler multiplies a rotation θ by (1 + h²θ²)^{−1/2}. With doubling steps, a linear mode of 0.01 rad/s keeps about 3 % of its size over 1,000 s (closed-form product). The file prints only the in-session figure, 20 s at 1 rad/s | label: "what turns or is exchanged is not held over long absences; only the kernel set of G4 is". Print the ½‖Δx‖² share over gaps. A Cayley step, (I − hA/2)⁻¹(I + hA/2), keeps the norm of a pure rotation and is still non-expansive for a fixed A. But at long steps it hardly damps a strong loss, and the ball bound for driven frames would need a new proof |
| EX3-m2 | §6 says that without the port PH is "two separate gated cells". G5 says his input still reaches her seat through 1 − ‖x‖² | "two gated cells coupled by one scalar"; the cell *room = 1* moves from beside into the block if (a) is to test separateness |
| EX3-m3 | The gap code passes the integer 0 as ξ and doubles x against fp32 weights; it does not run | a zero tensor; one dtype per call |
| EX3-m4 | 5·10⁻³ at λD = 10 is quoted as a property of the grid | "about 5·10⁻³ to 7·10⁻³, by where the last step is cut" |

**Expressivity.**
- *Against EW2:* EW2's flow under one constant input never separates two pasts; PH's can, since A reads x. In turn, EW2 can settle at a point away from zero in an absence; at floor 0 PH's store never rises. So neither nests the other.
- *Against selective SSMs:* with gates that ignore the state, PH is a linear selective SSM with a full matrix. Cell (c) is that corner.
- *Against GRU and LSTM:* both hold exactly by saturation, per coordinate; PH does it on learned directions.
- *Against attention, fast weights, DNC, Kalman fast weights:* no recall by content and no certainty.

**Originality.** Skew-plus-loss networks and port-Hamiltonian learners are known. The new part is the use: a fixed store, two seats, a learned port that depends on the state, trained by forecast only.

---

## 5. EX4: the reaction-network state

**Strongest form.** The shortest state of the last three rounds, and one line serves 100 ms, a night and a month with no horizon and no snapshot. Positivity and conserved totals hold for any weights and any step. It states what refutes it, including the plain outcome "EW5's law is shorter; drop this".

**Verified.** The column sums of M are e^{rΔ}, its off-diagonals are not positive, so M⁻¹ ≥ 0 and totals are kept. The step has exactly the flow's resting mixtures at floor 0, no false ones. EW5's body *law* is inside at S = 2, A = 0, h → ∞ with rate/h fixed; its *step* is not (1/(1+x) against e^{−x}). The switch example has rests at 0.070, 0.406 and 0.873 by substitution. The any-grid argument is right: each step is a weighted mean of b and an increasing g(b). 81 against 3.24 is right.

**Main objection EX4-m1: under "moves", the operator's floor does not mean its rate.** The file gives the formula itself (C3) and leaves it open (§12, item 5). Its size is larger than "too strong for large x" suggests. With x = r_min·d for one tick, the floor acts at r_min(e^x − 1)/x. The last ticks take about a fifth of the absence. At x = 6 the factor is about 67. With a floor of one per hour and a 30-day absence, x is near 144, so any conversion speed is swamped and the pools end at the population mixture. Splitting ticks, the file's idea, would need hundreds of them.
*Repair (0 tokens, in the where-list):* on ticks where the flow runs, let the solve use **Δt̃ = Δt^f·(e^x − 1)/x**. A resting mixture then satisfies (diag(1ᵀK) − K)c = −r_min(c − c̄₀) **exactly, for any tick length**. "Only fades" stays exact, floor 0 is unchanged, positivity and totals are unchanged. In the code f·Δt̃ = d·(1 − e^{−x})/x, which cannot overflow. What it costs: the approach to that rest is quicker in the last ticks, still first order.

| # | Objection | Repair |
|---|---|---|
| EX4-m2 | R-3 ("h → ∞") sends every rate to zero unless rate/h is held | state "with r_hi/h fixed" in the cell |
| EX4-m3 | GRU, LSTM and a diagonal SSM are named as baselines but are not in the 24.3 | print them beside at 2.7 each, or say which block supplies them |
| EX4-m4 | "Saturation" invites the reading "satiation". C7 shows a sharper threshold, not a need that stops pulling. The file says so once | keep that sentence next to the count table; Principle 6 needs the body beside it (§8) |
| EX4-m5 | The gradient bound (10⁵ per frame) says nothing, and a firmly held switch passes no gradient | the file's `rn.jac_chunk` and `rn.n_rests` with a rule: if n_rests = 1, the switch claim is withdrawn, whatever the loss |

**Expressivity.**
- *Against attention, fast weights, Kalman fast weights, DNC:* no recall by content.
- *Against SSMs:* A = 0, h → ∞ is a selective linear SSM on positive generators, which is a hidden Markov predictor. The rest is nonlinear in the state.
- *Against GRU and LSTM:* it can hold a switch, as they can; it adds a conserved budget, so one content grows only at another's cost.
- *Against EW2:* it can hold one alternative *instead of* another; EW2 under its Lipschitz bound cannot (EX6's Proposition C).

**Originality.** The step is modified Patankar–Euler, as the file says; MC-LSTM is the nearest learned relative. Rates learned from two people, a floor inside the solve, and one line for frame and absence are new here.

---

## 6. EX5: the bound code

**Strongest form.** Who, what and how long ago are held as products at full width, so a fact that differs in one part is told apart much better than in a matrix of the same size (0.031 against 0.16–0.20). It gives the only drain of his part from one pooled state.

**Verified.** The state is the diagonal of the fast-weight matrix. Containment in {diagonal SSM, any input map, any read} holds. Crosstalk √(K/2N), equal to a fast weight's at S = 2N, holds; the capacity rule and every table entry reproduce. The gap composes exactly. Old his content under a destroyed key has mean 0 and standard deviation ‖q‖/(√2·N).

**Serious objections: none.** The file already says the main thing: it computes nothing that a wide diagonal SSM cannot.

| # | Objection | Repair |
|---|---|---|
| EX5-m1 | **The drain proof needs the key to be independent of everything stored.** That is true when the inputs are recorded. Live, her conduct depends on reads that used the key, he answers it, and his answers are written. The key and the content then share a history | label P7 "open loop, or since the last closed-loop read"; the closed-loop case is open. `ex5.rekey_mean` is also to be run on closed-loop lives |
| EX5-m2 | A drain leaves E's window, so his last 0.8 s are written again under the new key | clear his half of the window with the drain |
| EX5-m3 | It uses `W.own_time.clock(bt)` and `.flow(bt)`, which v10.9 makes raise | the attribute form |
| EX5-m4 | At 32 numbers it is predicted to hold one item, so a comparison at EW2's size is lost in advance, and one at 1,040 is not a comparison with EW2 | judge it only against V-SSM, V-LA and V-split at 1,040; print that no equal-state reading against J-sm exists |

**Expressivity.** Contained in a diagonal SSM with a nonlinear read; a restricted fast weight; no error-correcting write (Kalman fast weights have one); no allocation (DNC has it); attention over the past does more at the cost of keeping the past.

**Originality.** Phasor codes, resonators and role binding are known, and CL1 is the hand-derived forerunner. The drain by replacing a key is the new part, and it stands or falls with V-split.

---

## 7. EX6: the dynamic neural field

**Strongest form.** The one line in the record in which a held *position* and *nothing* are both resting states by form. A brief event can leave something that stays, at a place, and the state can choose one alternative over another. Energy descent excludes cycles under a constant input.

**Verified.**
- Descent for h ≤ 0.8.
- No peak when R_f² < 1.
- Shift symmetry for every kernel strength.
- **Bistability:** at α = 1.7, 1,928 against 1,619; at 1.8, 6,964 against 3,260 (script, one evaluation each).
- **Floor survival:** the bound on (e^{rd} − 1)/h is 0.030 and 0.117; at h = 0.8 this gives r_min·τ < 0.029 and < 0.11, as filed.
- **Aliasing:** 18, 0.24 and 4·10⁻⁴ at n = 16, 24 and 32. The file is right that 24 is not justified by it.
- **Proposition C** is a clean proof that EW2 under its bound can never hold one alternative instead of another. It applies to every hosted non-expansive step.

**One bound can be tightened.** The file says a single-mode state has energy at least E(0) − 0.42 at α = 1.8. With the grid mean at most e^{α²c²/4}, the energy excess ½c² − log((ρ + e^{α²c²/4})/(1 + ρ)) is not negative for 0 ≤ c ≤ α at ρ = 4, at both 1.7 and 1.8. So it is at least E(0) up to aliasing, and the conclusion that two coordinates are held is stronger than filed.

**Serious objections: none.**

| # | Objection | Repair |
|---|---|---|
| EX6-m1 | **Peaks at the end of training may be inherited, not learned.** α starts at 1.7 under a cap of 1.8, where the sigmoid is about 0.94 and passes about a tenth of the gradient. "Training can keep or lose peaks" is then weak, and `nf.held_share` cannot tell the cases apart | an unsaturated parametrisation, or its own learning rate for α and κ; print the movement of α and κ from their start next to `nf.held_share` |
| EX6-m2 | Drift between grid points, the size of each basin, the cap 1.8 and the 24 × 24 grid are open | the file's `nf.synthetic_hold` before any training; 32 × 32 as the stated fallback |
| EX6-m3 | Under `each`, a small floor never ends a peak, so the usual floor label is false. The file says so and offers two placements | keep both, choose neither; carry the corrected label to the row. EX4 shows the same problem, so the next code base should have one floor sentence per state kind |
| EX6-m4 | Of 32 numbers, 8 held positions (S/4) and 4 on/off facts (S/8) are the most that lasts | print that count beside the equal-state table |

**Expressivity.**
- *Against EW2:* neither contains the other. EW2 is a free rank-32 map and never expands; EX6 has 2,360 parameters in the field and can hold separate alternatives.
- *Against attention:* the read over sites is a softmax, but over a fixed learned space, not over stored moments. It is a modern Hopfield step with averaged motion.
- *Against SSMs:* they have no selection. *Against GRU and LSTM:* they can latch; they have no continuum by form.
- *Against fast weights, Kalman fast weights, DNC:* nothing is stored by key.

**Originality.** Amari's field and modern Hopfield networks are known. Trained kernels, both people as input, and the explicit floor result are new in the record.

---

## 8. Joins and special cases

Each is three assignments. The first two were written out by script from the owners' lines and counted; they are private displays, offered to a designer and not filed.

| Join | Lines | weak / R sym. / R wr. | What it is |
|---|---|---|---|
| **EX4 + EW5's body, need on the read** (rn·𝒮) | 285 / 66 / 137 | 461 / 508 / **591** | (1) (K_t, b_t) as one tuple; (2) unchanged; (3) EW2's (3·n) with c for z. **Shorter than J-sm·𝒮 (612)** and brings the satiable need EX4 lacks |
| **EX6 + EW5's body** (nf·𝒮) | 337 / 117 / 137 | 564 / 611 / **694** | the same construction; +82 on J-sm·𝒮 |
| EX3 + EW5's body | ≈ 350 / 80 / 137 | ≈ 670 (estimate) | the need tilts the read only, so passivity is untouched |
| EW5's body written as pools of EX4 | — | — | refuse: it loses the exact step, and the two parts could not be lesioned apart |
| EX4 or EX6 under particles | — | > 600 (estimate) | not proposed: EX6 already settles on one reading |
| EX5 + body | — | — | wait until V-SSM and V-split are read |

**Special cases.**
- EW5's body law is EX4 at S = 2, A = 0, h → ∞; not its step.
- EX3 with gates that ignore the state is a selective linear SSM.
- EX5 is inside a diagonal SSM with a free read. EQ3 is its nearest earlier line, not a special case.
- EX6 with R_f² < 1 is a leaky contraction.
- EX3, EX4 and EX6 are three answers to EW2's one limit: that it cannot hold one alternative instead of another. EX3 gives up a resting point away from zero, EX4 gives up free coordinates, EX6 gives up non-expansiveness.

---

## 9. ONE most promising, ONE boldest

- **Most promising: EX4.** Shortest state, every proof holds, one line for a frame and a month, cells that can end it, a 0-token repair for its one real flaw, and a body join shorter than EW2's. A judgement on form; nothing has been trained.
- **Boldest: EX6.** It claims that where something stands in a learned space is held by the form of the law, and that training on half-minute forecasts will use this. The cell C-weak refutes it in one comparison.

---

## 10. For the home desktop

**Proposed, not decided. The order is not a ranking, and the final training set is the operator's.** Planning arithmetic, nothing measured. Base = map family + EQ6 + cache = 184.10. Home days = GPU-h × κ / 24.

| Design | Set | Data-centre GPU-h | Home days, κ 1.3 / 1.6 / 2.0 |
|---|---|---|---|
| **EW2 with its body join** (J-sm, J-sm·𝒮) beside EW5 A and its control | Z22 | **244.30** | 13.23 / 16.29 / 20.36 |
| **EX4** beside EW2's block | base + 25.65 + 24.3 | **234.05** | 12.68 / 15.60 / 19.50 |
| **EX6** beside EW2's block (shares two cells, −5.4) | base + 25.65 + 21.6 | **231.35** | 12.53 / 15.42 / 19.28 |

- EW2's block supplies the J-sm cell that EX4 and EX6 must beat, so neither is priced without it. Alone on the base they are 208.40 (11.29 / 13.89 / 17.37) and 211.10 (11.43 / 14.07 / 17.59).
- EX4's GRU, LSTM and diagonal-SSM cells are beside: +2.7 each. A body join on EX4 or EX6 has no price of its own; J-sm·𝒮's 19.55 is the nearest prior.
- EX4 needs EX4-m1 and EX6 needs EX6-m1 before a first gate. Neither can start before v10.10 registers its columns. EW2 is the nearest to code.
- No set here holds an act line, so no coverage is added.

---

## 11. Slots for round EY (deepening)

**Six designers (if EY starts before 2026-12-23 03:00 KST)**

| Slot | Deepens | Task |
|---|---|---|
| EY1 | EX1, EX2 | v10.10: EX2 imported by hash; step.py printed whole; the duration form restated in EW3 §9.1 and `cat_step`; `ring_push`'s body; [P-EX3] to [P-EX6] registered; one floor sentence per state kind |
| EY2 | EX4 | the corrected floor duration proved and displayed in the where-list; rn·𝒮 filed; more than two quantities: can the lagged step cross a threshold or cycle? By proof, or left open |
| EY3 | EX6 | an unsaturated start; grid and cap justified or changed; nf·𝒮; the size of the basin of "nothing" |
| EY4 | EX3 | a port that opens and an alive bar; an integrator for long absences that keeps rotations, with its own bound; the body join |
| EY5 | EX5 | the drain with her conduct in the loop; V-split and V-SSM written as displays; a decision rule that can end the line |
| EY6 | EW6, EX2 | the missing lists of J-iv-a and J-ta″; the acts line on v10.10 |

**Two designers and one critic (if EY starts after 2026-12-23 03:00 KST)**

| Slot | Deepens | Task |
|---|---|---|
| EY1 | EX1, EX2 | v10.10 as above, first-wave families first, then the four new columns |
| EY2 | EX4 | as EY2 above with rn·𝒮, and EX6's Propositions C and L used as the comparison: which of the two holds an alternative at equal state, and at what floor |

The critic takes, in order: the recount; the floor proof; the calls against the owners' files; the standing checklist.

---

## 12. Left open by this critique

1. Whether any of the four new states learns to use what its form allows. No proof here bears on that.
2. EX2's index lists agree with the displays; whether the code will depends on `ring_push`.
3. EX4 beyond one pool of two quantities; EX6 between grid points; EX5 in a closed loop.
4. EW5 C's and EW3's full files were not re-read, so EX1's rows for them were checked only where a call or a display is concerned.
5. Attributions of originality rest on memory and the files' own searches.

No experiments, training or simulations were run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
