# Critic CCEM2 — round EM: trainability and implementability on the home card

Angle: can each EM design be built, fit in memory and trained on one 24 GB card in the time the operator has, and does each one learn what it says it learns? Terms follow CCEL2. **Data-centre** means A100-80G-class GPU-hours. **Home** means one 24 GB RTX 3090/4090-class card, with home hours = data-centre × κ, κ = 1.3 / 1.6 / 2.0 (1.6 central). **Days** = home hours ÷ 24. Every figure is my arithmetic on the files as written. Private checks (memory sums, step counts, toy numerics on made-up values) were done by hand and are not evidence. No data was opened. training/data/README.md and the loader were read for shapes only: 64,619 interactions, about 4,016 dyad-hours, a train split of 62,474 and an eval_disjoint split of 1,666, 100-ms frames, mean interaction length 160–282 s by vendor.

---

## 0. Counts first: longer or shorter than the EL parent

Counts are tokens of the displayed equations, counted the way CCEL2 counted, against the parent's own count.

| Design | Equations | Tokens (form) | EL parent | Change |
|---|---|---|---|---|
| EM1 v8 + harness v12 | 3 per setting (S, C, C/slot) | 2,963 for the whole family, unchanged | EL1 v7 | **0 %** (code and harness change, not the equations) |
| EM2 masked reading | 3 | strong 485; complete C 595, S 514 | EL2 | strong 0 %; complete **+2 tokens (+0.3 %)** |
| EM3 acts hosted | 3 (H on C); 3 (AE) | H 729; AE 790 (872 if R is written out again) | J-e 650 | **+12.2 %** (H), **+21.5 %** (AE) |
| EM4 body variables | 3 | J-b2 strong 638; J-b2 weak 518; J-b1 strong 451, weak 331 | CCEL1's EL4 count 543 (455 as EL4 wrote it) | J-b2 strong **+17.5 %** against 543, **+40 %** against 455; J-b1 shorter |
| EM5 path repaired | 3 | 298; J-p1 451; J-p2 332 / 420 | EL5 276 | **+8.0 %** |
| EM6 test-time memory repaired | 3 | 341; complete (J-tp) 551 | EL6 306; J-ts 343; J-tp 541 | **+11.4 %** against EL6; −0.6 % against J-ts; J-tp +1.8 % |

- **None is out.** Every design is still at most three lines, learned and unnamed.
- **EM3's AE will grow again.** Once it takes EM4's (1·b), which is 251 tokens in strong form against EM3's 124, and a bounded gate (about +36), the AE is about 950 tokens. It is still three lines. Its rival is J-b2 strong at 638.
- **The trend matters on this angle.** Five of six designs grew by 8–22 %, and each increase came from a repair. Growth in tokens is not growth in cost on the card: EM5's +8 % is a stability term, and EM6's +11 % is a step rule. The training cost of each is priced below.

---

## 1. EM1 — code base v8 and harness v12

### Strongest form
v8 is the same three-equation map family as v7 (S, C, C/slot), with three changes:
- a phase 0 staged into 0a and 0b, so the first full run need not wait for every field's code;
- a decision-ready table that prices eight critics' sets side by side, none ranked;
- a run order with a cut trigger that moves blocks by how many critics picked them.

Its strongest property for the home card is that it adds no new learned part. Everything it prices has been priced before, and the C/slot full run is the run with the most evidence behind it.

### Does staged phase 0 let the first full run start? Yes, with one scope repair
Phase 0a holds what S, C, C/slot, A0 and the GRU paths need, so C/slot's first full run can start once 0a passes. The problem is that 0a also lists `nest.el1`:
- `nest.el1`'s flags (`overlap = schedule_v7`, `p3_pi = v7`) touch coupling and Principle-3 code, which v8 puts in 0b;
- those flags also compare against a v7 reference that is not yet coded.

As written, 0a can fail on 0b code and block the run it was staged to free.

**Repair.** Split the test:
- `nest.el1_0a` checks the S, C, C/slot, A0 and GRU paths only and stays in 0a;
- the overlap and p3_pi fields become per-field tests in 0b, each next to the code it checks.

This changes no equation, and C/slot starts on 0a alone.

