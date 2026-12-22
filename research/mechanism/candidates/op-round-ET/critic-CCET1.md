# Critic CCET1, round ET: mathematics and depth

Critic CCET1, 2026-12-22. This review covers ET1–ET6 against op-round-ET/00-brief.md, following each bullet of its Critique section. Every objection carries a repair. A design is out only if no repair keeps it at most three equations, learned and unnamed. I decide no operator switch, label no default as chosen, and rank no training set: the final set is the operator's.

**Read:** the ET brief; problem-core-operation.md (the decision of 2026-12-21, last section); brief.md at the repository root (there is no research/mechanism/brief.md); the top of report.md (the summary, the open list with its context notes, and Report 144); CCES1 in full, and CCES2 and CCES3 where they touch ES2–ES6, the joins and the slots; ET1–ET6, reading in full every section that touches a count, a proposition, an interface or a price; ES2–ES6 where an ET file builds on them. training/data was not reopened, and no data was opened.

**Private files** in /tmp/claude-0/CCET1/. None of this is evidence.
- len.py, len2.py: CCEH1's script, copied unchanged (byte-identical to CCES1's copy) and run over every display block of ET1–ET6 and ES1–ES6.
- piece.py: token counts of sub-expressions (ĝ strong or weak; ET3's displayed or compact body).
- tail.py: ET2's revival tail at β_r ∈ {5, 10, 15}. It gives the drive-level magnitudes, the 10⁻² point, the bias range on deficit coordinates, and the record-level ratio.
- gh.py: normalised Gauss–Hermite error on E[σ(a + sZ)] at 20, 40 and 64 nodes, against adaptive quadrature.

**Web:** one search. It confirmed Shaer, Maman and Romano, "Model-X Sequential Testing for Conditional Independence via Testing by Betting", AISTATS 2023 (PMLR 206; arXiv 2210.00354); see §4. Every other citation is from memory and is marked where it carries a claim.

---

## Equation count first: longer or shorter

**Footing.** CCEH1's script, run unchanged over every display block, labels included; CCEB1's convention as kept through CCEN1's R-N1 and CCEO1's R-O1 to R-O6. R is counted on two footings. "R sym." counts R as a symbol. "R wr." writes R's block once: +79 on the ER1/EN4 footing (ET2, ET3), or strong = weak + 20 with R wr. = weak + 103 on the EQ6/ES3 footing (ET4, ET5, ET6), as each parent filed. The state-rule column is CCER1's R-R1 (context, not a test).

| Design (setting) | Lines (my run) | Weak / R sym. / R wr. | ES parent (same footing) | **Longer or shorter** | State rules | Serious | Minor | Out? |
|---|---|---|---|---|---|---|---|---|
| **ET1** v10.5 + harness v19 | (1S) 78, (2S) 39, (1C) 104, (2C) 94, (3) 156 | **2,954** (28 blocks) | ES1 2,954 | **same (0 %)** | S 2, C 2 | 1 | 4 | no |
| **ET2** satiable body + J-allo-a (hosted) | (1·h) 219, (2·s) 129, (3·r) 120 | — / **468 / 547** | ES2 468 / 547 | **same (0 %)** | 1 | 0 | 3 | no |
| **ET3** J-rp-hq·𝒮 | (1·rp-𝒮) 357, (2·rp) 206, (3·rp-n) 186 | — / **749 / 828** | ES5's J-rp-hq 698 / 777 | **longer, +51 (+7.3 % / +6.6 %)**; compact body display 744 / 823 (+46) | 4 | 0 | 3 | no |
| ET3 main (= ER4) | ES5's lines | 461 / 461 | ES5 461 | same | 3 | | | |
| **ET4** Setting E (J-tc-a-e frozen) | (1·e) 180, (2·E) 457, (3·E) 519 | **1,156 / 1,176 / 1,259** | ES4's E 1,122 / 1,142 / 1,225 | **longer, +34 (+3.0 % / +3.0 % / +2.8 %)**; still the longest main setting in the record | 5 | 0 | 3 | no |
| ET4 Setting H (J-tc-a-h) | 180, (2·H) 254, (3·H) 483 | **917 / 937 / 1,020** | ES6's J-tc-a 942 / 962 / 1,045 | **shorter, −25 (−2.7 % / −2.4 %)** | 3 | | | |
| ET4 Setting I | 180, (2·I) 390, (3·I) 346 | **916 / 936 / 1,019** | ES4's I 889 / 909 / 992 | longer, +27 (+3.0 % / +2.7 %) | 5 | | | |
| ET4 arm `bank_form = perm` | 180, (2·E-p) 549, 519 | **1,248 / 1,268 / 1,351** | E main | +92 (+8.0 %) | 5 | | | |
| **ET5** J-vp (main) | (1) 145, (2) 167, (3) 60 | **372 / 392 / 475** | ES3 372 / 392 / 475 | **same (0 %)**: the centred clip costs **0 tokens** (M̄₀ moved outside the clip, same symbols) | 2 | 0 | 3 | no |
| ET5's **J-vp-n** | (1·n) 364, (2) 167, (3·n) 114 | 645 displayed (**618 weak** with ĝ = (m ⊙ f, m)) / **665 / 748** | CCES1's estimate ≈ 600 / 620 / 700 | +45 on the estimate (𝒮 and ĝ displayed in full) | 3 | | | |
| **ET6** J-tc-a closed | (1·tc-a) 183, (2·tc-a) 256, (3·tc-a) 503 | **942 / 962 / 1,045** | ES6 942 / 962 / 1,045 | **same (0 %)** | 3 | 0 | 4 | no |
| ET6 J-ct-ag | 256, EQ4's 133, 237 | 626 / 705 | ES6's J-ct-ag 626 / 705 | same; −12 on EQ4's J-ct-a | as J-ct-a | | | |
| ET6 option `fd` | (fd) block 69; whole lines 514 / 248 | +11 | J-tc-a / J-ct-ag | +11 (+1.2 % / +1.8 %) | | | | |

**Verdicts on the count:**
- **None is out.** Every setting has three display lines, each one assignment. No repair in this review adds a line or a token to any main setting.
- **Every claim the brief asked me to recount reproduces to the token on my run:** ET4's E +34 to 1,259, H 1,020, I 1,019 and the swap (perm) arm 1,351; ET3's join 828; ET5's J-vp-n 748 and the centred clip at 0 tokens. ET1, ET2 and ET6 are identical to their parents.
- **Same:** ET1, ET2, ET5 main, ET6. **Longer:** ET3's join (+7.3 %), ET4's E (+3.0 %) and I (+3.0 %). **Shorter:** ET4's H (−2.7 % against ES6's J-tc-a). This is the first round in which no main line grew by more than 7.3 %.
- **Two footing points (labels, 0 tokens).**
  - (i) ET5 calls 645 "weak", but its ĝ is in the strong form. On the weak footing (ĝ = (m ⊙ f, m), 17 tokens against 44) J-vp-n is **618**. Repair: print 618 / 665 / 748.
  - (ii) ET5 compares J-vp-n's 748 (R wr. = R sym. + 83, the EQ6/ES3 footing) with J-rp-hq's 777 (+79, the EN4 footing). The 4-token mismatch is harmless. Repair: compare on R sym. (665 against 698, or against 749 for ET3's join).

---

## The checks the brief names, in one place

| Check | Verdict | Where |
|---|---|---|
| **ET1: value coverage** (re-draw and compare; `num.hard` registry; every hard site must flip) | ✓ The design is right: a value trace sees through thresholds and selections, the union with the tangent trace is the covered set, and every zero-derivative ATen op must be issued through `num.hard`. **✗ Three gaps, together one serious objection (ET1-S1):** (a) the comparison window, t + 1 … t + 20, is shorter than delays the hosted families file (ES3's write lands 21 frames after its moment; ET4's perm lags reach δ + 30; δ itself is measured in phase 0a); (b) a hard site counts as "downstream" only if its *input* carries a tangent, so a site downstream of the draw only through another hard site is never required to flip; (c) "must flip" can fail spuriously at a site the draw cannot cross by bounds, and a single natural flip does not certify the leaves behind it | §1 |
| **ET1: the gap sub-step for act families** | ✓ The family's own step on an absence row, merged per stream, with the tracker advanced and the draw's past part re-formed, is exactly the unfolded reference. ET6's Proposition C proves the order argument, and ET2, ET4, ET5 and ET6 each match it. **✗ The ghost slot map collides for every `ghost_k` ≥ 2:** with K_g = max(K, 2) + 1, the bank's second ghost (slot K) and the lesion key (slot K_g − 1 = K) are the same slot. ET4 found this and asks for K + 2 (ET1-m1) | §1 |
| **ET2: the revival repair** | ✓ **Every number reproduces** (tail.py): at β_r = 10 the drive-level ratios are 0.173 / 0.0895 / 0.0421 / 0.0184 at d = 0 / 0.05 / 0.10 / 0.15; the 10⁻² point is 0.1846 (ET2: 0.185); the bias on deficit coordinates lies in [−0.0253, +0.0693]·ω_v² (ET2: ≤ 0.07ω²) and exceeds 10⁻³ ω_v² up to u = 0.711 (ET2: 0.72); P8 (per-variable on satiated coordinates) holds. ✓ **The claim that CCES2's quadratic backward fails its own magnitude test is right:** 2ũσ at β_s = 20, d = 0.15 is 2.3·10⁻⁴ against the reference 0.4, a ratio of 5.8·10⁻⁴ < 10⁻². CCES2's test was "at d = 3/β_s, ≥ 10⁻² of the unsatiated reference"; the temperature, not the exponent, sets the reach. Two refinements: the bias is "small" only against a lone variable (ET2-m1), and the reach that trains the body is the record's, which is larger (ET2-m2) | §2 |
| **ET3: the narrowed premise proved on `map_step`; the L-b lesion; Proposition 2′; ES5's L-bχ** | ✓ (P-ctx)'s table and induction are right, under binding V-6 (the host's `W.read` returns the need-free read and its block masses), and the certificate is correctly a value test. ✓ **The claim that ES5's L-bχ left the body in the selection twice is right**, checked against the displays: (i) ζ_j = nrm(W_ζ sg[z_{t_j}; b_{t_j}]) keeps the body at the item's birth; (ii) z_t = o°_{t−1}|_{d̂=0}, and the read's key contains ζ_{t−1}, hence b_{t−1}. ✓ Proposition 2′ follows: under L-b every tag is z-only, z is then body-free by induction, and the body reaches only d̂. ✓ Propositions 3–5 | §3 |
| **ET4: G′** (tie; per-regime ghost law; any K; total-effect null; live and in training under T1 and T2) | ✓ Steps 1–4 are right: only equal conditional means are used, so any K works; the tie plays no part; 𝒢-measurability holds in scope S-2 to S-4. **One precision:** F⁺_{s−1} includes "her frame s". In training ε̃_s is formed from her recorded frame s, so T1 conditions on its own argument and is unsatisfiable as worded. What the proof needs from frame s is only her mask and presence (ET4-m1) | §4 |
| **ET4: Proposition C** (count level at every (pull, floor) cell) **and the mark column** | ✓ D_t = a^C_t D_{t−1} + m(b^ε − b^{ε′})_k y with 𝒢-measurable a, m, y; the tie makes D = 0 at birth and after any drain. ✓ **The mark-column finding is right, and it bears on ET6:** in J-tc-a his mark ∅• is timed by S^{χ•} := S•|_{h → h^χ}, and h^χ keeps her lived target columns, which carry her past draws. So his mark column is not centred even at pull off (ET6-m1) | §4, §6 |
| **ET4: the swap (perm) arm's exact live validity at any stopping time** | ✓ **Proposition X holds:** given H^λ_t the K + 1 members are exchangeable (live draws are i.i.d. and, under H₀^d, independent of 𝒢; the draw re-enters only at t − λ + 1); q is symmetric apart from the scored index; the average over labellings of (K + 1)q₀/Σq is exactly 1; H^λ_t ⊆ H^λ_{t+1}; E[E^ν] ≤ 1 by Jensen. Ville and the decayed Shiryaev–Roberts bound follow per bettor. The same F⁺ wording applies (ET4-m1). The guarantee is per bettor (each has its own filtration); a maximum over bettors needs a union bound (ET4-m2) | §4 |
| **ET5: the centred clip** | ✓ 0 tokens; with m ≡ 0 the clip never binds; pull off is ES3's line bit for bit; birth and drain lie in the ball at either pull (‖M₀‖ ≤ 4 < 8); ‖M‖_F ≤ 12 / 8 | §5 |
| **ET5: the scope of monotonicity** (‖U_r‖ ≤ 2; exact σ_max ≤ 1) | ✓ The Hessian in vec(M) is (U_r H U_rᵀ) ⊗ kkᵀ with ‖H‖ ≤ ½, so L ≤ ½‖U_r‖₂², and m ≤ 1 ≤ 2/L ⇔ ‖U_r‖₂ ≤ 2. clip_ρ is the Euclidean projection onto the centred ball, so the projected step at the gradient's own point does not raise CE_s. "As applied, not a descent step" is correctly conceded | §5 |
| **ET5: the exact fast path for the clipped scan** | ✓ D′ = LW + PD₀ with L_{t,i} = e^{c_t − c_i} is the unclipped recursion; up to the first binding step the clipped and unclipped paths agree by induction; every W_t in a 21-frame block depends only on M from earlier blocks (s = t − 21). The fallback shares 1 − (1 − p)²¹ (2 %, 19 %, 89 %) are right | §5 |
| **ET5: J-vp-n's three propositions** | ✓ N1 (by induction; the keep flag reads `mu01_her(h, U_rπ)`, formed without the read); ✓ N2 (the parenthesised ramp returns +0.0; W_d·(±0) added to a separately computed W_k h leaves values unchanged; split product enforced); ✓ N3 (‖nrm(u + e) − nrm(u)‖ ≤ 2‖e‖/‖u‖; an empty memory makes the need inert) | §5 |
| **ET6: Lemma A** | ✓ It can be strengthened: live, nothing rendered reads 𝓗, so the law of the input stream is itself 𝓗-free, and "conditional on the input stream" can be dropped (ET6-m4) | §6 |
| **ET6: Proposition P** (equal expected counts under the total-effect null; negative log-level bias for K > 1) | ✓ for his typed-change and exposure columns. **✗ For his mark column in J-tc-a closed** (ET4's finding): hypothesis (a) is not implied by "her draw moves him by no path", because ∅• is formed in her engine from S^{χ•}, which reads her re-entered frames (ET6-m1). ✓ The bias sign is negative, with size ≈ ½(1 − 1/K)vW_eff/(C̄ + γ̄)²; the binomial check fits the delta method. P also needs F⁺ (her mask at t) rather than F_{t−1} (ET4-m1) | §6 |
| **ET6: Proposition C** (the gap fold) | ✓ an operation-order argument; tolerance stated | §6 |
| **ET6: ε_max = 3** | ✓ Every constant reproduces: 2Φ̄(3) = 0.27 %; 1 − (1 − 0.0027)³² = 8.3 %; v truncated 0.9733, v clipped 0.9950; at 2: 4.55 %, 77.5 %, 0.774, 0.921 | §6 |
| **ET6: 40 Gauss–Hermite nodes** | ✓ in substance: the error grows with the unit's scale s. On my finer grid (a ∈ [−4, 4], 81 points) 20 nodes give 5.2·10⁻⁶ / 1.3·10⁻³ / 8.2·10⁻³ / 1.9·10⁻² at s = 2 / 4 / 6 / 8, and 40 nodes 1.7·10⁻⁸ / **7.6·10⁻⁵** / 1.2·10⁻³ / 4.5·10⁻³. ET6's "≤ 3·10⁻⁵ up to s = 4" is about 2.5× optimistic (ET6-m3) | §6 |
| **ET6: `iv.prior_her_null`** | ✓ PSD; T3 holds; the her columns of Γ are born at 0. **Two side effects the file under-states, both removed by a Schur form at 0 tokens:** (i) with S₀^{•∘} = 0, his-key coefficients at birth are the *marginal* ones, which absorb the population's her → him association wherever her keys covary with his (omitted-variable transfer), so the association is moved, not removed; (ii) her code's maps change from D − BᵀA⁻¹B to D (ET6-m2) | §6 |
| **Every join written this round** | J-rp-hq·𝒮 ✓; J-tc-a-h (= ET4 H) ✓; J-tc-a-e frozen ✓; perm arm ✓; J-vp-n ✓; J-vp-tc·c ✓ (co-hosting, R-S1) | §7 |

---

## 1. ET1: code base v10.5 and harness v19

### Strongest form
**v10's 2,954 tokens unchanged, now with a coverage certificate that does not depend on derivatives.** Her draw is re-drawn and every state value compared bit for bit. Every zero-derivative operation must be issued through one registered module, and every registered site downstream of the draw must be seen to flip. Act families after a gap run their own step on an absence row, with the draw re-formed and the tracker advanced: the unfolded sequence is the reference, by construction. The ghost is one tensor whose law follows each regime. Source classes are widened, with a closure rule and one class per stored leaf. One leak rule (V2.pk-d) is closed once, by named engineering criteria. Eleven critics' sets are re-summed, with the cut-order label. It is a faithful host for ES2–ES6 and states as placeholders what the ET files must supply.

### Serious objection
- **ET1-S1. The value certificate has three holes: its window, its notion of "downstream", and what a flip certifies.** In substance it is the strongest guard the record has had; as written it can pass vacuously in the same families CCES1's ES1-S1 was about.
  - **(a) Window.** Leaves are compared at t + 1 … t + 20. ES3's write lands at t + 21 (s = t − H − 1). ET4's perm members feed the bank at lags up to δ + 30, and δ (`qc.dead_time`) is only known after phase 0a. ES2's and ES5's ring records are valued or replayed later still. A leaf first moved after frame t + 20 is never compared.
  - **(b) "Downstream".** `guard.hard_exercised` marks a site downstream if its *input* carries a non-zero tangent from the draw. A site whose input depends on the draw only through an earlier hard site (a keep threshold on a count incremented by 𝟙[‖u‖² ≥ 1]; top-N membership behind top-R) has a zero input tangent, so it is never required to flip. If the first site flips and the second never does, a leaf behind only the second is missed silently.
  - **(c) What "must flip" certifies.** A downstream site that the draw cannot cross (by the bounds of its other inputs) makes the guard fail spuriously after lengthening. A site that flipped once certifies only the leaves moved on that life.
  - *Repair (harness, 0 tokens):*
    - **(a′)** each family declares `Family.max_delay(cfg)`, the largest number of frames between a draw and its first effect on any stored leaf (H + 1; δ + max Λ + 1; ring lifetime). The window is max_delay + 20. `guard.window_covers` asserts the declaration against a run to the life's end on one life per family, about 1 GPU-h over all act families.
    - **(b′)** define "downstream" by **taint**: a site is downstream if its input carries a tangent **or** its input value changed under any resample.
    - **(c′)** add **intervention coverage**. For every registered site that is downstream, force its output to the complement at frame t (an override hook in `num.hard`), run the window, and require every leaf that moves to be typed. Natural flips become a logged share, no longer a pass condition. This certifies the leaves behind each site without needing the draw to cross it.
    - Also (implementation): run both coverage traces under `torch.use_deterministic_algorithms(True)` with a same-key control run that must be bit-identical, so that atomics cannot mark leaves. Add `aten::_local_scalar_dense`, `nonzero` and boolean-mask indexing to the `num.hard_registered` scan: Python control flow on a tensor value is a hard site that dispatch otherwise sees only through these ops.

### Minor objections
- **ET1-m1. The ghost slot map collides for every K ≥ 2.** K_g = max(K, 2) + 1 puts the ghost bank's second ghost at slot K and the lesion key at slot K_g − 1 = K. Two evaluations would share one random draw. *Repair:* **K_g = K + 2** (ET4's figure): slots 0 … K − 1 are ghosts, K the bank's ghost, K + 1 the lesion key and ET6's `fd` draw (a training-only use, so no clash); `acts.ghost_slots_disjoint`.
- **ET1-m2. The absence row's duration.** v10.5-6 writes Δt = Δ. ET2, ET3 and ET5 step their bodies and memories over κ_u(Δ)(1 − 𝟙^held). *Repair (wording):* "Δt on the absence row is κ_u(Δ) under `own.time = moves`, 0 under `only fades`, per held variable; the family reads it through its own `own.time` hook". `slot.conform.gap_fold` runs every `own.time` sub-row cell already.
- **ET1-m3. The interface ET4 needs is not yet listed:** `bank_form = perm`; the members ring [B, ≤ max Λ + 1, K + 1, 8]; 𝓜⁰; `tc.rate_view = his` as the main setting in H; `tc.mark_view = his`. *Repair:* add them as [P-ET4] interface rows; `tc.bank_ghost` gains `members`.
- **ET1-m4. One body law, two backward constants.** `body.law_shared` (ET2, ET3, ET5) compares forwards. ET3's lack ramp keeps ES5's σ(β_s u) at β_s = 20, while ET5 uses ET2's β_r = 10 for the same linear ramp. *Repair:* `BodyLaw` carries the lack ramp's backward constant (β_r = 10 by ET2's argument); `body.law_shared` compares backwards too.

### Expressivity, special cases, originality
Unchanged in expressivity (Kalman fast weights with certainty; a per-block softmax read). What v10.5 adds is mathematical: an invariance certificate from typed leaves that is closed under hard operations. With ET1-S1's intervention form it becomes a **counterfactual coverage test**, close to the "intervention on intermediate variables" of causal abstraction (from memory: Geiger et al.'s interchange interventions), applied here to type-checking a state. In the record that placement is new.

---

## 2. ET2: the satiable body final, with J-allo-a frozen

### Strongest form
**ES2's exact full-step value at 0 tokens, with a revival path whose size is now measured against a real yardstick and does not depend on the other variables.** The forward is unchanged, so P0–P7 hold bit for bit for every parameter value. The backward on a satiated coordinate is a function of (θ_v, h_v, ω_v) alone (P8). The straight-through terms are parenthesised, with a fp32 test off satiation. The share is its own ring field, so per-leaf typing applies. One `BodyLaw` serves ET3 and ET5. ET2 also corrects CCES2's proposed repair (the quadratic fails its own test).

### Serious objection
None.

### Minor objections
- **ET2-m1. "Bias ≤ 0.07 ω_v²" is small only against a lone variable.** On a deficit coordinate the added term 2ω_v²(sp_{β_r}(u)σ(β_r u) − u) exceeds 10⁻³ ω_v² up to u = 0.71, i.e. over about 80 % of the reachable range (u < 0.9). When another variable is deeper in deficit, the exact L⁴ partial 2ω⁴u³/Ψ is small. At u = 0.05 with another variable at 0.3 it is 2.8·10⁻³, while the tail adds 2.1·10⁻²: the backward near the level is mostly tail, and P4's potentiation structure is not what learning sees there. *Repair:*
  - label (0 tokens): "near the level the backward is dominated by a per-variable quadratic tail; P4's cross-variable structure governs learning only where the exact partial exceeds the tail's bias";
  - print `allo.tail_share` per deficit band (not only overall), read by nothing;
  - optionally, pre-registered and never by loss, a one-sided tail T_v = ω_v²(sp_{β_r}(min(θ_v − h_v, 0))² − sp_{β_r}(0)²). It adds nothing on deficits and keeps P8, at the price of a backward jump of 0.069ω_v² at the level.
- **ET2-m2. The reach that trains the body is the record's, and it is longer than the drive-level figure.** The magnitude test reads ∂Ψ_st/∂θ_v. But s_i = ramp(Ψ(ĥ) − Ψ(𝒮)), so on a satiated record the gradient is the *difference* of two tail slopes, ≈ 2g′(d)δ for a step δ. Against an unsatiated record with the same δ, the ratio is σ(−β_r d)² + β_r sp_{β_r}(−d)σ(1 − σ), halved by the outer ramp's σ(0) = ½. Numerically: 0.21 at the level, 10⁻² at d ≈ 0.21 at β_r = 10 (tail.py). ET2's sentence "it is smaller" is true in absolute terms but not as a ratio. *Repair (test wording):* `allo.surrogate_reach` also asserts the **record-level ratio** at d = 0.15 (expected ≈ 0.03 after the ramp's ½) and prints its 10⁻² point; A2's band stays at the more conservative drive-level 0.185.
- **ET2-m3. Gap re-formation for J-allo-a (§3.4) reads her code at x_∅ with the ring held.** That is right only if the absence row also leaves the share field and the rate caches untouched. *Repair:* add them to `allo.gap_draw_reformed`'s bit-identity list.

### Expressivity, special cases, literature
Unchanged from CCES1 §2: a per-key logit bias computed by running the model's own state transition on the key's content, then differencing a convex functional. The new backward is a **per-coordinate straight-through estimator with its own temperature**, in the family of surrogate-gradient methods for spiking and thresholded units (from memory: Neftci, Mostafa and Zenke 2019). Special cases as ES2. Originality is unchanged and high.

---

## 3. ET3: replay's need join final (J-rp-hq·𝒮)

### Strongest form
**Replay as the write, the need only as a tilt of the read key, and the body now exactly ES2's step operator, on the absent frame.** A data-flow certificate is proved over `map_step` as filed, by a value test: no carried field reads the need or the need-keyed read. Writes, selection, retention and the body are invariant in the need's parameters. The read equals the need-free twin bit for bit wherever nothing lacks, whatever came before. ES5's lesion is corrected: ET3 shows it left the body in the selection twice, and adds L-b, under which no write depends on the body at all (Proposition 2′). W_d's initialisation gives the body a gradient from step 0. The price is narrowed by a six-item profile plan.

### Serious objection
None.

### Minor objections
- **ET3-m1. One footing for the shared body law.** ET3 displays the gap composition (357), while ET2 and ET5 display one application and put the composition in the where-list as a schedule fact (CCES1's ES2-m2 ruling). Same law, two footings, a 5-token difference (piece.py: 28 against 23). *Repair:* bind the compact form, **744 / 823 (+46, +6.6 % / +5.9 %)**, and print 749 / 828 as transparency. R-N1 is met either way: the composition is a state-independent order of two displayed applications.
- **ET3-m2. The lack ramp's backward constant** (ET1-m4): adopt β_r = 10 from `BodyLaw`. The reach of σ(β u) at 3/β_r becomes 0.30 instead of 0.15.
- **ET3-m3. `nest.body_shared` "within 10⁻⁶ relative on gap frames".** Near b → 0 a relative tolerance is ill-posed in fp32. *Repair:* use |Δ| ≤ 10⁻⁶ + 10⁻⁶|b|, or compose ET3's two steps into ES2's coefficient pair (one scan op) and test bit for bit.

### Expressivity, special cases, literature
- **Special cases:** W ≡ 0 ∧ L-b is ES5 main, bit for bit. **L-b is J-vp-n's pattern on replay's map:** both are "the need tilts one read key, the twin is the same expression at d̂ = 0, writes are body-free". The record now has one construction, a **need port on a key**, on two memories.
- Mattar and Daw's "need" is cited by page; the conflation CCER1 made is now absent.
- **Originality:** as CCES1. L-b makes the strongest form explicit.

---

## 4. ET4: J-tc-a-e frozen

### Strongest form
**Three settings, each with an invariant for every parameter value, plus an arm that is an exact live test at any stopping time.**
- **E:** G′ holds for every K, with the tie and the per-regime ghost law; Proposition C now covers pull on **and his mark column** (a finding); a drift-only twin 𝓜⁰ makes the read evidence rather than a lived-time clock; rule (iii) gets a reference that no restart mass shifts.
- **H:** CCES1's J-tc-a-h, written shorter than ES6's J-tc-a.
- **Perm arm:** CCES1's swap form with its measurability clause, generalised to all K ghosts and four lags, and proved exact.

### Serious objection
None.

### Minor objections
- **ET4-m1. F⁺ should hold her mask and presence at s, not "her frame s".**
  - In training, ε̃_s = (z^R_s − ẑ^act_s)/e^{ŝ_s/2} is formed from her recorded frame at s. If F⁺_{s−1} contains that frame, ε̃_s is F⁺-measurable, and T1 (a conditional law of 𝒩(0, I)) is impossible as worded.
  - Live, the reading is consistent only under the convention that the rendered act at s enters at s + 1.
  - What ê needs from frame s is m°_s (and presence).
  - *Repair (wording, §1.1, §2.2 and ET6's Proposition P):* F⁺_{s−1} = F_{s−1} ∨ σ(m°_s, pres°_s). G′, C and X then go through unchanged; T1 and T2 become meaningful conditions.
- **ET4-m2. X is per bettor.** Each bettor has its own filtration H^{λ_i}. A statement about the bank (for example "any bettor crosses log 20") needs a union bound, or a product or mixture of e-processes on a common filtration. Mixtures across different lags are not e-processes on one filtration without care. *Repair (label):* "X's Ville bound is per bettor; the bank-level false-crossing bound is the sum over bettors at a fixed α_i".
- **ET4-m3. The centred read's 𝓜̄ rule** chooses between 10 and 30 by a measured share, as ES4 did. 𝓜 − 𝓜⁰ can be negative and large under H₀^d (log-wealth under a bad tilt), so saturation is two-sided. *Repair:* `es4.read_sat` logs both signs; the rule fires on either.

### Expressivity, special cases, literature
- **Literature (one search):** the main E form and the perm arm are, respectively, a sequential version of the **model-X conditional randomisation test** and its rank (permutation) e-value. The ghosts are resamples of the "treatment" from its known conditional law: her own head's law, known exactly live. Shaer, Maman and Romano (AISTATS 2023) combine exactly the model-X CRT with testing by betting. What is new here is that the treatment's law is the agent's own randomiser, and that the test is carried as a trained recurrent state read by her model of him. Also from memory: exchangeability martingales (Vovk); e-detectors (Shin, Ramdas and Rinaldo).
- **Special cases:** bank off = H; H at rate view = her and mark view = her masked is ET6's J-tc-a closed; the perm arm at K = 1, Λ = {δ} is ES4's swap; I at ER3's views is ER3.
- **Originality:** high. A live, anytime-valid randomisation test whose validity needs no model of the partner is, to my knowledge, without precedent among sequence layers.

---

## 5. ET5: the turn-taking projection final, and J-vp-n

### Strongest form
**The record's shortest new state, at 0 tokens over ES3, with every ES objection closed by a proof or a test.**
- **Centred clip:** the population tilt is never shrunk by a write; pull off is ES3 bit for bit.
- **Descent:** the write is a projected descent step at its true scope, with a factor-2 margin from the exact σ_max.
- **Fast path:** an exact fast path for the clipped block scan, with partial fallback and a pre-registered timing plan.
- **Alive bars and per-vendor reporting.**
- **J-vp-n (665 R sym.):** the brief's "need selects what she perceives" on the turn-taking memory. Writes are body-blind as well as need-blind (stronger than J-rp-hq, whose tags read the body), satiation is history-exact, and the need cannot invent: it is inert where the memory is empty. An equal-state cell (sham need, a derangement within the batch) is booked before any main run.

### Serious objection
None.

### Minor objections
- **ET5-m1. The footing labels** (counts section: 618 weak; compare on R sym.).
- **ET5-m2. The gradient through the exact σ_max** is undefined where the top two singular values tie. *Repair:* differentiate σ_max as u₁ᵀ(dŨ)v₁ (the SVD's top pair) with the singular vectors under stop-gradient, the same as spectral normalisation's estimator. Bit-equal forward; `vap.sigma_exact` unchanged.
- **ET5-m3. "Logits bounded by 12 nats"** bounds the L2 norm of the tilt vector. The largest *difference* between two logits, which is what moves a softmax, is ≤ √2·12. *Repair (wording):* "each logit by at most 12 nats; any logit difference by at most 17".

### Expressivity, special cases, literature
- **J-vp is a predictive-state representation for voice activity:** its state *is* a distribution over 2⁸ futures (from memory: predictive state representations, Littman, Sutton and Singh 2002; observable operator models, Jaeger). That suggests a widening slot (§9).
- **Fast weights:** M is a test-time-trained tilt (TTT; dynamic evaluation), with a ball projection centred on the operator's cell.
- **Special cases:** J-vp-n at W_d ≡ 0 is J-vp; J-vp at M ≡ M₀ is a VAP head on a gated linear recurrence.
- **Originality:** moderate in form and high in placement (as CCES1). J-vp-n's body-blind write is the cleanest need-conditioned memory in the record.

---

## 6. ET6: the act lines under one contract

### Strongest form
**One contract (AC-1 to AC-10) and three short statements under which four act lines are admitted with their displays unchanged.** Lemma A is a one-way partition for any masked reader. Proposition P is a count-level placebo with the bias sign stated. Proposition C covers the gap fold with the draw re-formed. ε_max = 3 is fixed by a stated argument. J-ct-ag becomes EQ4's act form. The quadrature is corrected (normalised weights, moment-matched scale, 40 nodes). A new inherited-estimate defect is found in J-iv-a's prior and given a 0-token repair. The fresh-draw arm is written, labelled for what it teaches his law, and kept out of the first wave for a reason that is correct: no admissible metric could adopt it.

### Serious objection
None.

### Minor objections
- **ET6-m1. Proposition P is false for his mark column in J-tc-a closed** (ET4's finding, checked).
  - In (1·tc-a), his mark ∅•_t reads S^{χ•}_{t−1} = S•|_{h → h^χ}, and h^χ keeps her lived target columns.
  - Live, her frame t + 1 carries ε_t, so his mark at t + ℓ depends on ε_t even when nothing of her reaches him.
  - Hypothesis (a) ("his events independent of the draws") is therefore not implied by the total-effect null for that column.
  - *Repair (either; 0 tokens or −25):* (i) restrict P's statement to "his typed-change and exposure columns; his mark column is outside its scope at every cell" and print `tc.draw_ghost_null` per column; or (ii) adopt ET4's H as "J-tc-a closed": his rate and his mark timed from his own view; 917 / 937 / 1,020; P then covers every column at every pull. Lemma A is unaffected, because his own view lies outside 𝓗.
- **ET6-m2. `iv.prior_her_null` moves the association instead of removing it, and it changes her code's birth maps.**
  - With S₀^{•∘} = S₀^{y∘} = 0, his-key coefficients at birth are the marginal (S₀^{••})⁻¹S₀^{•y}. These absorb (S₀^{••})⁻¹S₀^{•∘}β_∘ of the population's her → him coefficient wherever her keys covary with his.
  - In the joint solve, ridge-shrinking his coefficients toward that marginal then biases her lived coefficient toward zero.
  - Separately, ET6 notes that her code is born at D rather than D − BᵀA⁻¹B.
  - *Repair (0 tokens, a different parameter-only function): the **Schur form**,* S₀′ = blockdiag(S₀^{∘∘}, S₀^{rest} − S₀^{rest,∘}(S₀^{∘∘})⁻¹S₀^{∘,rest}).
    - It is PSD (a Schur complement of a PSD matrix).
    - Her columns are born at 0.
    - His coefficients are born at the *partial* coefficients, with no omitted-variable transfer.
    - The Schur complement with respect to her block equals ER6's, so **her code's maps at birth are EQ5's bit for bit** (T3 untouched).
    - Name it `iv.prior_her_null = schur`; keep ET6's form as `zero` for comparison; `nest.eq5_jiva_code` checks code° equal to EQ5's at birth.
- **ET6-m3. 40 nodes: the stated accuracy is ≈ 2.5× optimistic at s = 4** (7.6·10⁻⁵ on a finer grid in a). Cost is trivial, so *repair:* 64 nodes where `ctg.centre_scale` reports s > 4 (1.2·10⁻³ at s = 8), or simply 64 throughout. Add a label: "for units dominated by a few coordinates the projection of a truncated draw is not Gaussian, so the moment match removes truncation bias only to second order".
- **ET6-m4. Lemma A can be strengthened.** Live, every rendered act is a function of non-𝓗 state, so the law of his responses, and hence of the input stream, is invariant to 𝓗. *Repair (statement):* "live, unconditionally in law; in training, conditional on the recorded stream". This also makes `fd`'s "only h learns differently" a statement about laws live.

### Expressivity, special cases, literature
- **Special cases:** J-tc-a closed is ET4's H at her views. J-ct-ag (K → ∞) and J-ct-a-c meet. J-ct-ag in training is EQ4 main's her rows plus a Monte-Carlo compensator row.
- **Literature:** the ghost rows are the CRT's resamples (§4). AC-7's tie and the Schur null are, respectively, a placebo row and a partialled prior; both make "her effect on him" a within-life quantity.
- **Originality:** the contract form (one lemma, one placebo, one fold) is a real consolidation. The operations are their parents'.

---

## 7. Joins and special cases (each at most three equations)

**Special cases, in one list:**
- J-vp-n at W_d ≡ 0 is J-vp, bit for bit.
- J-rp-hq·𝒮 under L-b ∧ W ≡ 0 is ES5 main.
- ET4's H at her views is ET6's J-tc-a closed.
- ET4's E with the bank off is H; the perm arm at K = 1, Λ = {δ} is ES4's swap.
- ET2's body, ET3's b and ET5's b are one forward law (backward constants per ET1-m4).
- J-vp-tc·c is co-hosting (R-S1), not a join.

**Joins written this round, checked:** J-rp-hq·𝒮 749 / 828 (bind 744 / 823) ✓; J-tc-a-h (H) 917 / 937 / 1,020 ✓; J-tc-a-e frozen 1,156 / 1,176 / 1,259 ✓; the perm arm 1,268 / 1,351 ✓; J-vp-n 618 / 665 / 748 ✓.

**Joins proposed for the next round:**
- **"J-tc-a closed·h": ET6's contract on ET4's H.** One line set for J-tc-a in the record, 917 / 937 / 1,020 (−25 on ET6). Propositions P and C at every (pull, floor) cell and every column of his; Lemma A unchanged. This is a merge of two files' frozen forms, no new display.
- **One need port, two memories.** J-vp-n and J-rp-hq·𝒮 at L-b are one construction: key = nrm(base key + W_d d̂), with the base key's term computed separately. Write it once as a v10.6 slot primitive (`need.port`), so that both families share N1/N2's tests. 0 tokens.
- **J-iv-a·schur**: ET6's J-iv-a with the Schur null (ET6-m2), 713 / 792, 0 tokens.
- **Refused (each would need a fourth line or breaks a property):**
  - ET2's record incentive on J-vp's memory: a second valued store beside a two-state family.
  - ET5's projection as ET4's null law: a 256-way projection is a law of vocal onsets, not of his typed changes. That would be a new design, not a join.
  - Need in J-vp's projection π: it would make the write need-dependent and break N1.

---

## 8. Most promising and boldest

- **Most promising: ET5 (J-vp final, with J-vp-n).**
  - It is the shortest new state (372 / 392 / 475), unchanged in length.
  - Every proposition the brief asked me to check holds as stated, or with a wording fix.
  - Its price uncertainty now has an exact fast path and a booking rule.
  - J-vp-n puts Principle 6's "need selects what she perceives" on that state at 665, with writes blind to both body and need: the cleanest need-conditioned memory in the record.
  - Its equal-state cell (sham need) is booked before any main run.
- **Boldest: ET4's perm arm inside J-tc-a-e.** It is an anytime-valid live randomisation test, carried as a trained recurrent state, whose validity needs no model of the partner and no calibration. In form it is the model-X sequential CRT, with the agent's own randomiser as the known treatment law. It pays with the record's longest setting (1,351 R wr.), and it holds live only.

Noted beside the picks: ET2 is the record's Principle-6 core and is now numerically right; ET6's Schur-form catch, with the repair in ET6-m2, is this round's most consequential small item.

---

## 9. For the home desktop (proposed, not decided; the final set is the operator's)

**Designs from rounds EA–ET:** EQ6 (in the shared base), **ET2** (the satiable body, with J-allo-a acts), **ET5** (J-vp, with J-vp-n's V-N block) and **ET4** (E). ET3 is printed for scale.

**Shared base:** anchor 146.9 + EN2 lean 20.75 + EQ6 lean 15.7 + cache 0.75 = **184.10**.

**ET blocks (central, net of phase 0b):** ET2 lean 13.7; J-allo-a acts 4.6; ET5 J-vp 9.67 with EQ6 (filed footing; 6.24 chunk-batched only after the profile); J-vp-n V-N block 1.86; ET4 E adder 16.6; ET4 H adder 11.3; ET3 J-rp-hq·𝒮 39.6.

Data-centre figures are A100-80G-class GPU-h. Home days on one 24-GB card are data-centre × κ / 24. These are planning priors, not measurements; phase 0a's profile replaces every home figure.

| Proposal (not a ranking) | Blocks | Data-centre (central) | **Home days at κ 1.3 / 1.6 / 2.0** |
|---|---|---|---|
| **H1: base + ET2 + ET5 (J-vp + J-vp-n's V-N block)** | 184.10 + 13.7 + 9.67 + 1.86 | **209.33** | **11.34 / 13.96 / 17.44** |
| **H2: base + ET2 + J-allo-a + ET4 E** | 184.10 + 13.7 + 4.6 + 16.6 | **219.00** | **11.86 / 14.60 / 18.25** |
| **H3: base + ET3 J-rp-hq·𝒮** | 184.10 + 39.6 | **223.70** | **12.12 / 14.91 / 18.64** |
| for scale: base + ET4 H | 184.10 + 11.3 | 195.40 | 10.58 / 13.03 / 16.28 |
| for scale: base + ET5 J-vp alone | 184.10 + 9.67 | 193.77 | 10.50 / 12.92 / 16.15 |
| for scale: H1 with J-vp chunk-batched | 184.10 + 13.7 + 6.24 + 1.86 | 205.90 | 11.15 / 13.73 / 17.16 |

**What each adds:**
- **H1:** the body beside the shortest partner state, with need-keyed recall booked at equal state. ϑ_N has a site but no effect (no acts).
- **H2:** the body with her acts (ϑ_N on proxies on Seamless) and the live randomisation evidence (G′; the perm arm at gate scale).
- **H3:** replay as the write, with history-exact need-keyed reading.

**Prices only.** No cut order selects among these.

---

## 10. Slots for round EU (a widening round)

At least half the designers start from new fields or viewpoints. Fields already used since EA are listed in the earlier briefs (point processes, spoken dialogue, adaptive filtering, latent causes, volatility, TD and γ-models, dyadic coupling, internal models, consolidation, motor control, interoception, rough paths, test-time memory, Koopman operators, developmental contingency, causal inference under feedback, allostasis, turn-taking projection, e-processes, replay). The new fields below are not among them.

**Six designers** (if EU starts before 2026-12-23 03:00 KST):

| Slot | Origin | What it does |
|---|---|---|
| EU1 | deepens ET1 | **v10.6 and harness v20:** ET1-S1 (window by `max_delay`; taint-based "downstream"; intervention coverage; deterministic control run); K_g = K + 2; ET4's perm interface; `BodyLaw` with backward constants; `need.port` as one primitive; ET2–ET6 filled as [P-ETn]; the sets re-summed, none ranked |
| EU2 | **new field: systems neuroscience of persistent internal states (line attractors)** | A low-rank recurrent state whose slow manifold is learned. From hypothalamic line-attractor findings (Nair et al. 2023; Vinograd et al. 2024; Liu et al. 2024; Mountoufaris et al. 2024 in the research folder) and low-rank RNN theory (Mastrogiuseppe and Ostojic 2018). Persistence as learned integration along a slow direction, not as a floor; three lines; trained on Seamless's forecasting objective |
| EU3 | **new field: predictive state representations and observable operator models** | Her state as predictions of future tests on both people's channels, updated by learned observable operators. J-vp is the voice-only instance; this generalises it, and also asks what a partner memory over predictive states looks like |
| EU4 | **new field: sequential Monte Carlo with learned proposals** | Her state as a weighted set of hypotheses about him (variational SMC; particle-filter RNNs), resampled differentiably. Uncertainty as a population of states, not a variance. Compared with Kalman fast weights |
| EU5 | deepens ET2 + ET3 + ET5 | **The body family in one file:** `BodyLaw` final (ET2-m1, m2), the one need port on two memories (J-vp-n; J-rp-hq·𝒮 on the compact footing), each three lines and counted, with equal-state cells |
| EU6 | deepens ET4 + ET6 | **One act line and one evidence line:** J-tc-a closed on ET4's H (ET6-m1); J-iv-a with the Schur null (ET6-m2); F⁺ reworded (ET4-m1); the perm arm's bank-level bound (ET4-m2); 64 nodes for wide units |

**Two designers and one critic** (if EU starts after 2026-12-23 03:00 KST; at least one designer from a new field):

| Slot | Origin | What it does |
|---|---|---|
| EU1 | **new field: line attractors** (EU2 above) | as EU2 above, written run-ready on v10.5's slot interface, with a comparison to J-vp and ET2's body |
| EU2 | deepens ET1 + ET4 + ET6 | **v10.6 with the act contract:** ET1-S1 and m1–m4; J-tc-a closed on H; the Schur null; F⁺; the body family's interface rows (BodyLaw backward, `need.port`); sets re-summed, none ranked |

The one critic covers mathematics, trainability and principles, as CCES1's two-designer version did.

---

No experiments, training or simulations were run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
