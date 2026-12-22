# Critic CCEU1, round EU: mathematics and depth

Critic CCEU1, 2026-12-22. This review covers EU1–EU6 against op-round-EU/00-brief.md, following each bullet of its Critique section. Every objection carries a repair. A design is out only if no repair keeps it at most three equations, learned and unnamed. I decide no operator switch, label no default as chosen, and rank no training set: the final set is the operator's. I propose no fixed text for Claude.

**Read:** the EU brief; problem-core-operation.md (the decision of 2026-12-21, last section); brief.md at the repository root (there is no research/mechanism/brief.md); the top of report.md (the summary, the open list with its context notes, Report 145); CCET1, CCET2 and CCET3 in full; EU1–EU6 in full where they touch a count, a proposition, an interface, a primitive or a price; ET2–ET6 where an EU file builds on them; ES4's χ• definition; EH2's displays and objects. training/data was not opened, and no data was opened.

**Private files** in /tmp/claude-0/CCEU1/. None of this is evidence.
- len.py, len2.py: CCEH1's script, copied unchanged (byte-identical to CCET1's copy), run over every display block of EU1–EU6, ET1–ET6 and EH2.
- blk.py: extracts display blocks; EU1's blocks are byte-identical to ET1's, EU3's to ET4's (labels aside).
- art.py: the same script with one change, a thin space before a letter replaced by a space, to find where the script glues two tokens (§0).
- chk.py: ET2/EU2's record-level reach and its 10⁻² point; the glue scan.
- sm.py: EU4's map at N = 256, R = 4 with aligned, norm-saturated loadings, iterated from two starting points (the uniqueness finding of §4); and a hard-tanh variant.

**Web:** one search. It confirmed Ścibior and Wood, "Differentiable Particle Filtering without Modifying the Forward Pass" (arXiv 2106.10314): the forward pass is unchanged, and the gradient estimates are unbiased **if the forward estimator is unbiased**. That condition matters for EU5 (§5). Every other citation is from memory and is marked where it carries a claim.

---

## 0. Equation count first: longer or shorter

**Footing.** CCEH1's script, run unchanged over every display block, labels included; CCEB1's convention as kept through CCEN1's R-N1 and CCEO1's R-O1 to R-O6. R on two footings, as each parent filed: R wr. = R sym. + 79 (ER1/EN4 footing: EU2's A and C, EU6) or + 83 on R sym. / + 103 on weak (EQ6/ES3 footing: EU2's B, EU3, EU4, EU5). State rules: CCER1's R-R1 (context, not a test).

| Design (setting) | Lines (my run) | Weak / R sym. / R wr. | Parent or nearest earlier line (same footing) | **Longer or shorter** | State rules | Serious | Minor | Out? |
|---|---|---|---|---|---|---|---|---|
| **EU1** v10.6 + harness v20 | (1S) 78, (2S) 39, (1C) 104, (2C) 94, (3) 156 | **2,954** (28 blocks) | ET1 2,954 | **same (0 %)**; blocks byte-identical | S 2, C 2 | 1 | 4 | no |
| **EU2 A** J-allo-a frozen | (1·b) 219, (2·s) 123, (3·r) 120 | — / **462 / 541** | ET2 468 / 547 | **shorter, −6 (−1.3 % / −1.1 %)**: the display seam (ℓ(x, 𝟙^gap) → ℓ(x, 0)) | 1 | 0 | 3 | no |
| **EU2 B** J-vp-n | (1·n) 365, (2) 167, (3·n) 114 | **619 / 666 / 749** | ET5's J-vp-n 618 / 665 / 748 | **+1 on the script, 0 in content** (a re-braced subscript; §0 below) | 3 | | | |
| **EU2 C** J-rp-hq·𝒮 compact | (1·rp-𝒮) 352, (2·rp) 206, (3·rp-n) 186 | — / **744 / 823** | ET3 749 / 828; CCET1's bound compact 744 / 823 | **shorter than filed, −5 (−0.7 % / −0.6 %); identical to the bound form** | 4 | | | |
| **EU3** record line J-tc-a·h | (1·r) 180, (2·r) 254, (3·r) 483 | **917 / 937 / 1,020** | ET4's H 917 / 937 / 1,020; ET6's J-tc-a 942 / 962 / 1,045 | **same as H; −25 (−2.7 %) on ET6** | 3 | 0 | 4 | no |
| EU3 E | 180, (2·E) 457, (3·E) 519 | 1,156 / 1,176 / 1,259 | ET4 E | same | 5 | | | |
| EU3 perm arm | 180, (2·E-p) 549, 519 | 1,248 / 1,268 / 1,351 | ET4 perm | same | 5 | | | |
| EU3 `fd` | block 69; whole 928 / 948 / 1,031 | +11 | record line | +11 (+1.2 %) | 3 | | | |
| **EU4** J-sm | (1) 52, (2) 100, (3) 57 | **209 / 229 / 312** | J-vp 372 / 392 / 475 | **shorter, −163 (−43.8 % / −41.6 % / −34.3 %)**: the shortest operation in the record | 1 | 1 | 3 | no |
| **EU5** particle state | (1) 175, (2) 94, (3) 123 | **392 / 412 / 495** | v10's Setting C 354 (weak) | **longer, +38 (+10.7 %)**; against J-vp +20 (+5.4 %); against EH2 +100 | 2 | 1 | 4 | no |
| **EU6** categories | (1) 199, (2) 107, (3) 103 | — / **409 / 488** | EH2 292 (its three lines) | **longer, +117 (+40.1 %)**; +59 on the footing without x's definition; against ET2 −59 | 1 | 0 | 5 | no |

