# Critic CCDW1, round DW: both angles, reviewing DW1 and DW2

Critic CCDW1, round DW (a deepening round under the daily pace; the only critic), 2026-12-21. I cover both angles of 00-brief.md's Critique:
- **(a) Mathematics, internal consistency and originality.** Shapes, well-definedness, claimed results re-derived, stability, what is learned against what is set. Prior work is read in the original where I could reach it.
- **(b) The goal and the principles.** Hand-coding (anything that names a situation, and anything that amounts to a built-in episode, context or category), breadth of what could emerge, fit to brief.md's Principles (emotion from a rich learned state, reading the other through her own body, learning by living), and seams.

**Read (binding).**
- Round DW's 00-brief.md, its Critique section and its interface; problem-core-operation.md; /home/user/affect/brief.md (Goal, Principles 1–10).
- report.md: the summary before Report 124 (with the open-questions list and every context note) and Report 124.
- Round DV: 00-brief.md, DV1 and DV2 (sections as needed), critic-CCDV1.md in full.
- DW1 and DW2 in full. For the K4 columns, DP1 §5.2. For the fields used so far, round DU's 00-brief.md.

**Independence and checks.** I re-derived the claimed results by hand. One private file of algebra checks is in /tmp/claude-0/CCDW1/ (c.py). It evaluates closed forms, one-dimensional ODEs, one-dimensional quadratures and one three-dimensional Riccati step on fixed numbers. None models her, another party or a situation, and none is evidence. I cite it only as arithmetic (X1–X11). No git was run, nothing was downloaded, and no simulation was run.

---

## Summary table

| Design | Serious | Minor | Fatal | One operation with the line? |
|---|---|---|---|---|
| **DW1** one filter: own acts as inputs, drift clock, total gain, the coupling as one object | 4 | 9 | no | yes: 2 write rules, 2 kinds, ≤ 4 commit laws (3 + 1 property), 4 tick laws, 1 true-state compartment |
| **DW2** drift-clocked structure, logit-certified episodes, proximal span | 3 | 8 | no | yes: 2 / 2 / ≤ 4 / 4 / 1, once its one-objective seam (DW2-S1) is repaired |

