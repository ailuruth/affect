# Critic CCEL1, round EL: mathematics and depth

Critic CCEL1, 2026-12-21. This review covers EL1–EL6 against op-round-EL/00-brief.md (its Critique section followed as written) and the operator decision of 2026-12-21 (problem-core-operation.md, last section): at most three equations; learned, not derived; trained end to end on real interaction data such as Seamless Interaction; no named situations or behaviours; every objection with a repair. I read the decision, brief.md (Goal, Principles), the top of report.md (summary, the open list with its context notes, Report 136), all six EL files, the EK files they deepen or compare with (EK1's lines and where-list, EK2's block lines, EK4's join and R, EK5's chain, EK3's head where EL files read it), the three EK critiques (CCEK1 in full; CCEK2 and CCEK3 for their findings, rulings and picks), EG1's definition of the evidence π (for one check below), and CCEH1's count section for the token convention.

**My angle.** I re-derive the equations on one token footing and check the identities and nestings the brief names: the calibration-unit floor, the split packed-Σ backward, one R, `rows_other = inverse`, each new field's update and its nesting with v7 or a known operation, and every join written this round. I place each operation against attention, SSMs, linear attention and fast weights, gated cells, memory networks, Kalman fast weights and its own field's literature, and I judge originality.

**Method and limits.**
- Every identity marked ✓ was re-derived by hand in this review.
- Private checks in /tmp/claude-0/CCEL1/ are **not evidence**:
  - len.py: CCEH1's token script, copied unchanged; len3.py: CCEK1's label-normalised printer, unchanged. Run over every display block of EL1–EL6, EK1–EK5, and the join displays written below (joins.md).
  - chk.py (numpy, scipy): (a) E[Z²] under v7's calibration-unit floor when the over-confidence differs between a row's regimes; (b) orthogonality of a degree-8, s = 3 Taylor exponential on skew generators of growing norm; (c) LayerNorm's invariance to a uniform decay; (d) EL2's decode identity at one frame, and the size of the gap over a window on a random toy generator.
  - sets.py: the sums of the training sets proposed below, on EL1's §B.1 and §B.2 blocks.
- **From memory, and said so where used:** Pearl 2001 (controlled and natural direct effects); Bengio et al. 2015 (scheduled sampling); Ba, Kiros and Hinton 2016 (LayerNorm's scale invariance); Farina and Rinaldi 2000 and Jacquez's compartmental systems (linear copositive storage for Metzler generators with non-positive column sums); Kailath, Sayed and Hassibi 2000 (correlated measurement noise and whitening in the Kalman step); Ramsay and Woods 2014, Sterling 2012 and Sennesh et al. 2022 (allostasis: settling points against predictive regulation by effectors); von Holst and Mittelstaedt 1950 and Wolpert, Ghahramani and Jordan 1995 (the comparator model); Sun et al. 2024 (TTT), Behrouz et al. 2024 (Titans); Lou, Li and Ni 2024 (path development) and Cirone et al. 2024 (selective SSMs as signature projections). No web page was read this round, and nothing below rests on a quotation.

---

## Equation count first (one footing), and longer or shorter

**Convention.** CCEB1's, as kept through CCEK1. One rule on a stacked state counts once. A recurrence, or a selection that changes state, is an equation. A ring buffer, a cumulative sum, a histogram count, a stated MLP, `expm_fixed`, `inputs.clean`, F_α, `comp_add` (now TwoSum) and a no-gradient ratio of decayed linear sums are primitives. A per-setting table of closed forms counts with its line. A reading R that is not a listed primitive counts inside the line that reads it. Raw figures are CCEH1's len.py; "label-normalised" replaces a long `\textbf` label by a seven-token one, as CCEK1 did.

**Rulings this round** (each one a designer asked for, or one I found):

- **R1, EL6: the closed-form inner gradient counts inside line (2). ✓** ∇_W ℓ is fixed entirely by line (1) and the stated MLP; it introduces no parameter and no state, and its closed form (§2 of EL6: δ₂ = −(ω ⊙ m ⊙ ς) ⊙ e, δ₁ = (W₂ᵀδ₂) ⊙ (1 − h²), G₂ = Σδ₂hᵀ, G₁ = Σδ₁kᵀ, g_b = Σδ₁) is the exact backward of that MLP, re-derived here. This is the same standing as CCEK1's ruling on EK2's J × J block (a closed form of what the displayed lines already define). One condition: ς enters with no gradient, so the step is the gradient of ℓ **at fixed ς** (at the dilute levels this is exactly the Huber gradient; at `learned` it is an iteratively reweighted step). Write ς as sg(ς) in (1) (+2 tokens). A further remark that cuts the other way: line (1) is a definition, not a recurrence, so under the convention EL6 is honestly **two assignments and a read**; it keeps the three lines it filed.
- **R2, EL4: the body step (1·b) is an equation, not a primitive.** The brief's "linear recurrence" primitive, as the record has applied it, covers recurrences that are not the operation's own carried and read state: EK3's reverse scan that no state reads (CCEK1), running normalisers, no-gradient ratios of decayed sums. (1·b) is a carried state with learned, input-dependent rates whose closed form is read by (2·b) and (3·b); it is the operation. If it were a primitive, (1S), (1·ch), EL5's (2) and every Mamba layer would be zero lines and the three-line rule would mean nothing. **So J-b3 (EL4 inside S or C) is four lines and is not offered**, exactly as EL4 counted it strictly. Stacking ζ into (2S) "as one rule" does not help: the two rules differ (relaxation to a moving balance point against an elastic clip), and the concatenated display (≈ 158 tokens) is longer than the two lines it replaces. J-b2 (inside the chain) stays three lines.
- **R3, EL3: the hosted display is three lines, 650 tokens raw on v7's C with `key = inverse`** (written below as J-e: (1C·e) 136, (2C) 94, (3·e) 420), **+30.3 % against that setting's 499**; on S about 569 against 418 (+36 %). EL3's own figure (363 with R; "−9.5 % against EK4") compares an incomplete operation: its lines (1) and (2) carry no state of their own and need a host's, and its line (3) is an evaluation consumed by nothing (by CCEK1's ruling on EK3's reverse scan, neither an equation nor a primitive of the operation). The act is a read-type function of r_{t−1} and a ring (a primitive), so it folds into the read line; y° is a definition of the write's target, so it folds into (1C); x^cd is an input of c. Folded, the hosted operation has three assignments (M, Λ, the read with the act). EL3's sum figure (686) was an upper bound because R is counted once when the host already reads it.
- **R4, EL5's contraction and J-p2's Metzler claims.** Both ✓ in exact arithmetic; three qualifications are objections below (EL5-S1, EL5-m1, EL5-m2).
  - Contraction: every step's generator is G = S − D with S skew (the skew parts of all channels) and D = Σ_{k∈𝓜} ΔX^k diag(λ_k) ⪰ 0, since ΔX^k ≥ 0 on monotone channels. μ₂(G) = λ_max(½(G + Gᵀ)) = −λ_min(D) ≤ 0, so ‖e^G‖₂ ≤ 1 and ‖φ₁(G)‖₂ ≤ ∫₀¹‖e^{sG}‖ds ≤ 1. Signed channels contribute only to S, so movement only rotates; fading comes only from D, i.e. only along monotone channels. ✓ The affine part is not damped along signed directions, so boundedness needs a positive floor on the dissipation (EL5's P2 says so for r_min > 0).
  - J-p2: each L_j Metzler with column sums ≤ 0 and each ΔX^j ≥ 0 gives Σ ΔX^j L_j Metzler with column sums ≤ 0 (the cone is closed under non-negative combinations), so e^{ΣΔX^jL_j} is entrywise non-negative and column-substochastic, and `expm_fixed`'s clamp is a no-op. ✓ "EK5's passivity certificates carry over" holds for the linear storage function 𝟏ᵀU (a common copositive storage for every compartmental generator), not automatically for a quadratic certificate, which must be common to all L_j (EL5-m2).
- **R5, EL2: R†∘R equals the pairing reconstruction at one frame. ✓** At one frame o = R(y, v) = (q̃, ẑ) with q̃ a softmax, so q̂ = [q̃]₊/𝟏ᵀ[q̃]₊ = q̃ and R†'s mean is Σ_k q̃_k G_k(ẑ), which is EL1's pooled L_pair reconstruction token for token (chk.py (d): exactly 0). It holds because the pairing term is the pooled one and z is shared across modules. **It does not hold over a lived window or after the read's attention mixture:** the stored target is ⟨R(y_f)⟩ and R† of a mean reading is not the mean reconstruction (G_k is nonlinear, and q and z are averaged separately). On a random toy generator the window gap was 29 % of the reconstruction's norm (chk.py (d); not evidence, the size depends on the spread). EL2-m1 below.

| Design | Count | Parent or nearest | Designer's figure | Common footing (this review) | Serious | Minor | Out? |
|---|---|---|---|---|---|---|---|
| **EL1** code base v7 | **3 per setting**; chain primary 2 | EK1 (v6) | own lines identical; all blocks +0.7 % | **S 273 =, C 354 =, cause 298 =, vol 278 =, td 257 =, td-C 193 =, vol × td 297 =, cause × td 315 =; coupling 373 vs 366 (+1.9 %, = EK2's 367 label-normalised); chain with momentum 336 vs 321 (+4.7 %, EK5's (2) hosted); `key = inverse` 499 vs 500 (−0.2 %); all 28 blocks 2,963 vs 2,942 (+0.7 %)** ✓ | 1 | 4 | no |
| **EL2** Principle 3 complete | **3** ((1C), (2C), (3·p)) | EK4's join (485 / 404) | strong 485 =; complete C 593 (+22.3 %), S 512 (+26.7 %) | **(3·p) 423 raw, 388 label-stripped (395 with a seven-token label) ✓; C complete 593 (+22.3 %), S 512 (+26.7 %); `strong` identical to EK4's join** ✓ | 1 | 4 | no |
| **EL3** her own acts | **3 hosted** (R3) | v7's C / S with `key = inverse` (the host it needs) | 363 with R (−9.5 % vs EK4) | **lines as filed 272 raw; hosted J-e 650 raw on C (+30.3 % vs 499), ≈ 569 on S (+36 % vs 418)** | 0 | 4 | no |
| **EL4** allostasis | **3** (body, deficit, read) | v7's chain primary (248) | 286 (+15 %); J-b2 455 | **286 ✓ (+15.3 % vs 248; +4.8 % vs S); J-b2 455 ✓ (+83 % vs 248); with `body_input = reading` R adds ≈ 88, not ≈ 20 (≈ 543); J-b3 four lines (R2)** | 0 | 4 | no |
| **EL5** time as a path | **3** (path, step, read) | v7's chain primary (248; EK5's own 245) | 276 (+12.7 % vs 245) | **276 ✓ (+11.3 % vs 248); J-p1 431 ✓; J-p2 332 ✓ (+33.9 %)** | 1 | 4 | no |
| **EL6** test-time memory | **3** (2 assignments and a read; R1) | v7's S (273) | 306 (+12.1 %) | **306 ✓ (+12.1 %); write side 211 vs 117 (+80 %), read 95 vs 156 (−39 %)** | 1 | 4 | no |

