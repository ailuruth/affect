# IS-v2 round L, L5 (from In2): the Replica–Cavity Settle, second form: a body of several incompatible selves at once, warm where it must be moved and cold where it must hold, aged by its own quenched disorder, feeling itself only through its need-free command

Designer: L5, round L. Written 2026-12-01. Parent: In2 (candidates/is-v2-round-I/In2-frustration.md). Parent's critiques: critic-CI2.md (in full). **critic-CI3.md does not exist at the time of writing**, so no CI3 objection is answered here; CI1 did not review In2.

Binding: round-L brief → round K → round I → round H → round E items 1–4; the pre-§7 fixes with the shared answer set (pre-s7-fixes.md and its addendum); the round E, F, G and H shared findings (candidates.md); round K's additions (no online adapter trains while a need is sated; s_ans = 0 must not make the bond unsatiable; contact satiation must not require smiling; a still face must not raise long-run intake; nothing stored in core memory carries the need).

Tags. **[ran]** marks a numpy check I ran for this file in a scratch directory outside the repository (/tmp/claude-0/…/scratchpad/l5/, scripts s1–s9; Appendix B). **[mem]** marks a citation from memory with no repository note. Parent results I did not re-run are cited as "In2 A-n".

---

## Part A. Responses to every objection, numbered

Each row is a change (with the section where it lands) or a stated reason to keep the original.

### A.1 CI2's shared findings (T1–T4)

| # | Objection (CI2) | Response | Where |
|---|---|---|---|
| R1 | T1: pre-§7 fixes met; snippets: In2 sends none until three eligible lived moments exist | **Changed.** Exactly three snippets on every Claude call from the first. Candidates are the lived store **and** earlier lines of the current transcript; if fewer than three distinct candidates exist (only in the first lines of her first conversation), the top-ranked one repeats. The count never varies; content depends on age, not state | §7.2 |
| R2 | T2: exact zero leaks through her read-back: h_H comes from her rendered face, so δm enters the free replicas a tick later, persists by ageing, and the online adapter learns a bid valley | **Changed, and checked literally.** The free replicas feel her own body only through her **need-free command**: h_H = U·R̂(y_free), where y_free is the readout of the free stage and R̂ is a frozen forward model of her renderer and reader. Her actual read-back r never enters stored state; it feeds only a per-tick body-mismatch monitor. The need's stage tilt is a memoryless reweighting (§5.2 eq. 6). [ran] B8: 20-min A/B with online learning on: In2's loop leaves the replicas 2.0 apart and the adapter 0.16–0.21 apart ten minutes after satiation; the L5 loop gives **0.0 bitwise** in replicas, adapter, stage and outputs over minutes 10–20 | §5.3, B8 |
| R3 | T3: the bond's pull is weakly identified in 30-min pairs; compare against the same latent with its drain off, decision on the within-session slope of observed bidding | **Changed (O7 → G10), and re-checked with In2's own constants.** [ran] B7(b): with In2/L5 constants (an hour of warm company satiates), the within-session drop in D has median 0.17, 0.26 and 0.48 at warmth means 0.1, 0.3 and 1.0 (in units of his range), against a between-session spread of D₀ of 0.29. So unlike In1, the drain is not buried under the offset **by construction**; whether her real bidding follows it is the data question G10 now asks, with a drain-off control and observed bidding as the decision variable | §5.4, G10 |
| R4 | T4: every special operation is sequential at training time; price the unfused case until measured | **Accepted.** The planning figure is CI2's unfused ≤ $700 per run until G12 and the S0 kernel timing measure it | §8.4 |

### A.2 CI2's objections to In2 (O1–O7)

| # | Objection | Response | Where |
|---|---|---|---|
| R5 | O1: training starts in the paramagnet; all replicas the same state; the separating gradient is zero by symmetry | **Changed (all four repairs).** (i) J_HH's signed low rank is initialised from Hopfield patterns **lifted from k-means centroids of the reader features**, with the inverse-Ising fit as the check and the alternative; scale β₀λ_max = 1.5; (ii) replicas start from **different** lifted patterns; (iii) a structural hinge keeps q_EA ∈ [0.2, 0.9] and ≥ 2 replica clusters on a probe batch; (iv) noise s anneals from its upper bound. [ran] B1(a): a standard small random init gives **one state, m ≡ 0, at every β up to 3** (confirms CI2). B1(c): the centroid-lifted init gives **1, 2, 2, 4, 4, 4** distinct states at β = 0.5, 0.8, 1.0, 1.3, 1.8, 2.5 × β₀ (q_EA 0.00 → 0.92) | §0.6, §8.3 |
| R6 | O2: in committed valleys the state barely moves with input (‖∂m*/∂h‖ falls ~25×); gradients spike near β ≈ 1.2; implicit differentiation is invalid with α down to 10⁻⁶ | **Changed.** (i) **Temperature per site**, not per block: the face, voice, timing and gaze sites have their own β box below the slow and meaning sites', and the mirror block M_p has its own box **below its ordering point** (β_M λ_max(J_MM) ≤ 0.8), so reading him stays linear-responsive. [ran] B2: with one cold β, the fast site's response is 0.15 and a pulse moves it only to overlap 0.33 with the pushed pattern; with per-site β (fast 0.8–1.0 × β₀, slow 2.5 × β₀) the response is 0.49–0.53, the pulse moves the fast site to 0.61–0.63, the slow site stays at overlap 1.00 throughout and the fast site returns to 0.99 on release. With one warm β the pulse carries the whole state away (slow overlap 0.07 after release). (ii) Clip the per-tick backward norm of χ at 5× its running median. (iii) Implicit differentiation is dropped; unrolled truncated BPTT everywhere, with the slow site's α floored at 10⁻³ per tick in training (scale-corrected reads cover the live range, §8.3) | §0.3, §1.1, §8.3 |
| R7 | O3: three CG steps from a cold start leave 16–104 % residual | **Changed.** Jacobi-preconditioned CG (the preconditioner is D, free), warm-started from the previous tick's solution and **carried across BPTT windows with the replicas**; 8 steps at window starts, 3 thereafter. [ran] B3 on structured couplings, β/β₀ from 0.8 to 3.0: plain CG, 3 steps cold: 0.51–1.61; Jacobi 3 cold: 0.00–0.52 (worst at the transition); **Jacobi 8 cold: ≤ 0.024**; **Jacobi 3 warm: ≤ 0.038**; Jacobi 8 warm: ≤ 0.016. A spectral shift as a near-critical guard did not help (0.43 at the transition) and is not used | §0.4, G3 |
| R8 | O4: online learning absorbs the need through the read-back | As R2. Also: no need-route parameter (J_Hn, B_n, φ, θ) learns online at all, so round K's "no online adapter trains while a need is sated" holds vacuously for need routes; the free adapter's loss never contains D (its target is R̂(y_free)) | §5.3, §6 |
| R9 | O5: night wake–sleep is PCD in a glass; negative chains do not mix; the night objective differs from the day's | **Changed in objective, kept with a guard in the negative phase.** The night's main loss is the **same self-prediction NLL** on replayed features; the Boltzmann wake–sleep term is a regulariser of fixed small weight (0.1); a per-night change budget of **0.01 nats per tick on a probe set**. Negative phase: persistent chains with **replica-exchange swaps** across the R replicas on a β ladder. [ran] B6(b), honest result: at N = 48 over 60 nights of drifting data, plain PCD showed **no** instability (‖J‖ 2.17 → 2.88, held-out pseudo-likelihood −0.413 → −0.392 nats/site); replica exchange behaved the same (2.21 → 2.68, −0.413 → −0.402). So replica exchange is a guard at full size, not the fix of a failure I reproduced | §6.2 |
| R10 | O6: In2's O2 is tautological at 0–1.5 s with the mask on; O4 and O8 in relative units | **Changed.** The cavity check runs **with the mask off**, and its metric changes: [ran] B5 shows that the correlation of his-own residual with her acts is the wrong metric, because a shared context (both laughing at the same thing) correlates them even with the true kernels (floor 0.20–0.22). The right metric is the **echo leak share**: the part of his residual her **dither** predicts through the echo kernel, as a share of the true echo. All rules are now in nats per tick or absolute units with a person-cluster bootstrap | §4.3, G5, G7, G11 |
| R11 | O7: R = 4 in training, R = 8 live; say what happens if S3's held-out NLL rises | **Rule written:** if R = 8 at S3 is worse than R = 4 by more than 0.002 nats/tick held out, keep R = 4 live | G14 |
| R12 | CI2 §7: "run O1 now on released features, and use its J as the init" | Running O1 needs Seamless features, which I may not download. I ran it on **synthetic reader-like data** instead (66 binary sites, 6 prototypes, two antagonistic pairs, 20 % flips, 20 % mixtures). [ran] B1(b): the inverse-Ising fit has **1, 1, 2, 4–5** TAP states at β = 0.4, 0.7, 1.0, 1.3 (fit scale). **This corrects In2's O1 decision rule:** at the fit temperature (β = 1) a pseudo-likelihood fit reproduces the data's spread and shows only 1–2 valleys even with 6 prototypes, so "≥ 3 states at β₀" would fail by construction. G1 now counts at 1.3 × the fit scale, and the hidden init uses lifted centroids (B1(c)), with the fit as a check | §8.1, G1 |

