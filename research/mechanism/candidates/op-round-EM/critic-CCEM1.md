# Critic CCEM1, round EM: mathematics and depth

Critic CCEM1, 2026-12-21. This review covers EM1–EM6 against op-round-EM/00-brief.md. Its Critique section is followed as written: the count first, the strongest form first, every objection with a repair, a design called out only if no repair keeps it short, learned and unnamed, one most promising and one boldest, joins of at most three equations, training picks, and slots for round EN. It is written under the operator decision of 2026-12-21: at most three equations, learned and not derived, trained end to end on real interaction data such as Seamless Interaction.

**Read:**
- the decision (problem-core-operation.md, last section);
- brief.md (Goal, Principles);
- the top of report.md: the summary, the open list with its context notes, and Report 137;
- the EM brief;
- all six EM files;
- their EL parents, where the EM files change them (lines, where-lists, joins);
- CCEL1, CCEL2 and CCEL3, where they concern the EM slots and the rulings asked of this seat;
- CCEH1's token convention.

**Private files** in /tmp/claude-0/CCEM1/ (not evidence):
- len.py: CCEH1's script, unchanged except for a `__main__` guard so that it can be imported;
- cnt.py: the same tokeniser, run raw and with the bold label stripped;
- chk.py: numpy checks;
- joins.md: the two joins written here.

Nothing was trained or simulated, and no data was opened.

---

## Equation count first (one footing), and longer or shorter

**Convention.** I use CCEB1's convention as kept through CCEL1:
- one rule on a stacked state counts once;
- a recurrence, or a selection that changes state, is an equation;
- a ring buffer, a running normaliser, a no-gradient decayed ratio and a stated MLP are primitives;
- a closed form fixed entirely by a displayed line counts inside the line that uses it (CCEL1 R1);
- R, which is not a listed primitive, is counted **once per setting**, inside a line that reads it (ruling R2 below).

Every figure is CCEH1's script over the display blocks; "stripped" means the bold label removed.

| Design | Count | Parent | Designer's figure | This review (one footing) | Longer or shorter than the EL parent | Serious | Minor | Out? |
|---|---|---|---|---|---|---|---|---|
| **EM1** v8 + harness v12 | **3 per setting**; chain primary 2 | EL1 (v7) | 2,963 = 2,963 | **all 28 blocks byte-identical to EL1's; 2,963 = 2,963 (0.0 %)** ✓ | **neither** | 1 | 3 | no |
| **EM2** Principle 3 hosted | **3** ((1C), (2C), (3·p′)) | EL2 | strong 485 =; complete 595 (+2) | **(3·p′) 404 raw / 390 stripped against EL2's 423 / 388: +2 stripped ✓; strong 485 = ✓; complete C 595 (+0.3 %), S 514 (+0.4 %)** ✓ | **longer by 2 tokens on `complete`; identical on `strong`** | 0 | 3 | no |
| **EM3** acts hosted, J-ae | **3 per setting** (H; AE) | EL3 hosted (J-e, 650) | H 729; AE 790 (872 strict) | **H 729 ✓ (+12.2 % vs J-e); AE 790 ✓ with R once (R2); AE with EM4's (1·b) as filed 838; AE repaired here (J-ae′) 844 (+30 % vs J-e; +55 % vs J-b2 with R, 543)** | **longer** | 2 | 3 | no |
| **EM4** body variables | **3** (J-b2: chain, body, read) | EL4 (J-b2 543 with R) | 638 (+17.5 %); leak and arm not counted | **J-b2 strong 638 ✓; weak 518 ✓; J-b1 451 / 331 ✓; leak not counted, `rates_read_state` +8 in its own arm (R3); seat-symmetric repair 624 (R†∘R on both seats) or 590 (readings on both)** | **longer** (+17.5 %; +15 % after the repair; +8.7 % with readings on both) | 1 | 3 | no |
| **EM5** path repaired | **3** (path, step, read) | EL5 (276) | 298 (+8.0 %) | **298 ✓ (+8.0 %); J-p1 451 ✓; J-p2 332 ✓; with the lived-change repair (m1) 304 (+10.1 %)** | **longer** | 1 | 3 | no |
| **EM6** test-time memory repaired | **3** (two assignments and a read) | EL6 (306) | 341 (+11.4 %); complete 551 | **341 ✓; complete 551 ✓; with J named in the display (R4) 352 (+15.0 %), complete 562** | **longer** | 1 | 3 | no |

**Verdicts on the count.**
- **None is out.** Every operation keeps three display lines per setting, and every repair asked below adds at most 11 tokens and no line.
- **EM1 is the strongest result possible for a code base in a deepening round.** All 28 display blocks are byte-identical to EL1's (checked by string comparison, not only by count). Every v8 repair is a where-list item, a primitive's restated meaning, a flag or a test.
- **EM2's `strong` row is identical to EK4's join for the third round running.** Its `complete` row grows by exactly the two tokens of the centred variance.
- **The four new fields all grew, by 8–17 %,** because each now displays a repair the EL critics asked for: EM3 the typing and the common draw, EM4 log rates, the gap bit and the bounded gate, EM5 one ordering, EM6 the split and the step. None hides an object outside its lines. EM3's and EM4's honest counts are the largest in the round, because R is now displayed where it is read.

### Rulings asked of this seat

- **R1. EM3's training-time draw ε counts where it is written** (inside (3·e) and (3·ae)), as a definition and not a primitive. It is a value of an argument of the act line, fixed by R and the head's outputs, with no state and no parameter, so it is not an extra equation. The train/live branch is a where-list fact (`overset{train}`), the same standing as v8's `lived` targets.
- **R2. R is displayed once per setting.** It is one frozen object (stated MLPs plus constants), and the convention counts it inside a line that reads it, not inside every line that reads it. This is what CCEL1 did for J-b2 with readings (455 + ≈ 88 = 543) and what EM1 does in (3·i). So **AE is 790, not 872.** EM3 is right that (1·b) and (3·ae) read it. A symbol defined in one line of a setting and used in a sibling line is ordinary (M̄_t, G_t and Λ̄_t already work this way).
- **R3. EM3's direct effect D does not count.** It is an evaluation consumed by nothing, exactly CCEK1's ruling on EK3's reverse scan and CCEL1's R3. Its home is the harness module (`eval/el3_direct.py`), which is exempt. The guards E1/E12 are what make "read by nothing" true; if any reader were added, D would become a fourth line and EM3 would be out at that setting.
- **R4. EM6's closed-form directional derivative J^b g^b counts inside line (2), but the object it differentiates must be in the display.** R1 extends cleanly: J^b g^b is the Jacobian–vector product of (1)'s weighted residual along the gradient, so it is fixed by (1) and the stated MLP and adds no parameter and no state. The gradient is displayed as ∇_{W^b} ℓ_t, the derivative of a displayed function. J^b, by contrast, is the Jacobian of the residual, which (1) does not name, and the display uses it without defining it. *Repair (+11 tokens):* name the residual in (1) with an underbrace, r_t(W), and write ‖∂_{W^b} r_t(W̄_t) g^b_t‖² in (2). Main row 352, complete 562.
- **R5. EM6's Gauss–Newton step length: ✓, with two qualifications.** With r = √w ⊙ (y − f) and g = ∇ℓ = −Jᵀr, the step −αg changes the linearised residual by αJg, and ⟨r, Jg⟩ = −‖g‖². The minimiser of ‖r + αJg‖² is α* = ‖g‖²/‖Jg‖², the Cauchy point of the Gauss–Newton model, re-derived. With per-block η̄^b ∈ (0, 1) and two blocks per person, ‖r′‖² ≤ ‖r‖² − (2 − Σ_bη̄^b)Σ_bη̄^b‖u^b‖² by the triangle inequality and Cauchy–Schwarz. Persons' residuals are disjoint, so the bound holds per person. chk.py: worst ratio 0.948 over 2,000 random tanh networks (not evidence). The NLMS corner (one writer, f linear: α = 1/‖k‖²) is exact.
  - (a) The box clip(·, −τ, τ) is a projection, not a rescaling, so non-expansion is a statement about the step **before** the box. EM6 §3.4 says "unclipped entries"; the line's property should say so too.
  - (b) The display puts η̄ outside clip_ε, while §3.2's trust-region scale has η̄ inside. The two bind at different moves (η̄ε_a against ε_a). Pick one; the display's form is the stricter.