### The decision-ready table, run order and cut trigger, checked against EM2–EM6 as written
I re-summed EM1's eight sets and confirmed them on EM1's blocks:
- CCEL1 A = 195.6;
- CCEL1 B = 182.7 (186.6 with g3);
- CCEL3 = 204.0 (214.0 with EL3's gate).

The table, however, carries EL prices for blocks that the EM files have now re-priced:

| Block | EM1's (EL) figure | EM file as written | Change |
|---|---|---|---|
| EL2 lean → EM2 lean | 18.5 | 21.4 gross; **19.7** net of the shared R and phase 0b | +1.2 |
| EL6 lean → EM6 lean | 17.6 | 20.8 gross; **20.35** net of 0.45 phase 0 | +2.75 |
| EL3 lean (H) → EM3 lean | 10 | 9.6 gross; **9.15** net | −0.85 |
| EL3 full → EM3 full | 36 | **44.8** | +8.8 |
| EL5 lean → EM5 lean | 25.7 (30.2 with the second gap_grad run) | **32.6** without the long run; **48.5** with long runs at both arms | +6.9 to +18.3 |
| EL4 lean → EM4 | 8.7 (the standalone J-b1) | J-b2 + gate adds **9.0**, but only if the chain primary is in the set; otherwise chain lean 35 + EM4. EM4's own lean is **18.5** | depends on the set |

The sets, re-summed on the EM files:

| Set | Data-centre central | Home h at κ 1.3 / 1.6 / 2.0 | Days |
|---|---|---|---|
| CCEL1 A = CCEL2 | **≈ 196.8** | 256 / 315 / 394 | 10.7 / **13.1** / 16.4 |
| CCEL1 B | **≈ 186.7** (190.6 with g3) | 243 / 299 / 373 | 10.1 / **12.45** / 15.6 |
| CCEL3 | **≈ 205.2** | 267 / 328 / 410 | 11.1 / **13.7** / 17.1 |
| CCEL3 with EM3's lean H as its gate | **≈ 214.35** | 279 / 343 / 429 | 11.6 / **14.3** / 17.9 |

**No order changes.** The run order and the cut trigger (cut first the blocks no critic picked, then the chain lean, then the EL3 gate, then the coupling lean; P1 never moves) still hold with these prices. The cut trigger works on pick counts, not prices, so the re-pricing moves no block across it.

**Repair.** v8.1 takes every [P-EMn] count and price from its owner's file, as above, and marks EM4's adder as conditional on the chain primary.

### Interface items: EM2–EM6 against EM1 and against each other
Each item is listed with its repair. None of them needs an equation to change.

1. **Strong-form masking (EM1 against EM2).**
   - EM1's single `pi_mask` with ratio r is EM2's `shared_masked` form. EM2's strong form needs `dec_code = per_target`: code° for her targets and for every reader, code• for his targets only.
   - EM2's route r10 (the common keep statistic z̄² taken over both persons' channels) is missing from EM1.
   - **Repair:** add `dec_code ∈ {shared_masked, per_target}` and `keep_ch` (EM2 I9) to v8.1's flags.
2. **One function, three names.** `p3.ctx_rows_hers` (EM1), `p3.mask_him` (EM2) and `w3` (EM3) are the same function. EM2's test `p3.her_state` replaces EM1's `p3.ctx_rows`.
   - **Repair:** one name in the harness, with the others listed as aliases; `p3.her_state` takes over.
3. **Normalisation under the mask.** EM3 normalises over the unmasked entries only; EM1 uses LN over the full width.
   - **Repair:** one rule, LN over unmasked entries, with full-width LN as the special case in which the mask is empty. Test it both ways.
4. **EM6 keeps the shared-mask cost.** This contradicts EM2's per_target form.
   - **Repair:** EM6 books the per_target price at its complete row.
5. **A0 and acts (EM3 against EM1).** EM3 refuses A0 as a host for acts, but EM1 books an A0 + acts row.
   - **Repair:** v8.1 drops the A0 + acts row. This also fixes the memory problem in §7.
6. **Missing and renamed fields (EM3 against EM1).**
   - `own_src` is absent from EM1's Rule A list.
   - `theta_scope` is an engineering label in EM1; EM3 removes it from u and uses `own_typing`.
   - EM1 names `read_at_prior`; EM3 needs `read_at(prior | delta0_zero)`.
   - **Repair:** add `own_src`, take EM3's `own_typing`, and make `read_at` an enum.
