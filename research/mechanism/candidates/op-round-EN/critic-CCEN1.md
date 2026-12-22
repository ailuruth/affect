# Critic CCEN1, round EN: mathematics and depth

Critic CCEN1, 2026-12-22. This review covers EN1–EN6 against op-round-EN/00-brief.md. Its Critique section is followed as written:
- the count first, with longer or shorter than the EM parent;
- the strongest form of each design first;
- every objection paired with a repair;
- a design called out only if no repair keeps it short, learned and unnamed;
- one most promising and one boldest;
- joins of at most three equations;
- training picks for the home desktop;
- slots for round EO, a widening round.

It is written under the operator decision of 2026-12-21: at most three equations, learned and not derived, trained end to end on real interaction data such as Seamless Interaction.

**Read:**
- the decision (problem-core-operation.md, last section);
- brief.md (Goal, Principles);
- the top of report.md: the summary, the open list with its context notes, and Report 138;
- the EN brief;
- CCEM1, CCEM2 and CCEM3;
- all six EN files;
- their EM parents where the EN files change them (lines, where-lists, joins, budgets);
- CCEH1's token convention as kept through CCEM1.

**Private files** in /tmp/claude-0/CCEN1/ (none of this is evidence):
- len.py: CCEH1's script, as CCEM1 copied it;
- cnt.py: raw and label-stripped counts;
- ident.py: a byte comparison of display blocks;
- var.py: token prices of the counting variants ruled on below;
- blk.py: block printer;
- joins_ae_p.md: the join written below.

Nothing was trained or simulated, and no data was opened.

---

## Equation count first (one footing), and longer or shorter than the EM parent

**Convention.** I use CCEB1's convention as kept through CCEM1:
- one rule on a stacked state counts once;
- a recurrence, or a selection that changes state, is an equation;
- a ring buffer, a running normaliser, a no-gradient ratio of decayed sums and a stated MLP are primitives;
- a closed form fixed entirely by a displayed line counts inside the line that uses it (CCEL1 R1);
- R counts **once per setting**, inside a line that reads it (CCEM1 R2);
- evaluations read by nothing are not lines (CCEM1 R3).

Every figure is CCEH1's script over the display blocks, run once by me. Raw tokens are used throughout, except EN2, which, like EM2, reports (3·i)/(3·p′) label-normalised (a seven-token label). Its raw totals are given beside.