**Verdicts on the count.**
- **None is out.** Every operation is three display lines per setting, with R counted where it is read, the gradient counted inside its line, and EL3 counted in its host.
- **EL1** keeps every line it owns identical for the fifth round running (EH1 → EL1). Its +0.7 % is entirely hosted owners' lines (EK2's block form, EK5's weighted momentum).
- **EL2's `strong` row is identical to EK4's join**: every Principle-3 repair it owns at that row is a where-list mask. Its `complete` row is longer (+22 % / +27 %) because R† and the reading targets are displayed, as they should be.
- **The four new fields are all longer than their nearest entrant**, by 11–15 % standalone (EL4, EL5, EL6) and by 30–36 % hosted (EL3). That is the expected price of a new state type written in full; none hides an object outside its lines.

---

## The checks the brief names, in one place

| Check | Verdict | Where |
|---|---|---|
| **The calibration-unit floor** (v7-3) | **Unbiased where the model's miscalibration is uniform over the row ✓ (identity 23″ as stated). Biased again where the over-confidence differs between the row's regimes:** c̄_r is one number per row, so a row over-confident by 4 on quiet frames and calibrated on loud ones has c̄ = 2.5, the floor binds on the loud frames too, and E[Z²] there is 0.79 (0.44 at 8:1, 0.24 at 16:1) | **EL1-S1** |
| **The split packed-Σ backward** (30′) | **✓.** CovPrep's adjoint (ū₀, λ̄₀) = (g_u, g_lev); CovDown adds ū = −2φGu, λ̄ = φ²uᵀGu (∂φ/∂lev = −φ²), π̄̄ = −s²uᵀGu; the sum is identity 30, with π̄'s dependence on lev returned to CovPrep's g_lev by autograd outside. The "J writers inside one CovDown with Π̄ replaced by Π^{1/2}C⁻¹Π^{1/2}" sentence is right for the block step and imprecise for chained rank-1 steps (whiten first) | EL1, strongest form; EL1-m1 |
| **TwoSum** (29′) | **✓**: e = (x − (s − (s − x))) + (inc − (s − x)) is Knuth's six-flop error term with no ordering condition | EL1, strongest form |
| **One R** (v7-2; EL2 §2) | **✓ one object, d = 32, one pooled pairing term, `pair_only`, pre-fit and frozen, hash-checked; EL3, EL4 and EL5 read the same object.** Two prices for the same pre-fit (EL1 1.0–2.0, EL2 0.35–1.0) | EL1-m3 |
| **`rows_other = inverse`** | **✓ as a layout and a write** (his rows are 48 reading rows written by (1C)–(2C) unchanged in reading space); **R5 holds at one frame only** | EL2, strongest form; R5; EL2-m1 |
| **EL2's strong row** | **One route still open at every singular-evening level but `off`:** C's row-group summaries of his rows read Λ, and Λ's evidence π = m φ ς/ω reads his innovation through ς (and ω's surprise feed at `learned`). EL1's v7-10 already computes the summaries from her rows only; EL2's W3 keeps his | **EL2-S1** |
| **EL3's hosted display** | three lines, 650 / ≈ 569 (R3) | J-e |
| **EL3's identity at ϑ = 0** | **✓** y°|_{ϑ=0} = ā^tw + (ỹ° − ā): what is written as hers is the population's act at this moment plus her own residual. At ϑ = 1, v7 bit for bit (with x^cd = 0) ✓ | EL3, strongest form |
| **EL3's direct effect** | **✓ as a controlled direct effect** (Pearl's CDE with the mediator, his frames, fixed at a value that cannot depend on her act at t); the interventional row passes the no-effect test because one law serves both arms ✓ | EL3, strongest form |
| **EL4's body step** | **✓** ζ ∈ (0, 1) for any Δt (a convex combination of ζ_{t−1} and ζ* ∈ (0, 1)); semigroup at constant rates ✓; exact over a gap at rest rates ✓; (2·b) is that step's own closed form ✓. It is an equation (R2) | EL4 |
| **EL5's contraction and J-p2** | ✓ (R4), with three qualifications | EL5-S1, m1, m2 |
| **EL6's step bound** | **✓** per writer JJᵀ = ‖h‖²I + (‖k‖² + 1)W₂D²W₂ᵀ with D = diag(1 − h²), so λ_max ≤ ‖h‖² + 2‖W₂‖²₂ ≤ ‖h‖² + 2‖W₂‖²_F at ‖k‖ = 1; summed over writers; η̄ < 1 gives η̄λ_GN < 1 ✓ | EL6, strongest form |
| **EL6's linear corner** | **✓ GDN-λ = (1S) at S ≡ 0** with v7's keys, `step_norm = khat`, η̄ = 1, ω = β/‖k‖∞ | EL6 |