- **R6. EM4's gradient leak (+28) is not counted.** Its forward value is the exact ramp (`body.leak_value_exact`), so the operation, as a function, is unchanged. It is a training device with the standing of gradient clipping, EM3's EMA copy or scheduled sampling. This differs from EM6's inner gradient (R4), which is computed in the forward pass and written into state. **`rates_read_state` (+8) counts in its own arm:** a run at that arm runs a different operation (J-b2 at 646), and the primary stays 638. That arm also breaks two of EM4's exact facts (below, EM4-m1).
- **R7. EM4: R†∘R against a 48-wide reading for his seat.** R†∘R(f) = Σ_k q̃_k G_k(ẑ) is a deterministic function of the reading (q̃, ẑ), so the 48-wide reading is never less informative. R†∘R buys only equal widths with the weak row, at +12 tokens and 16 generator passes. **Either is admissible. The defect is elsewhere:** whichever map is chosen must be applied to both seats (EM4-S1).
- **R8. EM5's ordering claim ("a moment's write is exactly linear in its size") holds for the signed write and fails for the lived-change channel's own write** (EM5-m1). The gap-gradient bound (P7) holds in form; its constant must carry the clock write's fixed point (EM5-S1). J-p2's passivity ✓ (EM5, strongest form).
- **R9. EM1's corrected condition bound, 9J + 1, is right and tight.** C is a Gram matrix of window indicators with unit diagonal, so C ⪰ 0 and λ_max ≤ tr C = J. The eigenvalues of C_λ lie in [λ, (1 − λ)J + λ], and cond ≤ ((1 − λ)J + λ)/λ = 9J + 1 at λ = 0.1. **It is attained by J identical windows** (chk.py: 19, 28, 37 at J = 2, 3, 4). CCEL1's 10(J − 1) + 1 understated it. The correction is accepted.
- **R10. EM2's centred R† variance.** The identity is exact: Σ_k q̂_k(ĝ_k − ô)² = Σ_k q̂_kĝ_k² − ô² whenever Σ_k q̂_k = 1, which ReLU-normalise, its fallback and softplus all give. The centred form is non-negative term by term, so no rounding can make it negative ✓. **It is not accurate when the modules' spread is below bf16's resolution of |ĝ|:** ĝ_k is rounded to bf16 before the fp32 centring, so a spread of 1 % of |ĝ| carries a relative variance error of order 2·2⁻⁸/10⁻² ≈ 0.8. *Repair (EM2-m1):* run G_k's last linear layer with fp32 output (16 × 65 outputs per bin; negligible), so the deviations are formed before any bf16 rounding.

---

## The checks the brief names, in one place

| Check | Verdict | Where |
|---|---|---|
| **The slot-keyed floor ratio** (v8-7) | ✓ Identity 23‴ is re-derived. In a calibrated slot, max(1, ½·1) = 1 and E[Z²] = 1. In a slot over-confident by c > 2, E[Z²] = c/(νc) = 2. Between 1 and 2 it is c, as in v7. The bias is bounded by the key's mass on miscalibrated slots. **The hard fallback at n_min makes Z discontinuous in the visit weight** | EM1-m2 |
| **C in the coupling's mean, whitened** (v8-3) | ✓ The whitened noise is L⁻¹Π^{1/2}(Π^{−1/2}C_λΠ^{−1/2})Π^{1/2}L⁻ᵀ = I, so the block step, the unit-precision whitened step and J chained rank-1 steps give one posterior. C_jk = \|W_j∩W_k\|/√(\|W_j\|\|W_k\|) is the exact correlation of window means of white noise. **The label should be "exact to the shrunk model C_λ":** at λ = 0.1 the information of J identical writers is overstated by J/((1 − λ)J + λ), which is 1.08 at J = 4 | EM1-m1 |
| **W3 and her-rows-only summaries** | ✓ in EM1 v8-6 and EM2 W3′(a). **EM2 found one more route (r10): the common keep statistic.** It pools both persons' 0.1-s surprise into the flag that sets every write's confirmation count, so his raw frame reaches her rows' (M, Λ). **v8's mask, EM6's isolation test and EM1's identity 34 do not contain it.** The two forms of the decoder code also differ: EM1 zeroes his blocks for every target, while EM2 uses `per_target` | **EM1-S1; EM6-S1**; EM2 strongest form |
| **`complete`'s read-back** | ✓ R†∘R = the pairing reconstruction at one frame (CCEL1 R5), and only there. EM2 prints F_dec at frame, window and read scale, which is what CCEL1 asked | EM2 |
| **EM3's act head under `strong`** | ✓ through r̆ = W3(r), with `p3.act_rows`. **In AE, his body ζ¹ reads her untyped frame,** so her need-driven acts sit in a slow state that the twin keeps | EM3-S2 |
| **J-ae** | three lines ✓ (790, R once). **Its (1·b) is not EM4's (1·b):** EM3 reads R on both seats, EM4 uses raw for her and R†∘R for him. EM3 says "EM4's line governs"; with EM4's line as filed AE is 838 | EM3-m3; joins (J-ae′) |
| **EM4's log-space rates** | ✓ ζ* = ι⊘(ι + ℓ) = σ(log ι − log ℓ), and d log k/dx = log(r_b/r_lo)σ′(x) is the same at every timescale. **The slow-variable gradient still scales as k·L_b,** about 0.08 for a one-hour constant over the 300-s window. Log space removes σ′, not this factor. EM4 says so in words (§3.3); its alive condition should print it | EM4-m2 |
| **EM5's normalised read** | ✓ z ⊘ ŝ_{t−1} with c concatenated before Π: a uniform fade cannot be undone downstream without ignoring z. `path.floor_visible` at initialisation and on every checkpoint is the right test | EM5 |
| **EM5's exponential bound** | ✓ s from Σ\|ΔX^k\|‖A_k‖₁ bounds ‖G/2^s‖₁ ≤ ¼. **Two nits:** (a) for the augmented exponential the norm should include the affine column a_k; (b) the fp64 figure omits the e^{¼} the fp32 figure includes (3.3·10⁻⁹, not 2.6·10⁻⁹) | EM5-m3 |
| **EM6's split memory** | ✓ ℓ = ℓ^∘(W^∘) + ℓ^•(W^•), so g^{(∘,·)} reads only her innovations, and per-person blocks keep his curvature out of her step length (EM6's chk (e) shows the pooled normaliser's leak). **The keep statistic (r10) still reaches her network's write weight** under keep (n) × `common` | **EM6-S1** |
| **EM6's inner step** | ✓ R5 | EM6 |
| **Every join written this round** | J-ae (EM3): three lines ✓, but with a seam (EM3-m3). J-p1 and J-p2 (EM5) ✓. J-tp (EM6 complete) ✓. Two new joins written here (J-ae′, J-ta) | Joins |