| Design | Count | EM parent | Designer's figure | This review (one footing) | Longer or shorter than the EM parent | Serious | Minor | Out? |
|---|---|---|---|---|---|---|---|---|
| **EN1** v9 + harness v13 | **3 per setting**; chain primary 2 | EM1 (v8) | 2,963 = 2,963 | **all 28 blocks byte-identical to EM1's (ident.py); 2,963 (0.0 %)** ✓ | **neither** | 1 | 3 | no |
| **EN2** Principle 3 final | **3** ((1C), (2C), (3·p′)) | EM2 | strong 485 =; complete 595 = | **all 3 blocks byte-identical to EM2's;** strong 485, complete 595 label-normalised (602 raw) ✓ | **neither** | 0 | 3 | no |
| **EN3** J-ae final | **3 per setting** (J-ae′; H′; J-ta′) | EM3 (AE 790; H 729) | J-ae′ 892; H′ 741; J-ta′ 691 | **J-ae′ 124 + 178 + 590 = 892 ✓** (+12.9 % vs 790; +5.7 % vs CCEM1's 844); **H′ 137 + 94 + 510 = 741 ✓** (+1.6 %); **J-ta′ 161 + 132 + 398 = 691 ✓**; 690 with EN6's line (2) (EN3-m1) | **longer** | 0 | 3 | no |
| **EN4** body on the absence clock | **3** (J-b2: chain, body, read; J-b1: body, deficit, read) | EM4 (638) | 624 (−2.2 %) | **J-b2 strong 92 + 237 + 295 = 624 ✓; weak 518 ✓; J-b1 437 ✓; `rates_read_state` arm 632; step time and reset in the where-list (R-N3)** | **shorter** (−14 tokens) | 0 | 3 | no |
| **EN5** path final | **3** (path, step, read) | EM5 (298) | 303 (+1.7 %) | **101 + 145 + 57 = 303 ✓; a_c in the where-list (R-N2); J-p1 456 (by difference ✓); J-p2 332 ✓** | **longer** (+5 tokens) | 0 | 3 | no |
| **EN6** test-time memory final | **3** (two assignments and a read) | EM6 (341) | 353; complete 563; seq 385 | **127 + 131 + 95 = 353 ✓ (+3.5 %); J-tp 168 + 131 + 264 = 563 ✓; `step_order = seq` 127 + 163 + 95 = 385 ✓, admissible as one rule (R-N4)** | **longer** (+12 tokens) | 1 | 3 | no |

**Verdicts on the count.**
- **None is out.** Every setting keeps three display lines, and no repair below adds a line. The largest repair asked below adds about 10 tokens (an optional arm), and most add none.
- **Two files are byte-identical to their parents** (EN1, EN2). This is right for a deepening round whose repairs are routing, numerics and harness statistics. EN2's whole contribution (W3′ per target, D19, fp32 decode) sits behind lines that did not move.
- **One file got shorter** (EN4, −2.2 %), because one map for both seats is written once instead of twice.
- **The growth in EN3, EN5 and EN6 is all displayed repair:**
  - EN3: the bounded gate and floor, the clamp;
  - EN5: the lived change written last and taken as a length;
  - EN6: the residual named.

  None of these hides an object.
- **One figure of my predecessor is corrected.** CCEM1's J-ae′ at 844 omitted the bounded gate and the floor that EM4's read displays. On one footing J-ae′ is 892, not 844, and not ≈ 950 (CCEM2/CCEM3's estimate). EN1's v9-15 table must carry 892 (EN1-m2).

### Rulings asked of this seat (the counting questions the designers left open)

- **R-N1. One rule for what sits in a line.** The record has ruled case by case. Stated once:
  - **a function of the input or of the state** (anything that changes per frame) is displayed in the line that uses it;
  - **a function of parameters and operator rows only** (constant within a life) is a parametrisation, and sits in the where-list, like softplus on a rate or the free lower triangle of Ω;
  - **a fixed, non-learned function of inputs and operator rows** (a schedule fact) sits in the where-list, like v8's Δt_t;
  - a primitive (clip, a running scale) may be written or not, but the same way in every file of a family.

  R-N2 to R-N5 apply this rule.
- **R-N2. EN5's a_c stays in the where-list (303, not ≈ 318).** a_c = π_pull(Λ̂_c − ϖS_c)ẑ_c is a function of parameters (ẑ_c, s_c, Ω_c) and of two operator rows (π_pull; the absence flow through ϖ). These are constant within a life, so it is a parametrisation of the clock's affine column, exactly as λ_c = r_min + π_pull·softplus(s_c) already is. My tokenizer prices it at 15 if displayed (var.py), matching EN5's "about 15".
- **R-N3. EN4's step time (+33 by its writing; 27 by mine) and birth reset (+31; 24) stay in the where-list (624).**
  - Δt^b_t = Δt_t(1 − 𝟙^gap 𝟙^held) is a fixed function of an input and an operator row: a schedule fact, the same standing as v8's undisplayed Δt_t.
  - The reset ζ ← (1 − b_t)ζ + b_tζ*_∅ is a state change, but it is selected by an input boundary bit, not by content. It is the same initial condition every family applies through `init_state`, which no line displays. Displaying it in one family only would make counts incomparable.
  - EN3 where-lists the same two items for J-ae′, so the two files agree.
- **R-N4. EN6's ordered step (2s) is one admissible rule (385).**
  - A fixed-length block sweep (two blocks per person, in a fixed order) is a composition of two maps, W ↦ Φ₂(Φ₁(W)). The intermediate W̄^{<b} is defined inside the line and never carried.
  - This is the same standing as EM5's three-stage frame (flow, then rotation, then write), which has been counted as one line since EL5.
  - A per-step backtrack (halving a step whose own ratio exceeds 1) would be a content-selected change of state, so a fourth equation. EN6 refuses it for that reason, correctly.
  - **Counted as its own setting:** if the ladder of §3.4 adopts (2s), every report of that run carries 385 (EN6 says so).
- **R-N5. EN3's gate and floor in the line (892).**
  - **The gate must be displayed:** σ̂² ⊘ (1 + c ⊙ δ⁰(τ)) reads the state (δ⁰). EM3 displayed its own gate too.
  - **The bound on its coefficient**, c = (g_max/n)σ(W_π), is a parametrisation (R-N1) and could be where-listed (−7 tokens).
  - **The floor**, max(σ²_min, ·), is a clip primitive (−7 if where-listed). v8's lines never display it.
  - EN4 displays both, and EM4 did. The body family should keep one rule, so **892 stands as the comparable figure**, with 885 (floor where-listed) and 878 (floor and bound where-listed) printed beside. Each figure is admissible; none moves J-ae′ toward four lines.
- **R-N6. EN1's where-list repairs: none hides a line.**
  - **v9-12** (the shrinkage blend c̃ = (n_k c̄(k) + n_min c̄)/(n_k + n_min)) is a no-gradient ratio of decayed sums with a pseudo-count: n_k c̄(k) is the slot ratio's own decayed numerator. So it is a primitive.
  - **v9-4** (masked LayerNorm) is LN over a stated index set: a primitive.
  - **v9-1(c)** (`keep_ch`) is the harness's flag (a running percentile), a primitive since EF3. EN2 says why it is no entrant's line.
  - **v9-8** (ŝ born at the population RMS) is an initial value of a primitive.
  - **v9-7** (Δt^b) is R-N3.

  The defect in v9-1(c) is one of content, not of count (EN1-S1).
- **R-N7. D19 is not counted in any file.** His 0.1-s step in her body's coordinates, standardised by a running RMS, enters only the harness's keep flag. R is already displayed in every strong setting that reads it.

---

## The checks the brief names, in one place

| Check | Verdict | Where |
|---|---|---|
| **W3′ per target and r10** | ✓ in EN2 W3′ (a)–(f), with the pinned-door test. **EN2's door argument is right, and it refutes EN1's repair and EN6's statement of D19:** a forecast of him read through R is not admissible at `strong`, whether decoded from code• or from code° (below) | EN1-S1, EN6-S1 |
| **The keep statistic through her body map (D19)**: his previous frame through R | ✓ admissible: R is evaluated only at his recorded frames, so pinning R's outputs pins the flag. **A persistence reference measures his movement, not his surprise.** A no-gradient AR reference in reading space is admissible and makes it a surprise (EN2-m1) | EN2 |
| **EN1's finding:** the forecast of him inside D19 must come from code° | **Half right.** code• is a route, as EN1 says. But μ•_t = L G_τ o•_t ⊕ D_θ(·), and o•_t is the attention mix of his **raw stored rows** (in `ttt`, his network W•, trained on his raw futures). So R(μ•_t) moves when his raw frames move with R's outputs pinned, **whichever code feeds D_θ**. Identity 34′'s phrase "forecasts made from code°" is false as written | EN1-S1 |
| **fp32 generator output** | ✓ EN2 §2.2. CCEM1's "last layer fp32 out" was insufficient: the last layer's inputs (tanh of bf16 pre-activations) carry independent per-module rounding of the same order as the output's. EN2's table matches that reasoning; `all_fp32` is the right written form | EN2 |
| **J-ae′: typed, seat-symmetric body; fresh draw** | ✓ (1·b′): one input type in all four slot–seat pairs; his other slot reads e°. The fresh draw is ✓, and **EN3's typing-draw rule is the correct "train as live" rule** (below). The typed partner input is affine, not convex: ‖q‖₁ ≤ 3 ✓, so ‖ĝ(e°)‖ ≤ 3B_G ✓; MLP_b's other slot is trained on convex readings only (EN3-m2) | EN3 |
| **EN3's comonotone need share** | **Stronger than the label says.** The shared-draw coupling is the W₂-optimal (monotone-rearrangement) coupling of act and twin per coordinate. It is the only one of the three couplings named that gives a zero share when the two laws coincide, which ϑ_N's satiation argument needs. Under a strictly monotone (location–scale) mechanism, counterfactuals are identified within that model class (Nasr-Esfahany, Alizadeh and Shah, ICML 2023) | EN3 |
| **The body's reset and absence clock** | ✓ The affine scan mask A_t = (1 − b_t)a_t, B_t = a_tb_tζ*_∅ + (1 − a_t)ζ*_t is re-derived, and is associative. With A = 0 at a birth, no gradient crosses it. Stopped with "moves" gives Δt^b = 0, so ζ is held ✓ | EN4 |
| **EN5's clock fixed point** | ✓ in all eight cells. M = Λ^pull − ϖS is accretive, so ‖(I + r_min M⁻¹)⁻¹‖ ≤ 1. sym(A_c) = −r_min I − Λ^pull ⪯ −r_min I gives the trajectory bound ‖z₀‖ + 2‖ẑ_c‖ and the floor's contraction. **P7's constant (1 + 2‖ẑ_c‖)² is right, and CCEM1's (1 + ‖ẑ_c‖)² was wrong:** ‖I − e^{κA}‖ reaches 2 for a half-turn rotation | EN5 |
| **EN5's path-length lived change** | ✓ linear write; ✓ degree-1 homogeneous. **Refinement-consistent only for collinear increments:** for a curved path, Σ‖Δ‖ is the 1-variation and grows under refinement (chord ≤ arc), and measurement jitter adds a rate ∝ its RMS per frame (EN5-m1) | EN5 |
| **EN5's G5 bound** | the dilute bound omits the frame's time channels (clock, validity time), which can each dissipate up to r_max·δ = 2 nats per frame at the generator cap. It is stated as a lower bound, so it must include them (EN5-m2) | EN5 |
| **EN6's shrink ladder and residual in line (2)** | ✓ the residual is named (R4 met). ✓ With η̄ inside the trust region, the effective factor s^pη̄ ∈ (0, 1), so CCEM1's R5 bound holds. ✓ In (2s) the exact W₂ line step gives ‖r″‖² = ‖r′‖² − (2η − η²)‖u′‖², so the ratio is at most W₁'s alone. **The order (W₁, then W₂) is the right one** (variable projection, below). ✓ The ladder's precedence (stability, then fidelity at "off") is coherent. The 1 % is an engineering constant that a per-step certificate could replace (EN6-m1) | EN6 |
| **Every join written this round** | J-ae′ 892 ✓ (three lines); H′ 741 ✓; J-ta′ 691 ✓ with a seam (EN3-m1); J-p1 456 ✓; J-p2 332 ✓; J-tp 563 ✓; store join 447 (shown). Written here: J-ae-p (965), J-ta″ (690 / 722), J-tp-seq (595) | Joins |

---

## EN1: code base v9 and harness v13

### Strongest form
**One frozen code base whose 28 display blocks are EM1's, byte for byte, while every objection the three EM critics raised against v8 is a where-list item with its own test and a flag that restores the owner's form.** Re-derived here:
- **identity 23⁗** (v9-12): c̃ > 2 ⇔ n_min(c̄_r − 2) > n_k. So a calibrated slot is exactly unbiased once n_k ≥ n_min(c̄_r − 2), and at every n_k when the row ratio is ≤ 2 ✓. The blend is continuous in n_k, which repairs CCEM1's EM1-m2;
- **the floor-visibility arithmetic** (v9-14): half-life × log₂ of the fade, for example 14.4 lived minutes after a week at floor "1 per week" ✓, all nine figures checked;
- **the departure table:** every owner's form at a flag with a bit-for-bit test, v9's form with a departure test. That is the right shape for "v9 departs from an owner";
- **the bite denominator** (v9-11): every EK4-rule bound judged on flagged moments. This is mathematically necessary: a 0.1 % step rule cannot see a bound that binds on a set of measure < 0.1 %.

### Serious objection
- **EN1-S1. The D19 form hosted under `strong` (`keep_fc = code_her` inside `hers_R`) fails v9's own defining test, and identity 34′ is false as written.**
  - μ•_t(0.1 s) = L G_τ o•_t ⊕ D_θ(code, …). The first summand is the attention mix of his raw stored lived rows, and the record permits those to be read back as his own forecast and no further. Decoding the second summand from code° removes only the decoder's route.
  - With R's outputs of his recorded frames pinned (EN2 W3′.3), a perturbation of his raw frames moves his rows, so μ•, so R(μ•), so the flag, n, and her rows' (M, Λ). `p3.her_state` would fail, and strong would read "not implemented" on every keep × `common` cell.
  - The same holds at `complete` in a weaker form. EN1 and EN6 use "the innovation of his reading rows" there, while EN2 uses one rule in both rows so that the pair stays paired (N5′).
  - *Repair (no token):*
    - host EN2's `keep_stat = hers_reading` in both strong forms. His part is the 0.1-s step of R's readings of his recorded frames, against persistence (or against EN2-m1's reading-space AR reference);
    - retire `keep_fc`, keeping `code_his` and `code_her` only as the evaluation D19-e (`forecast_R`, read by nothing);
    - restate 34′ as: every listed quantity is a function of her rows, of R's outputs **at his recorded frames**, of his validity bits, his words and his presence, and of nothing else of his. Delete "forecasts made from code°".

### Minor objections
- **EN1-m1. Identity 23⁗ assumes ν = ½.** The bias condition is ν c̃ > 1, not c̃ > 2. *Repair:* write the threshold as 1/ν, so the identity survives any change of ν.
- **EN1-m2. Hosted counts.**
  - v9-15 carries J-ae′ at 844 and "≈ 950". On one footing it is 892 (R-N5).
  - EN4's J-b2 is 624, EN5's 303, EN6's 353 / 563 / 385.
  - J-ta′ is 691 as filed, 690 with EN6's line (2).

  *Repair:* replace the [P-ENn] figures with these.
- **EN1-m3. v9-9 hosts EM6's trust-region form, with η̄ outside the clip ("the stricter").** EN6 moved η̄ inside, with a fidelity reason (§4.1), and EN3's J-ta′ kept it outside. *Repair:* one form in v9, EN6's (inside). The non-expansion statement is unchanged (EN6 §3.1). `ttt.gn_nonexpansive` is tested before the box.

### Expressivity
Unchanged from v8 (CCEM1's table). What v9 adds is correctness, not reach:
- the strong form as one function in every reader;
- a calibration floor continuous in its evidence.

---

## EN2: Principle 3 final

### Strongest form
**One body map, one rule for every reader, and a test that defines the rule exactly:** pin R's outputs at his recorded frames, perturb his raw channels, and require bit-identity of every listed quantity. Three mathematical contributions this round:

1. **The door argument.** Any reference for his surprise that evaluates R at a forecast built from his raw stored values leaks those values into her keep count, because pinning R at recorded frames does not pin R at a forecast. Persistence in her body's coordinates is admissible. A private toy shows 0 against 0.78.
   - This is information-flow reasoning, and it has a name. `p3.her_state` is a **non-interference** test (Goguen and Meseguer 1982): his raw frames are the "high" input and her state the "low" output, with R as the only declassifier.
   - The D19 forecast route is an **implicit flow through a declassifier evaluated at a non-declassified argument**, the classic failure that the declassification literature catalogues (Sabelfeld and Sands 2005, from memory).
2. **fp32 through the whole generator** on the decode path, with the reason the last layer alone is not enough (above).
3. **One rule in both strong rows**, so that Δ(complete ‖ strong) contains no change of keep criterion.

### Serious objection
None.

### Minor objections
- **EN2-m1. Persistence makes his part a movement energy, not a surprise.** A smooth, predictable movement of his (steady speech prosody, a slow head turn) raises m• on every frame. The running percentile then flags his predictable motion. EN2 names this itself (§18.1) and says no forecast is admissible without a new head and loss.
  - *Repair (no head, no loss, no token):* **a reading-space AR reference.** Let r̂•_{t+0.1} = R•_t + A ⊙ (R•_t − R•_{t−0.1}), where A ∈ ℝ⁴⁸ is a per-dimension no-gradient running regression coefficient (a ratio of decayed sums of products of successive reading steps, clipped to [0, 1]), and let m• = mean_d((R•_{t+0.1,d} − r̂•_{t+0.1,d})/ŝ_d)².
  - It evaluates R only at his recorded frames t − 0.1, t and t + 0.1, so the pinned door passes. It is persistence at A = 0 (`keep_ref ∈ {persist, ar1}`).
  - It is an engineering arm chosen by flag agreement with `forecast_R` at `complete`, where that form is admissible, never by loss.
  - c• must also be 0 when the frame at t − 0.1 is invalid or across a gap.
- **EN2-m2. The 48 reading dimensions mix 16 simplex coordinates with 32 latents under one per-dimension scale** (EN2 §18.2). *Repair:* EN2 logs q̃'s share of z̄². Add the arm "his part in latent dims only, q̃ by the Hellinger step 2(1 − Σ√(q̃_t q̃_{t+0.1}))", which is admissible for the same reason, so the simplex part is measured on its own geometry.
- **EN2-m3. `forecast_R` as an evaluation at `strong` is itself a route.**
  - It reads his raw stored rows into a quantity compared with her flag.
  - *Repair:* register it as D19-e with the label EN2 gives, and add `guard.d19e_unread` (no Rule A, gate, cut or keep reader), as D is guarded.

### Expressivity
As CCEM1 for EM2, plus one statement no other entrant makes: **a learned system whose privacy property ("his raw values reach her only through her body map") is checked as exact non-interference with a single declassifier, per operator cell.** Nothing in the attention, SSM, memory-network or Kalman literature carries such a property as part of the operation. The nearest literature is language-based information-flow security (Sabelfeld and Myers 2003, from memory), which certifies programs, not trained maps. Slotted for EO.

---

## EN3: J-ae final (her acts on a seat-symmetric, typed body inside the chain)

### Strongest form
**The loop need → read → act → body, with every slow state she reads carrying only a ϑ-share of what her present need put into her act**, now including her model of his body. Four results are re-derived here.

1. **Six typing routes, each closed.** The new sixth, **the typing draw follows the frame**, is the correct "train as live" rule:
   - live, her rendered frame is her act at the live draw ε and is typed at ε;
   - in training, a scheduled frame generated at ε′ must be typed at ε′, because act − twin = (ẑ − ẑ^tw) + (e^{ŝ/2} − e^{ŝ^tw/2}) ⊙ ε depends on the draw whenever ŝ ≠ ŝ^tw.

   Typing it at the implied ε would subtract the wrong need share whenever the need moves the act's spread.
2. **The comonotone (shared-draw) counterfactual is not an arbitrary choice.**
   - For each latent coordinate, the shared draw maps act to twin by the monotone rearrangement z ↦ ẑ^tw + (σ^tw/σ)(z − ẑ). This is the optimal-transport (W₂) coupling of the two laws, so E‖c − c^tw‖² = ‖Δμ‖² + ‖σ − σ^tw‖², the smallest need difference consistent with the two marginals.
   - Independent draws give E‖c − c^tw‖² = ‖Δμ‖² + Σ(σ² + σ^tw²). **That is non-zero even when act and twin have the same law, so ϑ would not be inert at satiation.**
   - So among the three couplings the record names (comonotone, independent, antithetic), **only the comonotone one meets ϑ_N's own satiation argument.**
   - Truncation and the clamp are monotone, so the coupling stays comonotone under them.
   - Under a strictly monotone (location–scale) mechanism the counterfactual is identified within that model class (Nasr-Esfahany, Alizadeh and Shah 2023). What the data cannot rule out is the model class, not the coupling given the class.
3. **Proposition B′** with one constant ✓. The affine partner weights have ‖q‖₁ ≤ 1 + ‖q̂ − q̂^tw‖₁ ≤ 3, so ‖ĝ(e°)‖_∞ ≤ 3B_G ✓.
4. **The count is honest:** 892 with the gate and floor where EM4 put them (R-N5).

### Serious objections
None. EM3's two serious objections (the draw; the untyped partner slot) are repaired exactly as CCEM1 asked, and CCEM3's (ϑ_N's slot) by `lived_share`.

### Minor objections
- **EN3-m1. J-ta′'s line (2′) is EM6's form (η̄ outside the clip), and EN6 moved η̄ inside** (diffed: the two lines differ only there). *Repair:* take EN6's line (2) as filed. J-ta′ becomes 690. If EN6's ladder adopts (2s), J-ta″ is 722 (Joins).
- **EN3-m2. His other slot is trained on convex readings and fed affine ones.** θ_b trains on her seat, whose other slot holds o• (convex q). His seat's other slot holds e°, whose q may carry negative mass up to 2(1 − ϑ). This is EM4-S1's defect in a milder, ϑ-dependent form.
  - *Repair (an arm, about +10 tokens):* type the q-part in log-weights: q = softmax(log q̃ − (1 − ϑ)(log q̂^w − log q̂^{tw,w})). This is convex, exact at ϑ = 1 and exactly the untyped q when q̂ = q̂^tw, so the satiation identity is kept.
  - The z-part stays affine (it lives in ℝ³²).
  - Book `partner_q = logit` beside `affine` at stage-B gate scale. Report ζ¹'s sensitivity per ϑ level; adopt neither by loss.
- **EN3-m3. On clamped frames the training act is not her recorded latent.** With |ε| clamped, c^z ≠ z^R, so act − twin is evaluated at the clamp boundary while the written value starts from her recorded reading.
  - *Repair:* none needed beyond the log EN3 already keeps (clamped share). Add the label "on clamped frames the need share is computed at the boundary quantile". The coupling stays comonotone (above).
- **The label (CCEM1's EM3-m1) should be sharpened, not removed:** "need share under the shared-draw (W₂-optimal, comonotone) coupling: the only coupling of the three that is zero at satiation; identified within the location–scale model class, not beyond it."

### Expressivity
- **The field's own:**
  - the comparator model and efference copy;
  - Pearl's abduction–action–prediction;
  - **counterfactual identifiability for bijective mechanisms** (Nasr-Esfahany et al. 2023);
  - **optimal-transport couplings** (the comonotone coupling as the 1-D Brenier map);
  - scheduled sampling with its improperness.
- **Against attention, SSMs and gated cells:** none separates "what I did" from "what I would have done at zero deficit, at the same noise". A decoder-only sequence model cloning both seats has no twin and no typed memory.
- **Still not represented:** influence identified under feedback (EN3 §14 lists it). Slotted for EO.

---

## EN4: body variables on the absence clock

### Strongest form
**Eight satiable variables per seat, one law, one input type on both seats, a scan that restarts exactly at a life's birth, and a step that follows the operator's clock.** Re-derived:
- **The affine birth mask** keeps the scan associative, and kills gradient across the birth (A_t = 0).
- **Stopped with "moves" equals "only fades"** for the body: Δt^b = 0.
- **"One Δt step = two Δt/2 steps"** and **"a gap step is exact"** are labelled primary only, as CCEM1 asked. Both follow from frozen rates, and both fail under `rates_read_state`.
- **One map, written once, is shorter (624)** and removes the off-distribution evaluation that EM4-S1 found.

### Serious objection
None.

### Minor objections
- **EN4-m1. Her own seat now reads her own frame through R†∘R, so R's reconstruction error enters her own rates.** EN4 logs `R.recon_own` and predicts the price.
  - This is forced: the only seat-symmetric alternative under `strong` is the reading on both seats (602), since raw on both is weak. CCEM1 R7 showed the reading is never less informative than R†∘R of it.
  - *Repair:* keep R†∘R as filed (equal widths with the weak row, which is EN4's reason). **Book `body_map = reading` as a full-run contrast, not only a gate arm,** if the gate shows `R.recon_own` above R's validation floor. Then the information R†∘R discards is priced where it matters.
- **EN4-m2. The rest balance ζ*_∅ is a learned function of θ_b, so a life's starting body changes with training.**
  - This is harmless for the scan, but under the K4 phase and across checkpoints "a new life starts at rest" means a different rest.
  - *Repair:* log ζ*_∅ per checkpoint beside the alive conditions, and label it "the birth value is learned".
- **EN4-m3. The time-scale log.** k̂·L_b is printed ✓. Its first-order form ∂ζ_T/∂log k ≈ kL_b(ζ* − ζ₀) also needs the factor (ζ* − ζ₀): a variable born at its balance receives no gradient at any k.
  - *Repair:* print |ζ* − ζ₀| beside k̂L_b, so a "dead" variable is told apart from a "slow" one.

### Expressivity
- **Against SSMs** (S6, LRU): the same class of input-dependent diagonal relaxation with exponential (log-space) rates. Its packed-sequence resets match Mamba's per-sequence resets, here with a learned rest value and a bounded, satiable readout.
- **Against gated cells:** rates never read ζ (primary), so the body has no self-exciting loop.
- **The field's own:** allostasis, homeostatic RL (Keramati–Gutkin), and the operator's clock in place of a fitted one.

---

## EN5: time as a path, final

### Strongest form
**A linear neural CDE on both people's joint path in which, within each 100 ms:**
- time acts first (the exact augmented flow of the clock, validity times and boundary, with the lived change's dissipation);
- movement turns what is held;
- every write that measures the moment, its direction and its amount, is added last and is exactly linear in its own increment.

Re-derived here:
- **the clock's fixed point in all eight (pull, floor, flow) cells** (table ✓), with the trajectory bound and the floor's contraction;
- **P7's corrected constant** (1 + 2‖ẑ_c‖)² ✓. The correction is right against CCEM1, whose ‖I − e^{κA}‖ ≤ 1 is false for rotations;
- **"pull off ⇒ a_c = 0"** kept by gating the whole write with π_pull, which gives the row its plain reading (no learned rest point plays any part);
- **the length q = ‖W_q u‖:** homogeneous of degree 1, so "off" is off on both moment channels. It also cuts the generator's growth from quadratic to linear in a moment's size, which is what drove the fp64 share.

### Serious objection
None.

### Minor objections
- **EN5-m1. "A moment counts the same whether it arrives in one frame or in several" holds for collinear increments only.**
  - For a curved movement, Σ‖Δ‖ over finer frames is the 1-variation and only grows under refinement (chord ≤ arc). A `hold`-delivered lump therefore counts at most what its frames would.
  - Measurement jitter of RMS σ per channel adds ≈ ‖w_q‖σ√(dim) to q on every frame, so q carries a noise-driven second clock. Under EM5's square that term was σ², smaller for σ < 1.
  - *Repair (no token):*
    - restate `path.q_refinement` as "collinear splits"; add "chord ≤ arc" as the stated inequality;
    - log the **jitter rate**: q per lived minute on frames whose 0.1-s decoder surprise is below its median, printed beside the clock column;
    - if it is comparable to the clock's dissipation, book a gate arm `q_smooth`, the length of the validity-weighted EMA path ȳ at a 0.3-s constant (already a primitive in line (1)), labelled engineering.
- **EN5-m2. The G5 dilute bound omits the frame's time channels.**
  - On a frame the clock (δ = 0.1 s) and the validity times also dissipate, each up to r_max·δ = 2 nats per coordinate at the cap (r_max = 20). The printed "older content keeps ≥ exp(−r_max Σ_p‖w_q‖_∞ℓ‖ŝ‖)" is therefore not a lower bound.
  - *Repair:* multiply by exp(−r_max δ(1 + Σ_g η_g v̄_g)), and print both factors. The time factor is the same at every level, so the levels' spacing is unchanged.
- **EN5-m3. P7's affine column under a floor is (I − e^{κA})z*, not (I − e^{κA})π_pull ẑ_c.** Since ‖z*‖ ≤ ‖ẑ_c‖ the bound stands. *Repair:* write z* in §1's matrix (cosmetic).

### Expressivity
- **The field's own:** linear and log-signature neural CDEs (Kidger; Walker; Cirone), Lie–Trotter splitting, and now **the 1-variation as a learned clock**: a time-reparametrisation-invariant amount of change, which makes the state invariant to how slowly a movement is drawn but not to its shape.
- **Against Mamba:** the commuting diagonal corner.
- **Against DeltaNet:** rotation minus dissipation in place of projection.
- **Against gated cells:** linear in z for every path.

---

## EN6: test-time memory, final

### Strongest form
**Two small per-person networks per conversation, each taking a model-exact Gauss–Newton (Cauchy) step on its own displayed loss.** Its actual effect on the fit is logged, and its bounds are judged on the moments where they matter. Re-derived:
- **R5 with η̄ inside the trust region:** the effective factors s^pη̄ ∈ (0, 1) keep ‖r′‖² ≤ ‖r‖² − (2 − Ση′)Ση′‖u‖² ✓.
- **(2s) and variable projection.** f = W₂ tanh(W₁k + b) is a separable nonlinear least-squares model. Taking the linear block last at the actual h′ is the logic of **variable projection** (Golub and Pereyra 1973): the linear parameters are eliminated exactly given the nonlinear ones.
  - Hence the right order is EN6's: W₁ first, then the exact W₂ line step, which can only lower the ratio left by W₁.
  - The reverse order would leave W₁'s curvature error uncorrected.
- **The ladder's precedence** (stability, then fidelity at "off") makes CCEM2's shrink and CCEM3's raise compatible, without deciding the singular-evening row.

### Serious objection
- **EN6-S1. The where-list states D19 at `strong` as "R's reading of his recorded frame at t + 0.1 s against R's reading of his forecast mean". That form fails EN6's own §2.4 test.**
  - In `ttt` his forecast mean is L G_τ f_{W•}(…), and W• is trained on his raw futures. With R pinned at his recorded frames, his raw frames still move W•, so R(μ•), the flag, n, and ω^{∘,i} under keep (n).
  - That is r10 reopened through his own network.
  - *Repair (no token):* EN2's `hers_reading` (his 0.1-s reading step against persistence or EN2-m1's AR reference) at `strong` and at `complete`.
  - Run §2.4's test with the pinned door and the power check (unpinned: her key must move), as EN2 W3′.3 specifies.

### Minor objections
- **EN6-m1. The 1 % ratio rule could be a certificate.**
  - On the W₁ step the actual residual differs from the linear one by at most ½·max|tanh″|·‖√w ⊙ W̄₂‖ per writer times the squared pre-activation move, with max|tanh″| = 4/(3√3) ≈ 0.770 and the move ≤ ε_a by the trust region.
  - So the step provably decreases the fit whenever η(2 − η)‖u₁‖² ≥ 2‖r‖·0.385‖√w ⊙ W̄₂‖ε_a²√|𝒲^p| (to first order in the error).
  - *Repair (log only):* print the **certified share** beside P(ρ̃ > 1). A rung adopted on R-ratio then also says how much of its safety is proved and how much is observed.
- **EN6-m2. (2s) is predicted to be the operation actually trained** (§4.3: the ladder likely ends at (2s) with ε_a ≥ 4). *Repair:* say so in the count section and in v9's H6 row ("the run reports 385 when (2s) is adopted"), so no report presents 353 for a run that used 385.
- **EN6-m3. The writer-span step is still open.** CCEM1's suggestion stands: a damped Gauss–Newton solve for W₂ within the ≤ 14 writers' span (a ≤ 14 × 14 system per person), the VarPro solve of the linear block. It is a closed form of (1), so it stays inside line (2), and it lies between Cauchy (EN6) and GLS (v9's C). *Repair:* an arm `w2_step = span_gn` for EO, or left open, labelled.

### Expressivity
- **Against linear attention and fast weights:** the linear corner is NLMS / GDN-λ.
- **Against TTT, Titans and Miras:** a model-exact length and, with (2s), an exact solve of the linear block's line.
- **Against the mesa layer** (von Oswald et al.): first order in W₁, exact along a line in W₂, and nonlinear in features.
- **Against memory networks:** function, not slots.
- **Against Kalman fast weights:** still uncalibrated. The writer-span solve with a damped Gram matrix would supply the missing posterior covariance of W₂ in the writers' span (EN6-m3).

---

## Expressivity across the round (one table)

| Family | EN1 (v9) | EN2 (P3 final) | EN3 (J-ae′) | EN4 (body) | EN5 (path) | EN6 (test-time memory) |
|---|---|---|---|---|---|---|
| **Attention** | the store's read | values about him through her decoder | knows which inputs it caused, and the need share | deficit as query; exact off switch | fixed size; increments | recall through learned features |
| **SSMs (S4, Mamba)** | key-addressed Kalman write | — | — | the S6 class, bounded, satiable, birth-reset | non-commuting; Mamba is the commuting corner | gradient update through a nonlinearity |
| **Linear attention, fast weights** | nests GDN-λ/γ/κ | Kalman fast weight in a shared latent | — | — | rotation − dissipation | linear corner = NLMS |
| **Gated cells** | gates as rates | — | the act head | rates never read ζ | no gate reads the state | per-unit decay rates |
| **Memory networks** | evidence-counted slots | content through her encoder | typed memory of her acts | need chooses recall | none | function, not slots |
| **Kalman fast weights** | exact J-writer GLS | per latent row; curvature-aware decode | — | — | — | first order (span solve open) |
| **New-field links this round** | — | **non-interference with one declassifier** (Goguen–Meseguer; Sabelfeld–Sands) | **W₂-optimal coupling; bijective-SCM identifiability** | packed-sequence resets | **1-variation as a learned clock** | **variable projection** (Golub–Pereyra) |

**What no entrant represents yet:**
1. **influence identified under feedback** (her live ε as an instrument; unwritten for two rounds);
2. **certainty over the reading of him within a frame;**
3. **a calibrated test-time memory** (the writer-span solve);
4. **an operation whose Principle-3 property is a type, not a test:** non-interference by construction across every host.

**Originality.** Three ideas this round I cannot place in the cited literature as such:
- **EN2's door argument:** a privacy property of a trained map stated and tested as exact non-interference with one learned declassifier;
- **EN3's draw-follows-frame typing rule:** a counterfactual typing that is correct under scheduled sampling;
- **EN5's lived change as a path length** inside a linear CDE.

EN6's (2s) is a known splitting (block coordinate descent, variable projection) used for a new purpose: keeping "off" off while keeping the step safe.

---

## Most promising and boldest

- **Most promising: EN6.**
  - It is a new state type with a step that is a closed form of its own displayed loss.
  - In the ordered form, the linear block's line step is exact on the actual network, so the ratio is bounded by the nonlinear block's alone.
  - Its serious objection is one sentence of its where-list, repaired by EN2's statistic at no token.
  - Its lean set is ≈ 21 data-centre hours and fits the card with the widest headroom of the new fields.
  - The decisive comparison (`f = linear`, v9's S at equal state) is one paired run.
- **Boldest: EN3 (J-ae′).**
  - It is still the only entrant with a closed loop need → read → act → body → memory.
  - ϑ_N's argument holds exactly at satiation, and the coupling behind it is now shown to be the only one of the three named that can carry that argument.
  - It is longer (892) and rests on a body that Seamless trains to minutes only, which is why it is bold rather than promising.
- **The most consequential finding of the round is EN2's** (the door argument). Without it, every strong row in v9 and in EN6 would fail its own defining test on the keep cells.

---

## Joins and special cases (each at most three equations)

**Special cases, verified:**
- v8 = v9 at `nest.em1_0a` and `nest.em1_p3` ✓.
- EM2 = EN2 at `keep_stat = hers`, `decode_prec = bf16` ✓.
- `hers` = `hers_reading` at c• ≡ 0 ✓.
- J-ae′ at ϑ = 1 is EN4's seat-symmetric J-b2 with the act head (`ae.nest_jb2`) ✓. Its typed partner slot equals the untyped one at ϑ = 1 ✓.
- EN4's J-b2 at W_Q = 0, gate off and w_δ¹ = 0 is v9's chain primary ✓.
- EN5 at `q_form = sq`, `q_write = inside`, EM5's a_c is EM5 (`nest.em5`) ✓.
- κ ≡ 0 is the stopped clock ✓.
- EN6's (2s) at one block per person is (2) ✓ (W₁ frozen: the W₂ step alone).
- At `f = linear` both forms are NLMS per writer group ✓.

**Joins written or recounted here** (displays in /tmp/claude-0/CCEN1/joins_ae_p.md; counts on CCEH1's script).

- **J-ae-p: J-ae′ on lived time** (CCEM3's join 3, at EN-figures).
  - **The lines:**
    - (1·ch-p·e), EN5's chain on lived time with her typed write value y°: 134 tokens, plus the path's monotone part counted inside, as in J-p2 (63);
    - (1·b′), EN3's body: 178;
    - (3·ae′), EN3's read and act: 590.
  - **Count: three lines, ≈ 965 tokens.**
  - **The body's clock:** Δt^b = Δc on absence sub-steps and 0 on the boundary sub-step (EN4 §where-list; R-N3).
  - **Momentum:** refused with momentum (four lines).
  - **What it represents that neither parent does:** her acts, her body and her chain carried on one lived clock, with the need share typed into every slow state she reads.
  - **Positivity:** holds, because only monotone channels enter the chain's transport (J-p2), and EN5's lengths are ≥ 0.
- **J-ta″: EN3's act head on EN6 with EN6's line (2) as filed:** 690 (joint); **722 with (2s)**. This repairs EN3-m1.
- **J-tp-seq: EN6's `complete` row with (2s):** (1c) 168 + (2s) 163 + (3c) 264 = **595**.

**Considered and not proposed:**
- **EN2's AR reference inside any line:** it is a harness statistic, not a line (R-N7).
- **EN5 × EN6** (a path-addressed test-time memory): admissible by folding (1) into (2) (CCEM1). It is about 500 tokens and not written; I propose it for EO's deepening slot only if the 2-designer form is not used.
- **The body inside `ttt`:** still four lines.

---

## For the home desktop (proposed, not decided): picks from all rounds since EA

**Basis.** v13's footing (EN1 B.1–B.2):
- R once and H\*_gate once;
- v9's tests as their own block;
- each owner's phase-0 items inside H10.

The EN owners' lean figures replace the EM ones, net of R and phase 0:
- EN2 lean 20.75 (14.25–27.8);
- EN6 lean 21.2 (14.8–29.5);
- EN4 adder 9.2 (5.9–12.3);
- EN3 J-ae′ adder 5.65 (4.3–7.1);
- J-ta′ adder 7.85 (6.0–10.0).

Data-centre is A100-80G-class GPU-hours, low–high (central). Home is one 24 GB card at κ = 1.3 / 1.6 / 2.0 on the central figure until phase 0a's κ̂ replaces it. Days are home hours ÷ 24 on one card. Chain-type runs are expected nearer κ_chain 1.5–2.0, so rows with a chain block are slightly low at κ 1.6. **This is arithmetic, not a measurement, and the final training set is the operator's. The rows below are priced side by side and are not ranked.**

**Designs this angle proposes (three):**
1. **The map family on code base v9 with EH2 inside** (EF1 → … → EM1 → EN1), with EN1-S1 repaired;
2. **EN2's lean** (weak; `strong` with W3′ and D19 against persistence or EN2-m1's AR reference; `complete` beside, labelled broader; one frozen R; fp32 decode);
3. **EN6's lean** (`ttt_split = person`, strong with EN6-S1 repaired; `f = linear` at full scale; `inner = fixed` and `complete` at the gate; the shrink ladder's contingency booked separately).

The second and third rows are priced alternatives built on design 1.

| Set (priced, not ranked) | Data-centre, low–high (central) | Data-centre days | Home central at κ 1.3 / 1.6 / 2.0 (GPU-h) | **Home days at κ 1.3 / 1.6 / 2.0** | Home span (GPU-h); days |
|---|---|---|---|---|---|
| **1 + 2 + 3** (map family on v9 + EH2; EN2 lean; EN6 lean) | **131.9–248.4 (188.8)** | 7.9 | 245 / 302 / 378 | **10.2 / 12.6 / 15.7** | 171–497; 7.1–20.7 |
| the same if EN6's ladder fires (≤ +1.7) | 131.9–250.1 (190.5) | 7.9 | 248 / 305 / 381 | 10.3 / 12.7 / 15.9 | 171–500; 7.1–20.8 |
| 1 + 2 + 3 with J-ta′ (her acts on EN6's memory) as an adder | 137.9–258.4 (196.7) | 8.2 | 256 / 315 / 393 | 10.7 / 13.1 / 16.4 | 179–517; 7.5–21.5 |
| 1 + 2 + EK5's chain lean + EN4's J-b2 adder + EN3's J-ae′ adder (+ coupling and events gates; CCEM3's composition at EN figures) | 153.1–290.2 (221.4) | 9.2 | 288 / 354 / 443 | 12.0 / 14.8 / 18.4 | 199–580; 8.3–24.2 |

**Why these three designs, on this angle's criterion** (where the mathematics is settled enough that a training run answers a question rather than finds a bug):
- **Design 1:** its lines have been identical for three rounds.
- **Design 2:** Principle 3's strong form is exact by a defining test, once EN1-S1 and EN6-S1 adopt EN2's statistic.
- **Design 3:** the one new state type whose step has a proof and whose decisive comparison is one paired run.
- **J-ae′** is the boldest, but its body is data-silent beyond minutes on Seamless. Its gate is the natural first item of a second wave.

**Second wave, in order** (each on a first-wave checkpoint):
1. J-ta′ (7.85) on EN6's checkpoint;
2. EN4's J-b2 (with the chain) and then J-ae′'s stage A;
3. EN5's lean without the long run, at the 0.5 % cap.

**The final training set is the operator's. Nothing above is chosen.**

---

## Slots for round EO (a widening round)

EO is a widening round: at least half of the designers start from new fields or viewpoints. Every slot keeps the rules: at most three equations, learned and not derived, trained end to end on real interaction data, and implementable directly. If EO starts after 2026-12-23 03:00 KST it has 2 designers and 1 critic.

### Six designers (four from new fields)

| Slot | Kind | Task |
|---|---|---|
| **EO1** | deepening | **Code base v10 and harness v14.** Fix D19 everywhere (EN2's `hers_reading` in both strong rows; `keep_ref ∈ {persist, ar1}`; `forecast_R` as the guarded evaluation D19-e); restate 34′; set the trust-region form to EN6's; update the hosted counts (J-ae′ 892, 303, 353 / 563 / 385, J-ta″ 690 / 722); re-sum B.1 with the EN critics' sets, none ranked |
| **EO2** | deepening | **Test-time memory with a variable-projection step:** EN6 with the W₂ block solved in the writers' span (damped, ≤ 14 × 14 per person) inside line (2), between Cauchy and GLS. Its posterior covariance in that span is the first calibrated test-time memory; the certified-decrease log (EN6-m1) is included |
| **EO3** | **new field: temporal point processes** | Her state as the intensity state of a neural Hawkes / continuous-time process (Mei and Eisner 2017 and descendants), driven by both people's events and by the absence clock natively. Three lines; compared with EN5's path and v9's chain on the same gap law |
| **EO4** | **new field: Koopman operator learning** | The joint dyad lifted to learned observables, with a linear evolution whose spectrum is constrained (stable, with a learned clock). Compared with S4/Mamba and EN5 on what a spectrum can and cannot hold (rotation, non-commuting order) |
| **EO5** | **new field: information-flow security** | An operation in which Principle 3 is a **type**: provenance-labelled state, with his raw stream unable by construction to reach any of her state except through R (a declassifier). It is checked statically, with EN2's test as its dynamic witness. Three lines, hosted on v10 |
| **EO6** | **new field: causal inference under feedback** | Influence identified under feedback: her live ε as an instrument for his response, written as an evaluation wired to nothing, with every route to the forecast handle registered. On Seamless it is labelled "open-loop data: no instrument". If judged premature, it is a predictive-coding (energy-based inference) operation instead |

Critics: CCEO1 mathematics and depth; CCEO2 trainability on the home card; CCEO3 goal and principles.

### Two designers, one critic (at least one from a new field)

| Slot | Kind | Task |
|---|---|---|
| **EO-a** | deepening | **v10 + EN6's span step:** EO1's D19 fixes and counts, and EO2's variable-projection step for the first wave's memory row |
| **EO-b** | **new field** | **Temporal point processes (EO3)**, because the absence clock is the record's longest-open question and a point process holds it natively. If the operator prefers Principle 3 as a type, EO-b becomes EO5 |

The single critic covers mathematics, trainability and the checklist together.

---

## Statement

- **Counts:**
  - EN1 and EN2 are byte-identical to their parents (2,963; 485 / 595).
  - EN3: J-ae′ 892 (+12.9 % against EM3's AE; R-N5); H′ 741; J-ta′ 691 (690 repaired).
  - EN4: 624 (−2.2 %, shorter).
  - EN5: 303 (+1.7 %).
  - EN6: 353 (+3.5 %); `complete` 563; (2s) 385, one admissible rule (R-N4).
- **Rulings:** one rule for what sits in a line (R-N1). a_c, the body's step time and its reset stay in the where-list. The gate is in the line. EN1's where-list repairs hide no line.
- **Out:** none.
- **Serious objections, each repaired without a line:**
  - EN1: the hosted D19 reference (a forecast of him, from code° or code•) fails the defining test; adopt EN2's statistic;
  - EN6: the same D19 form in its where-list.
- **Most promising:** EN6. **Boldest:** EN3 (J-ae′). **Most consequential finding:** EN2's door argument.
- **Joins:** J-ae-p (≈ 965), J-ta″ (690 / 722), J-tp-seq (595), each three lines.
- **Picks (proposed, not decided):** the map family on v9 with EH2, EN2's lean and EN6's lean: 188.8 data-centre GPU-h central, ≈ 12.6 home days at κ 1.6 (10.2–15.7 at κ 1.3–2.0). Alternatives are priced beside it, none ranked.
- **EO:** a 6-designer version (four new fields: point processes, Koopman, information-flow typing, causal inference under feedback) and a 2-designer version.

No experiments, training or simulations were run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