---

## EL1: code base v7, frozen and codable

### Strongest form

**The code base every hosted family runs on, with every line it owns identical for the fifth round, now with the ten interface items reconciled bit for bit, one body map, a floor in calibration units, TwoSum with an fp32 carry, an fp64 exponential only on gapped streams, the coupling's fp64 step split so it saves only packed Σ, one gap-blind definition crossed with the rate arm, and the strong form of Principle 3 defined once.** Re-derived:
- **23″** ✓ where miscalibration is uniform: c̄ = 1 gives p·max(1, ½) = p and E[Z²] = 1 at any within-row spread (chk.py (a): 1.00 / 1.00 at ratios 1 and 16); over-confidence by k > 2 gives E[Z²] = 1/ν = 2; the map from k to E[Z²] is continuous at k = 2.
- **29′** ✓ (TwoSum, no ordering condition; the fp32 carry covers decrements down to 2⁻²⁴ of the carry).
- **30′** ✓ (above). The split is clean because lev's two uses (inside φ and inside π̄'s ς and H_ℓ) are separated at the Function boundary.
- **31′** ✓: a = min(f(Δt_blind, θ), e^{−r_min Δt}) agrees with clocked at Δt = Δt_blind at every floor level, and puts the floor on the real elapsed time.
- **33′** ✓: χ = 1, W_q = 0 is EH1's encoder key; R at d = 32 with P_R = I, ψ = F̄, z₀ = 0, κ₀ = 1 is EJ2's corner.
- **The overlap correlation** (v7-7) is the right object: the noise of J writers whose lived windows overlap has correlation C_jk = |W_j ∩ W_k|/√(|W_j||W_k|) under i.i.d. frame noise, C is a Gram matrix of window indicators, and the GLS precision is Π^{1/2}C⁻¹Π^{1/2}. With it, EK2-m1 (CCEK1) is answered in the lines.

### Serious objection

**EL1-S1. The calibration-unit floor moves EK1-S1's bias from heteroscedastic rows to rows whose miscalibration differs by regime.** c̄_r is one running mean of δ²/p per row. Where the model is over-confident on one regime of the key and calibrated on another (a common state early in training and on rare contexts), c̄_r averages the two, the floor binds on every frame of the row, and the calibrated regime is floored.

*The algebra.* Half the frames over-confident by k_q, half calibrated (k_l = 1): c̄ = (k_q + 1)/2. Whenever ν c̄ > 1, the calibrated frames get E[Z²] = 1/(ν c̄) < 1 and the over-confident ones k_q/(ν c̄).

| k_quiet : k_loud | c̄ | E[Z²] over-confident frames | E[Z²] calibrated frames |
|---|---|---|---|
| 4 : 1 | 2.5 | 3.21 | **0.79** |
| 8 : 1 | 4.5 | 3.56 | **0.44** |
| 16 : 1 | 8.5 | 3.76 | **0.24** |

(chk.py (a), ratio 1; at a 16:1 variance ratio the absolute guard takes the over-confident regime to 1.87–1.89, the calibrated figures are unchanged.) On the calibrated frames the bracket is negative, A falls there, and changeability is read low exactly where the model is right: the size of EK1-S1's defect (0.80 at 4:1), in a different condition.

*Repair (where-list only; (2·tA) keeps its tokens).* **Key the calibration ratio as the vol model keys its noise:** c̄_r(k_t) = the no-gradient decayed mean of δ²/p over the frames that read slot k (the same keyed decayed-sum primitive that gives Ŝ^A(k)), 128 × rows fp32, and Z = δ/√max(p·max(1, ν c̄_r(k_t)), ν₀ d̄²_r). Then each regime is floored only by its own miscalibration: 4:1 gives 2.00 / 1.00. Rows whose slots are rarely visited fall back to the row's c̄ below a visit count (an engineering constant, labelled). Test `voltd.floor_mixed_miscal` (one row, two regimes, over-confidence 4 on one and calibrated on the other: calibrated regime's mean bracket 0 ± 0.02 c_ℓ), beside `voltd.floor_heteroscedastic`. Identity 23″ is then restated "unbiased wherever the model is calibrated on the frames of the key's slot".

### Minor objections

- **EL1-m1. The whitening is stated imprecisely, and C can be near-singular.** Chained rank-1 steps need a diagonal measurement precision; with correlated noise one first whitens: ỹ = L⁻¹Π^{1/2}y, X̃ = L⁻¹Π^{1/2}X with LLᵀ = C, then J rank-1 steps at unit precision (order-free ✓). "Π̄ replaced by Π^{1/2}C⁻¹Π^{1/2}" in each rank-1 step is not that. Two writers born one frame apart on a long bin have C_jk → 1, so C⁻¹ amplifies the difference of two nearly identical targets; and H_ℓ caps innovations before whitening, which does not bound the whitened ones. *Repair:* shrink C_λ = (1 − λ)C + λI with λ = 0.1 (labelled engineering constant, cond(C_λ) ≤ 10(J − 1) + 1); Cholesky-whiten inside `CovDown`; apply H_ℓ after whitening; test `coupling.overlap_whiten` (block against chained whitened steps, fp64, J ∈ {2, 4}, one pair of identical windows).
- **EL1-m2. Two Functions "each saving only packed Σ_{t−1}"** save one tensor only if both hold the same storage; a `.contiguous()` or dtype cast in between doubles it. *Repair:* `coupling.saved_bytes` also asserts one data pointer for Σ_{t−1} across CovPrep and CovDown.
- **EL1-m3. One R, two prices.** EL1 books the pre-fit at 1.0–2.0 (1.5), EL2 at 0.35–1.0 (0.6) for the same object. *Repair:* one figure in v11's B.2 (EL1's, until phase 0 times it), and EL2's lean reprinted on it.
- **EL1-m4. v7-10 misses the route EL2 found (Π into D_θ), and EL2's W3 misses the one v7-10 closes (C's summaries).** *Repair:* v7-10 ∪ EL2's W3: under `strong`, P_m and all 14 summaries from her rows only (v7-10), and Π's his blocks of o, ϱ and M q zeroed (EL2 §4.2); `p3.ctx_rows` without holding the map fixed, at every singular-evening level.

### Expressivity

Unchanged from CCEK1 (GDN-λ/γ/κ, Longhorn, EE1 nested by flags; the only exact joint J-writer Kalman step with a positive-term leave-one-out; Kalman TD; an HGF level over TD rows), plus: the coupling's write is now a GLS step under overlapping windows (exact posterior for i.i.d. frame noise), the only entrant whose concurrent writers are decorrelated by their schedule. **Original in the competition:** one interface on which eight state types share a read, a schedule, a ring, an objective, one exponential, one arithmetic for slow decays and one body map.

---

## EL2: Principle 3 complete at three lines