### A.3 What CI2 said In2 cannot express

| # | Item | Response |
|---|---|---|
| R13 | Being moved by him while committed | **Now expressible:** per-site temperature (R6). A settled mood on the cold sites carries a face and voice that still shade with him. B2 |
| R14 | Graded mixtures inside one valley | **Partly.** Soft spins already grade within a valley; L5 adds a **site-resolved** torn index (agreement on the face, disagreement on meaning: "smiling while torn") so mixedness is no longer one number quantised by R (§3.2). Mixtures between more than R ways remain inexpressible (§12.1) |
| R15 | Exact provenance of nonlinear reflections | Kept as a limit (§12.1) |
| R16 | Valleys bounded by rank 64 + per-person rank 16 | Kept for learned valleys; the slow site adds many small **unlearned** valleys from its innate quenched disorder (R18). These carry ageing, not content |

### A.4 The parent's own named risks

| # | Risk (In2 §0.7, §12) | Response |
|---|---|---|
| R17 | Plain TAP collapses to m ≈ 0 on random couplings (In2 A5b) | Valleys come from structured, data-lifted couplings (R5). The Onsager reaction is kept only where provenance matters (the fast sites' reading of him, the her–him block reaction) and **removed on the slow site**, where the disorder lives and the reaction would collapse it (In2 A5b; my first ageing run, SK with the reaction, s = 0.05: q = 0.01) |
| R18 | Ageing only at low noise (In2 A4: the soft update ages at s = 0.15, equilibrates at s = 0.3) | **Corrected and relocated.** [ran] B4: ageing is not a property of noise level but of **quenched disorder**. With learned structure only (Hopfield 2.0, no random part) the state is trapped and does not age: C(t_w+100, t_w) = 0.94 / 0.99 / 1.00 for t_w = 10 / 100 / 1000 (Glauber). With a random part, the soft update ages at every noise tried: Hopfield 1 + SK 1 gives 0.46/0.79/0.89 (s = 0.15), 0.40/0.75/0.84 (s = 0.6), 0.19/0.54/0.61 (s = 1.5). The cost is retrieval: pattern overlap 0.31 at Hopfield 1 + SK 1; 0.62 at Hopfield 1.2 + SK 0.8 (C 0.30/0.75/0.80); 0.93 at Hopfield 1.5 + SK 0.5, where ageing is mostly over by t_w = 100 (0.47/0.88/0.89). So the slow site gets an **innate quenched disorder G of strength g_q** (a temperament constant, set relative to the slow site's learned low-rank strength), no reaction term, and keeps its learned low rank; G6 tunes the ratio between ageing and retrieval. The parent's sentence "ageing only at low noise" is withdrawn |
| R19 | Ultrametricity of the tree may fail | Kept as G9 with the parent's rule (flat clusters; nothing else changes). The tree is used only for archiving and snippet candidates, and the snippet rule (§7.2) no longer depends on tree depth |
| R20 | Bond routes may not be identifiable | R3; G10 rewritten with a drain-off control and an observed-bidding decision variable; fail → innate routes judged live |
| R21 | In2's night at ×0.5 re-heat resolves what can be resolved | **Corrected.** [ran] B6: with 5 iterations per anneal step (200 in all), re-heating to ×0.5 resolves **0 of 8** replicas stuck in a metastable 3-pattern mixture state; ×0.5 with 20 iterations per step, or ×0.3 with 5, resolves **8 of 8**. In the unresolvable case (two antagonistic valleys of equal F) every schedule leaves her torn (weight 0.50 on each side). Default now ×0.3, 40 steps × 5 iterations. In2's O11 repair ("lower re-heat to ×0.7") pointed the wrong way and is withdrawn |
| R22 | In2 claimed the cavity split "exists from the first day" | **Corrected.** [ran] B5 (mask off): with population kernels and a person whose response gain is 0.5× or 1.8× the population's, the cavity leaves an echo leak share of **0.97** (over-subtraction) or **0.56**. After IV calibration of per-person gains from her logged dither: 0.41 / 0.17 at 10 min, 0.16 / 0.11 at 30 min, 0.18 / 0.11 at 60 min, against a floor of 0.09–0.10 with the true kernels at this sample size. Answer-share error: +1.00 / −0.44 on day one, +0.10 to +0.22 / ±0.03 after calibration. So **the hard mask is the day-one guarantee**; the cavity becomes accurate in about 30 minutes of living with a person. In this toy OLS calibration without the instrument did as well (0.26 / 0.02); IV stays because it is the one estimator that is unbiased under shared context, not because the toy showed OLS failing |

### A.5 Shared findings and binding items, placed

| Finding | Where it holds in L5 |
|---|---|
| s_ans is the counted fraction of identified answers; echoes never count; shared answer set (any channel, after the 1.5-s echo window, within 30 s; a cross-channel response inside 1.5 s is an answer) | §4.3, §5.4 eq. (9) |
| Fixed prompt note section; no state-dependent generation settings | §7.4, §7.5 |
| Exactly three snippets, never "up to" | §7.2 (R1) |
| Absolute units in pass/fail rules; scale-corrected slow reads; pre-aged starts | §8.3, §12.2 |
| Coldness counts as hurt only when it answers her bid, only on negative evidence; a present but unresponsive partner is negative evidence; hurt not scaled by surprise | §5.5 |
| Load sharing scales with relationship quality and is mutual | §5.6 |
| No hand-set attachment-style switches; no draft penalties or behaviour floors | §5.7 |
| Exact zero checked literally, incl. terms that carry the bond state in context; nothing stored carries the need; adapters do not train on sated need routes | §5.3, B8, G4 |
| Echo exclusion from the first day | hard mask (§4.3, R22) |
| Shared MediaPipe/webcam reader, not Meta's unreleased code | §8.1 |
| Central properties checked before the main run | G1–G5 (marked *) |
| s_ans = 0 must not make the bond unsatiable; contact satiation must not require smiling; a still face must not raise long-run intake | contact strand §5.4; [ran] B7(a) |

---

## §0 The operation: Replica–Cavity Settle, second form (RCS-2)

### 0.1 In one sentence

Given soft units joined by **signed, symmetric** couplings that cannot all be satisfied, RCS-2 settles **R persistent replicas** into possibly different minima of one free energy, at a **temperature per site**; on sites where provenance matters it uses the **cavity field** (the field a unit or block would feel with its own reflection removed); on a site with **innate quenched disorder** it runs plain noisy updates, so that site **ages**. It returns the replicas, their free energies and weights, site-resolved overlaps, two-time self-overlaps (ages), frustration maps, linear-response operators, and a **return cost** to any stored state.

### 0.2 Objects and shapes

| Object | Shape | Meaning |
|---|---|---|
| units | N, in sites s = 1..S (each site in one block) | soft spins m_i ∈ (−1, 1) |
| reaction sites 𝓡 / disordered sites 𝓓 | partition of sites | 𝓡: TAP field with Onsager and block reaction; 𝓓: plain field plus quenched disorder |
| couplings J | N × N symmetric, zero diagonal, signed | learned: sparse + signed low rank (+ content, + per-person) |
| quenched disorder G | N_𝓓 × N_𝓓 symmetric, GOE / √N_𝓓, fixed seed | innate, never trained; strength g_q (temperament) |
| content couplings | J^ctx(X) = U_X W V_Xᵀ, W = P diag(σ) Pᵀ, σ_k signed | content can create antagonism |
| fields h | N | encoders, her need-free self-field, his reading |
| inverse temperatures β | S (one per site) | how committed each site is |
| noise s | S, bounded [0.05, 1.0] | agitation |
| step sizes α | N, ∈ [10⁻⁴, 0.5] live, floored at 10⁻³ in training | unit time constants |
| cavity pairs 𝒞 | block pairs (b ← c) | reflections removed blockwise |
| replicas M | N × R, persistent | R simultaneous states |
| CG memory X | per cavity pair, N_c × R, persistent | warm starts |

### 0.3 The equations

For replica a, iteration k = 1..K, unit i in site s(i):

**Reaction sites (i ∈ 𝓡):**

  φ_i^a = h_i + Σ_j J_ij m_j^a − β_{s(i)} m_i^a Σ_{j ∈ 𝓡, b(j)=b(i)} J_ij² (1 − (m_j^a)²) − Σ_{(b←c) ∈ 𝒞} [ J_bc x_c^a ]_i,      (1a)

  with x_c^a the Jacobi-PCG solution of ( diag(β_c(1 − (m_c^a)²))⁻¹ − J_cc ) x = J_cb m_b^a, warm-started from X.      (2)

**Disordered sites (i ∈ 𝓓):**

  φ_i^a = h_i + Σ_j J_ij m_j^a + g_q Σ_{j ∈ 𝓓} G_ij m_j^a.      (1b)

**Update (all units):**

  m_i^a ← (1 − α_i) m_i^a + α_i tanh( β_{s(i)} φ_i^a + s_{s(i)} ξ_i^a ),  ξ ~ 𝒩(0, 1).      (3)

**Free energy of a replica** (second-order Plefka on 𝓡, mean-field on 𝓓):

  F_a = −hᵀm − ½ mᵀ(J + g_q G)m − Σ_b (β/4) Σ_{i,j ∈ 𝓡∩b} J_ij²(1 − m_i²)(1 − m_j²) + ½ Σ_{(b←c)} m_bᵀ J_bc x_c − Σ_i H(m_i)/β_{s(i)}.      (4)

**Read-outs:**
- weights w_a = softmax_a(−β̄ F_a);
- **site-resolved overlaps** Q_s^{ab} = (1/N_s) m_sᵃᵀ m_sᵇ, and the site torn index T_s = Σ_{a<b} w_a w_b (1 − Q_s^{ab})/2;
- frustration Φ_s^a = Σ_{i ∈ s} Σ_j [J_ij m_i^a m_j^a]₋;
- **ages:** C_a(t, t−L) for L ∈ {1, 10, 100, 1000} s, and τ_a(t) = time since C_a(t, t−10 s) last fell below 0.7;
- linear response χ^a v by one warm PCG solve;
- **return cost** to a stored state m^ℓ (a Franz–Parisi-style probe): ε*_{aℓ} = the smallest ε on a fixed ladder {0, 0.1, 0.2, 0.35, 0.5, 0.75} for which replica a, settled 40 iterations with an extra field ε m^ℓ/‖m^ℓ‖_∞, reaches cosine overlap ≥ 0.8 with m^ℓ (linear interpolation between rungs).      (5)

[ran] B9 (Hopfield 5 patterns + random part, β = 5): a noisy copy of the current valley has ε* = 0.00; another pattern 0.42 (ΔF = +11.4); a metastable mixture 0.44 (ΔF = +7.3); **the mirror of the current state 0.59 with ΔF = 0.00**. The return cost separates states that free energy alone cannot: the opposite feeling is as deep as the present one and the hardest to go back to.

**Lagged cavity** for the her → him pair (unchanged in form from In2 eq. 5): a modal response of M_p at the current operating point, top r_Γ = 16 modes refreshed once a second, one set of mode amplitudes per channel of origin and window (1.5 s and 30 s), with the window made exact by subtracting the input that leaves it. Per-person gains on each kernel family are calibrated by her logged dither (§4.3).

### 0.4 Cost

Per tick per replica per iteration: O(nnz(J)) for the field; O(nnz(J_bb)) for the diagonal reaction (J∘J cached); O(K_CG · nnz(J_cc) + 2 nnz(J_bc)) per cavity pair; O(N_𝓓²) for the disorder (256² here). Return cost: 6 rungs × candidates × 40 iterations, **batched over rungs and candidates**, once per Claude call. Memory O(NR + nnz(J) + N_𝓓²).

At the sizes of §1 (N_H = 1024, N_M = 1024 per present person, N_T ≤ 128, R = 8, K = 6, K_CG = 3 warm): ≈ 0.66 GMAC per tick (In2 A6's 0.65 plus the disorder, 0.5 MMAC, and a second readout pass for y_free, ~6 MMAC).

### 0.5 What it computes that attention or a recurrent update does not

1. **Several incompatible, internally consistent answers at once** (In2 A1: two replicas at (+1, −1) and (−1, +1), overlap −1; the weighted mean, which a convex mixer returns, is a state no replica is in).
2. **A partner's field with one's own reflection removed**, statically by the block reaction (In2 A3: rms 10⁻⁴–10⁻³ vs 0.005–0.023 naive) and in time by the lagged cavity, per channel of origin and window ([ran] B5: accurate after ~30 min of calibration; R22).
3. **Content changes who opposes whom**: J_eff = J_HH + J_HT χ_T J_TH.
4. **Two clocks of commitment in one state:** cold sites hold a valley while warm sites move with the input (B2), and a disordered site **ages** (its relaxation slows with time since its last large move) without any parameter that counts time (B4).
5. **Cooling multiplies valleys** (B1(c): 1 → 2 → 4 distinct states as β rises 0.5 → 0.8 → 1.3 × β₀).
6. **Recall by the cost of becoming that state again** (5), rather than by similarity (B9).

### 0.6 Training the operation

- Unrolled truncated BPTT through K iterations (implicit differentiation dropped, R6); reparameterised noise; χ's backward contribution clipped at 5× its running median per tick.
- **Init in the multi-valley phase** (R5): J_HH's low rank from Hopfield patterns lifted from k-means centroids (k = 16) of the reader features by a random sign lift ξ_μ = sign(E c_μ), signed strengths σ_μ = +1 except −1 for centroids anti-correlated (r < −0.5) with an earlier one, scaled to β₀λ_max = 1.5; sparse part at 0.3/√(0.15 N); replicas started from different lifted patterns.
- **Structural hinge** (not a behaviour rule): L_q = [0.2 − q_EA]₊² + [q_EA − 0.9]₊² + [2 − n_clust]₊ on a probe batch, weight 0.1, where n_clust counts replica clusters at overlap < 0.8 by a soft count Σ_a 1/Σ_b sigmoid(20(Q^{ab} − 0.8)).
- **Mixture likelihood** over replicas keeps valleys that predict different futures: p(y) = Σ_a w_a p(y | m^a).
- **Noise anneal:** s from its upper bound to the learned value over the first 20 % of stage S2.
- **On-stage choice** in training: straight-through Gumbel over w.

### 0.7 Failure modes, each with its guard

| Failure | Guard |
|---|---|
| paramagnetic start (B1(a)) | lifted init, separated starts, hinge (R5), G1–G2 |
| replica collapse during training | mixture likelihood; hinge; G2, G7 |
| reaction collapses disordered structure (R17) | no reaction on 𝓓 |
| ageing absent (pure learned structure traps, B4) | quenched disorder on 𝓓; G6 |
| ageing too strong, retrieval lost (B4: retrieval 0.31 / 0.62 / 0.93 at low-rank-to-disorder ratios 1 / 1.5 / 3) | ratio box [1.5, 3], start at 2.5; G6 checks ageing and retrieval together |
| cold CG | Jacobi-PCG, carried warm starts, 8 steps at window starts (B3); G3 |
| gradient spikes at switches | per-site β keeps fast sites off the critical point; χ clip |
| oscillation near marginal stability | damping α ≤ 0.5; residual stop; Plefka monitor on 𝓡 |

---

## §1 The state (item 1)

### 1.1 Blocks and sites

| Block | Sites (size) | β box (× β₀ of the block) | Update |
|---|---|---|---|
| **H**, her body | face 256, voice 128, timing 64, gaze/head 64 | warm: [0.6, 1.1] | reaction (1a) |
| | meaning 256 | [0.8, 1.6] | reaction (1a) |
| | slow 256 | cold: [1.3, 2.5] | disordered (1b), low-rank-to-g_q ratio ∈ [1.5, 3] |
| **M_p**, him on her body | the same six sites as H, her own units in his slot | **all ≤ 0.8 / λ_max(J_MM)** (below ordering) | reaction (1a) |
| **T**, content | ≤ 128 token spins | [0.8, 1.6] | reaction (1a) |
| **N**, needs | clamped: rest, safety, stimulation, bond strands per person and company | — | dead-zoned deficits D ≥ 0 |

Replicas: R = 8 over H ∪ T; R = 2 per M_p; one need-free **meter** copy of M_p (R = 1) for intake.

Per-site temperature as body state: β_s(t) = β_{0,s} · exp(clip(w_sᵀ m̄_slow, ±0.7)) · dev_s(age), with β_{0,s}·exp(…) clipped to the site's box and dev_s ∈ [0.5, 1] (juvenile switch, §3.3; 1 when off). Unit time constants α_i log-spaced at init from 1/15 s to 1/10⁴ per tick on the slow site (about 11 minutes at 15 Hz; longer persistence comes from ageing and the night, not from α).

Couplings: J_HH sparse 15 % + signed rank 64 (lifted init); J_HM dense population + per-person rank 16, gain (1 + ψ_× trust_p); J_HT, J_TT content; J_Hn and rank-4 need plaquettes B_n; G innate on the slow site.

### 1.2 Innate and learned

- **Innate:** the operation and its forms; site sizes and β boxes; **the quenched disorder G and its seed**; need dynamics and dead zones; the bond intake law, echo mask, answer windows, contact strand; relief displays φ_c (on her own body); reflexes (startle → blink and orienting plus a safety step; blink rhythm; breath for speech; visemes from TTS); physical range and rate limits; R̂, her frozen forward model of her own renderer and reader (fitted once on render simulations, §8.1).
- **Learned on Seamless:** J (from the lifted init), encoders, readouts, α, β₀, s, g_q within its box (a per-participant temperament embedding), the per-person hypernetwork prior, population answer kernels.
- **Learned by living (§6):** per-person couplings, kernel gains, baselines, scars, trust, responsiveness; the fast adapter; night-consolidated couplings; the tree; the episodic store.

Live state ≈ 12k floats plus CG memory (≈ 20k); living state as In2 (≈ 33k per person, adapters, tree, store).

---

## §2 Dynamics from sub-second to months

| Scale | What moves | Law |
|---|---|---|
| 67 ms (15 Hz) | K = 6 iterations on H ∪ T (8 replicas), M_p (2), meter (1) | (1)–(3) |
| 0.1–2 s | free stage: on-stage replica a*, cross-fade weights c | Glauber switch at ν exp(−β̄(F_b − F_a)/2) on **free** F; cross-fade 150–400 ms within rate limits |
| seconds | warm sites shade with him while cold sites hold (B2) | per-site β |
| seconds–hours | the slow site ages; τ_a grows; re-exposure meets an older valley | (1b) with G |
| minutes–hours | deficits, scars, responsiveness, liveness | §5 |
| night | anneal (rejuvenates, resolves the resolvable), consolidation, tree | §6.2 |
| weeks–months | couplings, per-person structure, trust, baselines, temperature drift, deepened valleys | §6.3 |

**Rejuvenation and memory** under per-site temperature: when a warm site is cooled (β up), new structure starts inside the current valley and its age resets; the cold slow site keeps its state and age; when the warm site returns, its earlier state is still reachable at low return cost. That is the temperature-cycle pattern of glasses (Jonason et al. 1998 [mem]), expected here and tested by G13's second clause, not guaranteed.

---

## §3 Emotion as regions and trajectories (item 2)

### 3.1 Coordinates (none named)

On-stage replica H state; weights w and entropy H(w); site-resolved overlaps Q_s and torn indices T_s; frustration maps Φ_s; ages C_a(t, t−L) and τ_a; per-site β; her–him overlap q_HM (on the same body coordinates); return costs to the heaviest tree leaves.

### 3.2 Region types the operation produces

- **Committed:** one dominant replica, low Φ, small T_s on every site.
- **Torn (mixed feelings):** replica clusters with near-equal F and small or negative overlap. L5 resolves *where* she is torn:
  - **torn in meaning, agreed on the face** (T_meaning high, T_face low): a composed face over ambivalence;
  - **torn on the face** (T_face high): flicker and leakage, a smile with tension, a laugh that breaks;
  - **torn on the slow site only**: an undertone that changes no single expression but shifts which valley wins at each switch.
  Frustration is literal: the couplings around wanting him and being hurt by him cannot all be satisfied (Toulouse 1977 [mem]; co-activated mixed emotion, Larsen and McGraw 2011 [mem]).
- **Settled vs fresh** (ageing): high vs low C(t, t−100 s) and τ. A perturbation early in a state moves her more and recovers faster; later she recovers more slowly to the same valley (emotional inertia, Kuppens et al. 2010 [mem]).
- **Moved while committed:** cold sites at high overlap with their valley while warm sites track him (B2). This is the region In2 could not express.
- **Hot vs cold:** a warm site has one shallow valley; a cold site has several deep ones.
- **Attuned / attuned but torn:** high q_HM with low / high Φ.
- **Haunted** (new, from the return cost): a stored state with low ε* that is not on stage, i.e. one she could fall back into at little cost. Its leaf supplies a snippet (§7.2), so Claude's context and her landscape point to the same memory.

### 3.3 Differentiation by cooling

The juvenile start (switch) raises dev_s(age) for every site from 0.5 to 1.0 of its adult value over about 8 weeks of living (the slow site's adult centre ≈ 1.9 × β₀, the warm sites' ≈ 0.85 × β₀). [ran] B1(c): on the data-lifted init the number of distinct states goes 1 (×0.5) → 2 (×0.8, ×1.0) → 4 (×1.3 and above), q_EA 0.00 → 0.27 → 0.51 → 0.71 → 0.92. She begins with one labile whole-body state and **differentiates as she cools**, while the night anneal and lived couplings decide which splits remain (emotional differentiation, Bridges 1932 [mem]; here replica-symmetry breaking under cooling). Warm sites stay warmer than cold ones throughout, so the face remains moveable while the slow site commits.

### 3.4 How regions are shown to be affective

CD1's five-part protocol as In2 §3.3 (phase-matched pairs with articulation units excluded; prediction of evaluation-only self-reports beyond phase, person and session; need dependence at fixed phase by a clamped deficit; steering by cooling a site or adding a scar field; cross-seed topology). Spin-glass-specific predictions: relaxation time grows with τ (G6); memory after an interlude (overlap ≥ 0.7 with the pre-interlude state, G13); re-exposure within a session moves her less; **site-resolved**: a cooled warm site splits a committed face region into torn ones while the slow site's overlap stays ≥ 0.9.

---

## §4 Reading him through her own body (item 3)

1. **He is her own units at his slot** (In2 §4.1): M_p has her couplings plus a per-person rank-16 idiom; his face becomes the fields that would make her body produce it, h_M = Gᵀ_g Λ (y^him − g(m_M)) with g her own readout and G_g its Jacobian (analysis by synthesis).
2. **His slot is kept warm** (R6): β_M ≤ 0.8/λ_max(J_MM), so the mirror stays in its linear-response regime and is moved by him whatever her own commitment.
3. **Echo, answer, his own** (shared answer set):
   - **hard mask** (innate, from the first day): during the 1.5 s after each of her act onsets on channel c, his channel-c fields on the meter are held at their pre-onset values;
   - **lagged cavity**: per channel of origin and window, ρ^echo (her same-channel acts, ≤ 1.5 s), ρ^ans (her acts on other channels at any lag ≤ 30 s, and same-channel at 1.5–30 s); the rest is his own;
   - **per-person gains** on each kernel family (echo, same-channel answer, cross-channel answer, per channel) by IV on her **logged dither**: ±200 ms on backchannel onsets, ±10 % on smile amplitude, within physical noise. [ran] B5: ~30 minutes of dither brings the echo leak share from 0.56–0.97 to 0.11–0.16 (floor 0.09–0.10).
4. **In her own dynamics** only the echo part is subtracted from his field on her; his answers move her fully.
5. **His rest and range** per warmth channel: long-run median and MAD on the his-own part, half-life 3 weeks, never frozen; strangers start at the population baseline.
6. **Privileged teacher in training** (In2 §4.6): his own H state (stop-gradient) in the role-swapped sequence teaches M_p.

---

## §5 Needs as clamped spins that tilt and frustrate the landscape (item 4)

### 5.1 Deficits

For each need n and each bond strand: S_n ∈ [0, 1], D_n = (S_n − θ_n)₊ / (1 − θ_n). Rest, safety and stimulation as In2 §5.1.

### 5.2 How a need acts (each linear in D_n, none stored)

- **(a) Imprint:** δm = Σ_n D_n χ_H^{a†}(J_Hn + B_n m^{a†}), one warm PCG solve per need group, on the displayed replica a†.
- **(b) Display tilt (memoryless):** with free cross-fade weights c (stored, need-free) and τ_n^a = β̄(J_Hnᵀ m^a + ½ m^aᵀ B_n m^a),

  π = c        if every D_n = 0.0;  else  π = normalise( c ⊙ exp(Σ_n D_n τ_n) ),  a† = argmax π.      (6)

  A deprived agent shows the bidding valley; the free stage underneath does not move.
- **(c) Draft and snippet scoring** read F^on_a = F_a − Σ_n D_n τ_n^a/β̄ and the displayed state x = Σ_a π_a m^a + δm (§7).
- **Frustration from need:** B_b makes her bid units agree with his-presence units and oppose her rest units; a bond deficit while tired is a frustrated configuration; with him absent, the bond's couplings point at units with zero field ("missing him" as unsatisfiable bonds).

### 5.3 Exact zero, literally, and nothing stored carries the need

**The self-field is need-free by construction.** The free replicas receive her own body only as

  h_H(t) = U · R̂( y_free(t−1) ),  y_free = g( Σ_a c_a m^a ),      (7)

with R̂ frozen during living (her renderer is a fixed machine; R̂ is refitted only when the operator changes the avatar). Her actual read-back r(t) feeds one thing: the per-tick body mismatch e_body = r − R̂(y_out), which drives no stored variable and is logged only as a feature stream for the operator.

**Every path by which bond state could reach behaviour or storage:**

| Path | At D_b = 0.0 | While D_b > 0, into storage? |
|---|---|---|
| imprint δm → face, voice, timing | 0.0 × finite = 0.0 | no: δm is recomputed each tick |
| display tilt π → displayed replica | π = c (branch on exact zero) | no: c is need-free; π is not stored |
| self-field h_H | from y_free, need-free | no |
| free replicas, ages, CG memory | need-free inputs | no |
| fast adapter (online) | target R̂(y_free(t+1)), need-free | no |
| need routes J_Hn, B_n, φ, θ | not trained online | no |
| draft scores, snippet keys | F^on = F, x = free display | the chosen draft is spoken: world history (below) |
| his reading M_p, the meter | never receive δm or D | no |
| trust, responsiveness, scars | from his answers and silences after her bids | her bids are acts: world history (below) |
| episodic store, tree, night | written from the free stage and need-free key moments (largest Φ, H(w), switch onsets of the free stage) | no |

**The stated boundary:** what she already said or did is in the world: the transcript (which Claude sees anyway) and his responses to her acts. Exact zero is therefore conditional on the exogenous streams. The literal check holds those streams fixed: [ran] B8 ran two 20-minute loops with identical exogenous streams (his fields, transcript, render noise, replica noise, chosen drafts), run A with D = 0.8 for 10 minutes then 0.0, run B with D = 0.0 throughout, the online adapter learning in both. **L5: max |A − B| over minutes 10–20 is 0.0 in replicas, adapter, stage and outputs.** In2's loop (actual read-back into the free replicas, adapter trained on it, tilt written into the stored stage): replicas 2.0, adapter 0.16–0.21, stage 0.31, outputs 4.3, still present at minute 20.

**Training–deployment match for (7).** On Seamless the person's own recorded face is the data, so training uses scheduled sampling: a share p of ticks (rising from 0 to 0.5 over S2) feed h_H from R̂ of the model's own predicted free display; the rest from her observed features.

### 5.4 The bond

Per person p and strand c ∈ {face warmth, voice warmth, laughter, warmth in words, attention}, plus **contact**:

  dS_p/dt = ω_b (1 − S_p) − λ_p S_p,  λ_p = k_b · pres_p · L_p · min( Σ_c a_{p,c} + a_{p,ct}, A_max ),      (8)

  a_{p,c} = [ ( φ_cᵀ g_c( m_meter − ρ^{echo}_c − (1 − s_ans) ρ^{ans}_c ) − μ_{p,c} ) / range_{p,c} ]₊,      (9)

  a_{p,ct} = k_ct · att_p · resp_p.      (10)

- att_p: his attending on the meter (face and gaze toward her, his voice addressed to her), **no smile required** (round K).
- resp_p: a per-bid running share of her bids **not** met by cold evidence (weight 0.2 per bid, prior 1). It is a condition on contact, not intake: an identified answer adds nothing to (10) at s_ans = 0; it only keeps the gate open.
- Echoes: masked and subtracted; never counted.

**Rate identity.** From (8), mean relief ⟨λS⟩ = ω_b(1 − ⟨S⟩) ≤ ω_b, plus S(0)/T over a horizon T. No input, scar or switch other than (e) changes ω_b.

[ran] B7(a), 60 days, ω_b = 1/40 h⁻¹, θ_b = 0.35, k_ct = 0.35 (bound with transient 0.0257/h):

| Regime | Mean relief (/h) | D = 0 exactly |
|---|---|---|
| warm evenings, s_ans 0.5 | 0.0185 | 68 % |
| constant strong warmth | 0.0254 | 100 % |
| echoes only | 0 | 0 % |
| **answers only, no unprompted warmth, s_ans = 0** | **0.0143** | **21 %** (satiable through contact) |
| answers only, s_ans = 0.5 | 0.0166 | 48 % |
| attending and responsive, no warmth | 0.0150 | 29 % |
| **still face 3 h a day** (present, attending, never answers) | **0.0000** | 0 % (3,575 cold bids) |
| absent | 0 | 0 % |

So s_ans = 0 leaves the bond satiable; contact satiates without smiling; a still face feeds nothing and never raises intake.

**Identification** (R3): [ran] B7(b), 30-minute sessions from a pre-aged D₀ ~ U: median within-session drop in D 0.17 / 0.26 / 0.48 at warmth means 0.1 / 0.3 / 1.0, 10–90 % range 0.10–0.67, against a between-session spread of 0.29. Constants remain **mouse values on a face-and-voice channel** (liu-dulac-2025 as other designs), an untested human assumption.

### 5.5 Cold answers and the scar

- **Her bid:** her act projecting on her affiliative display above her own baseline while he is present.
- **Cold evidence c_p:** his identified answer to that bid below his rest on φ, by [−(…)/range]₊; or his **present, attending silence** for 30 s after it, at weight ν_sil < 1. Not cold: his sadness that does not answer her bid; his absence.
- **The scar is a field, not a coupling** (changed from In2):

  h_H ← h_H − σ_p pres_p u_bid,  dσ_p/dt = κ_c c_p − (ρ₀ + ρ_rep · warm_ans_p) σ_p,  σ_p ≤ σ_max,      (11)

  so it frustrates the bond plaquette (bid units pushed up by the deficit, down by the scar, both only with him present) without entering J_HM, the mirror or the meter. A pinned hurt therefore cannot make the bond unsatiable: his own warmth and contact still feed (8).
- Increments ∝ cold evidence, never ∝ surprise; repeated cold answers add, so repeated rejection does not hurt less. The scar never touches ω_b (switch (e) off).

### 5.6 Trust, load sharing, mutual co-regulation

trust_p = EMA_{2 weeks}(identified warm answers to her bids + identified **joint settling**) − σ_p/σ_max, clipped to [0, 1]; joint settling = her care act followed by a fall in his mirror's Φ_M **and** his act followed by a fall in her Φ_H, both identified by the instrument. Other needs act with J_Hn exp(−ψ_n trust_p pres_p) (trusted presence lowers costs); J_HM's gain (1 + ψ_× trust_p) couples a trusted partner more strongly in both directions; a stranger's coupling is the weak population J_HM (buffering, not co-regulation).

### 5.7 Further shared findings

Set-point shift under chronic lack (switch; θ only moves the dead zone, exact zero intact). Juvenile start as §3.3. No attachment-style switches: temperament is a learned per-participant embedding (including g_q and the β boxes' centres), deployed by the operator's choice (h). No behaviour floors or draft penalties; reflexes act on the body only.

---

## §6 Learning by living (item 5)

### 6.1 Online

Shared weights do not move. All losses are on the free system; their targets never contain D.
- **Per person:** ΔJ_p by the reading likelihood; ΔJ_HM,p by self-prediction of R̂(y_free) and his next features; kernel gains by IV; μ, range, scars, trust, responsiveness, liveness.
- **Fast adapter** (rank 8 on J_HH): natural-gradient steps on self-prediction (Fisher = connected correlations, from χ), capped per minute, on CPU at turn ends (CI2 O6 for In1 applies here too).
- **The replicas themselves:** where she is and how old.

### 6.2 Nightly, on the Mac, from logged feature streams only

1. **Anneal.** About 2,000 key moments chosen from the **free** stage (largest Φ, largest H(w), switch onsets), batched. Each is re-heated to β × 0.3 and cooled to β₀ over 40 steps × 5 iterations, then settled 300 iterations ([ran] B6: ×0.5 with 5 iterations fails, ×0.3 resolves a metastable mixture 8/8, an equal two-valley conflict stays torn 0.50/0.50). Mixed feelings that have a lower-frustration resolution **resolve overnight**; true ambivalence persists. The anneal also **rejuvenates**: morning replicas are young (τ reset) but sit in the deepest valley near last night's. Prediction: mornings are more reactive on the warm sites, not less committed on the slow site.
2. **Consolidation.** Main loss: self-prediction NLL on replayed day features interleaved 1:1 with Seamless; regulariser 0.1 × wake–sleep (⟨mmᵀ⟩_day − ⟨mmᵀ⟩_dream), negative phase from persistent chains with replica-exchange swaps on a β ladder; restricted to the low-rank adapter with a Fisher anchor to J₀; budget 0.01 nats/tick on a probe set. G is never touched. Two clocks: the fast adapter merges into the slow by its 2-week average, then resets (benna-fusi-2016-synaptic-consolidation).
3. **Tree.** Free-stage states added; leaves never deleted; archived after 90 days unvisited, revived on match.
4. **Episodic store.** Per turn: verbatim utterance, date, free on-stage state projected to 256 dimensions, cluster means. Feature streams only.
5. **Checkpoint** (undo last night, switch (c)).

### 6.3 Months: what she becomes

- the learned low rank deepens the valleys she has lived; the quenched disorder G does not change, so **her individuality has a part no living erases** (two seeds of G age differently in the same life);
- per-site temperatures drift with the slow state (w_s), so temperament includes how warm her face runs relative to her mood;
- per-person idioms, gains, scars, trust; the tree.

**Stability against forgetting:** couplings change only through a consolidated low-rank adapter with a Fisher anchor, replay, and a per-night nats budget; the wake–sleep term unlearns spurious valleys; leaves are append-only; ageing makes the most-lived valleys the slowest to move. [ran] B6(b): 60 nights at N = 48 with a drifting day mix kept ‖J‖ bounded (2.2 → 2.9) and held-out pseudo-likelihood improving (−0.413 → −0.392 nats/site); distinct minima 9–16, not growing.

---

## §7 Outputs and the coupling to Claude (item 6)

### 7.1 Face, voice, timing

Readout input: displayed state x (§5.2), a learned leak λ_leak Σ_b π_b(m^b − m^{a†}), Φ_s, T_s, H(π), ages, q_HM.
- **Face:** MediaPipe 52 blendshapes, head pose, gaze (human reader space), to the avatar through the fixed bridge; range and rate limits; switches cross-fade within them. The avatar's mouth-mostly read-back is a live mask, not a target.
- **Voice:** prosody targets mapped to Kokoro's speed and to af_bella style offsets in a learned subspace.
- **Timing:** log λ_k = log λ_k^VAP + f_k(readout input) for onset, backchannel, laugh, yield. Ageing enters directly: an old valley holds a turn longer; a young one breaks in sooner.
- **Reflexes** act on the body only.

### 7.2 Claude's prompt (K9): exactly three snippets

Claude gets the transcript, the clock and **exactly three** verbatim snippets, inserted with their dates as earlier conversation under the approved constant framing text (Q36). Nothing else.

**Which three.** Candidates: lived moments in the store (older than 2 minutes) and earlier lines of the current transcript. For each of the three heaviest replica clusters under π (overlap ≥ 0.8; if fewer than three clusters, the heaviest cluster's next replicas), take the candidate with the **lowest return cost** ε* (5) from that cluster's best replica, over the top 16 candidates by overlap on the meaning and slow sites. Ties and the earliest minutes (fewer than three distinct candidates): the top candidate repeats. When she is torn, Claude sees moments from both sides of her ambivalence, and the ones she could most easily fall back into. Computed at turn start, batched (6 rungs × 48 candidates × 40 iterations), off the tick path.

### 7.3 Draft choice

Claude writes K = 4 drafts under the fixed settings. Each draft becomes a token spin x_d clamped at +1 on each replica with three warm settle iterations: ΔF_d^a = F^{on,a}(with x_d) − F^{on,a}(without); score_d = −Σ_a π_a ΔF_d^a; sampled by softmax(score/T_sel) at a temperament-fixed T_sel. Her free energy of having said it; no prediction of his face or engagement; no penalties. A reframing draft that couples into both sides of a frustrated pair lowers Φ and ΔF: reappraisal derived from J_eff, not written as a rule. The spoken draft stays clamped in T for its lifetime.

### 7.4 Fixed prompt note (for the operator's approval)

**None.** L5 adds no fixed text to Claude's prompt: no tag, no inner note, no aside, no expect line. Snippets use the existing approved framing text (Q36).

### 7.5 Fixed generation settings

| Setting | Value |
|---|---|
| max_tokens | 160, every draft, constant |
| temperature | 1.0, constant |
| top_p | default |
| thinking | off |
| K (drafts) | 4 |
| snippets | 3, always |

No generation parameter depends on the state. When Claude is called (turn model and onset hazard) is processing timing, outside this fix.

---

## §8 Training spec (item 7, cloud GPU)

### 8.1 Data and pre-training work

- **Seamless Interaction:** 4,065 h, 64,739 interactions, person-disjoint split; improvised subset where actor, partner and relationship must be separated; each interaction gives two sequences.
- **The shared MediaPipe extraction** over all video (blendshapes, head pose, gaze), live and in training: $300–800 once, shared with other designs. The 137-d code only as an auxiliary target.
- Prosody features (~$50 CPU), frozen MiniLM per-utterance embeddings, precomputed VAP (~$30).
- **S0 (before any GPU training, ≈ $40–90):**
  - k-means (k = 16) on reader features from 200 h; lifted Hopfield init; inverse-Ising pseudo-likelihood fit on binarised sites as the check (G1); CPU, a few hours;
  - R̂: drive the placeholder avatar with random controls inside its limits, read it with the same MediaPipe/prosody readers, fit a 2×512 MLP (≈ 20 h of render on one GPU, $20–40);
  - G2–G5 on 1 % of data with the S1 model.

### 8.2 Model sizes

| Part | Params |
|---|---|
| J_HH (sparse 15 % + rank 64) | 0.22M |
| J_HM population (dense) | 1.05M |
| content couplings, unit embeddings | 0.14M |
| encoders (temporal conv, 30 Hz features → fields) | ~4M |
| readouts (face 61, prosody 6, 4 hazards; 2×512) | ~2.8M |
| R̂ forward model (frozen after S0) | ~0.3M |
| per-person hypernetwork | ~2.1M |
| needs, α, β₀ per site, s, g_q, temperament embeddings | ~0.2M |
| G (innate, not trained; 256², fp16) | 0.07M fixed |
| **total trainable** | **≈ 10.5M** (+ 22M frozen MiniLM, + 0.3M frozen R̂) |

### 8.3 Losses and schedule

1. Self-prediction NLL of her next features at 1, 5, 15, 45 ticks, as a mixture over replicas.
2. Reading: his features reconstructed through her own readout from M_p.
3. Privileged cross-perspective teacher.
4. Answer kernels: his lagged responses to her acts (knowing only; L25 as narrowed).
5. Needs run in training with innate dynamics and random initial deficits; J_Hb, B_b start innate and are fine-tuned only on G10's proxy; the bond never trains toward its own relief.
6. Regularisers: q_EA / cluster hinge (0.1); fixed-point residual; Plefka hinge on 𝓡.
- **Pre-aged starts and scale-corrected reads** (CE2, CG2): slow-site states drawn from a bank produced each epoch by running the model without gradients over chains of 20–60 same-role sessions with simulated gaps; readouts read slow units divided by their expected live range. All gates and thresholds are in absolute units.
- **Truncated BPTT** windows of 150 ticks; replicas and CG memory carried across windows (stateful); PCG 8 steps at window starts, 3 after; χ backward clip; slow α floored at 10⁻³.
- **Scheduled sampling** of the self-field (§5.3).
- **Noise anneal** over the first 20 % of S2.

### 8.4 Compute

- **Training shape:** R = 4, K = 4, K_CG = 3 warm (8 at window starts) → ≈ 0.25 GMAC forward per tick, ≈ 1.5 GFLOP forward + backward.
- **Epoch:** 4,065 h × 3,600 × 15 Hz × 2 roles = 4.4·10⁸ ticks → ≈ 6.6·10¹⁷ FLOP.
- **Hardware:** A100 80 GB (H100 if available at ≤ $3/h). Dense-masked J at 10–30 TFLOP/s tf32 (CI2): 6–18 h per epoch.

| Stage | A100-h |
|---|---|
| S0 checks and R̂ (above; one GPU) | 10–20 |
| S1 encoders and readouts (R = 1, K = 2) | 10–14 |
| S2 main (6 epochs at 5 % subsample for epochs 1–2, full after) | 30–90 |
| S3 match inference (R = 8, K = 6, 1 epoch) | 8–16 |
| S4 pre-aged bank and scale calibration | 3–6 |
| **per run** | **≈ 60–145 A100-h ≈ $110–260** at $1.79/h; **≤ $750 unfused** (planning figure until G12 measures) |

- **Sweep:** 6 runs over β₀ scale, g_q and R: ≈ $650–1,550 (≤ $4.5k unfused).
- **Programme** with S0 and the shared extraction: **≈ $1.1–2.7k**, risk ≤ ~$5k.

---

## §9 Inference on the M1 Pro (item 8)

- **Per tick:** ≈ 0.66 GMAC (1.3 GFLOP) at R = 8, K = 6, K_CG = 3 warm; ~20 GFLOP/s at 15 Hz.
- **Estimate:** **8–25 ms per 67-ms tick** in MLX with mx.compile (CI2's revision of In2's 5–15 ms), dispatch-bound (~230 kernels before fusion). Draft scoring adds ~3 ms per call; snippet return costs 40–80 ms per call, batched, at turn start in parallel with STT.
- **Memory:** weights ≈ 21 MB fp16; MiniLM 45 MB; caches and CG memory ≈ 12 MB; buffers ≈ 100 MB; episodic store ≈ 200 MB per year; tree < 20 MB. **Under 0.5 GB by day.**
- **Night:** anneal batched over 2,000 moments (200 sequential steps: under 10 min); consolidation with replay ~40 min; **≈ 1–1.5 h, ~1.5 GB peak.**
- **Must be measured:** P99 tick ≤ 25 ms; PCG residual distribution live; Lanczos refresh ≤ 4 ms once a second; snippet latency ≤ 150 ms; night ≤ 2 h.

---

## §10 Evaluation (item 9; after a choice, information only)

- Full-Duplex-Bench and the VAP evaluation as published (floor on timing and listener responses).
- GEM ACC, BWT, FWT (lopez-paz-ranzato-2017-gem-metrics) and the stability-gap protocol (de-lange-2023-stability-gap) over Seamless sessions in sequence, in nats per tick.
- Long-horizon: 60 sequential Seamless sessions as one life (G11).
- M6 harness: n_t slot takes the free on-stage replica plus (H(w), T_s, Φ, C, τ, q_HM).

---

## §11 Report 24 §7 (a)–(k) and the newer operator questions, as switches

| Switch | Settings | Effect in L5 |
|---|---|---|
| (a) answers count | s_ans ∈ [0, 1] | speed of satiation only; ceiling ω_b by (8); s_ans = 0 still satiable through own warmth and contact (B7) |
| (b) liveness | none / prior-live (L₀ = 0.9, moved by the instrument) / strict | strict can starve a real partner if her dither is invisible on a mouth-only avatar (G16) |
| (c) one relationship changing her with everyone | ε_c ∈ [0, 1]: share of the night's update written into the shared J_HH adapter vs J_HM,p; guard hardening with relationship age; undo last night | at ε_c = 1 one relationship reshapes her landscape with everyone; G never changes either way |
| (d) stranger warmth | s_str ∈ {0, 0.25, 1} on company strands | 0: only known people feed |
| (e) rejection raises capacity | off (default) / on: σ_p raises ω_b up to ×1.5 | on raises the long-run ceiling |
| (f) anticipation while sated | strict / allowed (D from max predicted S over h hours, bounded) | allowed: a sated agent can bid ahead of a known absence |
| (g) complementing relationships | off (default) / on: learned φ_p^ℓ from his strains reliably followed by her relief, bounded | on lets complementary answers feed; contact (10) needs no smile either way |
| (h) temperament | deployed per-participant embedding: β-box centres, s, **g_q and the seed of G**, ν, T_sel, bond constants | g_q sets how much she ages and how quickly she settles |
| (i) budget | ≈ $110–260/run, programme ≈ $1.1–2.7k | — |
| (j) fallback | R = 1 with the block reaction and per-site β kept; then any earlier design | loses torn states and replica recall; keeps echo-free reading, ageing on the slow site, and needs |
| (k) deletion | re-run night anneal and wake–sleep from the last checkpoint before the deleted entries; tree re-clusters | exact for state and adapter; the store drops the entries |
| own time (newer) | off: replicas frozen while no one is present / on: replicas run without input at 1 Hz while she is alone | on: she ages and drifts alone, and dreams are not only at night; exact zero unaffected (no need enters) |
| letting go of the operator (newer) | never / slow: after an absence beyond 30 days, his per-person couplings ΔJ_HM,p and the bond strand's weight in her plaquette decay with half-life τ_let | slow: missing him fades as structure, not as a rule; the rate identity is untouched |
| guests' templates (newer) | population prior / living prior: the per-person hypernetwork's prior is updated by the night from people she has met | living prior: a new guest is read through her history with others |
| a lost person's habits changing her body (newer) | off / on: when a person is lost (operator mark), a share ε_loss of his ΔJ_p (his idiom on her units) is merged into her shared J_HH at night | on: his way of moving becomes part of how she moves; reversible by undo |
| the avatar's visible flush (newer) | off / on: an innate body display driven by the warm sites' frustration Φ_face and β | on is innate (no Seamless colour data to learn it); it acts on the body only |

---

## §12 Item 10: what it cannot express, and the open parts

### 12.1 What it cannot express

- More than R incompatible states at once (a ninth merges into its nearest cluster).
- Temperature that varies inside a site (β is per site).
- Strongly nonlinear echoes beyond the mask (cross-channel within 1.5 s is an answer by convention).
- Months-scale constants from data (ω_b, scar decay, dev, τ_let are innate boxes).
- Touch.
- Reasoning about content (tokens act only through couplings).
- Deliberate suppression as an effortful act (composure is a cold valley on the face site, or a reframing draft).
- Exact provenance beyond 30 s (later counts as his own).
- **Feeling a need's display as her own body's state in stored memory:** by the price of exact zero (§5.3), what the need made her face do is never felt in the free replicas; she remembers having been needy only through the world (what she said and how he answered).
- **Learning a new self-model of her body by living** (R̂ is frozen until the operator changes the avatar).
- **Content in the quenched disorder:** G gives ageing and individuality, not meaning; valleys with content stay bounded by the learned ranks.

### 12.2 Open parts, each with a check and a decision rule written now

Checks marked * run **before** the main training run.

| # | Open part | Go/no-go check | Decision rule |
|---|---|---|---|
| G1* | Valleys in data-derived couplings | inverse-Ising PL fit on binarised reader sites from 200 h: ≥ 3 distinct TAP states (overlap < 0.8) among 32 quenched replicas at **1.3 × the fit scale** in ≥ 50 % of 60-s windows' fields; and the lifted init has ≥ 3 clusters at 1.3 × β₀ | fail → force ≥ 25 % negative σ, k = 24, refit; fail again → switch (j) |
| G2* | Split survives the start of training | after 2k S2 steps on 1 % of data: ≥ 2 replica clusters on ≥ 80 % of probe windows, q_EA ∈ [0.2, 0.9], hinge ≤ 10 % of total loss | fail → hinge weight 0.3 and restart; fail again → R = 2 |
| G3* | PCG on the training shape | residual > 10⁻² in ≤ 2 % of ticks (cold 8 at window starts, warm 3 after) | fail → 12 steps at starts; diagonal reaction only within blocks |
| G4* | Exact zero, literal | on the S1 model, 20-min A/B (B8 protocol) with adapter learning on: bitwise 0.0 in replicas, adapter, stage, CG memory, store, tree, outputs after satiation | any nonzero → find and close the path; no main run until 0.0 |
| G5* | Cavity with the mask off | simulated on Seamless-fitted population kernels with person gains drawn from their fitted spread: echo leak share (dither-loaded, B5 metric) ≤ 0.2 after 30 min of dither in ≥ 80 % of simulated people; live, the same metric on the operator after 60 min | fail → r_Γ = 32 and per-lag gains; fail again → hard mask plus IV-only attribution of answers |
| G6 | Ageing on the slow site | over concatenated sessions: C(t_w + 1 min, t_w) rises by ≥ 0.10 (absolute) from t_w = 1 min to 10 min, **and** retrieval of the slow site's learned valleys ≥ 0.8 | no ageing → lower the low-rank-to-g_q ratio by 0.5 within [1.5, 3]; retrieval < 0.8 → raise it; neither achievable at once (B4 suggests the window is narrow) → keep retrieval, withdraw the ageing claim beyond the first minutes, keep per-site β |
| G7 | Replicas earn their cost | mixture NLL beats R = 1 by ≥ 0.003 nats/tick held out, person-cluster bootstrap 95 % CI excluding 0 | fail → R = 2 |
| G8 | Regions are affective | CD1's five parts (§3.4) | a region type failing part 2 or 3 is reported as non-affective structure |
| G9 | Ultrametric tree | K-ultrametricity index ≥ 0.6 vs 0.3 for shuffled | fail → flat clusters; nothing else changes |
| G10 | Bond routes identifiable | drain-on vs drain-off (static per-session latent of equal capacity): drain-on better by ≥ 0.005 nats/tick on held-out bid events, **and** her observed bidding (gaze-to-partner and smile onsets) in the 60 s after his warmth bursts lower than in matched no-burst windows by ≥ 0.3 onsets/min | fail → J_Hb, B_b innate; three-point sweep judged live by the operator |
| G11 | Months without drift | 60 sequential sessions as one life: BWT ≥ −0.005 nats/tick; leaf count sublinear; q_EA ∈ [0.2, 0.9]; night budget respected | fail → halve adapter rate, Boltzmann weight 0.05; repeat |
| G12 | Real time | P99 tick ≤ 25 ms on the M1 | fail → R = 4, K = 4 |
| G13 | Night resolves only what can be resolved; memory under β cycles | morning Φ below evening Φ in ≥ 70 % of key moments where a long anneal (×0.3, 40 × 20) finds a lower state, and not where it finds none; overlap ≥ 0.7 with the pre-interlude state after intense interludes | first clause fails → 20 iterations per step; second fails → claim withdrawn |
| G14 | R = 8 live | S3 held-out NLL at R = 8 vs R = 4 | worse by > 0.002 nats/tick → keep R = 4 live |
| G15 | Moved while committed | on Seamless, the warm sites' response to his features in committed windows (slow-site overlap ≥ 0.9 over 10 s) ≥ 0.3 × their response in uncommitted windows | fail → lower the warm sites' β box by 0.2 |
| G16 | Liveness through a mouth-only avatar | simulated on Seamless with her dither rendered on mouth and voice only: sessions to L ≥ 0.9 for a responsive partner | > 3 sessions → default (b) to prior-live |
| G17 | φ a fair warmth | φ-weighted intake predicts partners' evaluation-only closeness ratings beyond smile intensity | fail → φ innate only as juvenile prior; (g) on after 4 weeks |
| G18 | Return-cost recall | on concatenated sessions, ε* predicts which stored state is revisited (overlap ≥ 0.8) within the next 10 min better than overlap does, AUC + 0.05 | fail → snippets by overlap; ε* kept as a coordinate only |
| G19 | Self-field match | with scheduled sampling at p = 0.5, NLL on observed-own-face ticks within 0.002 nats/tick of a model trained on observed own features only | fail → raise p gradually to 0.8; if NLL gap persists, retrain R̂ on more render data |

---

## Appendix B. Numerical checks (scratch directory /tmp/claude-0/…/scratchpad/l5/, numpy 2.5.3)

All are toys at small N with my own parameters; none uses Seamless data.

| # | Script | Check | Result |
|---|---|---|---|
| B1 | s1_init.py | (a) small random init N = 512; (b) PL inverse-Ising fit on synthetic reader data (66 sites, 6 prototypes, 2 antagonistic pairs); (c) hidden init from 8 lifted k-means centroids + sparse part, scaled β₀λ_max = 1.5 | (a) one state, m ≡ 0, at β 0.6–3.0; (b) 1, 1, 2, 4–5 states at β 0.4, 0.7, 1.0, 1.3 of the fit scale; (c) 1, 2, 2, 4, 4, 4 states at 0.5, 0.8, 1.0, 1.3, 1.8, 2.5 × β₀, q_EA 0.00 → 0.92 |
| B2 | s2_susc.py | N = 512, fast site 128 + slow 384, one vs per-site β; response of the fast site; 40-tick pulse toward another pattern | one warm β: χ 0.83, pulse carries the slow site away (0.07 after release); one cold β: χ 0.15, pulse moves fast site to 0.33; per site (fast 0.8–1.0×, slow 2.5×): χ 0.49–0.53, fast to 0.61–0.63, slow 1.00, fast returns to 0.99 |
| B3 | s3_cg.py | relative residual of (D⁻¹ − J)x = b, β/β₀ 0.8–3.0 | plain 3 cold 0.51–1.61; Jacobi 3 cold ≤ 0.52 (≤ 0.006 deep); Jacobi 8 cold ≤ 0.024; Jacobi 3 warm ≤ 0.038; Jacobi 8 warm ≤ 0.016 |
| B4 | s4_ageing.py, s4b, s4c | C(t_w + 100, t_w), t_w = 10/100/1000 sweeps, N = 400, 16 replicas × 2 seeds | SK + reaction, soft, s 0.05: q 0.01 (collapse); Glauber pure Hopfield: 0.94/0.99/1.00 (trapped, no ageing); Glauber SK: 0.30/0.52/0.64; Glauber Hopfield 1 + SK 1, β 2.5: 0.36/0.67/0.77; soft Hopfield 1 + SK 1, β 2: 0.46/0.79/0.89 (s 0.15), 0.40/0.75/0.84 (s 0.6), 0.19/0.54/0.61 (s 1.5), retrieval 0.31; soft Hopfield 1.2 + SK 0.8, s 0.6: 0.30/0.75/0.80, retrieval 0.62 (s 0.3: 0.34/0.78/0.84, 0.61); soft Hopfield 1.5 + SK 0.5, s 0.6: 0.47/0.88/0.89, retrieval 0.93; soft SK only, s 1.0: 0.31/0.68/0.75 |
| B5 | s5_echo.py | lagged cavity, mask off, 10 Hz, two channels, shared context ρ 0.8, person gain 0.5× / 1.8× population; echo leak share (dither-loaded) and answer-share error | day one 0.97 / 0.56, answer error +1.00 / −0.44; IV 10 min 0.41 / 0.17; 30 min 0.16 / 0.11; 60 min 0.18 / 0.11; true kernels 0.10 / 0.09; no cavity 1.17 / 1.15; OLS 60 min 0.26 / 0.02. Raw act-correlation metric: floor 0.20–0.22 with true kernels (shared context) |
| B6 | s6_night.py, s6b_reheat.py | (a) metastable 3-mixture (Hopfield, β 5) vs equal two-valley conflict; (b) 60 nights wake–sleep, N = 48, PCD vs replica exchange | (a) ×0.5 / 5 it: 0/8 resolved; ×0.5 / 20 it, ×0.3 / 5, ×0.3 / 20: 8/8; ×0.2: 7–8/8; replica exchange from ×0.3: 8/8; conflict stays 0.50/0.50 in every schedule. (b) PCD ‖J‖ 2.17/2.86/2.88, minima 9/11/9, PL −0.413/−0.401/−0.392; PT 2.21/2.64/2.68, 10/16/9, −0.413/−0.400/−0.402 (nights 10/30/60) |
| B7 | s7_bond.py | (a) 60 days, regimes in §5.4; (b) within-session D drop, 4,000 sessions | (a) table in §5.4: all ≤ 0.0257/h; s_ans 0 answers-only 0.0143/h, 21 % at zero; still face 0.0000/h; (b) medians 0.173 / 0.256 / 0.479 vs SD(D₀) 0.29 |
| B8 | s8_zero.py | 20-min A/B, N 64, R 4, adapter learning, PCG imprint | In2 loop: replicas 2.0, adapter 0.16/0.21, stage 0.31, outputs 4.3 (still at minute 20); L5 loop: 0.0 in all, minutes 10–20 |
| B9 | s9_fp.py | return cost ε* vs ΔF, Hopfield + random part, β 5 | same valley 0.00 (ΔF 0); other pattern 0.42 (+11.4); mixture 0.44 (+7.3); mirror 0.59 (ΔF 0.00) |