---

## EM1: code base v8 and harness v12

### Strongest form
**One frozen code base in which every display line is EL1's, byte for byte, while every defect the three EL critics found sits behind those lines in a where-list item, with its own test and a flag that restores the owner's form.** Re-derived here:
- **the whitened overlap** (identity 30″ ✓; the condition bound 9J + 1, tight, R9);
- **the slot-keyed calibration ratio** (23‴ ✓);
- **W3 as one function for every reader of r and Π** (34, as far as it goes);
- **the departure table** (v8-5), which turns two bit-for-bit tests that failed by construction into one owner-form test and one departure test each. That is the right mathematical shape for "v8 departs from an owner": a nesting at a flag value, plus a test of the departure.

The staged phase 0 is engineering, but it fixes a real ordering error: v7's monolithic phase 0 made the first run wait for the hardest code. The gate-scale head H\*_gate breaks a dependency cycle, the head being scheduled after its users. The table is re-summed with R once.

### Serious objection
- **EM1-S1. v8's strong form misses EM2's route r10, and identity 34 is stated for one decoder code.**
  - Under keep (n) with criterion `common`, the per-moment flag f_s reads z̄² over both persons' QC-clean channels at t + 0.1 s. It sets n for every write of moment s, her rows included.
  - So her rows' (M, Λ) depend on his raw recorded frame, not through R. v8's `p3.ctx_rows` would catch this, because her o enters Π and the test differentiates Π's inputs. **So v8 as written fails its own gate prerequisite at those cells, and strong reads "not implemented" there.** It also contradicts its own summary, "strong means the same in every reader".
  - Separately, v8-6 zeroes his Π blocks for every target. That is EL2's `shared_masked`, which CCEL3 showed over-closes the route the record's scope permits and inflates strong's price. EM2's `per_target` is the record's form.
  - *Repair (no token):*
    - host EM2's W3′ in full inside `p3.ctx_rows_hers`, that is (a) the summaries, (b) `dec_code = per_target`, and (c) `keep_stat_rows = hers` under strong and complete;
    - extend `p3.ctx_rows` to her rows' (M, Λ) after a lived window, which is EM2's `p3.her_state`;
    - restate identity 34 per target: every input of D_θ **for her targets and every exported reader** factors through R; his targets' code• may read his raw rows.
  - The same function must reach EM6's keep weight (EM6-S1).

### Minor objections
- **EM1-m1. The whitening's label.** "Exact to the white-noise overlap model" holds at λ = 0. At λ = 0.1 it is exact to C_λ, and certainty is overstated by at most J/((1 − λ)J + λ) (1.08 at J = 4, on identical windows). *Repair:* label "exact to the shrunk overlap model (λ = 0.1)", and log 1ᵀC_λ⁻¹1 against 1ᵀC⁺1 per step with J > 1.
- **EM1-m2. The slot ratio's fallback is a step function.** Below n_min = 64 the floor reads c̄_r, above it c̄_r(k), so Z jumps when a slot's decayed visit weight crosses 64. Under key drift during training, c̄_r(k) is also stale for a slot whose meaning has moved. *Repair (no state):* the shrinkage blend c̃_r(k) = (n_k c̄_r(k) + n_min c̄_r)/(n_k + n_min). It is continuous, equals the row ratio at n_k = 0 and tends to the slot ratio. Log the lag of c̄_r(k) behind a short-half-life copy as `voltd.slot_staleness`.
- **EM1-m3. The [P-EMn] figures.** On this review's footing:
  - EM2: strong 485, complete 595 / 514;
  - EM3: H 729, AE 790 (844 repaired, J-ae′);
  - EM4: J-b2 638 (624 or 590 repaired);
  - EM5: 298, J-p1 451, J-p2 332 (304 repaired);
  - EM6: 341 / 551 (352 / 562 with J named).

  The interface rows (v8-15, H4) host EM4's seat-asymmetric ĝ and EM3's J-ae with EM3's own (1·b). These must become one line (EM3-m3, EM4-S1).