### Strongest form

**A memory of the other in which every stored entry about him lies in her body's coordinates, written by EH1-C's two lines unchanged, and read back as his features by her own generator; with the record-scope row (`strong`) identical to EK4's join, and a third row (`complete`) where nothing of him is stored raw.**
- R is one autoencoder of her own frames whose encoder is one recognition step of the decoder; the term that trains it is exactly the term that makes R† a faithful decoder of R at one frame (R5 ✓). Storing his futures as readings and reading them back through R† uses the pair the term was fitted for.
- His rows' innovation is y^• − A M̄ in reading space, so (1C)–(2C) write him only through R: the write route (s_write) closes in the map, which no mask could do.
- **The Π route (§4.2) is a real find:** D_θ's code VIB(Π[o; ϱ; M q; …]) serves her targets too, so at `strong` with only P_m and the summaries masked, his raw stored futures still shaped her forecasts. EK4's test held the map fixed and could not see it.
- The fidelity order weak ⊂ strong ⊂ complete is an inclusion of closed routes ✓, and none is chosen by loss.

### Serious objection

**EL2-S1. At every singular-evening level but `off`, his raw values reach her context through C's row-group summaries.** W3 keeps C's summaries of his rows on the ground that they "depend on keys, evidence weights and validity only, never on his values". The evidence weight is π = m φ ς/ω (EG1, its line 136 and item 197). At `off`, ς ≡ 1 and ω reads only the write context, so the claim holds. At `dilute ℓ`, ς caps the innovation, so π reads |y^• − ŷ^•|; at `learned`, ς is a learned function of the innovation and ω's surprise feed v_g ē reads past moments' sizes; at `keep (n)`, ς = n on moments selected by their z̄². Λ on his rows then depends on his raw values, and so does "log mean state variance" over his row groups, which enters x, κ̄, the key and D_θ.

*Repair (where-list; no token).* At `strong`, compute every row-group summary from her rows only, as EL1's v7-10 already writes (7 of 14 inputs zeroed; P_m's width unchanged). At `complete` nothing changes (his rows are readings). Run `p3.ctx_rows` at every singular-evening level, keep level and floor level, not only at `off`. The price is a labelled input loss on her side, already in `strong`'s ledger.

### Minor objections

- **EL2-m1. R5 holds at one frame, not over a window or a read mixture.** The decode floor F_dec is defined per frame, so it under-states what `complete` pays on lived-window targets and on attention-mixed reads. *Repair:* print F_dec at both scales: per frame (as written) and per lived window, E[½ϖ(⟨y^•⟩ − R†(⟨R(y^•)⟩))² − ½log ϖ], one evaluation pass each; report the per-window figure beside `complete`'s price.
- **EL2-m2. J₀ is a π-weighted Jacobian at the rest point**, so the variance of a reading near one module far from z₀ is carried by every module's slope. *Repair:* store the 16 per-module Jacobians J_k(z₀) (33 k constants) and use Σ_k q̂_k J_k^{⊙2} v^z; same cost class, still linearised (label kept).
- **EL2-m3. The pre-fit price differs from EL1's** (EL1-m3).
- **EL2-m4. `complete` and `strong` are not nested** (N5, stated); the coupling's `complete` collapses his five validity groups to one, so its Σ is not comparable group by group with the raw coupling. *Repair:* report the coupling's `complete` price on his rows' feature NLL only, as §5.2 already does for J-a.

### Expressivity

- **Attention:** values about the other live in the reader's own generative code and are generated back at read time; no attention variant constrains what its values may be a function of.
- **Fast weights / Kalman fast weights:** an exact per-row Kalman write in a latent space shared with her body, with certainty per latent row.
- **Memory networks, autoencoders, latent world models:** the code is fitted on her frames only and frozen, then used to store and decode him.
- **Its field (MOSAIC, MFA/MCFA, simulation accounts):** forward and inverse models used not only to perceive but to store and forecast another.
- **Original:** "a memory of him that lies on the image of her own encoder by construction and by test". Nothing else in the competition, or in the operations listed, has that property.
- **What it still cannot represent:** certainty over his reading within a frame (a fourth line); his manner as an offset in his own coordinates (left out by Principle 3).

---

## EL3: her own acts, through an efference copy

### Strongest form

