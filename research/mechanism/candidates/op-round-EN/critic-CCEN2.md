# Critic CCEN2: round EN, trainability and implementability on the home card

Angle (the brief's CCEN2 row): can each EN design be coded directly, fit a 24 GB card with headroom, read its inputs validly, learn what it says across gaps, keep its gradients alive, and be trained in the time the operator has? Is EN1's harness part sufficient, fair and consistent with EN2–EN6 as they were actually filed?

Terms are CCEM2's:
- **Data-centre** = A100-80G-class GPU-hours.
- **Home** = one 24 GB RTX 3090/4090-class card; home hours = data-centre × κ, with κ = 1.3 / 1.6 / 2.0 (1.6 central) unless a block carries its own κ.
- **Days** = home hours ÷ 24.
- **The memory rule** (v8/v9): reserved headroom ≥ 1.8 GiB with a display, ≥ 2.0 headless; reserved = allocated × 1.15 until `mem.reserved` measures it.

Every figure here is my arithmetic on the files as written. Private checks are in /tmp/claude-0/CCEN2/ (a.py for the memory rows and the padded-bucket factor, b.py for the sets); they are not evidence. No data was opened. training/data/README.md and the loader were read for shapes in earlier rounds; nothing new was needed.

---

## 0. Counts first: each design against its EM parent

These are the designers' own counts on CCEH1's script. I checked that each file states its convention and that the parent figure it quotes matches the EM file and CCEM1's recount. I did not re-run the script; CCEN1 re-derives the counts.

| Design | Equations | Tokens (main form) | EM parent | Change |
|---|---|---|---|---|
| EN1 code base v9 (+ harness v13, exempt) | 3 per setting (2 in the chain primary) | 2,963 over 28 blocks | EM1 2,963 | **identical (0 %)** |
| EN2 Principle 3 final | 3 | strong 485; complete 595 (S: 404 / 514) | EM2 485 / 595 | **identical (0 %)** |
| EN3 J-ae final | 3 per setting | **J-ae′ 892**; H′ 741; J-ta′ 691 | EM3 AE 790; H 729; CCEM1's J-ta 666 | **longer**: +12.9 % (J-ae′), +1.6 % (H′), +3.8 % (J-ta′) |
| EN4 body on the absence clock | 3 | **J-b2 strong 624**; J-b1 strong 437; weak rows unchanged | EM4 638; 451 | **shorter**: −2.2 %, −3.1 % |
| EN5 path final | 3 | **303**; J-p1 456; J-p2 332 / 420 | EM5 298; 451 | **longer**: +1.7 % |
| EN6 test-time memory final | 3 | **353**; `complete` (J-tp) 563; arm `step_order = seq` 385 | EM6 341; 551 | **longer**: +3.5 %, +2.2 % |

- **None is out.** Every design is still at most three lines, learned and unnamed.
- **The trend is now small.** Three designs grew by 1.6–12.9 %, one shrank, and two stayed the same length. All the growth comes from repairs that are now displayed (EN3: EM4's body line, the bounded gate, the clamped draw; EN5: the lived-change write moved last; EN6: the residual named).
- **Items kept out of a display, for CCEN1 to rule on:**
  - EN4 keeps Δt^b (+20–33 tokens) and the birth reset (+31) out of the display, as schedule facts and initial conditions.
  - EN3 inherits the same choice.
  - EN6's `step_order = seq` (385 tokens) is an engineering arm that EN6 itself predicts the ladder will adopt (§6). If it is adopted, the line the run actually uses is the 385-token one, so its count should be quoted beside the 353.
- **On this angle, tokens are not cost.** EN3's +102 tokens add no learned parameter. EN6's +12 tokens add nothing. EN2's zero-token change, fp32 through the generator, is the one repair this round with a real compute price (§2).

---

## 1. EN1: can v9 be coded directly with every hosted setting?

### Strongest form
v9 changes no displayed symbol, and every repair the EM critics asked for has a named slot, flag and test:
- W3′ per target is one function, `p3.mask_him`.
- There is one name per function, with aliases.
- `nest.el1` is split, so phase 0a imports no 0b code. `harness.phase_imports` is a static check of this.
- There is one LayerNorm rule under any mask.
- Every hosted pair has a named memory condition.
- Every bound at "off" is judged on flagged moments.
- The slot ratio uses a shrinkage blend.

The 30-line `map_step` is coherent, and every branch is on a run-level flag. **The map family, C/slot's first full run, and phase 0a can be coded today from EN1 alone.** That was the point of the staged phase 0, and it holds.

### Verdict on "every hosted setting"
**Not yet, for a reason EN1 states itself.** EN1 was written in parallel with EN2–EN6, hosted each at the EM owner's figures, and marked the EN items [P-ENn]. Now that the EN files exist, I checked every [P-ENn] slot against what the owner actually filed. Fourteen items do not match. Most are names. Three change code paths (items 1, 4 and 8 below), and one changes a memory row (§1.2).

None changes an equation. All of them belong in a v9.1, not in a new round of design.

### 1.1 Interface items: v9 as filed against EN2–EN6 as filed (the v9.1 list)

| # | Item | v9 (EN1) | Owner as filed | Repair for v9.1 |
|---|---|---|---|---|
| 1 | **D19: where his reference comes from** in the keep statistic under `strong` | R(his recorded frame at t + 0.1) against **R(forecast of him)**. `keep_fc ∈ {code_her, code_his}`, with `code_her` bundled into the live form as "passing `p3.her_state`" | EN2 W3′.2: R(Y•_{t+0.1}) − R(Y•_t), **persistence in her body's coordinates**, standardised by a running per-dimension RMS ŝ that starts at `R.step_rms`. The forecast form is evaluation only (D19-e) | **Take EN2's form; retire `keep_fc`.** EN1's `code_her` also fails the pinned-door test. Under `strong`, μ•(0.1 s) = L G_τ o• ⊕ D_θ(code°, …), and o• is the attention mix of **his raw stored rows**. Masking his blocks inside Π (code°) does not remove the linear term L G_τ o•, so his raw stored futures still reach her keep flag. This is EN2's argument applied to code° as well as code•. EN2's form also needs **no extra R pass** (the readings are cached from the key), whereas EN1 budgets one (≈ 0.15 M MACs) |
| 2 | **Keep-statistic vocabulary** | `keep_ch ∈ {all, hers_R, hers}` as the bundle; `keep_stat_rows` an alias of `keep_ch` | EN2: bundle `keep_stat ∈ {all, hers_reading, hers}`, expanding to **`keep_ch` = a channel set** (HER_CH / ALL_CH) and `keep_his ∈ {raw, reading, none}`. EN6: `keep_stat_rows ∈ {through_R, hers, all}` | **The same name now has two types.** EN1's `keep_ch` is a bundle; EN2's `keep_ch` is a channel set. Canonical: EN2's `keep_stat` bundle with its two fine fields. `hers_R`, `through_R` and `keep_stat_rows` become aliases. `names.aliases` is extended to check that alias and canonical have the same type and value set, not only the same object |
| 3 | Masked LN flag and test | `norm_mask ∈ {full, masked}`; `norm.masked_ln` | EN2: `ln_mask`; `p3.ln_unmasked`. EN6's forward calls plain `LN(build_x(...))` | One flag and one test; aliases. **EN6's line 8 must call `mLN(·, live_mask)`**, or under `strong` his zeroed summary slots shift her LN statistics: the defect v9-4 was written to remove |
| 4 | **Decode precision** | fp32 for **G_k's last layer** only (v9-10) | EN2 §2.2: **`decode_prec = all_fp32`** (G in fp32 end to end). `last_fp32` is an arm admitted only by `decode.var_train_precision`. EN2's toy shows the last layer alone leaves a relative error of 4.5·10⁻² at a 1 % module spread | Host `decode_prec ∈ {all_fp32, last_fp32}`. **State its scope:** the variance path of R† (`complete`'s his blocks, the read-scale decomposition). Means (the body's ĝ, the act's a) stay on the precision the owner states. Re-run the memory rows (§1.2) |
| 5 | `rdag_jac` | {z0, oz}, "chosen by EN2" | EN2: J_k(z₀) in training; J_k(o^z) only as the evaluation `decode.jac_gap` | Fixed at z0; `oz` is evaluation only |
| 6 | Body-map flag | `body_map ∈ {rdr, reading}`; test path `asym` | EN4: `{rdagger, reading}`; test path `body_seats = em4`. Filed form: R†∘R on both seats | Aliases. `rdr` ≡ `rdagger` is the hosted form (EN3 takes the same) |
| 7 | `read_at` enum | {prior, delta0_zero, w0} | EN3: {current, delta0_zero, prior, w0} | Add `current` (the identity argument; the bit-for-bit test path) |
| 8 | **Path numerics** | `path_fp32_smax ∈ {3, 6}`; a **2 %** route-share trigger; an fp64 bucket of **8 streams**; ŝ at birth with a lower bound of 10⁻³ and a "factor 2" test | EN5: fp32 buckets **{3, 6, 8}**; fp64 at s ∈ {16, 32}, degree 12; **K = 32 frame-steps per 3,200, padded**, plus a spill call; a **0.5 % cap**; a closed-form absence step under "only fades"; ŝ²_pop as an EMA with a half-life of 200 optimiser steps, floored at 10⁻¹²; `path.s_birth` bit for bit, `path.s_birth_ratio` within a factor 4 | Take EN5's I1–I14 whole, and replace the B.3 step-10 text "with the 2 % route-share trigger". **Price the padded bucket correctly** (§5) |
| 9 | **`ttt` shrink rule** | `ttt_shrink` with x set at the gate from the log; `ttt_order = sequential` | EN6: **x = 1 %, fixed now**; `step_order ∈ {joint, seq}`; a three-rung ladder (seq; ε_a halved at most twice; `block_bound`); a **raise path** for the bite at "off", with precedence (stability first); the ratio log at +4 % run time on every run | Take EN6 §11 whole. Freeze 2's "the shrink rule's x" becomes "the adopted rung, ε_a and τ". `ttt_order` becomes an alias of `step_order` |
| 10 | J-ae′ count and figure | 844 (CCEM1), ≈ 950 (CCEM2/3) | EN3: **892** | Quote 892 (H′ 741, J-ta′ 691) |
| 11 | J-b2 count | "624 or 590" | EN4: **624** filed; `reading` contrast **602** | Quote 624 / 602 |
| 12 | `ttt` count | 352 / 562 (CCEM1) | EN6: **353 / 563**, seq 385 | Quote the owner's figures; seq 385 beside them |
| 13 | **The Principle-3 grid** | covering design (≈ 40–60 cells) on every change; the full grid (≈ 800 cells) once per hash | EN2: **the 800 cells are values of u, one per stream, so the whole grid is 13 batches of 64 under one compile per (`p3_form`, `k4_phase`, host)**; a covering design only for factors a host compiles in | Take EN2's batching. It makes the full grid cheap enough to run on every change. Keep the covering design only for compile-time factors. `p3.her_state` takes EN2's **pinned door** (`pin_reading`) as its definition |
| 14 | EN4's own requests | `tree_where(inp.reset, …)` per step | EN4 I-5: `comp_add`/`lin_scan` **with a reset argument and z_reset**; I-8: birth bits carried into the window buffer; I-17: ≈ 240 MB of host memory for the probe streams | Add the reset argument to `lin_scan` (one `where` per step, already written in EN4's helper note). Birth bits go into the buffer tuple |

**Two input-validity defects found in the owners' forward passes** (both are code, not equations):
- **EN5 line 4:** `phi = … W.R(f[:, 1]) …` calls R on his cleaned frame **without its validity or K4 mask**. R(y, v) weights every channel by v. Called without v, an absent face's zeros would be read as values: the defect v8's `inputs.clean` rule exists to prevent. **Repair:** `W.R(f[:, 1], v[:, 1] * W.k4mask(u))`, and add `data.invalid_invariant` on the path family's R call.
- **EN6 line 8:** plain LN under `strong` (item 3).

### 1.2 Memory per hosted pair under the 1.8 GiB rule, with EN2's fp32 decode

v9's §3.3 table holds for every row **except those that run `complete` with EN2's `all_fp32`**. EN2 §7 prices the fp32 G activations at +0.45–1.0 GiB allocated at B = 64 (store off, C host). I scale that increment as 0.15 + 0.85 × B/64 and the rest of the row by v9's own 0.15 + 0.85 × B/48 rule (a.py).

| Pair | v9's named condition | Headroom in v9 | With `all_fp32` | Verdict and repair |
|---|---|---|---|---|
| **A0 + `complete`** | headless at B = 48 (fallback B = 40 with a display) | ≈ 2.4 headless | **1.5–2.0 headless at B = 48: fails the ≥ 2.0 headless rule.** With a display: 0.5–1.0 | **Repair:** B = 44 with a display (2.05–2.5), or the labelled fallback B = 40 with a display (3.6–4.0). If v9 wants to keep B = 48 for pairing with A0 by stream, recompute R†'s decode in the backward pass (activation checkpointing on G only), which returns most of the +0.45–1.0 GiB. Or keep B = 48 headless only if `last_fp32` passes its test. EN2's own I15 already writes "headless at B = 48 or B = 40 with a display"; on EN2's own figures only the second passes |
| C, `key = inverse` + acts + `complete`, store on | B = 48 with a display | ≈ 5.4 | ≈ 4.5–5.0 | pass |
| C `complete`, store on | as v8 | ≥ 3.2 | EN2: ≤ 19.8 reserved, **≥ 2.7** | pass |
| J-ae′ stage B (chain m = 6) at `complete` | B = 64 (EN3 books `strong` runs) | ≥ 3.1 | **≈ 1.9** at the upper estimate | pass, at the line. **Repair** if J-ae′ `complete` is ever booked: name B = 56 or headless; `mem.reserved` decides |
| Chain m = 8 + body | B = 40 with a display | ≈ 4.5 | not affected | pass (not offered) |
| H′ store on | B = 48 with a display | **EN1 ≈ 5.9; EN3 ≈ 4.6** | — | Both pass. The 1.3 GiB difference comes from the scaling assumption (EN1 has 85 % of the peak scaling with B, EN3 60 %). **Repair:** one scaling rule in v13 until `mem.reserved` replaces it; EN3's is the conservative one |
| J-b2; J-ae′ `strong`; J-p2; path; `ttt` (all rows, `seq` included); J-ta′ | as filed | ≥ 4.2; ≥ 3.1; ≥ 4.1; ≥ 7.7; ≥ 7.5; ≥ 7.0 | unchanged (no `complete`) | pass |

**B = 40 fallbacks:** every B = 40 row in v9 still passes with a display (3.6–4.9 GiB), EN2's fp32 included. Each is labelled "batch differs; paired by seed only", which is the right label. The rule for any cell run at a smaller batch than its baseline is to report its loss **beside** the baseline, never inside a Rule A comparison. v13 should say this once, in B.6.

### 1.3 Is the harness sufficient, fair and consistent?

- **Sufficient:** yes, for the first wave. Phase 0a, freeze 1, the run order and the cut rule are complete and need no EN item.
- **Consistent with the files as written:** not yet. Items 1–14 above, and B.1/B.2's prices are EM prices (§8 re-sums them on the EN files).
- **Fair, with one repair: per-block κ.** v13 already carries κ_chain for chain runs and EN5's M(p) for path runs. EN2's fp32 decode adds a third kind of block whose κ may sit **below** 1:
  - fp32 non-tensor throughput is 19.5 TFLOP/s on an A100, against about 36 on a 3090 and 83 on a 4090 (vendor peaks, from memory);
  - bf16 tensor throughput favours the A100 by 2–9×.

  A step dominated by fp32 work outside autocast, with TF32 off (the map family's own lines, R†'s decode at `all_fp32`), is therefore priced with the wrong sign of κ if one central 1.6 is used. It is not too low; it may be too high. The bandwidth-bound small recurrent kernels push κ back toward 2.
  
  **Repair:** `perf.card_timing` reports κ̂ per block type (bf16 MLP, fp32 recurrence, fp32 decode, fp64 exponential), and the table prices sets per block. Until then, quote home figures at all three κ and say that per-block κ̂ replaces them.

---

## 2. EN2: Principle 3 final

### Strongest form
EN2 makes no equation change. It contributes:
- one strong-form function (W3′ per target);
- a keep statistic under `strong` that is **admissible by construction**: his 0.1-s step in her body's coordinates against persistence, from readings the key already computes, with no new R pass and 48 floats of tracker state;
- a defining test that is exact and bit-identical (the pinned door);
- the 800-cell grid batched as u-streams.

On this angle it is the most implementable piece of the round.

### All-fp32 generator decode: the cost, checked
- **What it costs:** `complete`'s R† on his 14 blocks is about 2.8 M MACs per stream-step. At B = 64 and L = 600 that is about 0.86 TFLOP per optimiser step (forward and recompute plus backward, ×4). That is about 40 % of the C host's fp32 work.
- **EN2's step factor of 1.4–1.9 for `complete` (central 1.6) is consistent** with that share on both classes. On the A100 it is FLOP-bound at 19.5 TFLOP/s in fp32. On home cards it is closer to bandwidth-bound.
- **EN2's lean price is +1.1 against EM2** (+0.8 for the fp32 decode, +0.05 for the grid, +0.3 for the evaluations): 22.5 gross, **20.75 on v13's footing** (net of R and phase 0b).
- **Objection.** The +0.8 is priced at one κ. The fp32 decode is the block whose home/data-centre ratio is most uncertain (§1.3): 0.5 if FLOP-bound on a 4090, about 2 if bandwidth-bound.
  **Repair:** `perf.card_timing` times `decode(prec = all_fp32)` at the first `complete` gate, and its κ̂_dec prices `complete`'s gate and full runs. If `last_fp32` passes `decode.var_train_precision` on the gate checkpoint, most of the +0.8 returns, as EN2 says.
- **Memory:** A0 + `complete` (§1.2).

### Gradient flow and stability
- code° and code• share Π and VIB. Her targets' gradient reaches Π through code°, his through code•, and VIB's KL is averaged. Nothing is starved, and no gradient crosses the mask in code°.
- The keep statistic carries no gradient.
- **ŝ (D19's running RMS)** starts at the population `R.step_rms`, is floored at ¼ of it, and is frozen on gaps. So the first moments of a life give finite flags, and the floor stops a still partner from making every small move "singular". Correct as written.

### Across gaps
- Stateless. D19's c• = 0 on the step that spans a gap, so the flag adds no Δt-shaped quantity.
- Learns nothing about Δt, as it should (labelled by the synthetic gap law).

### Input validity
D19 counts his part only when both frames are valid **with the same validity pattern**. A face appearing or vanishing is not counted as movement. This is the right rule and is cheap.

### Objection: the flag's share is quietly reweighted under `strong`
- c•_t is his valid channel count (up to 65), while m•_t is a mean over 48 reading dimensions. At full validity his part weighs as much as hers, as under `weak`.
- But the variance of a 48-dimensional standardised step and of 65 standardised forecast residuals differ. So the flag's rate of "his moments" changes between rows by construction, not by learning.
- **Repair:** log the share of flagged moments carried mainly by his part, per row (EN2's flag-agreement rates nearly do this). Do not reweight: the flag is a harness quantity, and its meaning per row is already labelled.

---

## 3. EN3: J-ae final (J-ae′; H′; J-ta′ priced)

### Strongest form
- Her acts are trained on her recorded frames through a body that is seat-symmetric and typed in all four slot-seat pairs.
- The scheduled-sampling frame now uses a **fresh truncated draw**, so the context finally sees its own latent errors (CCEM2's objection 1, repaired).
- The implied draw is clamped, and its moments are logged.
- Generated frames never reach ζ.
- ϑ_N is read only at the need-free twin.
- Memory: ≥ 3.1 GiB with a display for stage B (≈ 1.9 if `complete`, §1.2); J-ta′ has ≥ 7.0 GiB.

### Gradient flow
- L_self trains only the act head (r̆ under sg); the host trains only on L_total.
- The scheduled-sampling frame is generated under `no_grad`, so scheduled sampling never backpropagates through a generated frame. That is standard (Bengio et al. 2015), and correct here because loss targets are always recorded frames.
- The EMA copy (0.999) trails by about a quarter epoch at B = 64, L = 600. Acceptable, and its drift is logged.

### Objection 1: his partner slot is fed inputs his seat never trained on
- θ_b trains on her seat only (`seat_detach`). Her "other" slot is fed convex readings of him.
- His "other" slot is fed her **typed** reading ĝ(e°), an affine combination with negative weights whenever ϑ < 1, bounded by 3B_G. So his-seat ζ¹ runs MLP_b off its training distribution, by an amount that grows as ϑ falls. That is a smaller version of the defect CCEM1 found in EM4.
- **Repair (no equation):**
  - `body.partner_negmass` (already logged) becomes a **gate alive check**: the share of frames with negative mass > 0.05, and the median |negative mass|, per ϑ level.
  - Plus a coverage log: the share of ĝ(e°) entries outside the per-dimension range MLP_b's other slot saw on her seat.
  - If coverage fails at ϑ = 0, print the typed-slot results at that ϑ with the label "his modelled body read outside its training range". Drawing ϑ is not restricted (that would decide a switch).

### Objection 2: the J-b2′ checkpoint price on sets without the chain
- EN3 §9.3 books J-ae′ on CCEM1's B′ as 6.1 + **9.0** (EM4's adder).
- EN4 §7.3 says the adder (9.2) holds **only on a set that already runs the chain primary**. Without it, J-b2 needs the chain primary as its baseline: **17.2**.
- **Repair:** on a set without the chain, J-ae′ costs 6.1 + 17.2 = **23.3** gross (22.85 net of phase 0b), not 15.1. On a set with the chain (CCEM3's), it is 6.1 + 9.2.

### Budget, re-checked (EN3's own figures)
| Block | Value |
|---|---|
| J-ae′ lean adder | 6.1 (5.65 net) |
| J-ae′ full | 23.7 |
| H′ lean | 9.6 (9.15 net) |
| J-ta′ lean | 8.3 (7.85 net), on a set with EN6's checkpoint |

The arithmetic inside each row is correct.

### Across gaps
- The act ring is masked at a gap.
- The body relaxes over κ_u(Δ) under "moves" and is held under "only fades", with one draw per life for chain, body and act ring.
- What is learned across a gap is only the rates, and only within the 300-s window (EN4).
- **Nothing in the act head learns from gaps.**

### Implementability
EN3's forward pass is ≤ 30 lines and calls v9's names. With items 7 and 10 of §1.1 applied, it codes against v9.1 unchanged.

---

## 4. EN4: body variables on the absence clock

### Strongest form
- One map (R†∘R) on both seats, with equal widths in the strong and weak rows.
- A reset mask at a life's birth in the scan, the carry, the window buffer and the ring.
- The body's step on the operator's clock.
- An affine associative scan whose rates come from one batched MLP call over 3,600 records per chunk.
- Alive conditions per variable measured on held-out real streams.

It is shorter than EM4 and adds no state.

### The +9 % step cost, checked
- **Arithmetic:**
  - R and R†'s mean on both frames: 0.7 M MACs, forward only, detached, buffered.
  - MLP_b recomputed over the window: about 6 × 72 k × 3 ≈ 1.3 M per chunk frame.
  - Total: about 2 M against the chain's 16–19 M × 3 forward and backward.
  - That is **≈ 4 % of FLOPs**.
- EN4's +9 % therefore leaves room for the 3,000-record scan's kernel overhead, which on a home card is latency-bound. **The figure is a fair upper estimate.**
- **Repair (pricing only):**
  - `perf.card_timing` reports the body's share separately.
  - If R†'s mean runs under EN2's `all_fp32` (EN2's I1 lists "body input" among the decode's callers), add ≤ 2 % on a 3090 and about 0 on a 4090.
  - State in v9.1 which precision the body's ĝ uses. fp32 is the one-code-path choice: ĝ feeds an fp32 MLP_b and is buffered in fp16 anyway.

### Memory
- ≥ 4.2 GiB with a display for J-b2 (+0.35–0.4 for the body).
- J-b2 at chain m = 8 is not offered.
- Correct.

### Gradient flow
- The rates are in log space between r_lo and r_b. The leak gradient on the ramp keeps satiated variables alive in training.
- The scan's reset cuts both carry and gradient (`body.reset_birth` checks the gradient too).
- k̂·L_b is printed per variable, with three labels: rates slower than about 10 minutes are set by initialisation and r_lo, not trained. **This is the honest limit of a 300-s window on Seamless**, as CCEM2 found. Interactions average 160–282 s, so most windows span one interaction plus a gap.

### Across gaps
The rates and the carry are learned from gaps inside the window. The shape over longer gaps is set by construction (labelled).

### Objection: the staleness probe replays from birth in fp64 on four probe streams
- About 240 MB of host memory, at evaluation time only. Harmless, but EN1 does not yet host it (§1.1 item 14).
- **Repair:** host it as an evaluation hook, off the training step.

### Budget, re-checked
| Block | Data-centre (central) |
|---|---|
| Lean | 19.2 (18.8 net of phase 0b) |
| Adder with the chain in the set | 9.2 |
| Without the chain | 17.2 |
| Full | 43 |

The arithmetic inside each row is correct.

---

## 5. EN5: time as a path, final

### Strongest form
- The clock's fixed point is bounded (a_c = π(Λ̂ − ϖS)ẑ_c).
- The lived change is a path length, so it is linear in a moment's size.
- fp32 runs to s ≤ 8, so most frames never reach fp64.
- The "only fades" absence step is in closed form.
- The running scale is born at a population buffer.
- The fp64 price is finally stated in home terms with a cap.

Of all the families, EN5 is the one whose gap behaviour does not depend on a window: its transfer is exact for any Δt.

### Objection 1 (serious for the home price): the padded bucket makes the fp64 cost a step function, not linear in p
- EN5's M(p) = 1 + f_exp[p(ρ − 1) + g + b] assumes the routed frames cost ρ each. But the fp64 call has **fixed capacity K = 32 frame-steps per 3,200, padded**. Once one frame of a segment routes, all 32 slots are computed.
- At p = 0.1 %, P(at least one routed frame per segment) = 1 − e^{−3.2} ≈ 0.96. So almost every segment pays the full K = 32 call. That is a padded share of **1 % at any p between about 0.05 % and 1 %**.
- The honest home factor is therefore EN5's own **1 % row, M ≈ 1.17–1.82**, not 1.03–1.16 (at p = 0.1 %) or 1.10–1.45 (at the cap).
- On EN5's figures, the exponential blocks' home base is about 72 h. So the home lean at κ 1.6 is **≈ 116 h (≈ 4.8 days)** at any p up to the cap, against EN5's 87–100 h.
- **Repair (engineering, no equation):**
  - The generators G = Σ_k ΔX^k A_k depend on the inputs and parameters only, not on z. So the exponentials of a whole 600-frame chunk can be computed before the scan.
  - Route over the **chunk** (38,400 frame-steps), with fp64 buckets compiled at K ∈ {32, 64, 128, 256} and chosen by the count. The padded share is then between p and 2p.
  - M(p) becomes 1 + f_exp[p_eff(ρ − 1) + g + b] with p_eff ≤ 2p. At the 0.5 % cap that is still the 1 % row in the worst case; at 0.1 % it is ≤ 1.04–1.30.
  - `expm.route_share` reports both p and p_eff.
  - The memory cost is negligible (≤ 0.5 GB at K = 256).

### Objection 2: ŝ²_pop's value before the first optimiser step is unstated
- The buffer is an EMA updated after each step and floored at 10⁻¹². If it starts at 0 or at the floor, every birth in the first step reads z ⊘ 10⁻⁶. That is the defect §5 repairs, one step late, and in a step whose gradient enters AdamW's moment estimates.
- **Repair:** initialise ŝ²_pop from one `no_grad` forward on the first batch (the per-head mean of ‖z_h‖²/n at z₀ and the first frames), with the floor kept. Add `path.s_pop_init`.
- Separately, `path.s_birth` is written two ways (EN1: lower bound 10⁻³ and a factor 2; EN5: bit for bit, plus `s_birth_ratio` within a factor 4). **Take EN5's** (§1.1 item 8).

### Objection 3: the lived-change norm has a unit-norm gradient at small u
- ‖W_q u‖ has gradient W_qᵀu/‖W_q u‖, which does not shrink as the movement goes to zero. So near-still frames contribute full-size gradient directions to W_q.
- This is not unstable (the value is continuous), but the gradient on that channel is noisy.
- **Repair:** log the share of frames with ‖W_q u‖ below 10⁻³ of its median. If that share is large, the smoothed form √(‖·‖² + ε²) − ε (+7 tokens, which EN5 has already priced) is an engineering arm, chosen by the alive rule, never by loss.

### Input validity
The R call without v (§1.1). Otherwise correct: NaN f0 and absent faces become v = 0, and the validity time is per group.

### fp64 share cap
The 0.5 % cap is right as a stop rule, with the monitor and the stop at 10⁴ steps. The cap does not bound the cost until the bucket is count-sized (Objection 1).

### Memory
- ≥ 7.7 GiB.
- With chunk-level buckets: ≥ 7.2 GiB.

### Budget
| Block | Data-centre (central) |
|---|---|
| Lean | 51.1 (50.2 net) |
| Lean without the long run | 34.7 (33.8 net) |
| J-p2 | ≈ 8 |
| J-p1 | 18.3 |

The data-centre column is correct. The home column needs Objection 1's correction.

### Across gaps
- Only the boundary transfer and the clock write are learned. The transfer is exact for any Δt the law draws.
- ŝ is frozen over a gap.
- Under the synthetic gap law only the carry is scored (labelled).

---

## 6. EN6: test-time memory, final

### Strongest form
- A memory written at test time per person, with a Gauss–Newton/Cauchy step that is non-expansive before the box.
- A cheap actual-ratio log.
- A stability-first ladder written before any run, and a raise path for the bite at "off".
- No fp64, no fused kernel, and **≥ 7.5 GiB of headroom on every row**.

On this angle it is the cheapest and most robust new field.

### The ladder's cost, checked
- **What EN6 books:** the ladder as contingent, ≤ +1.7 data-centre on the lean (three screens at 0.07, one re-gate at 0.99, and seq's +3 % on later runs).
- **What EN6 predicts in §4.3:**
  - at ε_a = 1, B-trust binds on most flagged moments;
  - raising ε_a in the joint form fails R-ratio;
  - "the ladder is therefore likely to end at (2s) with ε_a ≥ 4".
- That path is not one re-gate. It is:
  - shrink rule → seq (one re-gate);
  - raise to ε_a = 2 (one re-gate);
  - raise to 4 (one re-gate).
- **Expected cost on EN6's own prediction:** about 3 × 0.99 + 0.4 of screens + seq's 0.45 ≈ **+3.8**. The lean becomes **≈ 25.5 gross (≈ 25.0 net)**, not 21.7.
- **Repair:**
  - Book the predicted path as the central figure, with "if the ladder does not fire" as the low end.
  - Or let one re-gate test the whole raise path. Each raise is screened offline on the same checkpoint (T9), and only the final setting is re-gated. That gives one re-gate (≈ +1.7) at the cost of screening a model trained under a different ε_a. That is acceptable for a numerics constant, but label it.

### Objection: R-ratio's 1 % threshold on 1,000 flagged moments is too noisy to decide a rung
- At a true rate of 1 %, 1,000 moments give about 10 events. The 95 % interval is about 0.5–1.8 %, so the rule's pass or fail is close to a coin flip near the threshold.
- **Repair:**
  - Raise the floor to 5,000 flagged moments per person. The evaluation pass already extends over validation lives until it reaches the floor, at a few minutes' cost.
  - Decide on the Wilson upper bound: pass if the bound is ≤ 1.5 %, fail if the lower bound is > 1 %, otherwise extend the sample.
  - This is engineering, written before any run, and reads no loss.

### Residual-ratio log
- +11 % of MACs, +4 % run time.
- Under seq the post-(p, 1) forward is reused, so it is free there.
- Booked in EN6's 21.7. v13 should carry it, because EN1's EM-based price omits it.

### Gradient flow
- The outer backward is first-order through the closed forms (no `create_graph`); `ttt.jac_norm` ≤ 1.05 is its alive check, with `alpha_grad = stop` as the fallback.
- Softplus rates are fine.
- The trust scale s^p = min(1, ·) has zero gradient where it binds, and on EN6's own prediction it binds on most flagged moments. **So on large moments the step heads η̄ get no gradient from those moments.** That is the G5 side of the bite, seen from training.
- **Repair:** log the share of η̄'s gradient mass from steps where s^p < 1, per person, beside the bite shares. No change to the step.

### Across gaps
- Large-Δt gap steps give gradient to slow λ.
- The flat optimum pushes λ toward carry, whose shape is set by construction (labelled by the synthetic gap law).
- The floor columns are printed.

### Implementability
- The 30-line forward pass codes against v9.1 once `mLN` (§1.1 item 3) and the keep vocabulary (item 2) are applied.
- `singular.py` per person and the four step heads are in EN6 §11.1. Their EN1 slots exist.

### Budget, re-checked
| Block | Data-centre (central) |
|---|---|
| Lean | 21.7 (21.2 net), ≈ 25 with the predicted ladder |
| Full | 51.3 |
| J-tp | inside the lean |

---

## 7. Most promising and boldest

- **Most promising: EN6.** On this angle it is the cheapest new field to run at home:
  - ≥ 7.5 GiB of headroom on every row;
  - no fp64;
  - its stability rules are written before any run, with only engineering constants;
  - its per-person split plus W3′ per target closes the r10 route at no memory cost;
  - J-ta′ gives it an act head at ≈ 7.9 more without a new host checkpoint.

  v9.1 (EN1 + EN2) stays the anchor every design runs on, and the first full run (C/slot) needs nothing from this round.
- **Boldest: EN3 (J-ae′).** It is the only design that trains what she does next through a body read in her own coordinates on both seats, with a twin that prices what need adds without deciding ϑ_N. The fresh-draw repair makes its exposure-bias claim testable. EN5 is the runner-up: an exact path whose cost on a home card is now stated (once the bucket is count-sized).

---

## 8. Joins and special cases (each ≤ 3 equations)

| Join or special case | Lines | Tokens | Home-card status |
|---|---|---|---|
| **J-ta′** = EN3's act head on EN6 | (1·ta′), (2′), (3·ta′) | 691 (EN3) | ≥ 7.0 GiB; lean 7.85 net on a set with EN6. **The cheapest act route on this angle** |
| **J-tp** = EN6 `complete` (EL6 × EL2) | 3 | 563 | ≥ 7.7 GiB; must book `per_target` (it does) and EN2's `all_fp32` R† (§1.2: still ≥ 7 GiB) |
| **J-ae′** = EN3 on EN4's body in the chain | 3 | 892 | ≥ 3.1 GiB (`strong`); ≈ 1.9 at `complete`; needs the chain primary in the set |
| J-b2 on lived time = EN5's (1·ch-p) + EN4's (1·b) + (3·b) | 3 | ≈ 640 (my estimate; EN4 §5.5 names it, uncounted) | no fp64 (Metzler chain path); memory ≈ J-p2 + body ≈ ≥ 3.7 GiB |
| J-ae′ on lived time (CCEM3's join 3) | 3 | ≈ 910 (estimate) | ≈ 2.3 GiB with a display (EN1); passes |
| EN2's strong form ≡ EK4's join ≡ v9's (3·i) with W3′ | — | 485 | **Special case**, not a join: same lines, per-target masks |
| EN4's J-b2 ⊃ v9's chain primary (body off) | — | — | **Special case**, pinned by `body.nest_chain` |
| EN6 `f = linear`, `inner = fixed` ≈ v9's S | — | — | **Special case within tolerance only** (`ttt.linear_is_S` logged, never claimed) |
| Path-addressed `ttt` (EL5 × EM6) | — | — | Left open by EN5; admissible only if EN6's line (1) folds into (2); not priced |
| Refused joins of earlier rounds | — | — | stay refused; nothing in EN changes their reasons |

---

## 9. The sets re-summed on the EN files (both columns; none ranked)

**Footing:** v13's (R once, H\*_gate once, owners' phase 0 inside H10, v9's tests 0.3). The EN owners' figures net of their phase 0:

| Block | Figure |
|---|---|
| EN2 lean | **20.75** (EM2 19.7) |
| EN6 lean | **21.2** (EM6 20.35); **22.9** with EN6's contingent ladder; ≈ 25.0 on EN6's own prediction (§6) |
| EN3 J-ae′ adder | **5.65** (EM3 AE 5.0) |
| EN4 adder with the chain in the set | **9.2** (EM4 9.0) |
| EN5 lean | **50.2**; without the long run **33.8** (EM5 47.6 / 31.7) |

Arithmetic in b.py, private, not evidence.

| Set (critic's round; not a ranking) | Data-centre central | Data-centre days | Home central at κ 1.3 / 1.6 / 2.0 (h) | Home days at κ 1.3 / 1.6 / 2.0 | On EN1's (EM) footing |
|---|---|---|---|---|---|
| CCEM1 A′ = CCEM2 = CCEL1 A (map family + EH2, EN2 lean, EK2 coupling lean) | **198.2** | 8.3 | 258 / 317 / 396 | 10.7 / **13.2** / 16.5 | 197.1 |
| CCEM1 B′ = CCEM2 3′ = CCEL1 B (EN6 lean for the coupling) | **188.8** | 7.9 | 245 / 302 / 378 | 10.2 / **12.6** / 15.7 | 186.9 |
| the same with EN6's contingent ladder | 190.5 | 7.9 | 248 / 305 / 381 | 10.3 / 12.7 / 15.9 | — |
| the same with the ladder as EN6 predicts it (§6) | ≈ 192.6 | 8.0 | 250 / 308 / 385 | 10.4 / 12.8 / 16.1 | — |
| B′ with g3 | **192.7** | 8.0 | 251 / 308 / 385 | 10.4 / **12.8** / 16.1 | 190.8 |
| CCEM3 (chain lean, EN4 adder, EN3 J-ae′ adder; coupling and events gates) | **221.4** | 9.2 | 288 / 354 / 443 | 12.0 / **14.8** / 18.4 | 219.5 |
| CCEM3 without the AE adder | **215.8** | 9.0 | 280 / 345 / 432 | 11.7 / **14.4** / 18.0 | 214.5 |

- **The EN repairs add +1.1 to +1.9 data-centre hours per set**, about 0.07–0.12 home days at κ 1.6. No set changes by more than 1 %.
- Sets with chain blocks are slightly low at κ 1.6 (κ_chain 1.75, as v13 notes).
- Sets with `complete` runs carry an unknown κ_dec (§1.3).
- **No order changes.** The cut rule counts picks, not prices.

---

## 10. Designs proposed for training on the home desktop (from all rounds since EA)

These are prices and a proposal, not a decision. The final training set is the operator's, and no set above is ranked.

| # | Design | Data-centre central (low–high) | Home h at κ 1.3 / 1.6 / 2.0 | Home days at κ 1.3 / 1.6 / 2.0 |
|---|---|---|---|---|
| 1 | **v9.1 map family (S, C, C/slot; store gated; blind cells) with EH2, the events gates, R, H\*_gate, H10, E₃′ and v9's tests**: the anchor, and the run with the most evidence behind it | **146.85** | 191 / 235 / 294 | 8.0 / **9.8** / 12.2 |
| 2 | **EN2's lean** (three rows on one frozen R: weak; strong with W3′ per target and D19 by persistence; `complete` beside it, labelled broader; `all_fp32` decode) | **20.75** (≈ 14.4–28.2) | 27 / 33 / 42 | 1.1 / **1.4** / 1.7 |
| 3 | **EN6's lean** (`ttt_split = person`, strong W3′; `f = linear` and `inner = fixed` as arms; J-tp at the gate) | **21.2** (≈ 14.6–29.7); 22.9 with the contingent ladder; ≈ 25.0 on EN6's prediction | 28 / 34 / 42 (30 / 37 / 46 with the ladder) | 1.15 / **1.4** / 1.8 (1.25 / 1.5 / 1.9) |
| 3″ | or **EK2's coupling lean** in its place (priced alternative) | **30.5** | 40 / 49 / 61 | 1.65 / **2.0** / 2.5 |

| Totals | Data-centre central | Data-centre days | Home h at κ 1.3 / 1.6 / 2.0 | Home days |
|---|---|---|---|---|
| 1 + 2 + 3 | **188.8** (190.5 with the ladder) | 7.9 | 245 / 302 / 378 | 10.2 / **12.6** / 15.7 |
| 1 + 2 + 3″ | **198.2** | 8.3 | 258 / 317 / 396 | 10.7 / **13.2** / 16.5 |
| 1 + 2 + 3 + J-ta′ lean (second-wave candidate, no new host checkpoint) | **196.6** | 8.2 | 256 / 315 / 393 | 10.7 / **13.1** / 16.4 |

**Notes on the picks.**
- This round I put EN6 as pick 3 and the coupling as the priced alternative, the reverse of CCEM2. EN6 is now:
  - fully specified (its stability rules written before any run);
  - 9.3 data-centre hours cheaper;
  - the one first-wave block with ≥ 7.5 GiB of headroom;
  - and it gives the act head (J-ta′) a host without a chain.
- The coupling lean still has more evidence behind it. Both are priced.
- **Not picked for the first wave:**

  | Block | Data-centre (central) | Home h at κ 1.6 | Why |
  |---|---|---|---|
  | EN3's J-ae′ | 5.65 + 17.2 without the chain | — | needs the chain and the J-b2′ checkpoint |
  | EN4's J-b2 without the chain | 17.2 | 28 | needs the chain primary as its baseline |
  | EN5's lean without the long run | 33.8 | ≈ 54 at κ alone; ≈ 80–95 with the padded fp64 factor until the bucket is count-sized | home price not yet settled |

  Each is first in line for a second wave, gated as v13's run order says.

---

## 11. Slots for round EO (a widening round)

At least half the designers start from new fields or viewpoints.

### Six-designer version: four new fields, two continuing

| Slot | Field and viewpoint | Task (≤ 3 equations, learned, unnamed; home-card cost stated) |
|---|---|---|
| **EO1** (new: control theory) | **Koopman / spectral latent dynamics** (Lusch, Kutz and Brunton 2018; from memory) | A latent whose transition is diagonal-complex in a learned basis, so the transfer over any Δt is exact elementwise in fp32 with no matrix exponential. It competes directly with EN5 on what a path gives across gaps, at a fraction of the home cost. The input-driven write is the second line, the read the third |
| **EO2** (new: event-time modelling) | **Neural temporal point processes / survival analysis** (neural Hawkes, Mei and Eisner 2017; from memory) | Irregular times as a native input. A continuous-time state that decays between frames and gaps, with a learned intensity read as a forecast of the next change (not of any named event). Price the integral term on the card |
| **EO3** (new: model-based learning without reward) | **Recurrent state-space world models** (RSSM, Hafner et al. 2019; from memory) | A deterministic carry plus a stochastic latent, trained by one variational likelihood of both people's frames. Her body map read on his seat as in W3′. No reward term. State what the KL term does across gaps |
| **EO4** (new: physics of synchronisation) | **Learned coupled oscillators** (a phase state with learned coupling; Kuramoto-type, written as a learned operation, not derived) | Phase carried across gaps as a free-running rotation, with her phase read through her body map on his seat. State what Seamless can train at 100 ms and what it cannot |
| **EO5** (continuing) | **v9.1 code base + harness v14** | This critique's §1.1 items 1–14; the A0 + `complete` memory row; per-block κ̂ in the table; EN5's count-sized chunk buckets; EN6's ladder priced as predicted; the sets re-summed on the EN files; EO1–EO4 hosted behind `Second` |
| **EO6** (continuing) | **J-ta′ final** (EN3's act head on EN6) | The cheapest act route. Fresh draw, `lived_share`, typing as EN3; memory and the ladder interaction (the act head reads code° while the ttt step runs seq); priced on a set without a chain |

### Two-designer version: one new field, one continuing

| Slot | Task |
|---|---|
| **EO-a** (new: control theory) | **Koopman / spectral latent dynamics**, as EO1: exact gap transfer in fp32, priced against EN5 and EN6 on the home card |
| **EO-b** (continuing) | **v9.1 + harness v14 with EN2 and EN6 consolidated**, J-ta′ priced as a hosted row, and every §1.1 item reconciled with tests |

If only one critic runs, the trainability angle (memory, κ per block, interface consistency) should be part of that critic's brief, because the v9.1 reconciliation is the item most likely to block a first home run.

---

No experiments, training or simulations were run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