**Verdicts on the count:**
- **None is out.** Every setting has three display lines, each one assignment. Every figure the brief asked me to recount reproduces to the token: EU1 2,954; EU2 A 541, B 749, C 823; EU3 identical to ET4 and ET6's lines; EU4 312 R wr. against J-vp; EU5 495 R wr. against Setting C; EU6 488 against EH2.
- **Shorter:** EU2 A (−6), EU2 C against its filed parent (−5), EU3 against ET6 (−25), EU4 against J-vp (−163). **Same:** EU1, EU3's E and arm. **Longer:** EU5 (+10.7 % on its nearest line), EU6 (+40.1 % on EH2, the largest growth this round, but it carries its own body-map input, which EH2 leaves to its host).
- **One footing finding (labels, 0 tokens): the script glues a macro to a letter after a thin space.** `\\,` is stripped before tokenising, so `\iota\,x` becomes one token `\iotax`. EU2 found one instance (ET5's (1·n)) and re-braced it. art.py finds three more, each **+2 tokens** if de-glued: **v10's line (3)** 156 → 158 (`\tau\,o`, `\oplus\;D`; so every setting using v10's read is 2 tokens light), **EU2 C's (3·rp-n)** 186 → 188 (the same read), **EU5's (1)** 175 → 177 (`\alpha\,e` twice). Nothing else in ET or EU is affected, and EH2 is not. *Repair (label):* the binding footing stays the script on the display as filed, so that every comparison over the record keeps one footing; the de-glued figure is printed beside where it differs (EU1 S 275, C 356; EU2 C 746 / 825; EU5 394 / 414 / 497). EU2 B's "+1" is then not a change at all: de-glued, ET5's J-vp-n is also 619 / 666 / 749.

---

## The checks the brief names, in one place

| Check | Verdict | Where |
|---|---|---|
| **EU1: `max_delay` window** | ✓ in form: window = max_delay + 20, lives lengthened, `guard.window_covers` asserts no late first effect. **✗ asserted on one life (`lives[0]`)**: where a first effect waits for an event (his change, a ring eviction), one life need not show the longest delay (EU1-m1) | §1 |
| **EU1: taint by tangent, value or forced flip, to a fixed point** | ✓ terminates: the tainted set grows monotonically in a finite set of registered sites, so at most S rounds and S forced runs per life. **Precision:** a site first tainted at frame t + k is forced at t, where its context may differ (EU1-m2) | §1 |
| **EU1: forced flips** | ✓ they certify the leaves behind a site without the draw crossing it; stricter, never looser. `round`'s flip is undefined on the grid (EU1-m2) | §1 |
| **EU1: the class lattice** | ✓ the admissible sets on a stored element, {s}, {o}, {r}, {s, o}, form a down-set of the powerset generated by {s, o} and {r}. A derived leaf may carry {s, r}; it is read by its most restrictive member and is never stored, so ES2's mixed record stays caught | §1 |
| **EU1: one BodyLaw, one need port** | **✗ EU1 and EU2 file two different code objects under the same names**: signatures, who forms D_flow, the ladder's base for replay, and the need port's return differ (EU1-S1, serious; shared with EU2) | §1, §2 |
| **EU1: absence rows freeze rings** | **✗ conflicts with filed families** that clear an input window at a gap (J-vp's code window; EU4's E window; EU6's ring and convolution buffer) (EU1-m3) | §1 |
| **EU2: one BodyLaw, shared need port, the seam fix** | ✓ within EU2: one class, one composition, one backward constant, one horizon, one ladder; the 𝒮 and d̂ strings are byte-identical across settings; the A seam fix is right and worth −6 | §2 |
| **EU2: "a parallel scan is not bit-exact"** | ✓ correct: an associative scan re-associates products and sums. And a_f·1 = a_f, a_f·(+0) + b_f = b_f hold exactly in IEEE, so the composed pair is exact off gaps. **Precision:** "FMA contraction off" needs explicit round-to-nearest intrinsics in a fused kernel (EU2-m1) | §2 |
| **EU2: ET5's reach 0.095, not 0.047** | ✓ σ(−3)/σ(0) = 0.0474/0.5 = **0.0949**; 0.76 and 0.36 at d = 0.05 and 0.15; the 10⁻² point at d = ln 199/10 = 0.529 | §2 |
| **EU2: record-level reach** | ✓ 0.2116 at the level, 0.067 at 0.10, 0.0317 at 0.15, 0.0178 at 0.185, 10⁻² at **d = 0.2182** (chk.py) | §2 |
| **EU2: horizon at 10 s** | ✓ the lack is non-zero at birth when τ < 47.5 s, a share of ln(47.46/30)/ln 120 = **9.6 %** (32.5 % at 30 s); every other variable's backward ≥ σ(−0.5) = 0.38 | §2 |
| **EU3: Proposition C on H at every cell and column** | ✓ under ES4's χ•, **which zeroes the Λᵀ block's non-his columns**. EU3's (and ET4's) where-list drops that clause. Without it, h^{χ•} would read Λ[his rows, her columns], which carries her draws, and C would fail (EU3-m1, wording) | §3 |
| **EU3: the narrowed P** | ✓ per-column table right; the record line covers every column at every cell by C | §3 |
| **EU3: F⁺ on her mask and presence** | ✓ T1 and T2 are now meaningful; every step of G′, C, X and P uses only (F⁺, 𝒢)-centring | §3 |
| **EU3: X per bettor, union over lags** | ✓ the 16 bettors at one lag share H^λ, so their mean is a test supermartingale there; across lags, a union bound at α/4 | §3 |
| **EU3: the Schur null** | ✓ PSD; her columns born at 0; his-key coefficients at the partial ones (Frisch–Waugh–Lovell); T3 untouched. **Precision:** with the ridge inverse, "partial" holds up to the ridge (EU3-m2) | §3 |
| **EU4: boundedness (P1)** | ✓ ‖T‖ ≤ ‖Ṽ‖₂‖tanh‖₂/N ≤ 1; each step is a convex combination | §4 |
| **EU4: non-expansive step at any step size (P2)** | ✓ Lip ≤ c(a + (1 − a)) ≤ 1 for every a ∈ [0, 1] | §4 |
| **EU4: the convex resting set of dimension ≤ 32 (P3)** | **✗ Under `sm.lip = one`, Fix(T_ξ) is always a single point**, for every ξ and b: tanh is strictly 1-Lipschitz off a point, so T is a strict pairwise contraction. "A segment, a flat or a point" is only ever a point; a long absence under "moves" forgets everything, slowly (EU4-S1, serious) | §4 |
| **EU4: τ/(1 − λ)** | ✓ to first order in h = Δt/τ. Exactly, τ_n = τ·h/((1 − e^{−h})(1 − λ)), a factor in [1, 1.58]. At λ → 1 under `one` the decay becomes algebraic, not exponential (sm.py: ‖z‖ ∝ t^{−1/2}) | §4 |
| **EU4: inputs change which directions are slow (P5)** | ✓ through the gains: J = ṼᵀD(ξ, z)Ũ/N. τ is scalar, so it changes speed, not direction. Under `one`, inputs can make a direction slow only by moving its units toward p = 0 | §4 |
| **EU4: the absence substeps** | **✗ the absence advances flow time at (1 − e^{−h})/h ∈ [0.63, 1] of the in-session rate**, because the step is an exponential-Euler step with T frozen. So "moves" over an absence is not the in-session flow over the same clock (EU4-m1) | §4 |
| **EU5: tempered clipped weights** | ✓ centring is shift-free; a frame moves any log-odds by at most 2c; ω fades toward uniform | §5 |
| **EU5: soft resampling with importance correction** | ✓ unbiased in the **unnormalised** corrected weights; the correction caps each ratio at 1/α = 2. **✗ The file then normalises** (log-softmax), which drops the random mass M_t = (1/N)Σ_n w_{A_n}/q_{A_n} (E M_t = 1) | §5 |
| **EU5: bias of its gradient** | ✓ biased by the dropped score term of the ancestor draw, as in FIVO, AESMC and VSMC; plus the ratio bias above at α < 1 | §5 |
| **EU5: is the untempered objective FIVO / AESMC / VSMC?** | **✗ only at α = 1, or with the mass carried.** At α < 1 the product estimator is a ratio estimator and is biased; L_G is then not a bound. And `sg`'s unbiasedness needs an unbiased forward. "β_r = d_r" should read β_r = 1 (softplus(b_r) = d_r), and the exact cell needs keep at off (n_t ≡ 1) (EU5-S1, serious, 0 tokens) | §5 |
| **EU5: fixed-iteration Sinkhorn** | **Ruling: a primitive by name**, when its iteration count, ε, log-domain form and marginals are stated; its use (the transported cloud) must be displayed in the line that uses it. The OT arm stays three lines | §5 |
| **EU6: placement and birth** | ✓ the CRP predictive with an isotropic normaliser difference (d/2)log(λ₀/λ); α = (N + 1)σ(·) gives P(new) ≈ s/(1 + s) at equal fit, scale-free. **✗ Births happen by accumulation**: the free slot is written every frame by w·q_{k*}, so a slot is born when its soft mass crosses n_min, not at a likelihood-ratio decision; and a reborn slot carries its remnant (EU6-m1, m2) | §6 |
| **EU6: fading** | ✓ per-slot rates from (e, log n), toward πΞ₀; the absence fades exactly. **✗ the ring is zeroed on the absence row**, which EU1's freeze clause forbids (EU1-m3) | §6 |
| **EU6: a special case of EH2?** | **Not exactly; a near special case.** It equals EH2's bin-0, `erase`-filing line with shared isotropic precision, the empty causes merged into one free slot, and a learned embedding. It differs in the birth form (one free slot against α/K on all slots) and in outcome writing at fixed lags rather than bins | §6 |
| **Every join written this round** | none written as a new display. Checked: EU2's three settings, EU3's three settings; the three EU2 cells | §7 |

---

## 1. EU1: code base v10.6 and harness v20

### Strongest form
**v10's 2,954 tokens unchanged, now with a coverage certificate that is closed by construction.** Each family declares its longest delay, and the guard compares every stored value over that window plus 20 frames. "Downstream" is taint by tangent, value or forced flip, iterated to a fixed point. Every downstream hard site is forced to flip, and every leaf that moves must be typed. All of this runs under deterministic kernels against a same-key control. Leaves are declared slices with a class set; ghost slots are K + 2; the hard-op scan exempts schedule- and input-tagged operands. Every ET family is hosted at CCET1's recount. A generic contract (A.11) lets a state with no absence step, a stochastic step or a growing set file without new harness members. Seventeen sets are re-summed, none ranked.

### Serious objection
- **EU1-S1. "One BodyLaw" and "one need port" are, again, two code objects.** EU1 (§2.3) and EU2 (§2.5) were written in parallel, and their modules disagree in exactly the ways CCET2 §2.2 listed for ET2/ET3/ET5:
  - **signature and duty:** EU1's `composed(x, gap, D_flow, dt)` takes D_flow from the host ("no family forms it"); EU2's `step(x, gap, D_clock, held)` forms D_clock·(1 − held) inside, through `rows.body_held(u)`;
  - **members:** EU2 has `run`, `run_fused`, `rest`, `anticipated`; EU1 has `lack(h, l)` with the anticipation inside; the dead-zone backward is an autograd Function in EU1 and `ramp_st` in EU2. The two forwards agree in value, apart from a possible −0.0 against +0.0;
  - **ladder:** EU1 gives replay base ×10 ("ET3 ×10"); EU2 gives base ×1 in every family, with ×10 reached only by the rule;
  - **need port:** EU1's `forward(base, d̂, w)` returns (key, twin key) for one window; EU2's `key(base, dn, perm)` returns one key over all H_d windows, with the sham permutation inside, and uses `F.normalize` (an ε clamp) where EU1 uses `nrm`.

  `body.law_shared` compares families, not EU1's reference with [P-EU2]'s module, so both would pass their own tests.
  - *Repair (code, 0 tokens):* **one module of record**, EU2's (it is the owner's and the superset), with three amendments taken from EU1:
    - D_flow formed by the host's `own.time` hook and passed in. `step(x, gap, D_clock, D_flow)`, where the hook reads `rows.body_held(u)`;
    - the port returns (key, twin) and takes `perm`;
    - one normaliser (`F.normalize` with its ε stated).

    The ladder base is the owner's: [P-EU2] ×1; [P-ET3] as filed (×10), printed as "ET3's base".
  - Add **`body.module_of_record`**, which asserts that v10.6's reference and every [P-*] body or port share one class object (an identity, not a value test). EU1's §2.3 becomes a pointer.

### Minor objections
- **EU1-m1. `window_covers` runs on one life.** Where a first effect waits for an event (an eviction of the 600-record ring; a lag-δ + 30 member entering only when the members ring advances; any write gated by his change), the longest delay is state-dependent. *Repair:* assert on all eight synthetic lives, one of them **event-dense** (his change and presence at every frame, every mask 1) and one event-sparse; declare `max_delay` as the bound on the event-dense life, with the label "an event-gated first effect may arrive later on real lives; coverage is certified on event-dense lives". About 0.1 GPU-h.
- **EU1-m2. Two precisions in forced coverage.**
  - A site first tainted at frame t + k is forced at t. Where a site's downstream leaf set depends on state (a keep budget spent, a ring full), forcing at t can miss leaves that forcing at t + k reaches. *Repair:* `hard.force` at t and at each site's first-taint frame t_s (recorded by H); take the union.
  - `round`'s flip "one grid step toward the input" is undefined when the input lies on the grid. *Repair:* +1 step there.
- **EU1-m3. The absence-freeze clause conflicts with filed families.** v10.6-8 asserts that every ring, FIFO and store is bit-identical across the absence row except its age stamps. But J-vp clears its 8-frame code window at a gap (ET5, as filed), EU4 clears E's window, and EU6 zeroes its 150-frame placement ring and its convolution buffer. `slot.conform.absence_freezes_rings` would raise on all three. *Repair:* a declared class **`cleared_at_gap`** for input windows and own-output rings, which may be zeroed (never pushed) on the absence row. The test asserts "bit-identical, or zero where declared cleared".
- **EU1-m4. EU3's AC-6 names `guard.act_reader` v3; EU1 files v4.** *Repair:* one name, v4; EU3's row aliases.

### Expressivity, special cases, originality
Unchanged in expressivity. What v10.6 adds is the closed counterfactual coverage test (CCET1's ET1-S1 now met as a fixed point of interventions). In form it is close to interchange-intervention checks in causal abstraction (from memory: Geiger et al.). A.11 is the first harness contract in the record that admits a native-Δ step, a stochastic step and a growing set without a new member.

---

## 2. EU2: the need family on one bit-exact body law

### Strongest form
**Three complete operations, A (462 / 541), B (666 / 749) and C (744 / 823), on one byte-identical 𝒮 and one byte-identical d̂, coded once.**
- Every ET objection against ET2, ET3 and ET5 is met by a label, a bar or a test, and every new number is right: the record-level reach (0.032 at d = 0.15, 10⁻² at 0.218), the linear reach (0.095 at d = 0.3, correcting ET5's 0.047), and the 10-s horizon share (9.6 %).
- The A display now shows what the code computes (−6).
- The sham need on replay (R-N) is equal-state by construction at equal parameters, because writes are need-blind (U3).
- U1–U4 are one statement set for the family.

### Serious objection
None of its own. EU1-S1 binds both files: EU2's module should be the module of record.

### Minor objections
- **EU2-m1. "FMA contraction off" in `run_fused`.** Triton and nvcc contract a·b + c to FMA by default. *Repair:* write the fused kernel with round-to-nearest intrinsics (`__fmul_rn`, `__fadd_rn` in CUDA, or the equivalent rounding-mode calls in Triton) and name them in `body.run_fused_bit`.
- **EU2-m2. "W_d's worst case ≈ 0.9"** is the expectation over W_d at the worst d̂, not a worst case over W_d. *Repair (wording):* "E‖W_d d̂‖² = ‖d̂‖²/8, so ≈ 0.9 at d̂ = 0.9 everywhere"; print the 99th percentile over draws.
- **EU2-m3. U3's input-stream clause** is right, but B and C are acts-off, so in a set where another family's acts render from a need-bearing read the clause binds them too. *Repair (label):* "U3 holds per set only where no rendered act reads a need-bearing read".

### Expressivity, special cases, literature
- Unchanged: a body with exact zero-order-hold steps, and a need that only tilts read keys.
- **Special cases:** B at W_d ≡ 0 is J-vp; C at W ≡ 0 ∧ L-b is ES5 main; A's twin at β ≡ 0.
- **Originality:** high in placement (the record's Principle-6 core), now in one law.

---

## 3. EU3: the acts line of record

### Strongest form
**ET4's H as the record line under ET6's contract: 917 / 937 / 1,020, every statement restated on F⁺, and nothing displayed grows.** Proposition C covers every column of his, his mark included, at every (pull, floor) cell. P is narrowed per column. X is per bettor, with a union bound across lags. Lemma A holds in law, live. The Schur null is a 0-token parameter function. The perm arm and the tilt bank each carry a guard that forbids any crossing reader. The saturation scale is a measured quantile with both signs. ε_max's head start is calibration-gated.

### Serious objection
None.

### Minor objections
- **EU3-m1. χ•'s definition drops the clause that Proposition C needs.** ES4 wrote that mLN_{χ•} "zeroes the rest, including the Λᵀ block's columns that are not his" (10 of 20 per lag kept; that is how 440 is reached). EU3 and ET4 write "his rows of the traces" only. The vector Λᵀ(χ•^s ⊙ b) has all 20 target columns, and Λ[his rows, her columns] counts her changes after his, which carry her draws. If the mask did not zero those columns, a^C and S^{χ•} would not be 𝒢-measurable, and C, G′'s step 3 and X's q would fail. *Repair (wording, 0 tokens):* restore ES4's clause verbatim. Add **`guard.tcah_his_view_cols`**: perturbing her columns of C leaves h^{χ•} bit-identical.
- **EU3-m2. The Schur null with a ridge inverse.** PSD still holds, because S^{ρρ} − S^{ρ∘}(S^{∘∘} + λI)⁻¹S^{∘ρ} ⪰ the exact complement ⪰ 0. But his-key coefficients are then the partial ones only up to the ridge, so schur.py's 10⁻¹⁶ holds at λ = 0. *Repair (label):* "partial up to the ridge λ; at λ = 0 exactly (FWL)"; print the gap at the filed λ.
- **EU3-m3. The union bound across lags** is right. The four lag means could instead be combined into one statement at α without a union bound, by a product of e-values when the lag filtrations nest, but they do not nest here. *Repair:* none; keep α/4 per lag and say why ("the lag filtrations are not nested").
- **EU3-m4.** The AC-6 name (EU1-m4).

### Expressivity, special cases, literature
- E and the perm arm remain, respectively, a sequential model-X CRT by betting (Shaer, Maman and Romano 2023) and its rank e-value, with the agent's own randomiser as the known treatment law.
- **Special cases:** the record line at `rate_view = her`, his mark from h^{χ∘} and χ• dropped is ET6's J-tc-a (`nest.tcah_tca`); E at bank off is the record line.
- **Originality:** high (unchanged); EU3's contribution is consolidation.

---

## 4. EU4: the slow-manifold state (J-sm)

### Strongest form
**The shortest operation in the record (209 / 229 / 312), with no write rule, no ring and no absence parameter.**
- The state is bounded by construction (P1), and each step is non-expansive at any step size (P2), so gradients cannot explode through z.
- An absence is the same line with an empty input, run for its flow time.
- The field's quantities are logged: the network time constant τ/(1 − λ), the line-attractor score, the input projections.
- The equal-state cells against J-vp and the body are booked, and a low-dimensional ablation is written before any run.
- The parameter count (211,873) and the cost (≈ 0.27 M MAC per frame) reproduce.

### Serious objection
- **EU4-S1. Under `sm.lip = one` the resting set is always a single point, so there is no line attractor and a long absence forgets everything.**
  - *Proof.* For x ≠ x′, ‖tanh x − tanh x′‖₂ < ‖x − x′‖₂ (tanh′ < 1 except at one point). Take two fixed points z ≠ z′:
    - if Ũz ≠ Ũz′, then ‖Tz − Tz′‖ ≤ (‖Ṽ‖₂/N)‖tanh(Ũz + c) − tanh(Ũz′ + c)‖ < (√N/N)‖Ũ(z − z′)‖ ≤ ‖z − z′‖, a contradiction;
    - if Ũz = Ũz′, then z = Tz = Tz′ = z′.

    So Fix(T_ξ) is a singleton for every input, every b, every rank (Brouwer gives existence). ∎
  - *What survives.* The P3 convergence (Krasnosel'skii–Mann) holds, toward that one point. Persistence over finite absences is slow relaxation: exponential at rate (1 − λ)/τ where λ < 1, and **algebraic** where the units sit at p ≈ 0 with norm-saturated, aligned loadings. sm.py, with N = 256, R = 4 and U = V = √N·Q: ‖z‖ ≈ 0.28, 0.10, 0.033, 0.010, 0.0034 after 10, 10², 10³, 10⁴, 10⁵ steps from two different starting points. Both converge to 0, roughly keeping their directions.
  - So the file's central claims are wrong as worded: "a segment, a flat or a point, of dimension at most R", and "what persists across an absence is exactly the learned set". P3(d) understates the case: not only can there be no two isolated resting points, there can be no two resting points at all. A4's prediction ("R = 1 can carry at most one number across an absence") becomes "at most a slowly decaying direction". Under `sm.lip = free`, multistability and continua are admitted but P1–P3 are lost; the linear corner has exact affine fixed sets.
  - *Repair (both available; 0 or about +7 tokens; three lines, learned and unnamed either way):*
    - **(a) relabel (0 tokens):** P3 becomes "a unique learned resting point per input; persistence is learned slowness toward it (exponential with τ_n = τ/(1 − λ), algebraic at the marginal limit)". The table's "a bounded, convex resting set" becomes "a unique resting point with learned, content-dependent slowness". A4's prediction is restated.
    - **(b) add an arm `sm.act = hardtanh`** (clip(·, −1, 1), a standard primitive; ≈ +7 tokens, 216 / 236 / 319). Hard-tanh is 1-Lipschitz but not strictly so, so P1 and P2 hold unchanged. Fix(T_∅) can then be a genuine convex set of dimension up to R: on its linear region T is affine, its fixed set is an affine subspace intersected with a box. **This makes the file's P3 true as written, with saturating edges (Vinograd et al.'s integration that saturates) and exact line attractors.** sm.py confirms a continuum of fixed points in the linear region. Cost: zero gradient on saturated units. Book it as a gate cell (≈ 2.7 data-centre GPU-h, 0.2 of a run), reported and never chosen by loss.
  - Either way, `sm.diag` logs the KM residual from two starting states per gap. Distinct limits are then a direct read of whether a continuum was learned (impossible under (a), possible under (b)).

### Minor objections
- **EU4-m1. The absence's flow time is not the in-session flow time.** Line (2) is an exponential-Euler step with T frozen at z_{t−1}. Along a direction with eigenvalue λ, one step multiplies the deviation by 1 − (1 − e^{−h})(1 − λ), against the flow's e^{−h(1−λ)}, with h = Δt^f/τ. The flow time advanced per step is therefore (1 − e^{−h})/h of the clock. That is ≈ 1 in session at large τ, but 0.63–0.79 on absence substeps (h ∈ (0.5, 1]), and at the cap 0.9/h. So "moves" for an absence of Δ runs the learned flow for 63–79 % of Δ, and the in-session τ_n is itself biased by h/(1 − e^{−h}) at small τ. *Repair (engineering, never by loss):* choose n = ⌈D_f/(0.1 τ_∅)⌉ (h ≤ 0.1, flow-time error ≤ 5 %), with n_max = 2,560, so H_∅ = 256 τ_∅. Cost: ≤ 2,560 substeps of 0.14 M MAC once per gap, trivial live, and gap frames only in training. Print `sm.flow_ratio` = (1 − e^{−h})/h beside every gap result. State τ_n with the factor h/(1 − e^{−h}).
- **EU4-m2. "A diagonal SSM can change only the speed of fixed axes; here the axes move" (P5)** is right for the state transition, but J-sm itself is **an R-dimensional leaky RNN whose transition is a one-hidden-layer MLP of width N, spectrally normalised**. "A rank-R network of N units" and "an MLP-RNN" are the same function. Beiran et al.'s universality is MLP universality in this reading. *Repair (wording, §9):* say so. The comparison to LSTM and GRU should then credit what is specific: the Lipschitz bound, the exact boundedness and the absence-as-flow, not low rank as such.
- **EU4-m3. Closest literature not named.** From memory: Lipschitz RNNs (Erichson et al. 2021), AntisymmetricRNN (Chang et al. 2019), coupled-oscillator RNNs (Rusch and Mishra 2021), and Miller and Hardt's "Stable recurrent models" (ICLR 2019). The last shows that uniformly contractive RNNs are approximable by truncated feed-forward models. Under `one`, J-sm is non-expansive but not uniformly contractive (the bound is approached as p → 0), which is exactly the regime where Miller–Hardt does not bite and where persistence lives. *Repair:* add these, marked from memory, and state the uniform-contraction distinction.

### Expressivity, special cases, originality
- **Against attention, SSMs, fast weights, gated cells, memory networks:** as filed, with EU4-m2's correction.
- **Against Kalman fast weights:** no certainty and no write; the opposite pole of the record.
- **The field's literature:** the hypothalamic line attractors of Nair et al., fitted by rSLDS, are approximate continua. Under `one`, J-sm can represent only their slowness, not their continuum; under (b) it can represent both.
- **Special cases:**
  - the linear corner is X3-A2 at rank R with a zero-order hold;
  - EU4 is not a special case of J-vp, the body or the map;
  - no earlier line in the record has it as a special case.
- **Originality:** low in mathematics (conceded), high in role. It is the record's first state whose absence behaviour is a learned flow with a provable bound.

---

## 5. EU5: the particle state

### Strongest form
**Her state as 16 weighted hypotheses, each forecasting both people jointly, in 392 / 412 / 495 tokens, permutation-equivariant, with a mixture read and a proper mixture score.**
- In the fully adapted order (weight by the predictive likelihood, move by the conditional transition) no proposal ratio is needed.
- Soft resampling caps every importance ratio at 1/α = 2.
- The decisive moment-collapse ablation (C2) is written before any run, with three predictions.
- The nest table is exact by flags (N = 1 a stochastic GRU; ρ ≡ 0 SIS; X1 S6 as a corner).
- Its literature is verified by search.

### Serious objection
- **EU5-S1. The FIVO proposition fails at α < 1 as coded, and "β_r = d_r" is the wrong exact cell.**
  - (i) **Normalisation after the soft correction drops a random mass.**
    - After resampling, the unnormalised weights are v_n = (1/N)·W_{A_n}/q_{A_n}, and E[Σ_n v_n f(z_{A_n})] = Σ_j W_j f(z_j) (EU5's private check is right about this).
    - Line (1) and the code then normalise (log-softmax), which discards M_t = Σ_n v_n. M_t has E M_t = 1, but it equals 1 only at α = 1.
    - L_G's product Π_t Σ_n W^n_{t−1} g^n_t then uses ratio-normalised weights after each resampling, so it is **not** an unbiased estimate of p(x_{1:T}), and −L_G is not a lower bound.
    - The proposition as stated ("any α ∈ (0, 1]") therefore holds only at α = 1.
    - It also matters for the `sg` arm: Ścibior and Wood's gradient is unbiased only if the forward estimator is (search, above).
  - (ii) **β_r.** u sums log-densities over coordinates, so the untempered cell is **β_r = 1**, i.e. softplus(b_r) = d_r. "β_r = d_r" would sharpen 49-fold.
  - (iii) **The keep multiplicity** multiplies the evidence. The exact cell needs keep at off (n_t ≡ 1).
  - *Repair (0 display tokens; objective and where-list):*
    - L_G adds −log M_t on each resampling frame (carry the log-mass of the corrected weights before normalising, `lg += logsumexp(corrected) − log N`). With this, the estimator is unbiased at every α ∈ (0, 1], and L_G is FIVO/AESMC/VSMC's objective at the exact cell;
    - the exact cell is restated as (β_r = 1, ω ≡ 1, c = ∞, n_t ≡ 1);
    - add **`ps.mass_unbiased`** (0b, synthetic: the mean of exp(−L_G) over keyed seeds matches a Kalman likelihood on a linear-Gaussian toy to within its Monte-Carlo error, at α ∈ {0.5, 1}).

### Minor objections
- **EU5-m1. What the particle set adds is partly the read, not the carried distribution.** A deterministic state of equal numel with a 16-component mixture-density read (an MDN head; Bishop 1994, from memory) also gives a multimodal, cross-person-coupled forecast and pays L_mix. Claim 1 of §2 is therefore not specific to a carried population. What is specific: components propagated by their own dynamics, and resolution by reweighting without travel (claims 2 and 5). *Repair:* book **C6**, a GRU at 1,040 numbers with a 16-component mixture read through the host's decoder on 16 learned heads, at equal state and the same L_mix, in `requires_cells` beside C1 and C2. P1 is then restated as "main beats C6 at equal state".
- **EU5-m2. The Sinkhorn ruling (asked of me). A fixed-iteration, log-domain Sinkhorn is a standard primitive by name**, like softmax and LayerNorm: a fixed composition of row and column log-softmax normalisations, with no state- or data-dependent control flow. It is admissible when its iteration count (10), ε, marginals (the weights; 1/N) and cost (squared distance between particles) are stated in the where-list. Its *use* is a function of the state and must be displayed: the transported cloud Z̃ = N·Pᵀ Z replaces the gather in line (2) (≈ +15 tokens; my estimate). **The OT arm stays three lines**, with its count printed. This ruling does not touch EU6's refusal of Sinkhorn, which is about an equipartition prior, not about counting.
- **EU5-m3. The clocks on the absence row.** EU5 uses Δt = κ_u(Δ) for both ω (weights fade: the clock) and γ (relaxation: under "moves", the flow). v10.6-8 separates them. *Repair:* ω reads the clock Δ; γ and the GRU's log(1 + Δ) read D_flow; under "only fades" the OU reads the clock (A.11 N4).
- **EU5-m4. The glue artifact:** (1) is 177 de-glued (§0); print 394 / 414 / 497 beside.

### Expressivity, special cases, literature
- **Against Kalman fast weights:** a non-Gaussian belief over a nonlinear state against a Gaussian belief over linear map weights. At the linear-Gaussian exact cell with N → ∞ (and with EU5-S1's mass carried) it converges to a Kalman filter over a state, not over map weights. The two are complementary, not nested.
- **Against attention:** a read over N hypotheses whose logits are accumulated evidence. Its closest standard operation is a mixture of experts with gating by filtered evidence.
- **Against EQ6:** no event alphabet; a tuple of the two would be four state rules (as filed).
- **The field's literature:** EU5 is, nearly exactly, a **PF-RNN** (Ma et al. 2020: per-particle GRU, soft resampling at α, learned observation weights) with three changes: a FIVO-style auxiliary objective, a mixture read in place of PF-RNN's weighted mean, and clocked fades.
- **Special cases:** X1 S6 and X2 I6 are corners or discrete ancestors (as filed); EH2 is not a special case either way.
- **Originality:** low in the field, high in the record: the first carried distribution over whole hypotheses.

---

## 6. EU6: a growing set of unnamed categories

### Strongest form
**A DP-mixture categoriser over both people's readings through her own body map, learned end to end only through the forecast, in 409 / 488 tokens.**
- The birth term is scale-free and a likelihood ratio.
- Slots die by fading and free themselves, with no state-changing selection, so the operation keeps one state rule.
- The read forecasts from each category's lived outcomes and from their disagreement.
- `cause_birth` is native, with all three levels drawn.
- The ablations, including the low-dimensional one (d = 2), are written before any run with falsifiable predictions.
- It is honest about being close to EH2.

### Serious objection
None.

### Minor objections
- **EU6-m1. Births happen by soft accumulation, not by the likelihood-ratio decision the file describes.** Line (2) writes w·q_{k*} into the free slot every frame. With q_{k*} = 0.01 the slot reaches n_min = 0.5 in about 50 frames (5 s), less its fading. It is then born with a prototype that is the q_{k*}-weighted mean of every poorly fitted moment of those seconds. Its score then switches from (α, u₀, λ₀) to (log n, U/n, λ), a jump at a registered hard site. The birth *time* therefore depends on n_min, the frame rate and the fading rate, not only on α. *Repair (label and print; 0 tokens):* "a category is born when the free slot's accumulated placement mass crosses n_min"; print `cat.time_to_birth` and the prototype spread at birth; n_min ∈ {0.25, 0.5, 1} as a printed sensitivity, never chosen by loss.
- **EU6-m2. The reborn slot's remnant, and the choice of slot.** k* is the lowest-index unborn slot, so a recently faded slot (mass just below 0.5) can be chosen and its remnant can be up to a third of the new category's prototype. *Repair (where-list, 0 tokens):* k* = argmin n over unborn slots (ties to the lowest index), which minimises the remnant; `cat.remnant_share` stays.
- **EU6-m3. Lagged writes across a slot's death and rebirth.** The ring stores w_s q_s by slot index. If a slot dies and is reborn within 15 s, the old placements' outcomes are written into the new category. *Repair (label and print):* `cat.reuse_within_lag` share; or forbid rebirth of a slot whose last death is < 150 frames old (a where-list rule on k*'s choice, 0 tokens).
- **EU6-m4. Zeroing the ring on the absence row** conflicts with EU1's freeze clause (EU1-m3). Declare the ring and the convolution buffer `cleared_at_gap`.
- **EU6-m5. The EH2 relation, ruled.** Under `erase` filing (context rows only, bin 0) and with Λ̃ = λI shared, EH2's line (1) at h = 0 is EU6's line (1), except for two things:
  - (a) EH2 spreads α/K over every slot and scores empty causes at their η₀ prototypes. EU6 exposes one free slot with base (u₀, λ₀). The empties of EH2, if they share η₀, act as one slot at α·K_empty/K: a reparametrisation;
  - (b) EU6 writes outcomes at three fixed lags rather than per bin.

  EH2 also already has per-slot forgetting heads (a^{slot}), so per-category fading is not new.
  - **Ruling:** a near special case, not an exact one. The difference that earns the slot is that EU6 runs as its own family with a learned embedding and 64 k numbers of state, against EH2's 249 k inside the map host.
  - *Repair:* none to the operation. Write §7's sentence as above, and keep the equal-state run against EH2 at K = 306 in `requires_cells` (as filed). It is the only thing that decides whether the slot earns itself.

### Expressivity, special cases, literature
- **Against attention:** attention over K learned summaries with a mass prior. With births off, U frozen, ρ = 1 and κ₀ = 0, it is normalised linear attention with a softmax feature map over K fixed keys (as filed; ✓).
- **Against memory networks:** DNC's free-slot allocation, with a likelihood-ratio birth (as filed).
- **Against Kalman fast weights:** a mixture against one Gaussian.
- **The field's literature:** Anderson's rational model (1991), online DP mixtures (Lin 2013), slot attention's competition. Barrett's "population of instances" is represented as running sums, honestly.
- **What the low-dimensional ablation tests:** A2 (d = 2) is a fair test of "a two-number space cannot separate futures". A1 (K = 1) tests whether categories carry anything beyond the present.
- **Originality:** moderate. The categories are over her body map's readings of both people, trained only by forecasting.

---

## 7. Joins and special cases (each at most three equations)

**Special cases, in one list:**
- EU2 B at W_d ≡ 0 is J-vp. EU2 C at W ≡ 0 ∧ L-b is ES5 main.
- EU3's record line at her views is ET6's J-tc-a; E at bank off is the record line.
- EU4's linear corner is X3-A2 at rank R. EU4 is an MLP-RNN with a Lipschitz bound (EU4-m2).
- EU5 at N = 1 is a stochastic GRU; X1 S6 is EU5's corner; EU5 is a PF-RNN with a mixture read.
- EU6 is a near special case of EH2 (EU6-m5).

**Joins written this round, checked:** none new. EU2's three settings and EU3's three settings reproduce.

**Joins proposed for the next round** (token estimates from piece counts; mine, not evidence):
- **J-sm-b: EU4 with the body as an input.** Line (1) reads [ξ°; ξ•; b_{t−1}]; line (2) becomes the tuple (z_t, b_t) with b_t = 𝒮(b_{t−1}; ĝ_t, 𝟙^gap) on EU2's byte-identical 𝒮. **≈ 372 weak / 392 R sym. / 475 R wr.** (+163). That is J-vp's length, with the body and a persistence that is a flow. Two state rules. The body's absence uses `BodyLaw.step`; z's absence uses EU4's substeps at the same D_flow.
- **J-cat-b: EU6 with her body variables.** e_t reads [Conv(x)_t; b_{t−1}] and line (2) becomes (Ξ_t, b_t). **≈ 572 / 651** (+163). Two state rules. This answers the brief's "interoceptive and exteroceptive" half without a fourth line. EU6's §12 thought a merge was needed; R-S1's tuple suffices.
- **J-sm·ht:** EU4 with `sm.act = hardtanh` (EU4-S1 (b)), 216 / 236 / 319.
- **Refused:**
  - EU5 + EQ6 (four state rules, as EU5 says);
  - EU5's particles over EU6's categories (a particle filter for mixtures, after Fearnhead 2004, from memory, would need ancestor draws over assignments: a fourth rule);
  - EU4's z read by J-vp's projection: it would make J-vp's write read a flow state, so a second recurrence beside J-vp's two (four rules).

---

## 8. Most promising and boldest

- **Most promising: EU2 (the need family on one body law).**
  - Every check the brief asked of it holds, and every correction it makes to its parents is right (0.095; 0.218; the seam; the non-bit-exact scan).
  - It carries the record's Principle-6 core in three complete operations on one byte-identical law, with a sham-need cell on each port.
  - Its one open item (EU1-S1) is a module-of-record decision at 0 tokens.
- **Boldest: EU5 (the particle state).** It is the first state in the record that is a distribution over whole joint hypotheses, read as a mixture and resolved by reweighting. Its serious objection is a 0-token repair (carry the log-mass), and its decisive ablations (C2, and C6 from EU5-m1) can refute it cleanly.

Noted beside the picks: **EU4 is the record's shortest operation (209)**, with the cleanest guarantees, once EU4-S1 is relabelled or given the hard-tanh arm.

---

## 9. For the home desktop (proposed, not decided; the final set is the operator's)

**Designs from rounds EA–EU:** EQ6 (in the shared base), **ET2/EU2 A** (the body), **ET5/EU2 B** (J-vp with J-vp-n's V-N block), **EU4** (J-sm, with its V-SM block) and **EU5**. EU6 is printed for scale.

**Shared base:** anchor 146.9 + EN2 lean 20.75 + EQ6 lean 15.7 + cache 0.75 = **184.10**.

**Blocks (central, net of phase 0b):** body lean 13.7; J-vp 9.67; V-N 1.86; EU4 main + V-SM block 22.95 (filed footing); the EU4 hard-tanh gate cell 2.7 (my estimate, 0.2 of a run); EU5 lean net 31.58 (N = 16); EU6 21.1.

Data-centre figures are A100-80G-class GPU-h. Home days on one 24-GB card are data-centre × κ / 24. These are planning priors, not measurements; phase 0a's profile replaces every home figure.

| Proposal (not a ranking) | Blocks | Data-centre (central) | **Home days at κ 1.3 / 1.6 / 2.0** |
|---|---|---|---|
| **P1: base + body + J-vp with V-N** (CCET1's H1, now EU2 A + B) | 184.10 + 13.7 + 9.67 + 1.86 | **209.33** | **11.34 / 13.96 / 17.44** |
| **P2: base + body + EU4** | 184.10 + 13.7 + 22.95 | **220.75** | **11.96 / 14.72 / 18.40** |
| P2 with the hard-tanh cell | + 2.7 | 223.45 | 12.10 / 14.90 / 18.62 |
| **P3: base + J-vp + EU5** | 184.10 + 9.67 + 31.58 | **225.35** | **12.21 / 15.02 / 18.78** |
| for scale: base + EU4 | 184.10 + 22.95 | 207.05 | 11.22 / 13.80 / 17.25 |
| for scale: base + EU5 | 184.10 + 31.58 | 215.68 | 11.68 / 14.38 / 17.97 |
| for scale: base + EU6 | 184.10 + 21.1 | 205.20 | 11.12 / 13.68 / 17.10 |

**What each adds:**
- **P1:** the body beside the shortest write-based partner state, with need-keyed recall booked at equal state.
- **P2:** the body beside the shortest state of all, whose persistence is a learned flow with provable bounds. Under EU4-S1 (b) it can have genuine continua. It is the natural host for J-sm-b next round.
- **P3:** the two most different partner states, a delayed-write memory and a carried distribution, on one base. EU5's C1, C2 and C6 cells decide whether the distribution adds anything.

**Prices only.** No cut order selects among these.

---

## 10. Slots for round EV (a deepening round)

The deepening round may deepen the new-field lines. EU's three new fields all survived, and each has a 0-token or 7-token repair and a three-line join to write.

**Six designers** (if EV starts before 2026-12-23 03:00 KST):

| Slot | Origin | What it does |
|---|---|---|
| EV1 | deepens EU1 | **v10.7:** EU2's module of record for `BodyLaw` and `need.port` with `body.module_of_record` (EU1-S1); `cleared_at_gap` (EU1-m3); `window_covers` on all lives with an event-dense one (m1); forcing at first-taint frames (m2); the glue footing label (§0); EU2–EU6 filled as [P-EUn] at this recount |
| EV2 | deepens EU4 | **J-sm final:** EU4-S1 (relabel, and the hard-tanh arm with its fixed-set log); substeps at h ≤ 0.1 with `sm.flow_ratio` (m1); the MLP-RNN wording and literature (m2, m3); **J-sm-b** written and counted |
| EV3 | deepens EU5 | **The particle state final:** the log-mass in L_G, the exact cell (β_r = 1, n_t ≡ 1), `ps.mass_unbiased` (EU5-S1); C6 at equal state (m1); the OT arm displayed under the Sinkhorn ruling (m2); two durations (m3) |
| EV4 | deepens EU6 | **Categories final + J-cat-b:** birth by accumulation labelled with its sensitivity (m1); k* by least mass (m2); the reuse rule (m3); `cleared_at_gap` (m4); EH2's relation written as ruled (m5); J-cat-b counted on both footings |
| EV5 | deepens EU2 | **The need family frozen on the module of record** (EU1-S1), with EU2-m1 to m3; nothing displayed changes |
| EV6 | deepens EU3 | **The acts line frozen:** ES4's χ• clause restored with `guard.tcah_his_view_cols` (EU3-m1); the ridge label (m2); the lag argument (m3); one guard name (m4) |

**Two designers and one critic** (if EV starts after 2026-12-23 03:00 KST):

| Slot | Origin | What it does |
|---|---|---|
| EV1 | deepens EU1 + EU2 + EU3 | **v10.7 with the need family and the acts line frozen on it:** EU1-S1 (one module of record), EU1-m1 to m4, EU2-m1 to m3, EU3-m1 to m4; every [P-EUn] filled at this recount; sets re-summed, none ranked |
| EV2 | deepens EU4 (+ EU6's join) | **J-sm final with J-sm-b:** EU4-S1 (relabel and the hard-tanh arm), EU4-m1 to m3, and J-sm-b counted; the J-cat-b sentence as a booked follow-up |

The one critic covers mathematics, trainability and principles, as CCES1's two-designer version did. EU5's EU5-S1 is a 0-token objective repair that EV1's v10.7 can record in [P-EU5]'s row, so the line is not lost if it has no slot.

---

No experiments, training or simulations were run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