**Her act is produced through her own body (R's generator G_k) from her lived read, and comes back as hers by the two paths von Holst and Mittelstaedt separated: an efference-side prediction ā (the corollary discharge) and the residual ỹ° − ā; what is written as hers is her act less a ϑ-share of what her lived state put into it.** Re-derived:
- **The ϑ site has a clean meaning:** y°|_{ϑ=0} = ā^tw + (ỹ° − ā). At need-free her memory stores the population's act at this moment plus her own residual; at realised, what she did; in between, a convex mix. ϑ never reads into (1), so the act is blind to it ✓.
- **The direct effect is the record's "off" form, as a controlled direct effect** (Pearl 2001, from memory): his frames over the n steps are fixed at a forecast made at t − 1, so no path from her act to her state through him is open, and every path that does not pass through him is kept. Two computation rows (mean; eight common draws) pass the no-effect test by construction because one law of his frames serves both arms ✓. For the first time since round EA, ϑ_N has a site and `seek.forecast`'s "off" is computable; both are wired to nothing that decides.
- **Against its field:** the comparator model (Wolpert, Ghahramani and Jordan 1995) predicts the sensory consequence of a command and passes on the difference; here ā is that prediction and x^cd's second block is the difference. Naming nit: the "efference record" e = R(ỹ°) is an afferent reading of her sensed frame; the efference copy proper is the command (q̂, ẑ) and its prediction ā. Nothing changes but the word.
- **Nesting with v7:** at ϑ = 1, x^cd = 0, v7 bit for bit ✓. It reduces, at G_k linear and no ring, to a frame-space behavioural-cloning head.

### Serious objection

None at the level of the mathematics. The count correction is R3 (a hosted display, written below as J-e).

### Minor objections

- **EL3-m1. The subtraction in (2) is in frame space, through a nonlinear mixture,** so ỹ° − (1 − ϑ)(ā − ā^tw) can leave the image of her generator, and under `theta_scope = all` R then reads off-manifold frames. *Repair:* take the ϑ-share in reading coordinates, e° = R(ỹ°) − (1 − ϑ)(R(ā^w) − R(ā^{tw,w})), and write y° = R†(e°) + (ỹ° − R†R(ỹ°)) (her residual kept in frame space); ϑ = 1 is unchanged bit for bit; +≈ 25 tokens inside (1C·e).
- **EL3-m2. Stage B couples two learners through targets.** At ϑ < 1, v7's write targets are a function of the act head, which reads v7. Stop-gradients prevent gradient coupling, not a moving-target loop. *Repair:* in stage B use an exponential-moving-average copy of the act head (no gradient, decay 0.999) to form ā^w and ā^{tw,w}, as target networks do; log the target drift.
- **EL3-m3. Closed-loop gain is logged, not bounded.** The act is bounded by construction (G_k is a tanh MLP with a linear output), so the loop cannot diverge; what it can do is settle into a fixed manner. *Repair:* add to `el3.closed_loop` the power-iteration estimate of the loop's Jacobian ∂a_{t+n}/∂a_t over n = 10 steps with his frames from a held-out recording, per ϑ level, reported, never a condition.
- **EL3-m4. The controlled form holds his frames at a window mean** (μ^•_{t−1}(τ_j) used as frame values), which is smoother than any frame he shows. *Repair:* label `dir_form = controlled` "mediator at its forecast mean (smoothed)"; the interventional row is the one whose mediator has frame-like spread.

### Expressivity

- **Against attention, SSMs, gated cells and memory networks:** none of them distinguishes which of its inputs it caused. EL3 splits its own past outputs into a prediction and a residual, and can write a ϑ-share of the state-driven part.
- **Against world models (Dreamer, RSSM):** actions and the other's frames are separate inputs, so roll-outs exist, but there is no return, no value and no imagination in training. The policy is a self-prediction.
- **Against active inference:** acts fulfil her own predicted frame. Precision scaling of the self-signal is left out (a fourth line).
- **Original:** the ϑ-weighted write of the lived part of one's own act, with the population twin as the reference, and a computable controlled direct effect of one's own act on one's own state. Neither exists in the operations listed.

---

## EL4: body variables, learned by prediction

### Strongest form

**A few bounded slow variables, each held between empty and full by two learned positive rates read from both people's features, with an exact closed-form anticipated deficit that is exactly zero at satiation, reaching the forecast only as the query of an attention over the last minute and as a precision gate.** Re-derived: ζ ∈ (0, 1) for any Δt ✓; the semigroup ✓; exact over any gap at rest rates ✓; at δ⁰ = 0 the query is 0, the ring read is the uniform mean, the gate is 1, and ∂read/∂ζ⁰ = 0 ✓. J-b2 at W_Q = W_π = w_δ¹ = 0 is v7's chain primary bit for bit ✓.

**Against its field.** It is a **settling-point** model in Ramsay and Woods' sense: the level is set by the balance of intake and load, with no comparator inside the dynamics. The comparator ξ appears only in the read. Sterling's allostasis, Keramati and Gutkin's homeostatic RL and Sennesh et al.'s predictive regulation all close a loop through effectors. EL4 has the prediction half (the anticipated deficit) and deliberately not the effector half. It says so (§6), and that is the honest place to stop under Principle 6 without acts.

### Serious objection

None at the level of the mathematics.

### Minor objections

- **EL4-m1. Annealing the leaky ramp to exact zero makes satiation absorbing.** After 15 % of training, a variable whose anticipated level stays above ξ on every frame gets no gradient into its rates, into ξ or into W_π: the objective is flat in all three. The alive check then reports it dead, but it cannot revive. *Repair:* keep the value exact and leak only the gradient, for the whole run: δ = [x]₊ + 0.01·(x − sg(x))·𝟙[x < 0]. This is EL1's clamp form. The value at satiation is still exactly 0, so the read is need-free exactly, and ∂/∂ζ is 0.01 there instead of 0. Log the gradient leak's share.
- **EL4-m2. ζ is monitored, not regulated, and cannot depend on its own level.** The rates read the inputs only. ζ_t is therefore a fixed causal filter of the inputs, a bounded input-driven EMA, and it cannot represent a variable whose filling or draining depends on how full it is beyond the linear relaxation. *Repair:* an engineering arm `rates_read_state`, in which MLP_b also reads ζ_{t−1}. The bounds still hold, because ζ* ∈ (0, 1) and a ∈ (0, 1). The gap step becomes a zero-order hold at the last rates, labelled "not exact over gaps". It is decided by Rule A at gate scale. "To regulate" waits for an act path (EL3) and is not wired here.
- **EL4-m3. Two Principle-3 routes remain under the strong form.** (i) `body_input = reading` passes his features through R into MLP_b, but the ring records g_i still carry his raw frames as values into Π. (ii) The count: R written out is ≈ 88 tokens, not ≈ 20, so J-b2 with readings is ≈ 543. *Repair:* under `strong`, ring records hold his half as R readings (48 + mask); print J-b2 at ≈ 543.
- **EL4-m4. The n variables are exchangeable, and W_π trades scale with δ.** *Repair:* report body variables sorted by learned time constant, and normalise W_π's columns (‖W_π^{·k}‖ ≤ w_max, labelled) so that a probe's reading of "which channels a variable sharpens" is not a scale artefact.

### Expressivity

- **Against attention:** the query is a learned, bounded, satiable deficit, and the read switches itself off exactly.
- **Against SSMs:** the same class as an S6 diagonal step (a difference of form, not capacity, as EL4 says): a bounded state, two positive rates, a moving balance point, and a read confined to key and precision.
- **Against gated cells:** ζ never feeds itself (m2).
- **Against memory networks:** need chooses what is recalled.
- **Original:** need-conditioned attention with an exact satiation zero, learned without any loss on the need. No operation listed has a read that is provably inert at satiation.

---

## EL5: time as a path

### Strongest form

**A linear neural CDE driven by both people's observed paths, whose transition is the development of the path into a matrix group (Chen's identity through a learned representation), with a sign rule (skew generators on signed channels, dissipation only on monotone ones) that makes every step a contraction for every path, typed time channels (clock, per-group validity time, lived change, boundary count), and the gap as two rectilinear steps, the absence on the operator's clock and a learned Δ-independent boundary transfer.** Re-derived:
- **P0** ✓ (augmented exponential = exact solution on a linear segment).
- **P1** ✓ (product of developments = development of the concatenation).
- **P2** ✓ (R4).
- **P3** ✓ (tree-like retraction: exp(−hÃ)exp(hÃ) = I, affine part included).
- **P5** ✓ (κ = 0 makes the absence step the identity).
- **E2** ✓ as an argument. If r(e^{κÂ_c}z) = r(z) on an interval and r is analytic, it holds for all κ ≥ 0; for a linear read r Â_c^j z = 0 for all j ≥ 1. This is the cleanest statement yet of what a clocked state learns under the synthetic gap law.
- **E4** (the boundary transfer is identifiable at κ = 0 draws) ✓.

**Against its field.** Linear CDEs with dense non-commuting generators project the signature (Cirone et al., from memory). Skew generators make the signed part a development into SO(n) per head, which is universal as n grows (Lou et al., from memory). Diagonal SSMs are the commuting corner, which EL5 books as the decisive run. **Against v7:** v7's blind gap is a special boundary generator (`path.v6_blind_corner`), and the chain is a CDE driven by the clock alone.

### Serious objection

**EL5-S1. The read's LayerNorm erases every uniform fade, the permanence floor's whole effect included, at the first read after an absence.** Line (3) reads LN(z^r_t). LN is invariant to positive scaling: LN(cz) = LN(z) (chk.py (c): 9·10⁻¹⁶ at c = e^{−24}).
- The floor enters as r_min·I inside λ_c, which commutes with everything: e^{κA_c} = e^{−κ r_min}e^{κÂ_c}. So the first forecast after an absence is **identical at every floor level**. The same holds under `blind`, where the floor is z ← e^{−r_min Δ}z.
- The floor acts only later, and only relative to new increments: it changes how fast new content dominates, not what is read of the old.
- Any uniform part of the clock's dissipation is likewise invisible. That hands the trained operation a free route to E2's Δ-flatness, by uniform decay rather than by placing content in Â_c's kernel. "Only clocks and lived change make it fade" is then false at the read.

*Repair (one line keeps its count; ≈ +10 tokens in (3)).* Read the scale explicitly: Π[LN(z^r_t); log(ε + ‖z^r_{t,h}‖)_{h=1..8}; c^r_t]. An alternative is to normalise by a no-gradient running scale rather than the instantaneous norm (z/√(EMA‖z‖²)), which keeps fades visible. Add the test `path.floor_visible`: after a one-day absence at floor 1 per hour, the read differs from floor "none" by more than the fp32 tolerance. Add the ρ diagnostic's scale part ‖z‖ per Δ bin beside the carry curve. No floor level is chosen or moved; the repair makes every level act as the row says.

### Minor objections