7. **`body_input` (EM4 against EM1).** EM4 withdraws `body_input` into the `p3_form` bundle; EM1's H4 keeps it as a flag.
   - **Repair:** take EM4's bundle and keep `body_input` as a read-only alias.
8. **The absence-flow slot is misnamed `gap_rates`** in EM4's I-6 and EM5's I6.
   - **Repair:** use the slot name EM1 uses.
9. **What the body reads (EM3 against EM4).** EM3's AE (1·b) feeds the 48-wide reading R(y) for both seats. EM4 feeds ĝ: her raw masked frame, and his R†∘R frame, 130 wide.
   - **Repair:** the AE takes EM4's ĝ, because EM4 owns the body. EM3's AE gate is shown unbounded; bound it as EM4 does.
10. **Generated frames into her body (EM3 against EM4).** EM3's `own_src = sched_ctx` feeds generated frames into her body's input. EM4's guards B9/B10 (`body_window_realised`, no ζ for a frame not sensed) forbid this.
    - **Repair:** with EM4 present, `own_src = sched_ctx` reaches the reading only and never ζ. B9 becomes a hard test in the AE.
11. **EM5 against EM1.** EM5 differs from EM1 in four places:
    - it uses z ⊘ ŝ_{t−1}, not "norm beside LN";
    - it runs fp32 at s ≤ 3 and fp64 above, not compiled buckets {3, 6, 10};
    - it weights by the forward-identical w(κ) = min(1, κ₀/κ), not a per-sub-step clip hook;
    - it names {through, stopped}, where EM1 names {through, sg}.
    - EM5 also removed q_max, but EM1's B.10 still cites it.
    - **Repair:** take EM5's forms and drop q_max from B.10. §5 changes the bucket boundary.
12. **The gap_grad test (EM1 against EM5).** EM1's test `own.gap_grad_runlevel` refuses any run in which gap_grad varies. EM5's gate runs draw gap_grad = ½ per life, with a label.
    - **Repair:** apply the test to full runs only. Gate runs log the per-life label instead.
13. **EM6 against EM1.**
    - EM6 uses a Gauss–Newton line step (`gn_line`) with a trust region in preactivation (ε_a = 1). EM1's H6 still describes a power iteration with a clip relative to ‖W₀‖.
    - The test is named `ttt.step_alive` in one file and `ttt.alive_step` in the other.
    - EM1 lacks per-person `singular.py`, the four step heads, and T6–T7.
    - **Repair:** take EM6 §10 as written into v8.1.
14. **EM2 I1–I16, EM3 I1–I11, EM4's 14 items, EM5 I1–I11 and EM6 §10 against each other.** Beyond items 3, 4, 8, 9 and 10, I found no other contradiction. The remaining items are additive flags and do not overlap.

### Most promising?
v8 is still the most promising design overall: no new learned part, and the most evidence behind its first full run. It needs the twelve-odd interface repairs above as v8.1. Those are code changes, not equation changes.

---

## 2. EM2 — masked reading

### Strongest form
The per-target code (code° for her and for every reader, code• for his targets only), together with the r10 route EM2 found:
- the keep statistic z̄² over both persons' channels leaks him into her state through a route that a single shared mask does not close;
- it is closed only by `keep_ch`.

This is a real find, and it costs nothing on the card: one more mask and a per-channel statistic.

### Objections and repairs
- **The test grid is about 800 cells.** At phase-0 cost that is cheap per cell, but each cell is a compile.
  - **Repair:** a pairwise covering design over the flags. About 40–60 cells cover every pair, and the full grid runs only on a failure.
- **Two masking forms are coded.** EM1 codes the shared form; EM2 needs per_target.
  - **Repair:** interface item 1 above.
- **Budget.** Lean (three rows) is 21.4, or 19.7 net of R. The strong row with W3 is hosted on one frozen R. `complete` runs beside it, labelled broader.

### Across gaps under the synthetic gap law
EM2 learns nothing new across gaps. R and R† are stateless, so whatever crosses a gap is the host's carry, and the mask only decides whose channels reach it. That is the correct scope for a reading, not a defect.

---

## 3. EM3 — acts hosted (H on C; AE)

### Strongest form
Acts become a hosted output head on C, trained against the recorded acts with:
- a target copy (EMA);
- scheduled sampling;
- a twin comparison through an implied draw.