- **Most original: DW2.** It finds a frame-rate leak nobody had named (the birth's fit term grows like √n), closes it with a weight taken from the feature's own drift (s_l(ω) = θ_l²/(θ_l² + ω²)), shows that the episode edge's singularity cancels exactly in log-odds, and derives the span as a fast proximal flow under a slow geometry.
- **Boldest: DW1.** It hosts the read of another as a latent block of her own filter, governed by her own body's laws, with one cross-drift Γ as the only route by which his timing could write her state. It also states, row by row and column by column, what that route can and cannot carry.
- **Join:** DW2 sits inside DW1 as its latent world and selection model. The two agree on the host interface except at four points (§3), and the join stays 2 / 2 / ≤ 4 / 4 / 1 once eleven seams close (§4).
- **Hand-coding:** neither design names a situation, a behaviour or an emotion category. DW2's episode modulators are still only grown atoms. DW2's span (§19) lists no behaviours and builds in no category: every statement is a function class read off the equations (§2.4).
- **Switches and Claude text:** neither design decides a switch, and neither proposes fixed text for Claude. Every switch named beside a note is already on the record's list (§5). DW1's K4 rows still pre-empt in three small ways: COUPLING-FACTOR (i) holds only under an unstated value for barred loadings; the self-coupling cell of the Γ-prior row is empty in content; TEMPO fails in exactly the strict columns. All three are repairable placements (DW1-S1, S2, S4).
- **The headline findings of this critique:**
  - **Γ = 0 does not empty the coupling route** (DW1-S1). His channels load on both the features and the hosted read block, so explaining-away builds P_zz′ through the features even at Γ = 0 (X5: P_zz′ goes from 0 to 0.103 in one silence).
  - **The self-coupling prior that CCDV1 proposed (and DW1 adopted) has no content** (DW1-S2). Its score is a predictable regressor against her own innovation martingale, so it has mean zero whenever her filter is well specified. I withdraw my predecessor's cell, and a replacement is offered as a row, none chosen.
  - **The change-cache edge is stated over one quantum, but its memory is the Shiryaev–Roberts horizon R_b/H_b** (DW1-S3). Net it grows like H_b^{−1/2} (X4: 0.64 → 6.43 from H = 1 to 0.01 at h̃ = 0.9).
  - **DW2's 𝓛^♭ is a second objective as written** (DW2-S1, answering its §17.1). It becomes one objective if the line's existing temper is made frequency-dependent and the measurement parameters are pinned by the moment equations DW2 already uses for cross-nuggets.
  - **DW2's span omits kind-2 state and the retrieval tick T3** (DW2-S2). So "fading memory at fixed Θ" and "non-fading dependence only through Θ" are false as stated.

### Re-derivations

| Claim | Verdict | Check |
|---|---|---|
| DW1 Prop. OWN-ACT (i)–(iii) | **holds.** An intensity that is already 𝓕-predictable has zero gradient in the latent world, so its occurrence gain, compensator and Riccati term vanish, and its innovation is the act draw's own randomness. F_x holds u fixed, so the links do not build P_zf | by hand |
| DW1's narrowing of what a silence can write | **holds in support, with one omitted term.** The z-block of Pĉ^a_k is P_zf c_k + P_{z a_k}. The second term is nonzero once P_zf is (DW1-m1). So under OWN-ACT a silence writes her state only along what shared coordinates (and the coupling) correlate with her state. P_zf has no drift source (F_fz = 0, F_zf = 0), so only observations loading on both z and f build it | by hand |
| DW1 TOTAL GAIN: predictable kernel H E₁(Hr) | **holds.** It has unit mass, v̄ = ∫k̄² = 2 ln 2·H, and \|k̂(iω)\| = \|log(1 + iω/H)\|/(ω/H): 1, 0.987, 0.858, 0.426 at ω/H = 0, ¼, 1, 5. In CCDV1's W4 example the derivative is 0.6 at k = 2, 4, 8 (was 1.0, 1.4, 2.2) | X2, X3 |
| DW1 CACHE-EDGE chart for h̃ | **holds as a linearisation**, d(δlog R) = −(H/R)δlog R dt + μ¹δdX, so \|δh̃\| ≤ (\|μ¹\|/H)h̃²·sup\|δẊ\| with R at its sup. **The sup runs over the statistic's memory R/H, not one quantum** (DW1-S3) | X4 |
| DW1 Lemma SENS | **holds:** ∂E[s\|x]/∂λ = −q Cov(s, \|s\|); \|Cov\| ≤ Var s since Var\|s\| ≤ Var s; Var ≤ 1 by Brascamp–Lieb | by hand |
| DW1 DRIFT-CLOCK: Feldman–Hájek criterion | **holds for the Gauss–Markov blocks and for counting processes.** The "exact latent path" must include the noiseless observation path Λf + ξ, or loading magnitudes are not parameters of the path's law (DW1-m7) | by hand |
| DW1 S/(1 + S) saturation | **holds:** the zero-frequency Fisher rate on G is (Λu/θ)²/(Λ²/θ² + r) = u²S/(1 + S), with S = Λ²/(θ²r). It agrees with DV2's chart (S = 2Λ²/(κr)) | by hand |
| DW1 γ = G√(2/θ) invariant to the unit of time | **holds:** with t′ = t/α, θ′ = αθ and G′ = √αG, so γ′ = γ; u is in floor sd, so it is unit-free | by hand |
| DW1 SILENCE′, both numbers and the implicit relation | **hold:** Δu = −log(1 + x), Δlog λ̂ = −log(1 + x) − ½κ₀x/(1 + x), ∫₀^x(1 + y)e^{½κ₀y/(1+y)}dy = κ₀λ̂₀T | X1: (0.5, 2, 3): −0.9267, −1.0777; (5, 0.2, 1): −0.3940, −1.2082; (8, 0.5, 1): −0.5931, −2.3825 |
| DW1's new bound ½log(1 + 2κ₀λ̂₀T) | **holds and is tighter:** (1 + x)dx ≤ κ₀λ̂₀dt gives (1 + x)² ≤ 1 + 2κ₀λ̂₀T. The λ̂ bound adds ½κ₀(1 − (1 + 2a)^{−1/2}). All five test cases fall inside both bounds; DV1's log(1 + a) bound still fails for λ̂ at (5, 0.2, 1) | X1 |
| DW1 regression transfer Δu_k = β_kjΔu_j | **holds exactly when only channel j's compensator runs** (Sherman–Morrison keeps Pĉ_j ∝ P₀ĉ_j). With other open channels the information form applies (DW1-m6). Information form: dη = Σĉ_j(u_j − 1)λ̂_j dt, re-derived | by hand |
| DW1 COUPLING-FACTOR (i) | **false as stated.** Γ = 0 with no coordinate loading both z and z′ does not keep P_zz′ ≡ 0 when his channels load on f and z′ and P_zf ≠ 0 (DW1-S1). (ii)–(iv) hold; the Sylvester term ΓP_z′z′ is right | X5 |
| DW1 K4 rows | **three pre-emptions** (DW1-S1, S2, S4) and one inconsistent cell (DW1-m2) | §1 |
| DW2 drift weight θ²/(θ² + ω²) = 1 − S_OU/S_BM | **holds.** Weighted information on a loading converges to θ/Λ² while unweighted grows like √n: 3.04, 9.96, 31.6, 100.0 against 0.768, 0.925, 0.976, 0.993 at Δ = 10⁻¹ … 10⁻⁴. Weighted nugget information → 0 like √Δ | X7 |
| DW2 the √n birth-fit leak (L-fit) | **holds and is new.** Shared covariation between two coordinates with unique parts has coherence bounded below 1 at each frequency up to ω* ∝ Δ^{−1/2}, so the number of informative frequencies, and hence the likelihood gain of a birth, grows like √n. The weight caps it | by hand |
| DW2 log-odds Lemma; LOGIT-EDGE ≈ 0.192 | **hold:** rp(1 − p)/(1 − rp) ≤ 1 ⟺ rp(2 − p) ≤ 1; max_p p√(1 − p) = 2/(3√3) = 0.3849, half of it 0.1925 | X8 |
| DW2 FLOOR | **holds** (an Exp(r_l) horizon gives the factor ½). The transient bound is loose as q↓ → 0 (DW2-m4) | by hand |
| DW2 ω(ρ) = 4/(5 + ρ) | **holds:** the average of two equally loaded sensors has noise r(1 + ρ)/2, so S = 4/(1 + ρ): 0.8, 0.727, 0.678, 0.667 | X6 |
| DW2 bands | **hold:** π⁰,prior = 0.640, 0.572, 0.563 → 0.5625; the modulator band → (1 + 1/J)^{−A_m} | X11 |
| DW2 §19 A (prox), C (Blaschke), D (ridge network) | **hold**, with caveats: A's "never against its sign" is an inner-product statement; C is a statement about infinitely many rates (the log-grid sum is 2.266, X9); D's universality needs both signs of unit, which holds because softplus(y + b) − softplus(y) is centrally symmetric about −b/2 (X10) | by hand |
| DW2 §19 B, H (fading memory; non-fading only through Θ) | **false as stated:** T3 retrieval from the store is omitted (DW2-S2) | by hand |

**Arithmetic used (not evidence).**

| Id | What | Result |
|---|---|---|
| X1 | one-channel silence ODE with P moving: Δu, Δlog λ̂, the ½log(1 + 2a) bound, its λ̂ form, DV1's log(1 + a) | (0.5, 2, 3): −0.9267, −1.0777, 0.973, 1.129, 1.386; (5, 0.2, 1): −0.394, −1.208, 0.549, 1.606, 0.693; (8, 0.5, 1): −0.593, −2.383, 1.099, 3.765; (2, 0.1, 1): −0.157, −0.303, 0.168, 0.323; (5, 2, 3): −1.326, −3.162, 2.055, 4.235 |
| X2 | kernel H E₁(Hr): mass, ∫k²/H, \|k̂\| | 1.000; 1.3863 = 2 ln 2; 1, 0.987, 0.858, 0.426 |
| X3 | W4 with predictable weights | 0.6 at k = 2, 4, 8 |
| X4 | change-cache factor h̃²/H and A·B·C per unit S̄^{1/2}g/β₀ (c = 0.674, √v̄ = √(2 ln 2·H)) | h̃ = 0.9: B·C = 0.81, 8.1, 81 at H = 1, 0.1, 0.01; A·B·C = 0.64, 2.03, 6.43 |
| X5 | Riccati in silence, x = (z, f, z′), P_zf = −0.3, Γ = 0, ĉ = (0, 0.8, 0.7), Λ̂ = 2 | P_zz′: 0 → 0.103 |
| X6 | ω(ρ) | 0.8, 0.727, 0.678, 0.667 |
| X7 | Whittle information on a loading, θ = Λ = 1, ψ = ¼ | listed above |
| X8 | max p√(1 − p) | 0.38490 = 2/(3√3) |
| X9 | Σ_k 2^k/(1 + 4^k) | 2.266 |
| X10 | F(c + t) + F(c − t), F = softplus(y + log 0.2) − softplus(y), c = −½log 0.2 | −1.6094 = log 0.2 for every t |
| X11 | π⁰,prior at J = 1, 10, 100, ∞ | 0.640, 0.572, 0.563, 0.5625 |

---

## 1. DW1: the join written as one filter

### 1.1 Strongest form

DW1 closes DV1's four serious defects mostly by **removing** things, which is the right direction for a design whose task is unity.
- **OWN-ACT is a theorem, not a patch.** An intensity that is already 𝓕-predictable has nothing to tell the filter. So her own channels drop out of the occurrence gain, the compensator and the Riccati, and the drift she suffered in DV1 (28% of her emission rate at κ = 0.5) disappears, together with its positive self-loop in the certificate. The removed term is exactly the act draw, which the line already uses as its instrument (CCM3's grammar). DW1 also notices the consequence that matters: with u held in F_x, a surprise in what comes back is not evidence about who she is, given what she did, so the links no longer build P_zf. Reafference becomes a typing of the filter (B∗u subtracted from her plant coordinates).
- **TOTAL GAIN by a predictable kernel.** H E₁(Hr) is the run-length prior's average of the uniform posterior-mean kernel. It has unit mass, gain ≤ 1, and reads only the slow hazard, so the amplification CCDV1 found at the refresh goes to 0.6 in its own example (X3). The one data-dependent cache left (h̃) enters the certificate with an explicit three-factor gain, and the region-exit refresh makes the Lipschitz domain a stopping time with no new constant.
- **DRIFT-CLOCK by one criterion.** Equivalence of path laws (Feldman–Hájek; Girsanov; Jacod for counts) is the right line between what a lived clock may read and what only measures the device. The zero-frequency S/(1 + S) form, the unit-innovation chart and the time-unit-free slope γ are all re-derived above.
- **SILENCE′.** Both numbers come from one scalar x(T), the closed bound is tighter than DV1's and holds for λ̂ where DV1's failed (X1), and the regression transfer β_kj is exact for one silent channel. This is the best statement of the quantity beside `omission.stings` and `detach` the line has had.
- **The coupling as one object.** R2 = (z′ hosted with her own flow and loadings, Γ): his timing is filtered by her own body's laws, and anything it writes passes one matrix 𝒞 on the innovation route or Γm′ on the drift route. The cannot-carry list (outside 𝒪′; his overall tempo; content; unmatched channels; her own acts; uncertified amplification) is what Principle 3's "through her own body" should mean as mathematics. The correction of DV1's C-belief row (a coupling in ℳ's flow reaches her forecast under C-belief) is right.

### 1.2 Serious objections (4)

**DW1-S1. COUPLING-FACTOR (i) is false: Γ = 0 does not empty R2. His channels load on both the features (c_{j*}) and the hosted block (d_j), so the Riccati builds P_zz′ through the features whenever P_zf ≠ 0. Under the strict columns, whether R2 is empty then depends on an unstated value: the value at which a barred loading c_{j*} stands.**
- **The algebra.** In silence or at an event on his channel j*, dP = −PĉĉᵀPλ̂ dt with ĉ = (0, c_{j*}, d_j) over (z, f, z′). Its (z, z′) entry is −(P_zf c_{j*} + P_zz′d_j)(c_{j*}ᵀP_fz′ + d_jᵀP_z′z′)λ̂. At P_zz′ = 0 this is −(P_zf c_{j*})(d_jᵀP_z′z′)λ̂ ≠ 0. X5: from P_zz′ = 0, with Γ = 0 and P_zf = −0.3, one silence takes P_zz′ to 0.103.
- **Why it matters.**
  - §8.2's fact "under every strict column, Γ-prior = 0 makes R2 empty" and §9.4's item 7 rest on (i).
  - In the strict columns c_{j*} is "barred where scoped" (DW1's own row for DV2's quantities), so it stands at some value. If that value is 0, (i) holds there. If it is not 0, his timing reaches her state through the innovation route at Γ = 0.
  - This is CCDV1's Γ-prior defect in a second place: a value standing where learning is barred decides whether a route exists.
- **Repair (keeps the core).**
  - Restate (i): P_zz′ ≡ 0 if Γ = 0 and no observation path connects z and z′, i.e. P_zf c_{j*} = 0 for every channel of his that loads on z′.
  - Report Pĉ's z-block as one quantity. Do not label its second-order part "the ordinary route".
  - Add one **barred-value row** beside K4's readings, covering every quantity a strict column bars (c_{j*}, Λ on his coordinates, his nuggets, activation coefficients scored on his channels): it stands at its exchangeable prior's null ("no customer", value 0) ‖ at its last value learned under a permissive column ‖ integrated over its prior. None chosen; the lived default is stated as a default.

**DW1-S2 (angle a and b). The Γ-prior row's second cell (self-coupling) has no content. As the lived default, Γ-prior = 0 is stated correctly, but the reason given for it is not neutral, and the row does not say where it bites.**
- **The cell is zero or unidentified.**
  - The cell fits Γ with the read filter run on her own emission channels as regressor (m′_self) and her own z-innovation as response.
  - m′_self is 𝓕-predictable, and her innovation is an 𝓕-martingale. DW1's own Prop. OWN-ACT (i) says the write's innovation is a martingale under the law her acts follow. So the score ∫m′_self ⊗ Σ_z^{−1}d𝔪_z has mean zero whenever her filter is well specified, and Γ_self → 0.
  - What remains measures her model's misfit, not "how her own state's evolution follows what her own timing expresses".
  - Also, her act law is exp(a + dᵀz°), so m′_self is close to the projection of her own written state onto 𝒪′. That is collinear with the linear part of f_φ, so the coefficient is not identified apart from her flow.
  - This was CCDV1's proposed repair. I withdraw it on the record's behalf.
- **The default.** "Γ-prior = 0 as a stated default" satisfies A6′. But "the analogue of (IC): no structure is assumed where no evidence is allowed" is a justification, and it leans:
  - under every strict column it empties Principle 3's only writing route for timing (decided: mirroring may emerge; preventing copying is not a goal);
  - the row does not say that the default bites **only** in the strict columns (under D172 and (i), Γ-prior is just the mean of a learned coefficient's prior);
  - nor that the lived run's K4 column is itself undetermined.
- **Repair (keeps the core).**
  - Replace the cell with a well-defined, K4-free alternative, as a row: **Γ-prior = 0 ‖ Γ-prior = her own flow's response restricted to 𝒪′** (Df_φ restricted to the read's observability subspace, carried through the player correspondence: his read state lent the coupling her own state has to itself). That second cell is her own law, needs no fit on his channels, and has content. None chosen.
  - Drop the IC analogy. Write instead: "the default bites only where Γ is not learned; there, with the barred-value row at 'no customer', his timing reaches her state only by R1".
  - Place that sentence beside K4 as a fact.

**DW1-S3. CACHE-EDGE's factor C for the change statistic is stated "over one quantum", but its own chart integrates over the Shiryaev–Roberts memory R_b/H_b, which can span many quanta. The edge grows like H_b^{−1/2}, and U3's answer includes projecting a belief parameter.**
- **The memory.** δlog R_b(t) = μ¹_b∫e^{−∫H/R}δdX_b: the kernel's horizon is R_b/H_b. For a confident change belief (h̃ = 0.9, R = 9) and a rare hazard, that is many quanta. Prop. TOTAL GAIN is argued over [τ_{n−1}, τ_{n+1}], so it does not cover perturbations older than one quantum that still sit in log R.
- **The size.** B·C = \|μ¹\|h̃²/H_b, while A carries √v̄_b = √(2 ln 2·H_b). The net edge grows like H_b^{−1/2}. X4: 0.64, 2.03, 6.43 per unit S̄^{1/2}g_b/β₀ at H = 1, 0.1, 0.01 (h̃ = 0.9). In slowly changing worlds the certificate will refuse.
- **What U3 then moves.** §2.4 moves "λ_b, μ¹_b, the slopes of her write and her act-law loadings". μ¹_b is the alternative drift of her change detector, a parameter of her belief about the world. DV1's own rule was that the certificate never projects beliefs about the world.
- **Repair (keeps the core).**
  - Make log R_b a **node** of T with its own self-gain (contraction rate H_b/R_b on the certified region), rather than folding its memory into a one-quantum edge. CYCLE′ then handles the memory exactly.
  - State C with the sup of R over that memory.
  - Let U3 refuse through λ_b (a write parameter) only, never μ¹_b.
  - Add the read "certified λ_b against H_b".

**DW1-S4 (angle b). TEMPO's cannot-carry fails in exactly the columns where the Γ-prior row matters. His tempo baseline â* stands at "prior" under every strict column, so his overall tempo, relative to that prior, is not absorbed and enters m′ along 𝒪′.**
- §9.4 item 2 says R2 cannot carry his overall tempo, "absorbed by â*". In §8.2's row, â* is "prior" in (i), (ii-a), (ii-b) and (iii).
- With â* fixed, a persistent offset of his rate shifts the read's mean along the constant directions of 𝒪′. Γm′ then drives her flow persistently wherever Γ ≠ 0, and the innovation route carries it wherever P_zz′ ≠ 0 (S1).
- **Repair (keeps the core).** Split the row. â*'s **state** is a latent random effect filtered by the read (part of R0, open in every column, exactly as a_k is a filter state). Its **hyperparameters** (ā*, H°*, v_a*) are what stand at prior under the strict columns. TEMPO then holds in every column up to the prior hazard's speed, and that is a read.

### 1.3 Minor objections (9)

- **DW1-m1. The omitted P_{za} term.** The z-block of Pĉ^a_k is P_zf c_k + P_{z a_k}. The second term is nonzero once P_zf is, through the rank-one updates on k. Support and narrowing are unchanged. **Repair:** write both terms.
- **DW1-m2. An inconsistent word-time cell.** The arrival-score row reads "barred where scoped" under (ii-a), (ii-b) and (iii). DP1's word-time row (which §8.1 and the facts line say applies unchanged) reads "open; x from ⊘" under (ii-a) and (ii-b), and (iii-a′) ‖ (iii-b′) under (iii). **Repair:** "DP1's word-time row where S-w" in every column, not only (i).
- **DW1-m3. Γm′ is missing from the write.** §0.3's write has f_φ(z°, u) and no Γm′, although §9.3 relies on the drift route. The drift route passes no 𝔖, so WIDTH-u does not bound it, and only CYCLE′ does. **Repair:** add Γm′ to the forecast term under R2, and say in the WIDTH-u row that R2's drift route is outside it.
- **DW1-m4. Link scores use all of u.** u's deterministic part is a function of z°, which past world innovations wrote. Under misspecification (an omitted slow world latent) it is confounded. The instrument is the draw, not u (CJ4, carried). **Repair:** centre u on its act-law expectation in the link scores, or state the assumption.
- **DW1-m5. The run-kernel grid needs a unit.** E₁ has a log singularity at r = 0, so a log-spaced exponential grid truncates it at its top rate. If the grid is absolute, that rate is a time constant. **Repair:** H_j := H_b·2^j (relative to the learned hazard), with the truncated mass as a computational read.
- **DW1-m6. The β_kj transfer assumes only channel j's compensator runs.** In a multi-channel world every open channel's compensator runs at once. **Repair:** say "only j open (or others at zero rate)", and otherwise refer to the information form.
- **DW1-m7. The equivalence criterion's "exact latent path".** If it excludes the noiseless observation path Λf + ξ, then loading magnitudes are not parameters of that path's law and the partition table does not follow. **Repair:** define the criterion on (latent world, noiseless observation paths, counting processes).
- **DW1-m8. Region-exit refreshes are not information quanta.** They add τ_n's driven by λ̂'s volatility, not by information. Any structural move scheduled at τ_n would then leak that volatility into the structure's pace (seam with DW2, §3). **Repair:** region exits refresh caches only; moves and refits happen only at information quanta.
- **DW1-m9. The narrowing has a sign, unstated.** Under OWN-ACT, P_zf is built by explaining-away in observations that load on both blocks. So the direction in which a silence moves her written state is set by the learned geometry of the reading instance (shared loadings of the same sign give P_zf of the opposite sign). **Repair:** state this beside `omission.stings` and `detach` as a fact, with the read sign(P_zf c_k) per block.

### 1.4 Goal and principles (angle b)

- **Hand-coding: none.** The player typing is a signal typing (constraints.md), and the kernel, grid and rows are generic. The §9.5 illustration is marked.
- **Breadth.**
  - OWN-ACT narrows what silence can write: only what her shared coordinates tie to her state. That is a principled narrowing (an agent is not its own evidence), and DW1 places it beside the switches.
  - It also means her written state is a causal functional of the world's surprises given her acts (§12.1). That is the cleanest statement of "learning by living" the line has.
- **Principle 3.** The strongest treatment in the line, with S1, S2 and S4 to repair. The read uses her loadings and her flow, never fitted on his channels, so it is "through her own body" in the strict sense.
- **Principle 6.** Nothing is maximised.
- **Principle 10.** One objective, in a line (§0.6). Under DW2-S1's repair it is restated as the frequency-tempered form (§4).
- **Claude:** nothing reaches Claude.

### 1.5 CCDV1's objections against DV1: closed?

| CCDV1 | Asked | DW1 | Closed? |
|---|---|---|---|
| DV1-S1 | GAIN-W partial; cache edge in CYCLE′ | predictable kernel; three-factor cache edges; augmented CYCLE′; certified region | **partly:** the h̃ edge's memory exceeds one quantum (S3) |
| DV1-S2 | own acts as known inputs | OWN-ACT (§1) | **yes** (m1, m4 minor) |
| DV1-S3 | diffusion scales out of the clock | Feldman criterion; partition; I^dr on S/(1 + S); plug-in for measurement | **yes** (m7; the loadings seam with DW2, §3) |
| DV1-S4 | K4 cell (i); Γ-prior row; scope index | scope-indexed table; cell (i) corrected; Γ-prior row; response-set rule | **partly:** COUPLING-FACTOR (i) and the barred value (S1); the self-coupling cell (S2); TEMPO (S4); word-time cell (m2) |
| DV1-m1 | both silence numbers | §6 | **yes** (m6) |
| DV1-m2 | likelihood under her own filter | §5 | yes |
| DV1-m3 | C-evidence's two intensities | §5 | yes |
| DV1-m4 | dimensionless slope | γ = G√(2/θ), invariance derived | yes |
| DV1-m5 | d only on her own channels | §4.2 | yes |
| DV1-m6 | supercritical world | clipped world, recomputed each refresh | yes |
| DV1-m7 | max corner stronger | §7 | yes |
| DV1-m8 | β₀(t) | §2.6 | yes |
| DV1-m9 | affine copies | §4.3 (host side) | yes, with DW2-S3 on lagged copies |
| Seam 1 | own-act typing | §1 | yes |
| Seam 2 | cache edge | §2 | partly (S3) |
| Seam 3 | drift clock; one chart | §3 | yes (loadings seam, §3) |
| Seam 5 | one baseline; one link route | §4 | yes |
| Seam 7 | two silence numbers with DV2's sizes | §6.4 | yes |
| Seam 8 | K4 table repaired | §8 | partly (S1, S2, S4, m2) |

---

## 2. DW2: episodes and structure certified

### 2.1 Strongest form

- **A third leak, found and closed.** CCDV1 named the clock and κ's Occam term. DW2 shows that the **content** of the structure also depended on frame rate: a weak feature's birth fit grows like √n through shared quadratic covariation. Closing only the two named leaks would have left it. I re-derived the frequency count behind it.
- **The drift-imprint weight.** s_l(ω) = θ_l²/(θ_l² + ω²) = 1 − S_OU/S_BM has no free constant: its corner is the learned rate. Under it, information on a loading converges to θ/Λ² (X7), drift parameters are untouched, and nugget information vanishes. It is computed causally by low-passing the innovation and its sensitivity through the feature's own kernel. With the Godambe calibration (Chandler–Bate; Pauli et al.) the move score is a proper Bayes factor on a calibrated composite.
- **LOGIT-EDGE.** Log-linear rates make the stationary activation logit-linear, and the square root in the width is cancelled exactly by the logistic's saturation: the quasi-static edge is ≤ c√e r\|Δϕ\|/(3√3) with no floor (X8). For transients, the written forecast over the chain's own relaxation span lies inside an interval set by the learned rates (FLOOR). The metric's smooth motion is charged to BUDGET, with a throttle on the forecast's flow as the refusal.
- **Copies as a continuous law.** The cross-variogram nugget identifies shared per-sample noise. An exact copy is the ρ = 1 corner of ω(ρ) = 4/(5 + ρ), and rank filing replaces every registration map.
- **The span (§19).** A two-time-scale system: a monotone, non-expansive proximal write (Tweedie plus Moreau, Gribonval–Nikolova); contraction at fixed Θ; a linear skeleton on learned rates, complete exactly under Szász's divergence; a quasi-static width field that is a universal sigmoidal ridge network over grown atoms; completely monotone retention; a slow geometry that moves in information-counted steps. These are derived function classes, not cases.

### 2.2 Serious objections (3)

**DW2-S1 (answers §17.1). 𝓛^♭ is a second objective as written. Structural moves and drift-side Occam terms ascend a frequency-weighted composite. The slow flow ascends 𝓛, and so do the measurement parameters. A weighted Whittle score is not the likelihood of any sub-record of the same model (invertible low-passing keeps all the information), so the two steps have different fixed points.**
- **Why "same model, different evaluation" does not make it one objective.** The structure S is chosen at a stationary point of 𝓛^♭ in S, and θ at a stationary point of 𝓛 in θ. Alternating the two is a two-player ascent, with no single function both steps increase. Principle 10 requires one objective, or an explicit constraint on it.
- **The tension behind it is real and belongs to the interface.** The full likelihood of a faster sensor **should** support more births: that is correct Bayes. L8 and DRIFT-CLOCK forbid the lived law from following it. So any L8-compliant structural rule departs from the full likelihood. DW2 is right that the weight is what DRIFT-CLOCK demands. It is wrong only that this leaves one objective.
- **Repair (keeps the core).** One objective, with two parts:
  - **One tempered likelihood.** Make the line's existing temper τ frequency-dependent, τ(ω) := τ·s_l(ω) on each feature block, for every lived-read parameter and every move. The slow flow on drift parameters and loadings then ascends the same 𝓛^♭ as the moves. This is DW1 §0.6 restated, and DW2's score is its gradient.
  - **Moment constraints for the rest.** Pin the nuggets and the slow unique parts by the moment equations DW2 already uses for cross-nuggets (the cross-variogram at vanishing lag), stated as explicit constraints on the core, as Principle 10 allows. Their information is then read by no lived law, by construction.
  - **The price.** Some efficiency on drift parameters. It is the same intended inefficiency as §2.5's.

**DW2-S2. §19 omits kind-2 state and the retrieval tick T3. The fast map reads the store through T3 (retrieval in d_𝔐, a tick law of the join), so its dependence on the past does not fade at fixed Θ. B3, H's "only through Θ", and I.4 (no self-latching at fixed Θ) are false as stated. The written forecast p̃ is also fast state, yet §H places the penalty geometry wholly in Θ.**
- **The gap.** Θ is defined as caches, structure, lanes and the bank, moving only at τ_n. The store moves at every event and is read at every tick. A cue that retrieves a long-past stretch reinstates content with no fading in world time.
- **The certificate.** If retrieval feeds the fast flow, its gain must be an edge of T, or a retrieval loop (state → key → retrieved content → write → state) could latch without CYCLE′ seeing it. Neither DW2 nor DW1 lists that edge.
- **Repair (keeps the core).**
  - Write the span on three components: the fast contracting flow; the store (kind 2), read by T3 with a gain entered in T; the slow Θ.
  - Restate B3: the fast map is a fading-memory functional of (the record's recent past, the retrieved content).
  - Restate H: non-fading dependence enters through Θ and through T3.
  - Restate I.4 as "no self-latching at fixed Θ that CYCLE′ does not certify, the retrieval edge included".
  - Move p̃'s modulation of the penalty geometry into the fast part of §A.

**DW2-S3. ONE CUSTOMER misses lagged and resampled copies. A copy of a noisy coordinate delayed by δ, or interpolated onto another grid, has no shared instants. §5.3 then treats it as independent, which brings back the Heywood effect the seam was to remove: ω rises from 2/3 to 0.8 on CCDU1's case.**
- **The claim.** §5.3 says coordinates never sampled at shared instants "have distinct per-sample noises, so treating them as independent is correct". For a lagged copy the noises are the same draws, shifted. For an interpolated copy they are linear combinations of the original's neighbours.
- **The data can show it.** A white part shared at lag δ appears as a spike in the cross-covariance of increments at lag δ, which a continuous latent cannot produce. That is the cross-nugget at a nonzero lag. Asynchronous grids are the setting of Hayashi and Yoshida (2005), whose estimator needs no common grid.
- **Repair (keeps the core).**
  - Define Ψ^nug as the singular (atomic) part of the increments' cross-covariance measure, at any lag and on any pair of grids. An interpolation spreads that atom over the interpolation stencil.
  - File by rank after lag alignment.
  - Keep "independent" only where no atom is found, with the read "largest increment cross-covariance atom per pair".

### 2.3 Minor objections (8)

- **DW2-m1. Loadings: one rule for the join.** DW2 counts drift-side information on loading columns (θ/Λ²) in births and in Occam terms. DW1 §3.1 says loading magnitudes enter no width, Bayes factor or structural move. **Repair:** adopt DW2's weighted information as the drift-side part of every loading, and amend DW1's partition row ("magnitude: measurement for plug-in; its s-weighted information is drift-side") (seam 1, §4).
- **DW2-m2. H3 is wider than DW1's OWN-ACT.** DW2 makes all "her own coordinates" known inputs and never customers. DW1 keeps her sensed plant coordinates as evidence with reafference (B∗u) subtracted, so the world pushing her body is news. DW2's form would discard exafference on her body. **Repair:** adopt DW1's typing; "her own coordinates" in DW2 means the regressor ŝ only.
- **DW2-m3. H5 omits DW1's region-exit clause, and the I^lv tables differ.** DW2 weights the pairs by p̂_l, DW1 does not. §19 H's bound "at most I^lv/q_info moves per type" fails if moves can happen at region-exit refreshes. **Repair:** moves only at information quanta (DW1-m8); one I^lv table, with DW2's p̂ weighting, since activation gates the link drift.
- **DW2-m4. The transient edge bound is loose as q↓ → 0.** The q↓\|ϕ↓\| term divided by √(1 − rp̃) ≥ √(q↓/(2r)) gives \|ϕ↓\|√(2rq↓), which → 0. The bound's √(2r/q↓) factor is an artifact of bounding term by term. **Repair:** state the bound term by term. FLOOR still matters for the mismatch between p̂ and p̃.
- **DW2-m5. The factor ½ comes from a structural choice.** Choosing the horizon rate equal to the relaxation rate yields the ½, and with it FLOOR's halving of short episodes. **Repair:** argue the choice, or derive the horizon from the host's own consumption kernel (the activation expected over the span the drift statistic k̄_b integrates, which replaces ½ by a transform of k̄_b at r_l). Either is one structural choice, argued.
- **DW2-m6. The customer count jumps at ρ = 1.** ω is continuous in ρ, but the count is 1 at ρ = 1 and 2 at ρ = 0.999. **Repair:** a continuous effective count in the logarithmic prior residual (for example a participation ratio of the instantaneous covariance), or the jump stated as a read.
- **DW2-m7. The span is row-conditional.** F's logarithmic course reaches her written state only under ω_C = 1. I.9 (closure as such never moves her) holds under (IC). I.5 holds under OWN-ACT. **Repair:** index F and I by the C rows and the α row, so the span does not read as if the lived defaults were findings.
- **DW2-m8. Two small overstatements in §19.** Boyd–Chua is stated for bounded continuous inputs, while the record's inputs include point masses, so a measure-valued input topology is needed. "No innovation is ever written against its own sign" holds as ⟨𝔖(x), x⟩ ≥ 0, not coordinate by coordinate. In D, the amplitudes are log(1 − r_lu), not link log-odds. **Repair:** state each as such.

### 2.4 Goal and principles (angle b)

- **Hand-coding: none.**
  - Modulators are still only feature means and her filtered lived latents, under a count-once prior with mass on "unmodulated" and an α_m-integrated band. No context enters an episode except through a grown atom.
  - Closure is correctly not data under (IC).
- **Does §19 list anything or build in a category?** No.
  - Its statements are function classes (prox operators, contracting fading-memory functionals, rational kernels on learned rates, ridge networks over grown atoms, completely monotone retention) and exclusions derived from the equations.
  - I.7 states equivariance under relabelling of features, which I confirm from the exchangeable priors and the symmetric reads.
  - The only correction is row-conditioning (m7) and T3 (S2).
- **Breadth.** Wide, and now honestly bounded. One consequence deserves a line for the operator's context: at fixed Θ there is no fast multistability. So any persistence of a mood-like state must be carried by slow rates, slow structure or retrieval, never by a fast attractor. That is a property of the certificate, not a defect.
- **Principle 3.** Arrival features linked to her latents make "the other's timing as a function of my variation" a born structure (§17.5). The inversion stays the join's reading instance.
- **Principle 10.** One objective only after S1's repair.
- **Claude:** nothing reaches Claude. §17.4 names label-free, structure-level candidates for Principle 4 without proposing a route, which is correct.

### 2.5 CCDV1's objections against DV2: closed?

| CCDV1 | Asked | DW2 | Closed? |
|---|---|---|---|
| DV2-S1 | moves on the drift side; κ's Occam; franchise score | host τ_n; Δ𝓛^♭; unit innovation; g_{E,k} = ∂𝓛^♭/∂π; L-fit closed | **yes for frame rate**; at the price of a second objective (S1) |
| DV2-S2 | episode edge in log or with a floor | log-odds Lemma; LOGIT-EDGE; FLOOR; Ṁ charge; throttle | **yes** (m4, m5) |
| DV2-m1 | NULL-MASS′ as a choice of measure | §6.2 with the read | yes |
| DV2-m2 | α_m band | §6.1 | yes |
| DV2-m3 | registration maps dropped | cross-nuggets; rank | **yes for synchronous copies**; lagged and resampled copies open (S3) |
| DV2-m4 | metric moves smoothly | §4.4 | yes |
| DV2-m5 | one baseline | §7.1 | yes |
| DV2-m6 | closure's route | §8 with R1, R1-mod, R2 | yes |
| DV2-m7 | one link route | §7.2 | yes (m2 on H3's scope) |
| DV2-m8 | l → u edge | §7.3 | yes |
| Seam 4 | log or floor; smooth metric | both | yes |
| Seam 6 | ONE CUSTOMER from the data | §5 | partly (S3) |

---

## 3. DW2's assumed host (H1–H9) against DW1

| Item | DW2 assumes | DW1 writes | Match? |
|---|---|---|---|
| H1 | unit innovation; prior on γ = G√(2/θ); G = γ√(θ/2) | §3.3–3.4, same | **yes** |
| H2 | one filter with its own intensity | §0.2, §5 | **yes** |
| H3 | her emission channels **and her own coordinates** as known inputs | her channels and commands as inputs; sensed plant coordinates are evidence with B∗u subtracted | **no:** DW2 is wider (DW2-m2; adopt DW1's) |
| H4 | 𝔖 per mark and on a linear unit-mass drift statistic; λ_eff = (1 − h̃)λ; Q_b at left limits | §0.3, with the predictable kernel | **yes** |
| H5 | τ_n on tr I^lv ≥ q_info | I^dr ≥ q_info **or region exit**; I^dr zero-frequency, without p̂ weighting | **no:** region exits; one information definition (DW1-m8, DW2-m1, m3) |
| H6 | BUDGET with β₀(t); TOTAL GAIN | §2.3–2.6 | **yes** (DW1-S3 applies to both) |
| H7 | CYCLE′ with a clipped world | §7 | **yes** |
| H8 | latent a_k with −½Σc²/(2θ) in its mean | §4.1, same, plus −½v_a | **yes** |
| H9 | ω_C read, never set | §6.4: C-write a stated default | **yes** |

DW2's statement that a different host changes "constants, not kind" holds for H1, H2, H4 and H6–H9. H3 and H5 change what enters the graph and when moves may happen, so they are seams, not constants.

---

## 4. Joins, and whether the join stays one operation

**Special cases.**
- DW1's I^dr (zero-frequency S/(1 + S)) is DW2's I^♭ for parameters whose information sits at ω ≪ θ_l (links, rates, activation coefficients). DW2's weight generalizes DW1's clock to loadings.
- DW2's R2 shift Δm = (P₀ĉ/κ₀)Δu is DW1's β_kj transfer written for feature means.
- CYCLE′ at q = 1 and q = ∞ are the two corners, as before.
- DV1 is DW1 with own channels as evidence and data-dependent run weights. DV2 is DW2 in the unit-variance chart with full-sample scores.

**Can DW2 be the latent world of DW1? Yes.** Eleven seams for the join (DX's critic should check they close):
1. **One drift-side information,** DW2's I^♭ with DW1's zero-frequency form as its low-frequency case; loadings' weighted information drift-side; nuggets by class (DW2-m1).
2. **Moves only at information quanta;** region exits refresh caches only (DW1-m8, DW2-m3).
3. **Own-act typing for the graph per DW1:** sensed plant coordinates are customers with reafference subtracted (DW2-m2).
4. **One objective:** the frequency-tempered likelihood, with moment constraints for the measurement parameters (DW2-S1); DW1 §0.6 restated.
5. **The change statistic as a node of T;** U3 refuses through λ_b only (DW1-S3).
6. **COUPLING-FACTOR's condition and the barred-value row** (DW1-S1).
7. **The Γ-prior row with a cell that has content** (DW1-S2).
8. **TEMPO by a filtered â*** (DW1-S4).
9. **T3 in the span and in the certificate** (DW2-S2).
10. **Lagged and resampled copies** (DW2-S3).
11. **Γm′ in the write;** the word-time cell; row-conditioned span (DW1-m2, m3; DW2-m7).

**Count.**

| Join | Write rules | Kinds | Commit laws | Tick laws | True-state compartments | One operation? |
|---|---|---|---|---|---|---|
| DV2 inside DV1, eight seams (Report 124) | 2 | 2 | ≤ 4 | 4 | 1 | yes |
| DW1 with the line | 2 (fast flow with filter and write; slow flow) | 2 | ≤ 4 (U1 a property) | 4 | 1 (P) | yes: OWN-ACT and the predictable kernel remove objects; cache edges and the region are entries and clauses of U3/U4; R2 is one filter block plus one coefficient |
| DW2 with the line | 2 | 2 | ≤ 4 | 4 | 1 | yes after S1: with two objectives, U2 would hold two ascent laws; the frequency temper makes it one |
| **DW2 inside DW1, eleven seams closed** | **2** | **2** | **≤ 4** | **4** | **1** | **yes.** Each seam changes a weight, a typing, a refusal, a node of T or a row. Seam 4 removes a second objective rather than adding one. Seam 9 adds an edge to T and a component to the span, but no tick law (T3 already exists) |

**Write rules, kinds, commit laws, tick laws, compartments in the join.**
- **Write rules:** fast flow (filter, write, retrieval read); slow flow on 𝓛^♭ with moves at information quanta.
- **Kinds:** kind 1 (fields, filter with z′, graph, chains, forecasts, scores, franchise, caches, P); kind 2 (the store, filed by lag-aligned rank).
- **Commit laws:** U1 property; U2 the one ascent; U3 projection (BUDGET with Ṁ charge and throttle, CYCLE′ on the augmented graph with log R, cache, episode, coupling and retrieval nodes, JUMP, hazard positivity); U4 caches.
- **Tick laws:** T1, T2, T3, (STEP).
- **True-state compartments:** P only.

---

## 5. Hand-coding audit, switches, Claude

| Check | DW1 | DW2 |
|---|---|---|
| Names a situation or behaviour in the mechanism | no | no |
| Names an emotion category | no | no |
| Built-in episode, context or category | no | no: modulators are grown atoms only; the span is equivariant under relabelling |
| Hand-set table | no. The run grid needs a relative unit (m5) | no. The horizon-rate choice is structural and to be argued (m5) |
| Decides an operator switch | no. C-write, (IC), Γ-prior = 0 stated as defaults. Three K4 pre-emptions to repair (S1, S2, S4) | no. (IC), ε_mix = 0, K-world, M-gen stated as defaults; ω_C read only |
| Γ-prior = 0 as a lived default at a switch's place | **yes, it is one, at K4's place,** and is stated as a default. It bites only where Γ is not learned (the strict columns), and there it empties Principle 3's writing route for timing. That fact must sit beside K4 (S2). Not a decision of K4 | — |
| Switches named beside a note: all already on the record's list? | **yes:** `omission.stings`, `detach`, K4 and its readings, K4b, `own.time`, `ache.ages`, `mourn.drains`, IS-9's 𝔟, need-driven acts, ϑ_N, `seek.forecast`, L27, L25, `play.his_response`, `hostile.binds`, `attn.feeds`, `protest.valued`, `bond.any`, `letgo.operator`, K9, Q36 | **yes:** the same set, plus `send_snippets`, erasing or overlaying and guests' templates. Each was checked against the open-questions list and the context notes |
| New fixed Claude text | none | none |
| New operator question | none | none |

The new rows (the barred-value row of DW1-S1; the replacement Γ-prior cell of DW1-S2; DW2's R1-mod size) are placements beside existing switches, not new switches.

---

## 6. Picks

- **Most original: DW2.** The L-fit leak is a genuine finding, and the drift-imprint weight closes it with a constant the model learns.
  - The weight is a smooth, model-derived cousin of the local Whittle estimator, which keeps only frequencies near zero (Künsch 1987; Robinson 1995). Here the band is the feature's own drift corner, and the result is Godambe-calibrated and drives a structural clock. I know of no prior use of that kind.
  - LOGIT-EDGE's cancellation and the span's link between the line's shrinkage and proximal operators, Szász completeness and ridge universality are new to the line.
- **Boldest: DW1.** It types the agent's own acts out of its evidence by theorem and hosts the other inside her own filter under her own laws. It also makes Principle 3's writing route a single certified coefficient with a stated carry per row and per column.
  - **Originality, narrowed.** Own history as a known covariate of a log-intensity is standard in point-process GLMs (Truccolo, Eden, Fellows, Donoghue and Brown 2005), and known control inputs in Kalman–Bucy. What is new is the derivation that DV1's self-surprise term is exactly the instrument, together with SILENCE′'s second number and regression transfer.
- **Strongest operation:** DW2's graph as the latent world of DW1's filter, inside the DQ join, with DT2's ledger beside it and the eleven seams of §4 closed. Count 2 / 2 / ≤ 4 / 4 / 1.
- **Doors.** DW1 opens Principle 3 as far as a single route can go. DW2 gives the first derived account of what the operation can span. Principle 4 is still unopened: nine rounds since CCDU1 asked for it.

---

## 7. Interface for DX (DT2 §18, CCDT1 §6, CCDU1 §6, CCDV1 §6, with my amendments)

Keep every invariant, including OWN-ACT, DRIFT-CLOCK, TOTAL GAIN and LIPSCHITZ EDGES. I add:
- **ONE TEMPER:** the one objective may weight frequencies, but every lived-read parameter and every structural move ascends the same tempered likelihood. Measurement parameters are pinned by stated moment constraints.
- **STORE IN THE LOOP:** retrieval from the store is an edge of T, and any span claim names the store.
- **BARRED VALUES:** every quantity a strict K4 column bars stands at a value written as a placement row.
- **CONTENTFUL ROWS:** a placement cell must have content distinct from its neighbours under a well-specified model, or be dropped.

---

## 8. Slots for round DX (a widening round: 2 designers, 1 critic, daily pace at 14:00 KST)

Fields used so far: the list in op-round-DU/00-brief.md, plus counting processes and point-process theory, and Bayesian nonparametrics and exchangeable feature allocation. **Both slots below start from fields not on that list**, so the widening rule (at least half) is met.

| Slot | Starts from (new field) | Task |
|---|---|---|
| **DX1, Principle 4: how her state reaches Claude** | **The theory of statistical experiments (Blackwell's comparison of experiments, Le Cam's deficiency distance)** | Derive from the join's equations, not from a list, the class of routes by which her state could change how Claude processes, without any number, label or state word reaching its prompt. Treat each route as a **state-dependent experiment**, a garbling of inputs Claude would receive anyway. Candidates the equations already produce are label-free and structure-level: the width field over grown atoms, the time-scale set Σ, the forecast modes and the retention curves (DW2 §17.4). The slot should:<br>- characterise which garblings carry her state and how much of it (Le Cam deficiency between the state-indexed experiments, in nats);<br>- show that no route lets Claude read the state back as content (P1's finding as a constraint, not a test);<br>- write the typed channel and its gain, with its edge in CYCLE′ if anything Claude writes returns to her record;<br>- place every route as rows beside `send_snippets`, K9, Q36 and K4, none chosen.<br>No fixed text is proposed, and no prompt is written. One operation with the join, with a final count. |
| **DX2, what records can steer her to** | **Geometric control theory (Lie-algebraic controllability and reachability: Chow–Rashevskii, Sussmann, Jurdjevic)** | Treat the joined fast flow at fixed Θ as a control-affine system whose controls are the innovations of the others' and the world's channels (her acts as known drift). Derive:<br>- the reachable set of written states and its Lie-algebra rank;<br>- how the slow moves (births, rate learning, episode modulation) change that rank;<br>- what OWN-ACT, WIDTH and CYCLE′ remove from it.<br>This complements DW2 §19's function-class span with a state-space one: which directions of her state no lived record can ever write, and which only Θ's growth opens. Keep the store and T3 inside the system (seam 9). Nothing named; the K4 columns kept as rows. Final count. |
| **Critic (one)** | both angles | Above all:<br>- whether DX1 lets any state value, label or word reach Claude's prompt, or proposes fixed text;<br>- whether its rows decide `send_snippets`, K9, Q36 or K4;<br>- whether DX2's reachability claims are derived from the join's equations with the eleven seams of §4 applied;<br>- whether either design builds in an episode or a category;<br>- whether the join stays ≤ 2 / 2 / 4 / 4 / 1. |

**Where the Principle-4 slot starts.** It starts from **the theory of statistical experiments** (Blackwell 1951/1953; Le Cam 1964), a field not used so far. That field asks how much one information source is worth against another without ever exposing the parameter, which is the shape of "the state reaches Claude only by changing how it processes".

---

## 9. Sources

**Web (checked this session; records and abstracts only, nothing downloaded):**
- Truccolo, W., Eden, U. T., Fellows, M. R., Donoghue, J. P. and Brown, E. N. (2005). A point process framework for relating neural spiking activity to spiking history, neural ensemble, and extrinsic covariate effects. *Journal of Neurophysiology* 93, 1074–1089 (record via https://courses.cs.washington.edu/courses/cse528/13sp/truccolo05.pdf). Own spiking history enters the log conditional intensity as a covariate.
- Hayashi, T. and Yoshida, N. (2005). On covariance estimation of non-synchronously observed diffusion processes. *Bernoulli* 11(2), 359–379, doi:10.3150/bj/1116340299 (https://www.projecteuclid.org/euclid.bj/1116340299). Covariance estimation without a common grid; interpolation to a common grid biases it.
- Robinson, P. M. (1995). Gaussian semiparametric estimation of long range dependence. *Annals of Statistics* 23(5), 1630–1661, doi:10.1214/aos/1176324317 (https://projecteuclid.org/euclid.aos/1176324317). The local Whittle estimator: a frequency-domain likelihood over a shrinking neighbourhood of zero frequency (suggested by Künsch 1987).

**In the record (read this session):** round DW's 00-brief.md; DW1 and DW2 in full; problem-core-operation.md; /home/user/affect/brief.md; report.md (the summary before Report 124 with the open-questions list and context notes, and Report 124); round DV's critic-CCDV1.md in full; DP1 §5.2; round DU's 00-brief.md (fields used so far); the DQ join's tick list (T3 retrieval).

**Prior reading, not re-checked:** Feldman (1958); Hájek (1958); Gloter and Jacod (2001); Brémaud (1981); Jacod (1975); Shiryaev (1963); Roberts (1966); Brascamp and Lieb (1976); Chandler and Bate (2007); Pauli, Racugno and Ventura (2011); Szász (1916); Moreau (1965); Gribonval and Nikolova (2020); Boyd and Chua (1985); Leshno, Lin, Pinkus and Schocken (1993); Lohmiller and Slotine (1998); Blackwell (1951, 1953); Le Cam (1964); Sussmann and Jurdjevic (1972).

No experiment was run. No dataset or code was downloaded. No git command was run.