- **EL5-m1. "Per-frame norms ≤ ¼ after the caps" is not implied by the caps.** Entries are capped at r_max = 20 and lived change at q_max = 4 per frame, so ‖ΣΔX^kA_k‖₁ can reach tens or hundreds. Degree 8 with s = 3 then loses orthogonality on the skew part. chk.py (b): ‖EᵀE − I‖₂ = 8·10⁻¹³ at ‖G‖₁ = 4, 4·10⁻⁷ at 16, 5·10⁻² at 64. With no damping along signed directions, that error compounds over 36,000 frames an hour. *Repair:* s from the step's own norm (bucketed, as v7 does on gaps: s = ⌈log₂(2‖G‖₁)⌉), or a labelled cap on ΣΔX^k‖A_k‖₁ with its bite logged; run `path.contraction` in fp32 at the configured s.
- **EL5-m2. J-p2's passivity.** Positivity and mass non-increase carry over (R4). A quadratic storage certificate must be common to every L_j, which is not given. *Repair:* state J-p2's certificate as the linear storage 𝟏ᵀU (exact for compartmental generators), and re-derive EK5's quadratic ones for the sum, or label them "not carried".
- **EL5-m3. Boundedness at floor "none" with the pull off** rests on softplus(λ_k) > 0 on validity-time channels, which can be arbitrarily small. *Repair:* λ_k ≥ λ_min (10⁻⁶ s⁻¹, labelled engineering), so P2's bound is finite in every cell.
- **EL5-m4. E2 assumes flatness for each carried state on an interval of κ**, whereas G1 gives flatness of the population optimum. *Repair:* state E2 as a property of the optimum on the support of carried states, and read ρ only on post-boundary states of streams whose carry curve is positive.

### Expressivity

- **Against SSMs:** movement is a channel of the transition (non-commuting), and the contraction holds for signed inputs, which a selective SSM's Δ_t ≥ 0 argument cannot cover.
- **Against attention:** fixed size and reparametrisation-invariant across holds, with time entering only through named channels.
- **Against DeltaNet:** its transport is a projection driven by levels; here it is a rotation-minus-dissipation driven by increments.
- **Against the chain:** a CDE driven by the clock, movement and observation, at the price of per-association persistence.
- **Original (as far as I know):** the typed time channels, the sign rule, and the gap as two rectilinear steps with one of them at the operator's place. It is the first entrant whose state is invariant to time reparametrisation by construction, and whose only door for absence length is a named channel.

---

## EL6: a memory whose weights learn during the conversation

### Strongest form

**A two-layer fast network per stream, written once per frame by one curvature-normalised, clipped and boxed gradient step on a learned, per-channel-weighted fit to lived futures, decayed per hidden unit toward a meta-learned resting network over exact Δt, and read as v7's item 0.** Re-derived:
- **R1 and the closed form** ✓.
- **The Gauss–Newton bound** ✓, so each step contracts the innovation on its linearised fit (normalised LMS).
- **The box** ‖W − W₀‖∞ ≤ τ bounds the state and the read at every operator cell, including floor "none" with the pull off.
- **The linear corner** is exactly S's GDN-λ ✓. TTT-MLP is the undecayed, unnormalised corner ✓, and Titans without momentum the decayed one ✓.
- **Against its field:** the value view is fixed to the moment's lived future, which is data and not a learned reconstruction. The inner loss's per-channel weight ω is learned from the birth context only (G1 kept), and the write is late. That is TTT turned from reconstruction into forecasting, with Miras's "attentional bias" learned per channel.
- **The decisive comparison is booked:** `f = linear` at equal parameters, plus S from P1.

### Serious objection

**EL6-S1. No mask reaches Principle 3's strong form, because her and his outputs share one hidden layer.** A step on writer i moves W₁ and b₁ by Σδ₁kᵀ, with δ₁ = (W₂ᵀδ₂) ⊙ (1 − h²). Its his-half δ₂^• is his raw innovation. That moves the hidden features her outputs read, so **his raw futures change her recall o^∘**: a write route into her stored state that v7's masks cannot close. In v7's map, rows are separate, and no write of his row moves hers. Objection 9 of EL6 also misses EL2's route: o's his half enters Π → D_θ, whose code serves her targets.

*Repair (one rule on a stacked state; written below as J-ts, 343 tokens, +12 % against 306).*
- **Split the memory by person:** f_W(k) = (W₂^∘tanh(W₁^∘k + b₁^∘); W₂^•tanh(W₁^•k + b₁^•)), at equal parameters (128 hidden units each). His raw innovations then move only his network.
- Under `strong`, mask Π's his half of o (EL2 W3) and compute keys from the strong-form context.
- Under `complete`, store his targets as readings and decode by R† (J-tp, 541 tokens).
- `ttt_split ∈ {shared, person}` is a fidelity item under the one rule, never chosen by loss. `shared` is reported as "weak form (shared hidden layer)".

### Minor objections

- **EL6-m1. The floor's half-life is a weight-space figure.** Shrinking both layers by ρ moves f_W − f_{W₀} by first- and second-order terms in ρ (EL6 §4 says so). The function-space retention at a floor level therefore lies between e^{−r_minΔt} and e^{−2r_minΔt}. *Repair:* in the harness's half-life / one-month / one-year columns, print EL6's interval [T_½/2, T_½] beside each floor level; add the test `ttt.floor_function_space`.
- **EL6-m2. The normaliser in code and display differ.** The code adds Σ‖h‖² over all J writers, dead ones (m = 0) included, but 2‖W₂‖² over live writers only. The display sums both over 𝒲_t. *Repair:* one form, live writers only in both terms (a looser bound with dead writers is still valid but shrinks steps when a face is absent).
- **EL6-m3. ς with no gradient** (R1): write sg(ς) in (1).
- **EL6-m4. With store off, item 0 is the only memory read**, so v7's `store` tier has no counterpart here. *Repair:* none needed; label "store off only" in the harness's support table.

### Expressivity

- **Against key-addressed tables and linear fast weights:** a write can move the memory's own features, so the address space is learned during the conversation. A linear fast weight stores at most d_k independent associations before interference.
- **Against Kalman fast weights:** first-order and uncalibrated, with no per-entry precision, which EL6 states honestly.
- **Against SSMs:** the update is a gradient of a learned loss through a nonlinear map, not a linear injection.
- **Against MAML:** online inner steps that never end, with decay.
- **Original:** a test-time-trained memory whose value view is lived futures, written late, with a learned per-channel attentional bias and exact-in-Δt per-unit decay. The nearest published forms (TTT, Titans, Miras) reconstruct the present.

---

## Expressivity across the round (one table)

| Family | EL1 (v7 maps; all settings) | EL2 (his rows in her coordinates) | EL3 (acts, efference) | EL4 (body, deficit-keyed read) | EL5 (path development) | EL6 (test-time MLP memory) |
|---|---|---|---|---|---|---|
| **Attention** | the store's read | values about him generated by her decoder | knows which inputs it caused | deficit as query; exact off-switch | fixed size; increments, not positions | recall generalises through learned features |
| **SSMs (S4, Mamba)** | key-addressed joint Kalman write | — | — | S6 class, bounded, two rates | non-commuting; contraction for signed inputs; Mamba is the commuting corner | gradient update through a nonlinearity |
| **Linear attention, fast weights** | nests GDN-λ/γ/κ, Longhorn | Kalman fast weight in a shared latent | — | — | DeltaNet's projection replaced by rotation − dissipation | linear corner = GDN-λ |
| **Gated cells** | gates are rates | — | — | ζ never feeds itself | — | per-unit rates as forget gates |
| **Memory networks** | evidence-counted slots | content stored through her encoder | — | need chooses recall | none | function, not slots |
| **Kalman / Bayesian fast weights** | exact J-writer step; GLS under overlap | per latent row | — | — | — | first-order, uncalibrated |
| **The field's own** | HGF over TD rows | MFA/MCFA, MOSAIC | comparator model; Pearl's controlled direct effect | settling point, no effector | linear CDE, development, Chen | TTT, Titans, Miras, MAML |