AE closes the loop through a body, which is J-ae. It is the only design in the round that trains the state on what the person does next as well as on what is sensed, and it offers the ϑ_N-free twin as a check on what a need term adds. (Whether ϑ_N enters is the operator's switch; I price both arms and decide neither.)

### Objection 1: scheduled sampling with the implied draw is close to teacher forcing
During training the draw is implied: ε = sg((z^R − ẑ)/e^{ŝ/2}). Substituting it back gives the command c_z = z^R, so a "generated" frame is a ≈ R†R(recorded). A frame that scheduled sampling replaces is therefore the recorded frame passed through R†R. The model never sees its own error grow, which is the point of scheduled sampling (Bengio et al. 2015, "Scheduled Sampling for Sequence Prediction with Recurrent Neural Networks"). Exposure bias is left as it was.

**Repair.**
- Frames substituted by scheduled sampling use a **fresh** draw ε ~ N(0, I) truncated at ±ε_max.
- The implied draw is kept only for the twin comparison, where matching the record is what is wanted.
- No equation changes; this is one switch in the sampler.

### Objection 2: the implied ε is unbounded in practice
Early in training, ŝ is small and the residual is large, so the implied ε reaches many standard deviations. Its distribution then differs from the live (truncated) draw.

**Repair.** Truncate it at ±ε_max in training as well. Log its first two moments as an alive check: mean near 0, variance near 1 by the end of the warm-up.

### The EMA target copy
- A decay of 0.999 is a horizon of about 1,000 steps.
- At B = 64 × 60 s, one step is about 1.07 dyad-hours, so an epoch of about 4,000 dyad-hours is about 3,750 steps.
- The target therefore trails by about a quarter epoch. That is acceptable, with no repair.

### Objection 3: `own_src = sched_ctx` against EM4's body
See interface item 10. With EM4's body, the generated frames must not reach ζ.

### Objection 4: A0
EM3 itself refuses A0 as a host; EM1 should drop its A0 + acts row (item 5).

### Memory
C with key = inverse plus acts, with the store on, is by EM3's own estimate ≤ 18.3 GiB allocated. ×1.15 gives about 21.0 GiB, which is at the 21.0 trigger and leaves about 1.5 GiB with a display.

**Repair.** Store off for the AE gate, which leaves ≥ 5.1 GiB; or B = 48 with the store on.

### Budget
- Full: 44.8.
- Lean H: 9.6 (9.15 net).
- AE adder: 5.0, plus a J-b2 checkpoint (7–9) if the AE takes EM4's body.

### Across gaps
Nothing of its own. The acts ring is masked across a gap. AE's body relaxes across the gap with an exponential whose shape is set by construction; only its rate is learned, through EM4's window.

**Boldest.** EM3 is the boldest design of the round (§8).

---

## 4. EM4 — body variables (J-b1, J-b2)

### Strongest form
J-b2 is a body ζ with learned rest rates and a learned carry, read through ĝ. Its gradient through rest reaches back across a 300-s window by a linear scan with recompute. J-b2 contains the chain primary as its body-off case.

### Does the 300-s window fit?
Yes.
- **Buffer:** about 0.1 GB.
- **Recompute:** about 0.15 GB with checkpointing.
- **Step time:** about +7 %.
- J-b2 keeps ≥ 4.3 GiB of headroom with a display (EM4's figure less my +0.3 GiB for the window).

### Is it enough?
For what it claims, yes.
- I checked EM4's sensitivity arithmetic: kt·e^{−kt} averaged over the window gives 0.30 / 0.0083 at a 60-s window and 0.10 / 0.039 at 300 s. So 300 s is what brings minute-scale rates into the gradient.
- Interactions average 160–282 s, so a 300-s window spans most of an interaction plus its gaps.
- Rates up to about 5–10 minutes are identified.
- Day-scale variables stay data-silent (the ratio is about 0.017 at one day). EM4 labels this rather than claiming it; that is correct.

### Defect 1: the scan does not reset at a life's birth
The lin_scan runs across a life's birth that falls inside the window or the chunk, so the end of one life carries into the next.

**Repair.** A reset mask in the scan (multiply the carry by 0 at a birth) and in the buffer. One test: `body.reset_birth`, at a birth placed mid-chunk.

### Defect 2: the carried ζ0 is stale
ζ0 is up to five chunks old. This is acceptable for rates at minute scale. Log the staleness.

### Pricing
- EM4's own lean is 18.5.
- J-b2 + gate adds 9.0 only on a set that already holds the chain primary.
- J-b1 standalone is EL1's 8.7.

### Across gaps
EM4 learns the rest rates and the carry from the gaps that fall inside the 300-s window. Under the synthetic gap law, gaps longer than the window teach nothing; the decay shape across them is set by construction.

---

## 5. EM5 — path repaired

### Strongest form
EM5 is the only design whose state moves along an exact path between frames. Its gradient across a gap is the exact transfer, and floor costs are now visible. Its two exponentials per frame are the price of that exactness.

### Two exponentials per frame
- About 12.1 M MACs per frame.
- In fp32, κ̂_path may come in below 1.3, so home cost is close to data-centre cost.

### Objection 1: the fp64 fall-back is priced as data-centre
EM5 books the fall-back as ≤ 3 % at data-centre rates. On GA102/AD102, fp64 runs at 1/64 of fp32:
- a 3090 gives about 0.56 TFLOPs in fp64, against an A100's 9.7;
- so κ_fp64 is about 7–17, not 1.6;
- each 1 % of frames routed to fp64 adds roughly 0.3–1× of the exponential work on the home card.

The route share depends on the learned generator size: r_max is 20 per entry, and q is uncapped and enters quadratically. So the share cannot be measured at phase 0, only at the gate.

**Repair.**
- fp32 up to s ≤ 6, with the contraction guard; fp64 only beyond.
- Add an alive and price trigger on the route share: if it exceeds 2 % on the gate, stop and re-price before the full run.

### Objection 2: the fp64 bucket overflows
The fp64 bucket is padded to 8 streams. At a 10 % route share and B = 64 the arrivals are Poisson with mean 6.4, so P(more than 8) ≈ 0.2.

**Repair.** Overflow spills to a second padded call, which is logged. The route-share trigger above keeps this rare: at a 2 % share the mean is about 1.3 streams, so overflow is negligible.

### Objection 3 (serious): ŝ at a life's birth
EM5 does not state ŝ's value when a life is born.
- With the floor at 1e-6 and the clipped update, ŝ grows at most by a factor of about 1.00035 per frame.
- So it takes about 40k frames (≈ 66 min) to reach 1.
- Meanwhile z ⊘ ŝ explodes.

**Repair.** Initialise ŝ at a population RMS, kept as a no-gradient buffer updated from train batches, with a lower bound. One test: `path.s_birth`.

### Memory
EM5 reserves 10.5–14.5 GiB, which leaves ≥ 8 GiB with a display.

### Budget
- Lean: 32.6 without the long run, 48.5 with long runs at both arms.
- J-p2: +8.
- On the home card add the fp64 term above. At a 1 % share that is about +3–10 home hours per lean.

### Across gaps
Only the boundary transfer and its placement are learnable; floor costs are now visible. Under the synthetic gap law the transfer is exact for any Δt the law draws, so EM5 is the one design whose gap behaviour does not depend on a window.

---

## 6. EM6 — test-time memory repaired

### Strongest form
EM6 uses a two-layer memory written at test time by a Gauss–Newton/Cauchy line step (`gn_line`) inside a trust region in preactivation (ε_a = 1). There are four step heads, per-person `singular.py`, and decay rates kept positive by softplus.

It is:
- the cheapest new field;
- ≥ 7.5 GiB of headroom;
- no fp64;
- a step that is alive by construction.

### The step and the trust region
- The Gauss–Newton/Cauchy step is scale-free and alive.
- It is non-expansive in the linearised model only.
- At saturation α grows like 1/(1 − h²)², and the trust region catches it.
- ε₀ is safe.

### Objection: simultaneous updates can overshoot
W₁ and W₂ step together, and ε_a = 1 lets h move by up to about 0.76. So the W₂ line step, computed on the old h, can overshoot. The linear model is exact for W₂ alone, not for the pair.

**Repair.**
- Log the actual post-step residual ratio over the 14 writers.
- If it exceeds 1 on more than x % of steps (x set at the gate, not decided here), shrink ε_a by half and log it.
- Alternatively, step W₁ first and recompute h before W₂'s step. That costs one more forward pass of the memory, about +3 % step time.

### Rates
Softplus rates are fine in log space.

### Across gaps
Gap steps with large Δt give gradient, so a slow λ is learned. The flat optimum, though, pushes λ ≪ 1e-5, which is carry with a Δt-shape set by construction. Label it as such; it is not a defect.

### Budget and memory
- Lean: 20.8 (20.35 net).
- Memory: ≥ 7.5 GiB.

---

## 7. Memory headroom on 24 GB, every run type

The rule is ≥ 1.8 GiB with a display. All figures are allocated × 1.15, against 24 GiB.

| Run type | Headroom with a display | Rule | Note and repair |
|---|---|---|---|
| A0 at B = 48 | ≥ 1.9 | pass | CCEK2's figure |
| A0 + `complete` at B = 48 | ≈ 1.4 (upper estimate) | **fail** | complete costs +0.25–0.55 GiB at B = 64, which I scale to B = 48. EM1 claims ≥ 1.8. **Repair:** headless, or B = 40 with a display |
| A0 + acts at B = 48 | ≈ 0.8–1.5 | **fail** | acts cost +0.5–1.3 GiB at B = 64. **Repair:** drop the row, as EM3 itself refuses A0 as a host; else headless at B = 40 |
| S, C, C/slot | as EM1 | pass | unchanged |
| C, key = inverse, + acts, store on | ≈ 1.5 | **at the trigger** | **Repair:** store off (≥ 5.1) or B = 48 |
| Coupling (EK2) | ≥ 3.0 | pass | unchanged |
| Chain, m = 8 | ≥ 1.8 | pass, at the line | unchanged |
| EM4 J-b2, 300-s window | ≥ 4.3 | pass | +0.3 GiB for the window |
| EM5 path | ≥ 8 | pass | EM5 reserves 10.5–14.5 |
| EM6 | ≥ 7.5 | pass | |
| EM2 lean (three rows) on one R | as its host | pass | adds a mask and per-channel stats |

---

## 8. Most promising and boldest

**Most promising: EM1, v8 as v8.1.** It adds no learned part and its first full run is now unblocked by staged phase 0, once `nest.el1` is split. Among the new fields, EM6 is the most promising on this angle: cheapest, plenty of memory headroom, no fp64, and an alive step.

**Boldest: EM3.** It trains acts as a hosted head, closes the loop through a body in AE, and offers a twin that prices what a need term adds without deciding it. Its training draw needs the fresh-draw repair before it tests what it claims. EM5 is the runner-up for boldness: an exact path.

---

## 9. Joins and special cases (each ≤ 3 equations)

| Join or special case | Equations | Tokens | Status |
|---|---|---|---|
| **J-ae** = EM3's AE with EM4's (1·b) as body and a bounded gate | 3 | ≈ 950 | **Join to take** in EN. It replaces EM3's own body line and uses EM4's ĝ |
| **J-tp** = EM6 complete = EL6 × EL2 (memory with the masked reading) | 3 | 551 | Join, priced at EM6's complete row; must book per_target (item 4) |
| EM2 strong ≡ EK4's join | 3 | 485 | **Special case**, not a new join: same equations, new mask |
| v8's S as EM6's linear corner | — | — | **Special case**: EM6 with `f = linear`, `inner = fixed` is a delta-rule linear memory of S's kind. It is not identical to v8's S unless the step size and the decay coincide; test as `ttt.linear_is_S` within tolerance, not claimed equal |
| **J-p2** (EM5's path with EM2's reading) | 3 | 332 / 420 | Join, as EM5 priced it (+8) |
| J-b2 ⊃ the chain primary | 3 | 638 | **Special case**: body off gives the chain primary |
| Refused joins of earlier rounds | — | — | **Stay refused**; nothing in EM changes their reasons |

---

## 10. Designs from all rounds since EA proposed for training on the home desktop

The final training set is the operator's. These are prices, not a decision.

| # | Design | Data-centre central | Home h at κ 1.3 / 1.6 / 2.0 | Days |
|---|---|---|---|---|
| 1 | **v8.1 map family (S, C, C/slot) with EH2**, events gates and R, i.e. set A less picks 2 and 3 | **146.6** | 191 / 235 / 293 | 7.9 / **9.8** / 12.2 |
| 2 | **EM2's lean, three rows on one frozen R** (weak; strong with W3 at per_target; `complete` beside, labelled broader) | **19.7** net (21.4 gross) | 26 / 32 / 39 | 1.07 / **1.31** / 1.64 |
| 3 | **EK2 coupling lean**, hosted, strong arm at `ctx_other = inverse` | **30.5** | 40 / 49 / 61 | 1.65 / **2.03** / 2.54 |
| 3′ | or **EM6's lean** in its place (priced alternative) | **20.35** net (20.8 gross) | 26 / 33 / 41 | 1.10 / **1.36** / 1.70 |

| Totals | Data-centre central | Home h at κ 1.3 / 1.6 / 2.0 | Days |
|---|---|---|---|
| 1 + 2 + 3 (= CCEL1 A = CCEL2 on EM prices) | **≈ 196.8** | 256 / 315 / 394 | 10.7 / **13.1** / 16.4 |
| 1 + 2 + 3′ (= CCEL1 B) | **≈ 186.7** | 243 / 299 / 373 | 10.1 / **12.45** / 15.6 |
| 1 + 2 + 3′ with the coupling gate g3 (3.9) beside it | **≈ 190.6** | 248 / 305 / 381 | 10.3 / **12.7** / 15.9 |

**Notes on the picks.**
- I keep CCEL2's set as the first choice because the coupling lean has the most evidence behind it.
- The 3′ variant is cheaper by about 10 data-centre hours and is in memory comfort (≥ 7.5 GiB). With 3′, EM6's row reads "weak on the memory's features" unless J-tp is booked.
- **Not picked for the first wave:**
  - EM3 (lean H 9.15 net; AE + J-b2 about 21–23 more);
  - EM5, whose fp64 share is unmeasured;
  - EM4 without the chain.
- Each of these is the first candidate for a second wave, gated as in EM1's run order.

---

## 11. Slots for round EN (deepening round, 2026-12-22 09:00 KST: 6 designers, 3 critics)

### Six-designer version
| Slot | Task |
|---|---|
| **EN1** | **v8.1 code base + harness v13.** Reconcile the interface items in §1 (one masking form with `dec_code`, `keep_ch`, one name for the Principle-3 function, one LN rule, `own_src`, `own_typing`, `read_at` as an enum, `body_input` alias, the absence-flow slot name, EM5's forms without q_max, `gap_grad` test on full runs only, EM6 §10). Split `nest.el1`. Fix the memory rows in §7. Re-sum the table on the EM prices in §1. Equations unchanged |
| **EN2** | **EM2 deepened.** Per-target code as the strong form; r10 closed by `keep_ch`; a pairwise covering grid in place of about 800 cells; the per_target price booked for EM6's join |
| **EN3** | **EM3 deepened into J-ae.** A fresh truncated draw for scheduled sampling, the implied draw for the twin only; ε truncated in training, with moments logged; EM4's ĝ and bounded gate; `sched_ctx` kept off ζ; no A0 host; store off at the gate |
| **EN4** | **EM4 deepened.** A reset mask at a life's birth in the scan and the buffer; staleness logged; J-b2 priced with and without the chain |
| **EN5** | **EM5 deepened.** ŝ at birth from a population RMS; fp32 to s ≤ 6; a route-share trigger with a home price; an overflow rule for the fp64 bucket; the q bound restated |
| **EN6** | **EM6 deepened, with J-tp.** Logged post-step residual ratio and an ε_a shrink rule (or W₁-then-W₂); step names unified; per-person `singular.py` handed to EN1 |

Critics:
- **CCEN1:** shortness and the principles: counts against the EM parents.
- **CCEN2:** trainability on the home card: memory, prices, numerics.
- **CCEN3:** harness and tests: interface consistency, joins.

### Two-designer version
- **EN-a: v8.1 with EM2 inside.** The interface reconciliation of §1, EM2's per-target code and `keep_ch` as the strong reading, EM4's reset mask and EM5's ŝ initialisation carried as harness items, and the memory rows of §7.
- **EN-b: EM6 deepened, with J-tp.** If the operator prefers boldness, EM3 → J-ae with the fresh-draw repair takes this slot instead.

The two-designer version needs one or two critics; the trainability angle (this one) should be kept.

---

No experiments, training or simulations were run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