- **EM1-m4. Pending budget items** (B.1's adders, on the EM owners' figures):
  - EM2 lean 19.9 (+1.4 against 18.5);
  - EM3 lean H 9.6 and AE adder 5.0 (in place of EL3's 10 and 36);
  - EM4 lean 18.5 and adder 9.0;
  - EM5 lean 48.5, or 32.6 without the long run (against 25.7);
  - EM6 lean 20.8 (against 17.6).

  The EM5 change is the largest: +6.9 to +22.8 central, because `gap_grad` became two full runs. *Repair:* re-sum B.1 with these figures and keep the EL figures as history.

### Expressivity
Unchanged from v7 (CCEL1's table). What v8 adds is correctness, not reach: GLS-exact overlap in both mean and certainty, and a calibration floor that is unbiased per key slot. Against Kalman fast weights, v8's C remains the only entrant with an exact multi-writer posterior under correlated writers.

---

## EM2: Principle 3 hosted

### Strongest form
**One body map, one rule for every reader, and a test that defines the rule.** `strong` is the live arm, under the record's scope. `complete` is booked beside it, labelled broader, and identical in every tensor and parameter shape thanks to the padding (N5′).

Three mathematical contributions:
1. **Route r10.** The common keep statistic is a pooled, both-person surprise flag that sets her writes' confirmation count. It is neither "through R" nor "his own forecast". It was found by reading the keep criterion's definition (EF3, EG6), not by enumerating readers. That is exactly why `p3.her_state` differentiates her stored (M, Λ) and not only her readers: the test defines the rule, so an unlisted pooled statistic fails it.
2. **`dec_code = per_target`:** one Π and one VIB at two masks. This closes Π into D_θ for her targets and keeps his own decoder correction, which the record permits. `dec.her_targets_equal` makes the two forms identical on her targets.
3. **The centred R† variance with per-module Jacobians.** The identity is exact, the result is non-negative term by term, and it is +2 tokens (R10).

### Serious objection
None.

### Minor objections
- **EM2-m1. bf16 quantisation of ĝ_k before centring** (R10). *Repair:* fp32 output for G_k's last layer. `decode.var_train_precision` should compare against an fp64 reference computed **from unrounded module outputs**, not from the rounded ones.
- **EM2-m2. Linearisation at the wrong point.** ĝ_k = G_k(o^z) is evaluated at the stored latent, but J_k is taken at z₀. For a reading far from rest, the delta-method term uses the rest-point slope. *Repair:*
  - either J_k at o^z by forward mode on his blocks only (16 modules × 32 directions × 7 bins per step, batched; ≈ 0.36 M multiply-adds per bin);
  - or keep J_k(z₀) and print the calibration of his reading rows per ‖o^z − z₀‖ band (EM2 prints per z² band; make the band distance from z₀).
- **EM2-m3. The `complete`/`strong` price at the read scale is a log, not a bound.** The read-scale gap ‖R†(Σ_i s_iV_i) − Σ_i s_iR†(V_i)‖ is printed at the gate. Its size is set by G_k's curvature times the attention spread: by Jensen, the gap is second order in the spread of V_i about its mean. *Repair:* print the bound ½ sup‖∇²G‖·Σ_i s_i‖V_i − V̄‖² beside the measured gap, so a reader can tell the generator's curvature from the attention's spread.

### Expressivity
- Against attention: values about him are generated by her decoder.
- Against MFA/MCFA, MOSAIC and inverse-model readings: one frozen map shared by readers, write and decoder.
- Against memory networks: content stored through her encoder.
- Against Kalman fast weights: a Kalman memory in a shared latent with a curvature-aware decode variance.

What `complete` represents that no other entrant does: a memory of the other whose every stored entry lies on the image of one's own encoder. That is the record's mirror claim as a statement about the support of a state.

---

## EM3: her own acts, hosted and stable, with J-ae

### Strongest form
**Her act is the one random generator in the system whose noise is hers, and the need share of what she remembers is a counterfactual on that noise.**
- **H:** v8's read of the pair (W3-masked) and her last 0.8 s issue a command in her body's coordinates. Her generator renders it. A twin at the population map, with **the same draw**, says what the population would have done.
- **AE:** the twin is the read evaluated at zero deficit. This is the first entrant in which ϑ_N's record argument, "need-free", is exact: at δ⁰ ≡ 0 act and twin coincide, so every ϑ level writes the same.

Two leaks were found and closed here:
- the twin's read itself must be evaluated at δ⁰ = 0, not only the head;
- the spread of the act's random part is need-shaped, so act and twin are compared at one common draw.

The common draw is, mathematically, **Pearl's abduction–action–prediction counterfactual under a location–scale structural model**. In training the exogenous noise is recovered from her recorded latent (ε = (z^R − ẑ)⊘e^{ŝ/2}), then pushed through the twin's mean and scale. That is the standard counterfactual for monotone (comonotone) noise. Proposition B (uniform boundedness at every ϑ, from G's bounded image and v8's own bounds) is ✓ as stated live.

### Serious objections
- **EM3-S1. The exposure-bias arm `own_src` is vacuous in the latent.**
  - In training ε is the implied draw, so c^z = ẑ + e^{ŝ/2}ε = z^R exactly (forward pass, line `eps = ... if live else ...`). The "generated" frame a = Σ_k q̂_kG_k(z^R) is her recorded latent rendered with predicted mixture weights.
  - Scheduled sampling therefore never shows the context its own errors in the 32 latents. Only q̂ is generated, so Rule A's free-running criterion compares arms that differ only in q.
  - *Repair (no token; pseudo-code only):* the generated context y_s uses a **fresh** draw ε′ ~ 𝒩(0, I) truncated at ±ε_max, a_gen = Σ_k q̂_kG_k(ẑ + e^{ŝ/2}ε′). The implied draw stays only where it belongs, in the typing of y°, e° and ā° (act and twin at one draw).
  - `guard.em3_draw` gains: "the scheduled-sampling frame never uses the implied draw".
- **EM3-S2. A fifth typing route: his body ζ¹ in AE reads her untyped frame.**
  - In (1·b) his rates read R(y^{p̄}) with p̄ = her. §5.4 types only her own ζ⁰ ("body_own = o_s", untyped by design, and neutralised because the twin zeroes δ⁰).
  - ζ¹ is a slow carried state, so her need-driven acts enter it at every ϑ. δ¹(𝒯) then enters Π in **both** act and twin (the twin keeps δ¹ by design, as "a reading of him").
  - So at ϑ = 0 her later acts still change through a slow memory of her need-driven acts. That contradicts §5.3's "four routes, each closed" and the record's meaning of "need-free".
  - *Repair (+5 tokens, in J-ae′ below):* his body's partner slot reads her **typed** reading e°: o^{∘→•} = e°. Her own ζ⁰ keeps her sensed frame (§5.4's argument holds there). At ϑ = 1 it is the same line bit for bit.
  - Label: "his body, as she models it, receives her acts as remembered (typed)". If the record prefers the untyped form, it is a placement fact printed beside ϑ_N: "her need-driven acts reach δ¹ at every ϑ".

### Minor objections
- **EM3-m1. The counterfactual is not identified by data.** Any coupling of act and twin noise with the same marginals (comonotone, independent, antithetic) gives the same interventional distributions and different need shares. *Repair:* label "need share under the comonotone (shared-noise) counterfactual; a choice of the search, not identified by data". Book one test path, `twin_draw = independent`, at gate scale; it is reported and never adopted, so the share's sensitivity to the coupling is printed.
- **EM3-m2. The implied draw is not truncated in training but the live draw is.** Proposition B's z-part bound uses ε_max, but in training |ε| ≤ (sup|z^R| + sup|ẑ|)e^{−s_min/2}, a different constant, and live and training noise laws differ in their tails. *Repair:* clamp the implied ε to ±ε_max in training too, log the clamped share, and state B with one constant.
- **EM3-m3. J-ae's (1·b) is not EM4's.** EM3 reads R on both seats with masks and the gap bit (124 tokens). EM4 uses ĝ with raw for her and R†∘R for him (251 with R). With EM4's line as filed, AE is 838, and it inherits EM4-S1. *Repair:* one line for both files. J-ae′ below takes EM4's line, made seat-symmetric (EM4-S1) and typed (EM3-S2): 844 tokens, three lines.

### Expressivity
- **The field's own:** the comparator model and efference copy (von Holst–Mittelstaedt, Wolpert), Pearl's counterfactual by abduction, and scheduled sampling with its known improperness (Huszár 2015), which EM3 cites and correctly makes an arm.
- **Against attention, SSMs and gated cells:** none of them separates "what I did" from "what I would have done at the population map, at the same noise". A decoder-only sequence model trained on both seats clones acts but has no twin and no typed memory of its own acts.
- **What J-ae represents that no other entrant does:** the loop need → read → act → body, with the need share of memory exactly zero at satiation.
- **Still not represented:** influence identified under feedback. Live, ε is an exogenous input the loop cannot reach, the instrument CCEL1 named. EM3 does not write the evaluation (its brief row did not ask). It is slotted for EN.

---

## EM4: body variables, trainable

### Strongest form
**Eight satiable variables per seat, each a relaxation to a balance point that is a sigmoid of the difference of two log rates.** The rates are learned from both people's features through her body map. The expected deficit, exactly zero at satiation, keys only the read and sharpens precision by at most 16, never below v8's floor. Writes are need-blind (X2 I23).

Re-derived:
- ζ ∈ (0, 1) for any Δt and rates;
- one Δt step = two Δt/2 steps at constant rates;
- exact gap steps;
- the gate in [1, 1 + g_max] (per horizon, n columns of (g_max/n)σ(·) against δ⁰ ∈ [0, 1]ⁿ);
- at δ⁰ = 0 the read is bit for bit the need-free read;
- J-b2 at W_Q = 0, the gate's code path off and w_δ¹ = 0 is v8's chain primary.

The deepest point in the file is §3.3. **What froze slow timescales in EL4 was the gradient's horizon, not the sigmoid.** Log space removes σ′; only a longer window (300 s, training only) raises k·L.

### Serious objection
- **EM4-S1. The body law is shared across seats but reads differently typed inputs per slot, so his seat runs it off-distribution.**
  - MLP_b[ĝ^p; ĝ^{p̄}] with ĝ⁰ = her raw frame and ĝ¹ = R†∘R(his frame) under strong. θ_b trains on her seat only (`body_grad = self`), so in training the **own** slot always holds a raw frame and the **other** slot a projection.
  - On his seat the slots swap: own = projection, other = raw.
  - ζ¹, and through it δ¹, which enters Π in every read, is thus the learned law evaluated on input types it never saw. The error is of the order of R's frame reconstruction error in each slot.
  - "The same law on both seats" holds for parameters, not for the law's inputs. In a seat-symmetric design that is the law.
  - *Repair (shorter):* apply one map to both seats. Either R†∘R on both (ĝ^p = (m^p⊙Σ_kq̃^p_kG_k(ẑ^p), m^p) with (q̃^p, ẑ^p) = R(f^p, m^p)): J-b2 624 tokens, equal widths with the weak row kept. Or the 48-wide reading on both, EM3's form: J-b2 590.
  - The weak row keeps raw on both seats, which is seat-symmetric already.

### Minor objections
- **EM4-m1. `rates_read_state` breaks two exact facts.** With rates depending on ζ_{t−1}, the step is the exact flow of frozen rates, not of the state-dependent ODE. So "one step of Δt = two of Δt/2" and "a gap step is exact over any length" fail at that arm. *Repair:* label both facts "primary only", and test the arm against an fp64 ODE solve at gap lengths up to one day (its error printed).
- **EM4-m2. The slow-variable alive condition should print the horizon factor.** ∂ζ_T/∂log k ≈ kL_b(ζ* − ζ₀) for kL_b ≪ 1: about 0.08 for a one-hour constant over 300 s, about 0.003 for a one-day constant. *Repair:* in the sorted per-variable log (§8.3), print k̂·L_b beside each variable's gradient share, and label variables with k̂L_b < 0.05 "slower than the training horizon: rate set by initialisation and r_lo". This states as a number what §4 states in words.
- **EM4-m3. The leak is a biased surrogate.** For x < 0 the backward slope ε_g extrapolates the active piece. A satiated variable's parameters then drift toward the edge at a rate set by ε_g times the read's sensitivity, with no forward effect. *Repair:* EM4 logs the leak share already. Add the drift of ξ − ζ* on variables that stay satiated on > 99 % of frames (alive condition 2 then has a direction as well as a share).

### Expressivity
- Against SSMs (S6/Mamba, LRU): the same class of input-dependent diagonal relaxation, with LRU's exponential parametrisation, but bounded in (0, 1) and with a satiable readout.
- Against attention: need as an additive query with an exact off switch.
- Against gated cells: ζ never feeds its own rates (primary), so the body cannot learn a self-exciting loop.
- The field's own: Keramati–Gutkin's homeostatic drive, Sterling's allostasis and Yoshida's homeostatic RL. The difference is that nothing is a reward; the deficit only selects what is read.

---

## EM5: time as a path, repaired

### Strongest form
**A linear neural CDE on both people's joint path in which, within each 100 ms, the monotone channels fade and write first (the exact augmented exponential), movement then turns what is held (orthogonal), and movement writes last.** Each frame is the exact flow of a rectilinear path in a lifted channel space, so Chen's identity holds in the affine group.

The read sees z at its scale against a lagged, clipped, no-gradient running RMS. So the floor's fade is visible at the first read after an absence, and E2′ turns that into a theorem-level statement: under the synthetic gap law the floor costs likelihood unless the read ignores z.

Re-derived:
- s from the increment gives ‖G/2^s‖₁ ≤ ¼;
- `gap_grad` is a run-level arm, which decides nothing about `own.time`;
- **J-p2's passivity ✓:**
  - the mass storage 1ᵀU is common under any non-negative combination of compartmental generators;
  - C1 (tridiagonal Metzler, sign-symmetric, so H(s) = Σ_k q_k²/(s − λ_k) with λ_k ≤ 0 is positive real) holds for every frozen combination but has no common storage;
  - C3 (L + Lᵀ ⪯ 0, closed under non-negative sums, with ω ∝ b) gives the common quadratic storage ½‖U‖² under any lived-time variation;
  - in discrete time the exact exponential is a 2-norm contraction, and the post-transport write and 𝒴_τ's projection are non-expansive.

### Serious objection
- **EM5-S1. Under "moves", the clock's write is not a relaxation toward ẑ_c, and its fixed point can be hundreds of times larger.**
  - With a_c = π·softplus(s_c) ⊙ ẑ_c and A_c = S_c − Λ_c (S_c skew), the absence step's fixed point is z* = (Λ_c − S_c)⁻¹P_cẑ_c, not ẑ_c. Its norm is bounded by (max p/min λ)‖ẑ_c‖, and λ_c is initialised log-spaced from 1 s to 3 days.
  - Two coordinates at the extremes, coupled at ω ≈ √(λ_maxλ_min), give ‖z*‖ ≈ 255‖ẑ_c‖ (chk.py; random skews give about 4).
  - So the sentences "the clock's write is now relaxation toward ẑ_c, bounded independently of κ" (P2′) and P7's constant (1 + ‖ẑ_c‖) hold only under "only fades", where S_c is masked. Under "moves" the bound is independent of κ but its constant is that amplification. After a long absence the carried state lands at z*, not near the population point.
  - *Repair (no display token; where-list):* a_c = (Λ^{pull}_c − ϖ S_c)ẑ_c.
    - At floor "none" the fixed point is ẑ_c exactly, in both absence flows.
    - With a floor, z* = (I + r_min(Λ^{pull}_c − S_c)⁻¹)⁻¹ẑ_c. (Λ^{pull} − S)⁻¹ is accretive, so the resolvent has norm ≤ 1 and ‖z*‖ ≤ ‖ẑ_c‖ (chk.py: 0.96–0.98).
    - Under "only fades" it equals EM5's form.
    - P7's constant then becomes (1 + ‖ẑ_c‖)², since the augmented exponential's norm is bounded by 1 + ‖z*‖ on each side of the Fréchet integral.

### Minor objections
- **EM5-m1. The lived-change channel's own write still saturates in its size (R8).**
  - The q-channel's write is inside the augmented monotone exponential, so a moment writes φ₁(−qλ_q)q·a_q = ((1 − e^{−qλ_q})/λ_q)a_q.
  - At λ_q = 0.7, q = 10 writes 1.43 against a linear 10. q = 100 and q = 1,000 write the same 1.43 (chk.py).
  - Route (i) of §1 survives for this one channel, so "at `off` no learned rate and no cap acts on a moment's own write" is false for it.
  - *Repair (+6 tokens, 304):* move the lived-change write to the post-rotation write copy: g^{𝓜∖𝒬} inside the augmented block, + g^{𝒮∪𝒬} after it. The q channel's dissipation still displaces older content. Or keep the form and print the saturation a_q/λ_q beside the singular-evening row, labelled.
- **EM5-m2. A long fade's visibility depends on the running scale's half-life.** After a fade of e^{−24}, ŝ re-adapts downward without a clip, at the 10-minute half-life. The fade is then seen against new content for about log₂(e^{24}) ≈ 35 half-lives of lived frames, roughly 6 hours. EM5 states the half-life. *Repair:* print this "visibility window" (half-life × log₂ of the fade) beside each floor level's columns, so the floor's live meaning is read in absolute time.
- **EM5-m3. Exponential nits.** (a) Scale by Σ_k|ΔX^k| max(‖A_k‖₁, ‖a_k‖₁): the augmented matrix's norm includes its affine column. (b) The fp64 truncation figure is 3.3·10⁻⁹ with e^{¼}, as for fp32.

### Expressivity
- **The field's own:** Kidger et al.'s neural CDEs and their linear, log-signature descendants (Walker et al. 2024; Cirone et al. 2024, linear CDEs as universal on path functionals at the level of the signature). EM5's ordering is a Lie–Trotter splitting read as a path, and Magnus-type corrections are deliberately not taken.
- **Against SSMs:** Mamba is the commuting, diagonal corner. EM5's signed channels rotate, so the order of movements is represented (P4), which no diagonal SSM can do.
- **Against DeltaNet and fast weights:** the projection is replaced by rotation minus dissipation, so nothing is erased by a new key, only displaced by lived change.
- **Against gated cells:** no gate reads the state, so it is linear in z for every path, and stable.

---

## EM6: test-time memory, repaired

### Strongest form
**Two small per-person networks per conversation, each taking one exact Cauchy step of the Gauss–Newton model of a learned inner loss when a future is lived.** The step is scale-invariant (α(c·e) = α(e)), so it is alive at initialisation, three to four orders of magnitude above EL6's. It is provably non-expansive on its model per person (R5). It is exactly NLMS at one writer with a linear memory, so v8's S is its linear corner.

The split by person makes the inner loss additively separable (ℓ = ℓ^∘ + ℓ^•), so his innovations cannot enter her hidden features, and per-person blocks keep his curvature out of her step length. The function-space ceiling under the floor, ‖Δf(ρ)‖ ≤ ρC(Δ), is ✓: tanh is 1-Lipschitz and bounded, so each unit contributes at most ρ(|D₂| + |W₂⁰||D_a|). **A test-time learner whose step length is a closed form of its own displayed loss, with a Lyapunov-type decrease on its model, is new in this search and, as far as I know, in the TTT line** (TTT, Titans and Miras use fixed or learned scalar rates, not a model-exact line search).

### Serious objection
- **EM6-S1. Route r10 reaches her network's write weight.**
  - "Keep (n) replaces writer i's ω^i by 1 − (1 − ω^i)^n", where n is set per moment by the harness's flag. Under criterion `common` that flag is z̄² over both persons' channels, so W^∘ depends on his raw recorded frame at every keep (n) level, not through R.
  - `p3.ttt_split_isolated` runs at every singular-evening level, K4 reading and `gap_carry` cell, but not at keep levels × criterion, so it would not see this.
  - The slot's core claim, "no mask needed for his raw futures to stay out of her recall", holds for the inner gradient and fails for the step weight.
  - *Repair (no token):* adopt EM2's W3′(c) (`keep_stat_rows = hers` under strong and complete), and run the isolation test at every keep level × criterion × hold.

### Minor objections
- **EM6-m1. J undisplayed** (R4): +11 tokens.
- **EM6-m2. The step's two forms and the box** (R5 a, b): one trust-region form, and the non-expansion property stated before the box.
- **EM6-m3. The function-space interval is not guaranteed.**
  - Δf(ρ) = ρL + ρ²Q with L first and Q second order in the departure. If L and Q partly cancel at ρ = 1, ‖Δf(ρ)‖/‖Δf(1)‖ can exceed ρ by any factor, so the printed interval [T½/2, T½] holds only when L and Q are aligned.
  - *Repair:* label the interval "small-departure heuristic; the ceiling ρC(Δ) is the guarantee". Have `ttt.floor_function_space` log the share of streams whose ratio falls outside [ρ², ρ].

### Expressivity
- Against linear attention and fast weights (DeltaNet, GDN-λ, Longhorn), the linear corner is GDN-λ's NLMS. For several writers, EM6's step is the steepest-descent Cauchy point of their joint fit, not the joint least-squares solve v8's C computes.
- Against TTT, Titans and Miras: the step length is model-exact rather than learned.
- Against memory networks: function, not slots.
- Against Kalman fast weights: first order and uncalibrated (no variance on what it recalls). The `complete` row adds R†'s mixture spread, not a posterior.
- **A possible deepening:** the full Gauss–Newton step within the span of the ≤ 14 writers' residual directions (a ≤ 14 × 14 solve per person, Levenberg-damped) lies between EM6's Cauchy step and C's GLS. It is still a closed form of (1), so it stays inside line (2).

---

## Expressivity across the round (one table)

| Family | EM1 (v8) | EM2 (him in her code) | EM3 (acts, twin) | EM4 (body) | EM5 (path) | EM6 (test-time MLP) |
|---|---|---|---|---|---|---|
| **Attention** | the store's read | values generated by her decoder | knows which inputs it caused, and its need share | deficit as query, exact off switch | fixed size; increments, not positions | recall generalises through learned features |
| **SSMs (S4, Mamba)** | key-addressed Kalman write | — | — | S6 class, bounded, satiable | non-commuting; Mamba is its commuting corner | a gradient update through a nonlinearity |
| **Linear attention, fast weights** | nests GDN-λ/γ/κ, Longhorn | Kalman fast weight in a shared latent | — | — | rotation − dissipation for DeltaNet's projection | linear corner = NLMS / GDN-λ |
| **Gated cells (LSTM, GRU)** | gates as rates | — | the act head is one | rates never read ζ (primary) | no gate reads the state | per-unit rates as forget gates |
| **Memory networks (NTM, DNC)** | evidence-counted slots | content through her encoder | a typed memory of her own acts | need chooses recall | none | function, not slots |
| **Kalman / Bayesian fast weights** | exact J-writer GLS, overlap whitened | per latent row; curvature-aware decode | — | — | — | first order; Cauchy step on its model |
| **The field's own** | HGF over TD rows | MFA/MCFA, MOSAIC | comparator model; Pearl's counterfactual by abduction | allostasis, homeostatic RL | linear CDEs, Chen, Lie–Trotter | TTT, Titans, Miras, NLMS, Gauss–Newton |

**What no entrant represents yet:**
1. **influence identified under feedback** (EM3's live ε as an instrument: unwritten);
2. **certainty over the reading of him within a frame** (EL2's fourth line, still refused);
3. **a calibrated test-time memory**: EM6 is first order, C is calibrated but linear; the bridge is the writer-span Gauss–Newton step above.

**Originality, briefly.** EM3's common-draw twin (a counterfactual by abduction used as a memory-typing operation) and EM6's model-exact step are the two ideas this round adds that I cannot place in the cited literature as such. EM5's monotone-first ordering is a known splitting given a new meaning (a moment's write is not shrunk by its own size). EM2's r10 is a finding, not an invention: one should look for pooled statistics, not only readers.

---

## Most promising and boldest

- **Most promising: EM6.** It is a genuinely new state type that is now mathematically settled:
  - its step is a closed form of its own displayed loss, model-exact and non-expansive;
  - it is alive at initialisation;
  - its linear corner is already in v8, so the decisive `f = linear` comparison is one paired run;
  - its strong row closes his write route by a separable loss rather than a mask, with one route (r10) to add;
  - its lean set is 20.8 data-centre hours and fits the card with wide headroom.
- **Boldest: EM3, through J-ae.** It is the first entrant with a loop from a satiable body variable through the read to an act and back into memory. ϑ_N's record argument is exact there at satiation, and the need share is defined as a counterfactual on her own noise. Its two serious objections are each a one-line repair.
- **Close behind on both counts: EM5** (a theorem-level account of what a clocked state can learn about elapsed time under synthetic gaps, now with the floor visible) **and EM1** (the code base everything runs on).

---

## Joins and special cases (each at most three equations)

**Special cases, verified:**
- v7 = v8 at `nest.el1` ✓; EK2's pooled coupling = the J = 1 corner, where whitening is the scalar Π^{1/2} ✓.
- EK4's join = EM2 at `rows_other = raw`, `strong` ✓; `strong` and `complete` share shapes (N5′) but are not nested.
- v8 = EM3-H at ϑ = 1, x^cd = 0, act unused ✓; J-b2 = AE at ϑ = 1, x^cd = 0, act unused ✓; at W_Q = W_π = w_δ¹ = 0 the AE twin equals the act, so ϑ is inert ✓.
- v8's chain primary = J-b2 at W_Q = 0, the gate's code path off and w_δ¹ = 0 ✓.
- EL5 = EM5 at `step_order = joint`, `read_norm = ln`, `q_cap = 4`, `gap_grad = drawn`, s = 3, free a_c ✓; the commuting corner ⊂ EM5 ✓; blind = stopped clock at floor "none" ✓.
- v8's S (GDN-λ) = EM6's linear corner at `step_norm = khat` ✓; NLMS = EM6 at one writer, f linear ✓; EM6 complete at `raw` = EM6 main ✓.

**Joins written here** (displays in /tmp/claude-0/CCEM1/joins.md; counts on CCEH1's script).

**J-ae′: EM3's AE with EM4's body line, made seat-symmetric (EM4-S1) and typed for his body's partner slot (EM3-S2).** Three lines, 844 tokens: (1·ch·e) 124 + (1·b′) 178 + (3·ae) 542, with R displayed once, in (3·ae).

$$
\textbf{(1·b′) body}\qquad \zeta^p_t=\zeta^{*p}_t+\big(\zeta^p_{t-1}-\zeta^{*p}_t\big)\odot e^{-\Delta t^b_t\,(\iota^p_t+\ell^p_t)},\quad \zeta^{*p}_t=\iota^p_t\oslash(\iota^p_t+\ell^p_t),\quad (\iota^p_t,\ell^p_t)=r_{\rm lo}\,\big(r_b/r_{\rm lo}\big)^{\sigma(\mathrm{MLP}_b[\,\hat g(o^{p}_t);\ \hat g(o^{\bar p\to p}_t);\ \mathbb 1^{\rm gap}_t\,])},\quad \hat g(o)=\big(m\odot\textstyle\sum_k q_kG_k(z),\ m\big),\ o^{p}_t=R(f^{p}_t,m^{p}_t),\ o^{\circ\to\bullet}_t=e^{\circ}_t,\ o^{\bullet\to\circ}_t=o^{\bullet}_t
$$

- **Facts:**
  - one law on both seats, in both slots on the same input type;
  - her own ζ⁰ reads her sensed reading (EM3 §5.4 kept);
  - his ζ¹ receives her acts as remembered (typed).
- **Nestings:** at ϑ = 1 it is EM3's AE with EM4's line, seat-symmetric, bit for bit, and at ϑ = 1 with the act unused it is J-b2 (seat-symmetric).
- **What it represents that neither parent does:** a need-to-act loop whose need share is absent from every slow state she reads at ϑ = 0.

**J-ta: EM3's act hosted on EM6's test-time memory.** Three lines, 666 tokens: (1·ta) 154 + (2) 125 + (3·ta) 387. Against EM3's H host on C (729) it is −8.6 %; against EM6 it is +95 %.

$$
\textbf{(1·ta) inner loss}\qquad \ell_t(W)=\tfrac12\sum_{i\in\mathcal W_t}\Big\|\big(\omega^i_t\odot m^i_t\odot\mathrm{sg}(\varsigma^i_t)\big)^{\odot\frac12}\odot\big(y^i_t-f_W(k^i_t)\big)\Big\|^2,\quad f_W(k)=\big[W^{p}_2\tanh(W^{p}_1k+b^{p}_1)\big]_{p\in\{\circ,\bullet\}},\quad k^i_t=\mathrm{nrm}\big(\Theta_K[c^{w,i};e_{h(i)}]\big),\quad y^{\circ}_t=\tilde y^{\circ}_t-(1-\vartheta)\odot\mathrm{sg}\big(a^{w}_t-a^{{\rm tw},w}_t\big)
$$

(2) is EM6's update unchanged, and (3·ta) is EM6's read (3) followed by R's definition and EM3's act part of (3·e), verbatim (in joins.md), with the twin's read r̆⁰ being the read at W_t → W₀.

- **The point:** in EM6 the population map is literally W₀, the meta-learned resting network. So EM3's `twin = prior_map` is the same memory read at W₀, with no second state, and the ϑ-share is "what her own conversation-trained network added to her act".
- **Labels:**
  - lived-state proxy, as H;
  - her inner targets are bin means of y° frames;
  - under strong the act head reads EM6's r through W3 (EM6's Π mask), with EM6-S1 repaired.
- **Nesting:** EM6 at ϑ = 1, x^cd = 0, act unused.
- **What it represents that neither parent does:** a memory trained during the conversation on her own typed acts, whose difference from the population network is exactly the lived share ϑ governs.

**Considered and not proposed:**
- **J-ae on EM6** (body, act, test-time memory): three display lines only if EM6's (1) is folded into (2), which R1 permits. That is admissible but about 1,000 tokens; not proposed.
- **EM4's deficit as EM6's query:** four lines (CCEL2's refusal stands).
- **EM5 × EM6** (a path-addressed test-time memory): admissible by the same fold, not written.
- **Coupling × chain; EM5's path into v8's context:** refused as before.

---

## For the home desktop (proposed, not decided): picks from all rounds since EA

Blocks and prices are EM1's B.1–B.2 (data-centre: A100-80G-class GPU-hours, low–high (central)). The EM owners' lean figures replace the EL ones (EM1-m4). The home card is one 24 GB card at κ = 1.3 / 1.6 / 2.0 on the central figure until phase 0a's κ̂ replaces it. Days are home hours ÷ 24 on one card.

**Set B′ (proposed): three designs.**
1. **The map family on code base v8 with EH2 inside it** (EF1 → … → EL1 → EM1), with EM1-S1 and m1–m2 repaired.
2. **EM2's lean set** (weak, strong with W3′ in full, complete on padded rows; one frozen R).
3. **EM6's lean set** (`ttt_split = person`, strong with EM6-S1 repaired; `f = linear` at full scale, `inner = fixed` and `complete` at the gate).

- Plus H10, E₃′, H\*_gate, the events gate g4 and the flip checks, as in CCEL1's set B. Set B is 182.7 central; +3.2 for EM6's lean and +1.4 for EM2's.

| Set | Data-centre, low–high (central) | Data-centre days | Home central at κ 1.3 / 1.6 / 2.0 (GPU-h) | **Home days at κ 1.3 / 1.6 / 2.0** | Home span (GPU-h); days |
|---|---|---|---|---|---|
| **B′** (map family + EH2; EM2 lean; EM6 lean) | **131.3–246.3 (187.3)** | 7.8 | 243 / 300 / 375 | **10.1 / 12.5 / 15.6** | 171–493; 7.1–20.5 |
| B′ with the coupling gate g3 beside it | 135.2–250.2 (191.2) | 8.0 | 249 / 306 / 382 | 10.4 / 12.7 / 15.9 | 176–500; 7.3–20.8 |
| **A′** (for comparison: EK2's coupling lean in place of EM6's lean) | **138.3–260.9 (197.0)** | 8.2 | 256 / 315 / 394 | **10.7 / 13.1 / 16.4** | 180–522; 7.5–21.7 |

**Why these:**
- **One code base, one body map, paired by stream and seed.** The first wave then answers, in one run family each:
  - what reading him through her body costs, at `strong`, priced per target;
  - what storing him only in her coordinates costs, at `complete`, labelled broader;
  - whether a memory trained during the conversation beats v8's linear memory at equal state (`f = linear`, the one decisive comparison of a new state type).
- **EM6 against EK2's coupling.** EM6 is cheaper (−9.7 against A′), and its isolation is by construction rather than by mask. A′ is kept in the table because the coupling's strong arm is the only first-wave test of a multi-writer Kalman posterior under overlap (EM1's whitening).

**Second wave, in order** (each on a first-wave checkpoint):
1. EM3 lean H (9.6), on the trained strong C checkpoint, with EM3-S1's fresh draw;
2. EM4's J-b2 with the seat-symmetric line (lean 18.5), then J-ae′ stage A (adder 5.0);
3. EM5 lean without the long run (32.6), with EM5-S1;
4. EK3 hosted.

**The final training set is the operator's. Nothing above is chosen.**

---

## Slots for round EN (a deepening round)

EN starts at 09:00 KST on 2026-12-22, before the 2026-12-23 03:00 KST pace change, so it has **6 designers and 3 critics**. The 2-designer version is given for the case in which the operator changes the pace earlier.

### Six designers, three critics

| Slot | Deepens | Task |
|---|---|---|
| **EN1** | EM1 | **Code base v9 and harness v13.** Host EM2's W3′ in full in `p3.ctx_rows_hers`: summaries, `dec_code = per_target`, and the her-channel keep statistic, with the test extended to her rows' (M, Λ) and identity 34 restated per target (EM1-S1). The shrinkage blend for the slot ratio and its staleness log (m2). The whitening's label (m1). Every [P-EMn] figure replaced by the owner's, with this review's recounts. B.1 re-summed with the EM lean sets, both columns, none ranked. |
| **EN2** | EM3 + EM4 | **J-ae, final.** One body line for both files: seat-symmetric (EM4-S1) and typed for his body's partner slot (EM3-S2), as J-ae′, at its true count. The fresh-draw scheduled sampling (EM3-S1). The comonotone counterfactual labelled, with a `twin_draw = independent` test path (m1). The implied ε clamped (m2). `rates_read_state`'s exact facts labelled (EM4-m1). k̂·L_b printed per variable (EM4-m2). |
| **EN3** | EM6 | **Test-time memory for the first wave.** J named in the display (R4). r10 closed and the isolation test run at every keep level × criterion (EM6-S1). One trust-region form, and non-expansion stated before the box (R5). The function-space interval labelled (m3). The writer-span Gauss–Newton step written as an arm inside line (2), with its nesting between Cauchy and GLS. J-ta written as a hosted row, not booked. |
| **EN4** | EM5 | **Time as a path, final.** The clock write a_c = (Λ^{pull} − ϖS)ẑ_c, with z* = ẑ_c at floor none and ‖z*‖ ≤ ‖ẑ_c‖ under any floor, and P7's constant restated (EM5-S1). The lived-change write moved after the rotation or labelled (m1). The visibility window per floor level (m2). Scaling with the affine column (m3). J-p2 × td priced on v9. |
| **EN5** | EM2 | **Principle 3, numerically final.** fp32 output for G_k's last layer and an fp64 reference on unrounded outputs (m1). J_k at o^z on his blocks, or the calibration per distance from z₀ (m2). The read-scale curvature bound beside the measured gap (m3). Principle 3 for body inputs under J-ae′ (his body's partner slot typed against R) and for EM6's `complete`. |
| **EN6** | EM3 (instrument) | **Influence under feedback, as an evaluation only.** Her live ε as an instrument for the closed-loop slope of his response (two-stage, on held-out live-like closed-loop evaluation; on Seamless labelled "open-loop data: no instrument exists in recordings"). Guarded and wired to nothing, like D, with every route to the forecast handle registered. If the critics judge it premature, EN6 instead deepens EM4 standalone (J-b1) at gate scale. |

### Two designers, one critic

| Slot | Deepens | Task |
|---|---|---|
| **EN-a** | EM1 + EM2 | **The first wave ready to train:** v9 with EM1-S1 (W3′ in full, r10, per-target code), m1–m2; EM2's numerics (G_k's fp32 output, J_k at o^z or the banded calibration); the table re-summed; every phase-0a/0b prerequisite of set B′ or A′ written as a test. |
| **EN-b** | EM6 | **The nearest new field, ready for the first wave:** EM6-S1, R4, R5's two fixes, m3; the `f = linear` decision rule; J-ta written, not booked. **If the operator prefers her acts on a body,** EN-b becomes EN2 (J-ae′ final, with EM3-S1 and EM4-S1). |

The single critic covers all three angles.

---

## Statement

- **Counts:** every design is three display lines per setting. EM1 is identical to EL1, byte for byte. EM2 is +2 tokens on `complete` and identical on `strong`. EM3 is 729 (H) and 790 (AE; 844 as J-ae′). EM4 is 638 (624 or 590 repaired). EM5 is 298 (304 repaired). EM6 is 341 (352 with J named). All are longer than their EL parents except EM1 and EM2's `strong`.
- **Out:** none.
- **Serious objections, each with a repair that adds no line:**
  - EM1: route r10 and the per-target code are not hosted;
  - EM3: the scheduled-sampling arm uses the implied draw; his body reads her untyped acts;
  - EM4: the seat-asymmetric body input;
  - EM5: the clock write's fixed point under "moves";
  - EM6: route r10 reaches her step weight.
- **Most promising:** EM6. **Boldest:** EM3 (J-ae).
- **Joins:** J-ae′ (844) and J-ta (666), three lines each.
- **Picks (proposed, not decided):** set B′, 187.3 central, 12.5 days at κ 1.6, or A′, 197.0, 13.1 days.

No experiments, training or simulations were run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