**What no entrant represents yet:**
- **a loop from a body variable to an act and back** (EL3 has acts without needs, EL4 needs without acts; joined inside v7 they are four lines);
- **certainty over his reading within a frame** (EL2's fourth line, refused);
- **influence identified under feedback** (CCEK1's closed-loop identification, still unslotted). EL3 makes it newly possible: her act's random part ξ is, live, an exogenous input the loop cannot reach. That is the instrument the closed-loop literature asks for, and EL3's own ablation (its §12) already names the residual as "CF1/CJ4's instrument".

---

## Most promising and boldest

- **Most promising: EL1.** It is the code base every pick runs on. Its own lines are identical for the fifth round, and its numerical repairs (TwoSum, the gap bucket, the split backward) each check out here. One body map is now one object. Its serious objection (EL1-S1) has a where-list repair that changes no displayed line, and its routes join EL2's with one union (EL1-m4). Among the new fields, **EL6** is nearest to training: 18 data-centre hours lean, it fits the card with ≥ 7 GiB headroom, its linear corner is in v7 already, and its decisive comparison is booked.
- **Boldest: EL5.** It is a new state type with a sign rule, a contraction for every path, and a theorem-level account (E2) of what any clocked state can learn about elapsed time from synthetic gaps. Its serious objection is one read input. Close behind: **EL3**, which gives ϑ_N its first site and computes `seek.forecast`'s "off" form for the first time since round EA.

---

## Joins and special cases (each at most three equations)

**Special cases, verified (✓ each re-derived or checked against its named test):**
- v6 = v7 at the `nest.ek1` flags ✓; EJ2's pooled coupling = the J = 1 corner of EK2's block ✓.
- EK4's join = EL2 at `rows_other = raw`, `p3_form = strong` (token for token) ✓; (3·p) = (3·i) at `raw` ✓.
- v7 = EL3 at ϑ = 1, x^cd = 0 ✓.
- v7's chain primary = EL4's J-b2 at W_Q = W_π = w_δ¹ = 0 ✓.
- The commuting (diagonal SSM) corner ⊂ EL5 ✓; EL5's blind = EL5's stopped absence clock at floor "none" ✓; v7's blind gap = a special boundary generator ✓.
- S's GDN-λ corner = EL6's linear corner ✓; TTT-MLP and Titans-without-momentum ⊂ EL6 ✓.

**Joins written by designers, checked:**
1. **J-b2 (EL4 in the chain):** 455 ✓; 543 with `body_input = reading` (EL4-m3).
2. **J-p1 (EL5's path as the map's address):** 431 ✓. **J-p2 (the chain on lived time):** 332 ✓ (R4; EL5-m2).
3. **`complete` on the coupling and J-a (EL2):** 627 and 528–632, three lines each ✓.

**Joins written here** (displays in /tmp/claude-0/CCEL1/joins.md; counts on CCEH1's script).

**J-e: EL3 hosted in v7 (C, `key = inverse`), three lines, 650 raw (+30.3 % against 499).** (2C) is unchanged; the act folds into the read, and the ϑ-weighted target into the write:

$$
\textbf{(1C·e) map}\qquad M_t \;=\; \underbrace{W_0+\frac{\rho_t\odot\Lambda_{t-1}}{\underbrace{\rho_t\odot\Lambda_{t-1}+(1-\rho_t)\odot\Lambda_0}_{\bar\Lambda_t}}\odot(M_{t-1}-W_0)}_{\bar M_t}\;+\;\bar\Sigma_t\odot\Big[\mathbf A_t^{\top}\,\underbrace{\big(I_J+\Pi_t\,\mathbf A_t\,\mathrm{diag}(\bar\Sigma_t)\,\mathbf A_t^{\top}\big)^{-1}\Pi_t}_{G_t}\,\big(\mathbf y_t-\mathbf A_t\bar M_t\big)\Big]_{\text{row by row}},\quad \mathbf y^{\circ}_t=\tilde y^{\circ}_t-(1-\vartheta)\odot\mathrm{sg}\big(\bar a^{w}_t-\bar a^{{\rm tw},w}_t\big)
$$

$$
\textbf{(3·e) read and act}\qquad \big(\mu^r_t(\tau),\,\sigma^{2\,r}_t(\tau)\big) = \text{(3·i) as in v7},\quad \big(\hat q_t,\hat z_t,\hat s_t\big)=\mathrm{MLP}_g\big(\mathrm{LN}[\mathrm{sg}(r_{t-1});\,\mathrm{Conv}_g(e_{t-8:t-1});\,\kappa^{\circ}_t]\big),\ a_t=\textstyle\sum_k\hat q_{t,k}G_k\big(\hat z_t+e^{\hat s_t/2}\odot\xi_t\big),\ a^{\rm tw}_t=a_t\big|_{r\to r^0},\ x^{\rm cd}_t=\big[R(\tilde y^{\circ}_t,v^{\circ}_t);\,v^{\circ}_t\odot(\tilde y^{\circ}_t-\mathrm{sg}(\bar a_t))\big]
$$

(The count uses (3·i) written out in full, R included once: 420 tokens.) ā is a at ξ = 0, superscript w the write copy, x^cd enters c, and the ring e is a primitive. **It nests v7's `key = inverse`** at ϑ = 1, x^cd = 0, with the act output unused. **What it represents that neither parent does:** a memory written from her own emitted acts, with a ϑ-share of their lived part removed, addressed through the same body map that produces them.

**J-ts: EL6 split by person (EL6-S1's repair), three lines, 343 raw (+12.1 % against 306).** It changes only line (1); (2) and (3) are EL6's:

$$
\textbf{(1·ts) inner loss, split by person}\qquad \ell_t(W)\;=\;\tfrac12\sum_{i\in\mathcal W_t}\Big\|\big(\omega^i_t\odot m^i_t\odot\varsigma^i_t\big)^{\odot\frac12}\odot\big(y^i_t-f_W(k^i_t)\big)\Big\|^2,\qquad f_W(k)=\big(W^{\circ}_2\tanh(W^{\circ}_1k+b^{\circ}_1);\ W^{\bullet}_2\tanh(W^{\bullet}_1k+b^{\bullet}_1)\big),\quad k^i_t=\mathrm{nrm}\big(\Theta_K[\,c^{w,i};\,e_{h(i)}\,]\big)
$$

It nests EL6 at block-tied hidden layers (`ttt_split = shared`) and keeps the GDN-λ corner.

**J-tp: EL6 × EL2's `complete` row, three lines, 541 raw.** His targets are stored as readings, and his half of the read is decoded by R†:

$$
\textbf{(1·tp)}\qquad \ell_t(W)=\tfrac12\sum_{i\in\mathcal W_t}\Big\|\big(\omega^i_t\odot m^i_t\odot\varsigma^i_t\big)^{\odot\frac12}\odot\big(\hat y^i_t-f_W(k^i_t)\big)\Big\|^2,\quad \hat y^i_t=\big(y^{\circ i}_t;\ \langle R(y^{\bullet},m^{\bullet})\rangle^i_{\mathcal L}\big),\quad f_W \text{ as (1·ts) with a 48-wide his head}
$$

$$
\textbf{(3·tp)}\qquad \big(\mu^r_t(\tau),\sigma^{2\,r}_t(\tau)\big)=\big(L\,G_\tau\,\hat o^r_t,\ (L\,G_\tau)^{\odot2}\hat v^r_t\big)\oplus D_\theta\Big(\mathrm{VIB}\big(\Pi[\,o^r_t;\ \bar\kappa^r_t;\ c^r_t\,]\big),\kappa_t,\varphi(\tau)\Big),\quad (\hat o,\hat v)=\big(o^{\circ},0;\ R^{\dagger}(o^{\bullet},0)\big)
$$

(The count displays R and R† in full, once each.) **What it represents:** a test-time-trained memory of him that lies on her body's code, whose features of him are learned during the conversation. No parent has both.

**Considered and refused, or not proposed:**
- **EL3 × EL4 inside v7:** map, certainty, body and the read with act make four assignments. The reader-only form (body, read with deficit, act) is three lines, but it has no write, so ϑ has no site there; not proposed.
- **EL5 × EL6** (a path-addressed test-time memory): three lines only if EL6's line (1) is folded into (2), which R1 permits. It is admissible, but not written and not proposed this round.
- **EL5's path into v7's context:** a fourth recurrence, refused, as EL5 says.
- **Coupling × chain:** refused, as in EK.

---

## For the home desktop (proposed, not decided): picks from all rounds since EA

Blocks and prices are EL1's §B.1–B.2 (data-centre class: low–high (central)). The home card is at κ = 1.3 / 1.6 / 2.0 on the central figure until phase 0's κ̂_type replaces it. sets.py re-adds them (private, not evidence).

**Set A (proposed):**
1. **The map family on code base v7** (EF1 → … → EK1 → EL1; P1 with the store gated and the 2 × 2 blind cells), with EL1-S1 and EL1-m1–m4 repaired, and **EH2 inside it** (P2).
2. **EK2's coupling, lean, hosted** (lean ×3, `regressor = inverse` ×1 at `ctx_other = inverse` on the frozen R, static ×1; J-a as a gate arm after its head).
3. **EL2's lean set** (weak, strong and complete rows on one frozen R; EL2-S1 repaired), **in place of EK4's join lean**. It is net of the R pre-fit and phase 0, which the set already books.
- **Plus** H10, E₃′, the events gates g4 and the flip check ×2, as in CCEK1's set.
- **Total:** data-centre **138.0–259.5, central 196.1** (≈ 8.2 days); home central **255 / 314 / 392 GPU-h, ≈ 10.6 / 13.1 / 16.3 days**; span 179–519 home hours (7.5–21.6 days). That is CCEK1's set on EL1's table (190.8), +5.3 for EL2's complete row.

**Set B (the new-field variant; for the operator's comparison only):**
- Set A with **EL6's lean set** (`ttt_split = person`, `f = linear` and `inner = fixed` at the gate) **in place of the coupling lean**.
- Data-centre **128.0–239.0, central 182.1** (≈ 7.6 days); home central **237 / 291 / 364 GPU-h, ≈ 9.9 / 12.1 / 15.2 days**; span 166–478 (6.9–19.9 days).

**Why these:**
- Each is a three-line setting on one code base, so every comparison is paired by stream and seed.
- One frozen body map serves the coupling's strong arm and both of EL2's strong-form rows, so the first wave answers, in two operations at once, what reading him through her body costs in forecast. With EL2 it also answers what storing him only in her coordinates costs.
- EL6's lean set is the cheapest test of a genuinely new state type, and its `f = linear` arm decides in one run whether it is more than v7's GDN-λ corner.

**Second wave, in order:** EK3 hosted (after its gate); EL5's lean set (≈ 26 data-centre, ≈ 1.8 days, after EL5-S1); EK5's chain lean; EL3 stage A on a trained v7 checkpoint (≈ 10 lean); EL4 standalone (J-b1) at gate scale.

**The final training set is the operator's; nothing above is chosen.**

---

## Slots for round EM (a deepening round)

### Six designers, three critics (if EM starts before 2026-12-23 03:00 KST)

| Slot | Deepens | Task |
|---|---|---|
| **EM1** | EL1 | **Code base v8 and harness v12 in one file.** EL1-S1 (the ratio floor keyed by slot; `voltd.floor_mixed_miscal`); m1 (shrunk, Cholesky-whitened overlap; H_ℓ after whitening); m2 (one storage for saved Σ); m3 (one R price); m4 (v7-10 ∪ EL2's Π mask, tested at every singular-evening level). It also hosts four settings behind the interface: EL6's `second = ttt` with `ttt_split`; EL5's interface items (`metzler = False`, the gap's two sub-steps, validity time); EL3's J-e as `acts = efference`; and EL2's `rows_other` and `mark_input`. The decision-ready table is re-summed with the EL lean sets in both columns, none ranked. |
| **EM2** | EL2 | **Principle 3 complete, trained-ready:** EL2-S1 (summaries from her rows, every level); F_dec at frame and window scale (m1); per-module Jacobians (m2); `complete` on the coupling and J-a priced on feature NLL (m4); the J-tp join with EL6 written as a hosted row. |
| **EM3** | EL3 | **Her acts, hosted and stable:** J-e as the file's own display and count; the ϑ-share in reading coordinates (m1); the stage-B target copy (m2); the loop Jacobian (m3); and her act's random part ξ as an instrument for a closed-loop slope of his response, written as an evaluation only, guarded and wired to nothing. |
| **EM4** | EL4 | **Body variables, inside the chain and through her body:** J-b2 with `body_input = reading` and the ring's his half as readings (m3), at its true count; the gradient leak kept for the whole run (m1); `rates_read_state` as a labelled arm (m2); sorted variables and bounded W_π columns (m4). It writes, without wiring it, the route by which an EL3-type act could move ζ. |
| **EM5** | EL5 | **Time as a path, read at its scale:** EL5-S1 (the norm into the read; `path.floor_visible`); s from the norm (m1); J-p2's common storage (m2); λ_min (m3); E2 restated on the support (m4); the lean set priced on v8. |
| **EM6** | EL6 | **Test-time memory, split and complete:** EL6-S1 (`ttt_split = person` with the Π mask; J-ts and J-tp); function-space floor columns (m1); one normaliser (m2); the `f = linear` decision and the retention probe written as gate rules. |

### Two designers, one critic (if EM starts after 2026-12-23 03:00 KST)

| Slot | Deepens | Task |
|---|---|---|
| **EM-a** | EL1 + EL2 | **The first wave ready to train:** v8 with EL1-S1 and m1–m4; EL2-S1 and EL2's rows hosted on one frozen R; the coupling's strong arm at `ctx_other = inverse`; every phase-0 prerequisite of Set A written as a test; the table re-summed. |
| **EM-b** | EL6 (+ EL2) | **The nearest new field, ready for the first wave:** `ttt_split = person` with the Π mask (J-ts), J-tp as its complete row, the function-space floor columns, and the `f = linear` decision rule. **If the operator prefers her own acts**, EM-b becomes EM3 (EL3 hosted as J-e, with the instrument evaluation). |

The single critic covers all three angles.

---

## Statement

No experiments, training, simulations or data access were run for this review. The private algebra, token and arithmetic checks in /tmp/claude-0/CCEL1/ are not evidence. Levels, rows, cells and readings are named only as the files name them. Every repair above changes an implementation, a test, a definition of an engineering arm, a label or a read input, never a switch's value or default. The proposed sets are proposals; the final training set is the operator's.

No experiments, training or simulations were run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
