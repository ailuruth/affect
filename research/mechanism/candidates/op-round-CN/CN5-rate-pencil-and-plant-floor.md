# CN5: The dyad and the body at every speed. Each learner's speed is a posterior covariance, so its inverse is affine in the inverse of that learner's own rate; the dyad's stability over the whole range of either rate is therefore one linear pencil eigenproblem, whose real roots are the only rates at which the stability type can change. The motor floor is the plant's own actuation noise on face and voice, read back through her self-view, and its read is the identification instrument. Her self-model is held at one reference design by calibration weights, whose error is a product of two approximation errors and does not grow with the command's dimension through a grid. Both L27 readings are written; `seek.forecast` keeps four neutral cells. Nothing is added to the join's count

Designer CN5, round CN (deepening), 2026-12-14. Slot (00-brief.md, CN5 row): *the dyad and the body at every speed. A read over the whole range of speed ratios (where CM4's scalar claims fail), the motor floor's size from her plant's measured noise read through the self-view, calibration weights at the command's real dimension, the look-change prior shift, both L27 readings written and `seek.forecast` kept neutral; decide no switch.* Main thread: unity.

**Read.** Round CN's 00-brief.md; problem-core-operation.md; brief.md (Goal, Long-term goal with S4–S6, Principles, especially 3 and 8); constraints.md §1–3 with the 2026-12-01 annotations (K4, K4b, K6, K9, and L27 in §5's form as quoted in report.md); report.md's summary, Report 89 and the full open-questions list (`seek.forecast`, L27, K4 and its readings: all undecided). Parents in full: CM4 and CM5. Host skimmed: CM1 §0, §0.1, §5.4–§6 (R″, Prop. D, the count and the 8 exceptions in 4 groups). All three round-CM critiques: CCM1 §2 (X6–X9), §6, §7, §9; CCM2 §1, §5, §6; CCM3 §1, §5, §6, §8–§10.

**Read in the original this session (record or abstract only):**
- Saydy, Tits and Abed, *Guardian maps and the generalized stability of parametrized families of matrices and polynomials*, Math. Control Signals Systems 3:345–371 (1990); UMD technical report 1988 (record): guardian maps are scalar maps that vanish when their argument loses stability; for one- and two-parameter families they give necessary and sufficient conditions.
- Zhao and Percival, *Entropy balancing is doubly robust*, J. Causal Inference 5(1) (2017); arXiv 1501.03571 (record and abstract): entropy balancing is consistent if either a linear outcome regression on the balanced moments or a logistic propensity model is correct.

**From prior reading, not re-checked:** Stéphanos 1900 and Fuller 1968 (bialternate and Kronecker sums for stability); Rosen 1965; Arrow–McManus 1958; Cross 1978; Kaszkurewicz and Bhaya 2000; Lohmiller and Slotine 1998 (contraction analysis); Deville and Särndal 1992 (calibration estimators); Hainmueller 2012 (entropy balancing); Shimodaira 2000; Kish 1965; Harris and Wolpert 1998 (signal-dependent motor noise); Jones, Hamilton and Wolpert 2002 (constant plus signal-dependent noise in force production); Faisal, Selen and Wolpert 2008; Wu et al. 2014; Dhawale, Smith and Ölveczky 2017; Selten 1975; Ljung 1999 and Söderström–Stoica 1989 (closed-loop identification with an external dither); Fudenberg–Kreps 1993; Esponda–Pouzo 2016; Movellan 2005 and Butko–Movellan 2010; Nehaniv and Dautenhahn 2002; Plummer 2015; Borkar 1997. Stoytchev 2011 and Gold–Scassellati 2009 remain read from abstracts only (via CM5).

**No validation was run.** No simulation of her, no partner, no gate, no benchmark. Four equation checks are in /tmp/claude-0/cn5/ (checks.py, calib.py; §13): root locations of fixed matrices against a pencil's eigenvalues, one quadrature-style moment identity, one clipped-variance identity, one 2 × 2 LMI.

**Independence.** I read no other round-CN design.

---

## 0. The operation in one paragraph

The operation is the join's tick (CM1 host) carrying CM4's level-1 learning group (what another learns of her, from her own self-view, by her own write rule under the port swap) and CM5's body-at-one-design perception, with five changes. Each repairs a serious objection and none adds a rule or a kind of state.

1. **The speed read is a pencil (§4).** In the join, a block's speed in Fisher-whitened coordinates is Γ = (ν⁰Λ̃⁰ + I/(hq))⁻¹, so **Γ⁻¹ is affine in s = 1/(hq)**, the inverse of the learner's own learned rate. The rest point and the coupling matrix G do not depend on rates (mean-held relaxation never moves a rest point). The dyad's Jacobian ΓG can lose or gain stability only where two of its eigenvalues sum to zero. That happens only at the real roots of det(G ⊗ Γ⁻¹(s) + Γ⁻¹(s) ⊗ G), which is a **linear pencil in s**. So the whole set of stabilising rates is a finite union of intervals, with at most n(n − 1)/2 boundary points, read exactly by one generalised eigenproblem. Over both rates it is a real algebraic curve in the rate plane. This replaces CM4's false scalar claims (CCM1 S1) with the exact read.
2. **The floor is the plant's own noise, read through the self-view (§3).** On the continuous coordinates of face and voice only, the emitted command is u ⊕ ξ with ξ the declared plant's actuation noise. For a physical or simulated-muscle plant (S4), its covariance is a learned variance block of her self-view law. For a noiseless rendered plant (the current placeholder), the declared plant carries a noise stage at the population human actuation noise in the anatomical basis, with its draw on the tape. **One instrument form serves both:** ξ̂_t, the realised noise as her own self-view reads it, is exact when the draw is on the tape and a cut read of the self-view otherwise. No size is chosen for exploration.
3. **Calibration weights at the reference design (§2).** CM5's fixed partition (K^{d_u} cells) becomes entropy-balancing weights w_i ∝ exp(λᵀg(u_i)) on her emitted acts, matching the reference design's moments of a calibration span 𝒢. The self-model's limiting bias is bounded by **a product**: how far the design ratio is from 𝒢, times how far the basis error's moments are from 𝒢. It is zero if either factor is (double robustness). The command's dimension enters only through how well 𝒢 spans those functions.
4. **The reference design is chosen from the body, and a look change shifts the prior (§2.3–2.4).** The design is the population human actuation law in the anatomical basis, ν_ref. Its mean is a resting face, not "every action unit half on" (CCM3 m1). It is the design the population bridge T^h is naturally fitted at. At a declared change of look, her self-model reopens at the old mean shifted by the exact offline difference of the two renders' maps, so her read of others moves only in gain (CCM1 S2).
5. **The dyad's global statements and the loop at satiation (§4.4–4.5).** On the bounded reachable set, a uniform diagonal-weighted LMI gives contraction for every speed path whose precision does not sharpen too fast. In particular, **at full satiation with a habit that does not read her belief about him, the dyad has exactly one rest point, globally attracting**, for any coupling size. A table states which arms reopen the loop at satiation: CM6's Arm 1b, and L27's reading (a) where its bound binds.

**The one-line form** (inside rule 1's tick, per copy c):

  X_{t+1} = (C_t ∘ Π_{A_t} ∘ normalise ∘ ⟦tick⟧^{m̂}_h)(X_t ; o_{t+1}),
  u^{emit}_t = u_t ⊕ ξ_t on (y, v) only,  ξ_t ~ k_𝔓(· | u_t),  ξ̂_t = E[ξ_t | record, x^{sv}_{t+1}] ⟂ span ψ(u_t),
  w_i = n_eff · exp(λᵀg(u_i)) / Σ_j exp(λᵀg(u_j)),  λ = argmin_λ { log Σ_i exp(λᵀg(u_i)) − λᵀE_{ν_ref} g },   (CN5)

with CM4's (R♭) for ϑ_c and CM5's exact cut read û_c unchanged in form. The stability type, the stabilising rate set Ŝ, the satiation loop table and every certificate are **reads**.

**The count: 2 write rules, 2 kinds of state** (§7). Numbered exceptions: none added, none removed against Report 89's list. B1 is narrowed (persistence on motor directions is now physical). The group-C declaration grows by one item (the plant version, which carries its noise stage). U1's list of borrowed priors gains one, the reference design, under every reading. CM5's partition and CM4's chosen Σ_♭ leave the list of constants.

---

## 0.1 Objection ledger: every objection the critics raised against CM4 and CM5

### Against CM4

| Critic | Objection | Answer or repair | Where |
|---|---|---|---|
| **CCM1 S1** (serious) | M4(c)'s "no speed stabilises a rest point violating both extreme conditions" and (f)'s "cannot stabilise one violating (ii)" fail beyond the scalar case: an example with spec(S) ∋ 1.015 and spec(S + AB) = 1.12 ± 0.39i is stable for e ≈ 0.04–5 | **Repaired by the exact read.** (c) is restated as conditions *in the limit* of each extreme. The set of stabilising rates over the whole range is the read Ŝ, whose boundary lies in the real roots of one linear pencil (Prop. P1), over either rate (P2) and over both (P3). (f) becomes: her learned rate moves s_H along her reachable interval, and whether some reachable rate stabilises is read from the pencil. Check K1 reproduces the phenomenon (a 2 + 2 case unstable at both extremes, stable for e ∈ (0.206, 1.019), with the pencil giving both endpoints) | §4.1–4.3 |
| CCM1 m1 | M2(b) omits the cross-covariance of ϑ_c and m_c | **Repaired:** the driving term uses E_q[ϑΦ(m)] from the joint stalk group, and the cross-covariance enters the read r_c | §5 |
| CCM1 m2 | (SG) is tight in the scalar case only for μ ≥ 0 | **Restated:** the LMI is tight in the real scalar case (d_H/d_M = −B/A when μ < 0; check K4: μ = −2 and −30 certified where (SG) fails); (SG) is its bound for aligned coupling | §4.4 |
| CCM1 m3 | P_c is a covariance, not a precision | **Renamed:** P_c is his column covariance; P_c⁻¹ accumulates information | §5 |
| CCM1 m4 | The floor's information under clipping | **Repaired:** i_♭(v) := inf_{u∈Y} vᵀCov_ξ(ψ(u ⊕ ξ))v/σ² > 0. At a bound, a coordinatewise clipped Gaussian keeps variance σ²(½ − 1/(2π)) ≈ 0.341σ² (check K3) | §3.3, Prop. F(a) |
| CCM1 m5 | M4(g) uses R′ in open loop | **Repaired:** CM1's R″ (pathwise, closed loop) with the floor as persistence on motor directions (CCM1 X6); M4(g) becomes Prop. C's bounded reachable set | §4.4 |
| CCM1 m6 | The floor's bound on ‖B‖ needs Cauchy–Schwarz | **Stated:** ‖D_mE_{q∗k}[f]‖ ≤ √Var_{q∗k}(f) · √‖I_{q∗k}(m)‖ with I_{q∗k} ≼ I_q (data processing); for a Gaussian location act, I_{q∗k}(m) = Dμᵀ(Σ_q + Σ_𝔓)⁻¹Dμ | Prop. F(d) |
| **CCM2 S1** (serious) | The certificate and the floor are classical (Rosen; Cross; Kaszkurewicz–Bhaya; Selten; dither) | **Cited and narrowed** (§10). What remains new is: the pencil over the learner's own rate, which exists because the speed is a posterior covariance; the factorisation through D_mπ, now with global uniqueness at satiation; the floor as the plant's noise read back through her self-view as the instrument | §10 |
| **CCM2 S2** (serious) | The floor's size is hand-set but need not be: it is the plant's measured motor noise, estimable by CM5's self-view block | **Adopted, and extended to the noiseless plant.** For a physical or muscle-model plant, Σ_𝔓 is a learned variance block of the self-view law. For the rendered placeholder, Σ_𝔓 is the population human actuation noise in the anatomical basis, borrowed as δ^pop is. The floor's full support also gives CM5's coverage (CM5-m4) | §3 |
| CCM2 m1 | FLS "every uniformly strict BN equilibrium stable whatever the discount" is not in the abstract | **Dropped** | — |
| CCM2 m2 | M4(g) via R′ | As CCM1 m5 | §4.4 |
| CCM2 m3 | M4(e)'s zero at satiation follows from IS-9 directly | **Stated as a consequence**; the new content is the global uniqueness (Cor. C1) and the per-arm table | §4.5 |
| **CCM3 S1** (serious) | The floor's discrete part randomises draft selection and context composition: not a physical limit, and a random channel into Claude's context | **Repaired:** k_𝔓 acts on the continuous face (y) and voice-prosody (v) coordinates only. Speaking onset, context composition and draft selection carry no floor; their off-path refresh rests on the habit's learned spread, as before. Prop. F holds on motor directions only, which is where B1 and CM5's coverage need it | §3.1 |
| **CCM3 S2** (serious) | L27 is placed only as an objective term on the change in him (one of two readings), which must exclude his expressions under Principle 6 and needs its own satiation | **Repaired:** both readings written. (L27a) is a typing change admitting his replies as learning targets, plus a support constraint D_H(u) ≤ ε₂₇ on the act, with no objective term. (L27b) is a valuing term on Δ_H restricted to his learned state of her and his words, with his expressive channels excluded, multiplied by a present gate that is zero at satiation. Form, gate and ε₂₇ are the operator's. New fact: (L27a)'s constraint reopens the dyadic loop at satiation where it binds | §8.2, §4.5 |
| CCM3 m1 | The floor is a design choice presented as physics; its size is pushed into the look decision | **Answered:** for a physical plant it is physics and is read. For the rendered placeholder it is borrowed human noise in the anatomical basis, so it does not depend on the look; what the look changes is only its visible image J_TΣ_𝔓J_Tᵀ. A context note goes beside Principle 8 | §3.2, §8.3 |
| CCM3 m2 | `seek.forecast` has a fourth cell; state the reference law | **Written:** four cells on two ports, reference = an independent draw from her habit passed through the same plant | §8.1 |
| CCM3 m3 | ω_c conditioned on his orientation under reading (ii) | **Repaired:** per-copy level only under (ii) and (iii) | §8.3 |

### Against CM5

| Critic | Objection | Answer or repair | Where |
|---|---|---|---|
| **CCM1 S1** (serious) | A fixed partition needs K^{d_u} cells: coverage, the h² rate and n_eff fail at an action-unit command's real dimension | **Repaired by calibration (entropy-balancing) weights** on a span 𝒢 of p_g functions. The bias is bounded by a product of two L²(ν_ref) approximation errors and is zero if either vanishes (Prop. B1). There is no grid. Check K5 (d_u = 10, n = 2·10⁴): unweighted bias 0.907; entropy balancing on 𝒢 = {u} gives 0.111, equal to exact density-ratio weights (0.114, the finite-sample floor), because the design's log ratio lies in 𝒢; a 2-per-axis partition (1024 cells) gives 0.554 | §2.1–2.2 |
| **CCM1 S2** (serious) | At a look change, M_copy = M_T,old + δ^pop_new carries a mean bias of the size of the change | **Repaired as proposed:** the new plant version opens with prior mean M_T,old + (T^{ref}_{render,new} − T^{ref}_{render,old}) and the innate width. M_copy's mean stays at T^h, the gain drops, and "transiently and in gain only" now holds (Prop. B3) | §2.4 |
| CCM1 m1 | Watson's necessity index is not an average of canonical correlations | **Whitened:** ν²_g := tr(Var z^{−½}BΣ_hBᵀVar z^{−½})/dim z | §2.5 |
| CCM1 m2 | D6 is a lower bound | **Stated** as the confounding-robust lower bound on the discrimination rate | §2.5 |
| CCM1 m3 | D2 omits the offset's uncertainty; "exact" holds for a Gaussian surrogate | **Repaired:** 𝒰 is defined on the full basis κ = (1, κ̃); the read is exact for the Gaussian surrogate of ν_ref's moments | §2.5 |
| CCM1 m4 | n_eff drops (1 − ν_∅)² | **Moot:** there are no cells. n_eff is Kish's (Σw)²/Σw² | §2.2 |
| CCM1 m5, CCM3 m2, CCM2 m1 | The plant version is opened from outside the two rules; old statistics leave "by rule 2" | **Booked** in group C (declarations from outside the operation, beside the enrolment label); old sites leave by rule 1's allocation | §7 |
| CCM1 m6 | Names (𝔪_sv, CL6's temperature) | 𝔰_sv and CM1's stationary-region η | throughout |
| **CCM2 S1** (serious) | D6's precedents: Movellan 2005, Butko–Movellan 2010, challenge–response liveness | **Cited and narrowed:** what survives is identity as a term of the binding's predictive among several copies, at a rate driven by her exogenous draws (now including ξ̂) | §2.5, §10 |
| **CCM2 S2** (serious) | In the limit her lived map cancels; the like-me read and a population AU inverse coincide asymptotically | **Stated so (Prop. B3(c)).** Principle 3 survives in her coordinates, her gain (self-uncertainty), range(M_T) and self-before-other. The δ^pop → 0 row (the pure like-me read, with its look-dependent bias) is reported beside Principle 8, so the trade between Principles 3 and 8 is visible | §2.4, §8.3 |
| CCM2 m2–m3 | Cite Nehaniv–Dautenhahn; mark abstract-only reads | Done | §10, header |
| CCM2 m4, CCM3 (CM4 seam) | Coverage should rest on the floor, not the habit's spread | **Done:** Prop. F(b) | §3.3 |
| CCM3 m1 | Uniform ν₀ shrinks another's face toward "every action unit half on" and compromises toward unused extremes | **Repaired:** ν_ref is the population human actuation law in the anatomical basis. Uniform ν₀ is kept as a reported row with its derived prediction | §2.3 |
| CCM3 m3 | The estimand clause is moot under the join's grammar; write "the tape is never a target" once | **Written,** widened to "the tape and its self-view read are never targets" (§3.2). The backward-moment finding moves to a context note beside K4 reading (i) | §3.2, §8.3 |
| CCM3 m4 | Identity by contingency bears on "replays feed the bond" and on "a partner who looks but has stopped tracking her" | **Context notes** (§8.3) | §8.3 |

---

## 1. Objects

**From the host, unchanged.** The carried family 𝒬⁺ (index roots, blocks θ_b, the fast conditional-Gaussian layer, the act cluster, the copies θ_c = θ_self + Δ̄ + Δ_c, the misfit block 𝔰) and the store 𝒮 (windows with sites, records with the act's tape, archives). Rule 1 is the tick: predict, one generalised-Bayes condition with weighted sites, one moment-conserving projection including the store's allocation. Rule 2 is the priced commit: bounded proper-score bets (log score on finite-sum normalisers, weighted Hyvärinen score on densities). The act (A*) is a Gibbs tilt of the habit with present gates γ_{t,k} = 0 on each satiation set (IS-9).

**From CM4.** Per copy c: his fast state m_c; ϑ_c ∈ ℝ^{d_◁×d_Φ} (his learned emission of her displayed signals, matrix-normal, rank d_ϑ); P_c (his column **covariance**, a read of her record); ω_c (a Gamma observation-weight block); o^◁_t = (x^{sv}_t, x^{echo}_t, w_t), what she shows as a perceiver receives it; (adapt) in the commit's null.

**From CM5.** The contingency kernel {B_{c,ℓ}} at lags ℓ ≥ 1; the self-view x^{sv} = enc(render(y)) with kernel T; the echo E; the line (validity at τ_ext > Δ, power from π_self); the exact cut read û_c = H_c⁻¹(M_cᵀR_c⁻¹r_c + Λ_refū_ref); the bridge δ^pop; identity by contingency.

**New or changed objects (none a new kind):**
- **The plant 𝔓.** A hardware declaration, as τ_ext and the sensor floors are: render or muscle model, voice synthesiser, encoder, and the plant version. 𝔓 includes the actuation noise kernel k_𝔓(· | u) on the continuous face and prosody coordinates (§3).
- **The reference design ν_ref.** The population human actuation law over the anatomical basis, an offline prior of the same standing as δ^pop and T^h (§2.3).
- **The calibration span 𝒢 = (g_1, …, g_{p_g}).** Functions of the command. This is a structural constant replacing CM5's partition (§2.1).
- **Σ_𝔓.** Under a physical plant, a variance block of the self-view law (kind i). Under a noiseless plant, a declared constant of the plant's noise stage.

---

## 2. The body at one design, in the command's real dimension

### 2.1 Calibration weights (CCM1 S1 on CM5)
Each self-view site (κ(u_i), x^{sv}_i) in the store carries the generalised-Bayes weight w_i/η_sv, where:

  w_i = n_eff · e^{λᵀg(u_i)}/Σ_j e^{λᵀg(u_j)},  λ = argmin_λ { log Σ_i e^{λᵀg(u_i)} − λᵀ E_{ν_ref} g },  n_eff = (Σw)²/Σw² (Kish).

- The dual is convex. Its solution makes the weighted sample's g-moments equal ν_ref's exactly. These are Hainmueller's entropy-balancing weights: the minimum-KL reweighting of her emitted design with those moments (Deville–Särndal calibration with the entropy distance).
- **Admissibility (unchanged from CM5):** the weights read only her *emitted* acts u_i, which are declassified under every K4 reading (CJ4 J2), and ν_ref's moments (type ⊥, offline). They never read q_a(u), which carries his face under K4b and is not released under (iii). So one form serves lax, (i), (ii) and (iii).
- **Computation.** Sites are kept in the store (CM1), so λ is re-solved by a few Newton steps at window close. That costs O(n_W p_g²) per step, off the fast path, with n_W bounded by relaxation (about 1/(hq) effective sites). Between solves, λ is held (a predictable lag in A1).
- **Choice of 𝒢 (structural, argued).** 𝒢 ⊇ κ̃ (her command basis) always. Further terms are the lowest-order products κ̃_jκ̃_k on the directions where 𝔰_sv's misfit is largest, up to p_g terms. p_g trades bias (Prop. B1) against variance (n_eff falls as more moments are matched). It names no situation.

### 2.2 Prop. B1 (the bias is a product of two approximation errors)
Let her emitted acts have running design μ̄, absolutely continuous with respect to ν_ref on the continuous coordinates (Prop. F(b) guarantees this). Let f = enc∘render = β_refᵀκ + ρ with E_{ν_ref}[κρᵀ] = 0, so ρ is the basis error at ν_ref. Write Π_𝒢 for L²(ν_ref) projection onto span(1, 𝒢).
- **(a) Limit.** The weighted design converges to μ̃, the I-projection of μ̄ onto {μ : E_μ g = E_{ν_ref} g}. Its density ratio is r̃ = dμ̃/dν_ref = (dμ̄/dν_ref)e^{λ*ᵀg}/Z.
- **(b) Bias identity.** The self-model's limit satisfies

  β(μ̃) − β_ref = G̃⁻¹ E_{ν_ref}[(r̃ − 1)(κρᵀ − Π_𝒢(κρᵀ))],  G̃ = E_{μ̃}κκᵀ,

  so ‖β(μ̃) − β_ref‖ ≤ ‖G̃⁻¹‖ · ‖r̃ − 1‖_{L²(ν_ref)} · ‖κρᵀ − Π_𝒢(κρᵀ)‖_{L²(ν_ref)}.
  *Derivation.* E_{μ̃}[κfᵀ] = G̃β_ref + E_{μ̃}[κρᵀ]. Then E_{μ̃}[κρᵀ] = E_{ν_ref}[r̃κρᵀ] = E_{ν_ref}[(r̃ − 1)κρᵀ], since E_{ν_ref}κρᵀ = 0. Finally, E_{ν_ref}[(r̃ − 1)h] = 0 for every h ∈ span(1, 𝒢), by the calibration constraint and by normalisation. ∎ No Gram exactness is needed.
- **(c) Double robustness.**
  - If log(dν_ref/dμ̄) ∈ span(1, 𝒢), then μ̃ = ν_ref and the bias is zero, whatever the basis error.
  - If each entry of κρᵀ lies in span(1, 𝒢), the bias is zero, whatever her policy.
  This is Zhao–Percival's double robustness of entropy balancing, transposed from a treatment effect to an agent's self-model.
- **(d) Dimension.** d_u enters only through how well span 𝒢 approximates the two functions in (b). A partition of K cells per axis is the special case where 𝒢 is cell indicators, which needs K^{d_u} terms. Here p_g is chosen once. For smooth policies whose log ratio is close to low-order in κ̃ (a Gibbs tilt of a habit with features in κ̃ is exactly that), the first factor is small at p_g ≈ d_u.
- **(e) What still depends on her policy:** the rate, through n_eff and through ‖r̃ − 1‖. Not the limit beyond (b).
- **(f) Check K5** (d_u = 10, design ∝ e^{aᵀu} on [0, 1]^{10}, misspecified f, basis (1, u), n = 2·10⁴): unweighted bias 0.907. Entropy balancing on 𝒢 = {u}: 0.111, n_eff/n = 0.44. On {u, u²}: 0.112. Exact density-ratio weights: 0.114, which is the finite-sample floor, matched because the log ratio is linear in u, case (c). A 2-per-axis partition (1024 cells, 1017 covered, 11 with a single site): 0.554.

### 2.3 The reference design from the body (CCM3 m1 on CM5)
- **ν_ref := the population human actuation law over the anatomical basis** (FACS action units now, muscles under S4; population prosody for the voice). It is estimated offline from the same actuation-coded material T^h is fitted from (K4b source (ii); no emotion labels; which material is the operator's, Principle 7; nothing downloaded here).
- **Three consequences, all wanted:**
  1. **The read's prior** (ū_ref, Λ_ref) is the population's mean and spread of actuation: near a resting face, with real co-activation structure. So where her gain is low, another's face is shrunk toward rest, not toward "every action unit half on".
  2. **The bridge needs no reweighting on the population side.** T^h fitted from human material is already the ν_ref-projection, while CM5 had to reweight it to the uniform ν₀. With T^{ref}_{render} computed by quadrature over ν_ref (Monte Carlo over its sample), δ^pop = T^h − T^{ref}_{render} is consistent with her lived T at the same design (B3).
  3. **The projection is most accurate where human faces are,** not at rarely used extremes.
- **Requirement:** ν_ref ≪ μ̄ on the continuous coordinates. This holds under every reading because of the floor (Prop. F(b)).
- **Cost to unity:** ν_ref is one more borrowed population prior in U1, now used under the lax reading too. The alternative row is CM5's uniform ν₀, which borrows nothing and is already in the join (as the defensive component of the act's proposal, which is unchanged). It has the derived prediction "shrinks another toward the range's centre". Both rows are reported; the default argued here is ν_ref.

### 2.4 Prop. B3 (a look change moves the read in gain only; what the limit is)
Let a declared plant change (look, render or muscle model) occur at t₀.
- **(a) The shifted prior.** The new plant version's self-view block opens with mean M_T(t₀⁻) + (T^{ref}_{render,new} − T^{ref}_{render,old}) and the innate start width. The difference is computed exactly offline, by the same quadrature as δ^pop. δ^pop is recomputed at once. The old version's sites stay in the store as a closed channel's sites and leave only by rule 1's allocation.
- **(b) Gain only.** To first order in T's error, M_copy = M_T + δ^pop_new keeps its mean at T^h through the change. T's width is reset, so 𝒰_c is large on the new face's unexplored directions and the read's gain falls there (CM5 D2(e)). His percept moves into the residual w until she relearns herself. **The look changes her reading of others transiently and in gain only.** The shift is not T's prior; it only moves the old mean. CM5's ablation "offline T as prior" remains a separate ablation.
- **(c) The limit (CCM2 S2, stated).** M_T + δ^pop → T^h: in the limit her own lived map cancels, and she reads a human face with the population human map, in her own actuation coordinates. Principle 3's content survives in four places:
  - her coordinates (the command basis);
  - her gain (her own self-uncertainty, transiently and wherever she has not explored);
  - range(M_T): what she can produce at all;
  - self-before-other.

  The pure like-me read (δ^pop → 0) keeps her lived map in the limit and carries a permanent bias that depends on the look. That row is reported beside Principle 8 (§8.3).

### 2.5 CM5's minors, repaired
- **Watson's indices, whitened.** Necessity ν²_g = tr(Var z_g^{−½}(Σ_{ℓ∈Λ}B_{g,ℓ}Σ_hB_{g,ℓ}ᵀ)Var z_g^{−½})/dim z_g. Sufficiency is as in CM5. Both are now averages of the same squared canonical correlations, over g's and over her act's directions respectively. Σ_h now includes the floor's read ξ̂.
- **Offset.** 𝒰_c(R) is taken on the full basis κ = (1, κ̃), so Cov(t₀, T̃) enters as a linear term in ũ. The read is exact for the Gaussian surrogate N(ū_ref, Λ_ref⁻¹) of ν_ref, not for ν_ref itself.
- **D6 as a lower bound.** 𝒟_{cc′} (CM5's formula, with Σ_h counting the exogenous parts u's draw and ξ̂) is the confounding-robust lower bound on the per-tick discrimination rate between two copies. The full rate counts all of ψ(u), because the copies' mean difference is known at predict.

---

## 3. The floor: the plant's own noise, read through the self-view

### 3.1 Where it acts (CCM3 S1 on CM4)
Only on **the continuous motor coordinates of face (y) and voice prosody (v)**. Speaking onset, context composition and draft selection carry no floor. Principle 3 allows "the face's and voice's innate physical limits", and the floor is such a limit. Principle 4 and K9 are untouched: nothing random reaches Claude's context or the choice among drafts except through the act's learned draw, as before.

### 3.2 Its law and its size (CCM2 S2, CCM3 m1)
u^{emit}_t = u_t ⊕ ξ_t, ξ_t ~ k_𝔓(· | u_t), clipped at the innate range Y. Two cases, one form:
- **(a) A plant with its own noise** (the S4 muscle model with activation noise, or a physical device). k_𝔓 is the plant's. Nothing in the operation draws it, so it is not on the tape. Its covariance is a learned variance block of the self-view law:

  x^{sv}_{t+1} = Tκ(u_t) + J_T(u_t)ξ_t + ε^{enc}_{t+1},  Cov ξ_t = Σ_𝔓(u_t) = Σ_0 + Σ_k c_k κ̃_k(u_t)²Π_k,

  a constant plus signal-dependent form (Harris–Wolpert; Jones, Hamilton and Wolpert), with Σ_0 ≻ 0 and c_k ≥ 0 learned. It is identified apart from:
  - the encoder's floor R_enc, a declared sensor floor of the box;
  - the basis error, which is a deterministic function of u and is carried by 𝔰_sv's mean part,

  because ξ is white across ticks and enters through J_T(u). The read Σ̂_𝔓 is **the floor's size, measured, not set.**
- **(b) A noiseless plant** (the current rendered action-unit placeholder). Rendering is deterministic, so (a) would read zero, and persistence and coverage would rest on the habit's spread again. The declared plant therefore includes a **noise stage** whose law is the population human input-referred actuation noise in the anatomical basis, Σ^{pop}_𝔓. It is estimated offline from repeated productions in the same material T^h comes from, referred to input through T^h. Its draw is written to the tape.
  - This is borrowed body physics, of the same standing as δ^pop.
  - Because it is defined in the anatomical basis, **it does not depend on the look**. The look changes only what is visible of it, J_TΣ_𝔓J_Tᵀ.
  - No number is chosen to obtain exploration. Under (b), the self-view block of (a) still runs and reads Σ_𝔓 back, which checks the declared stage against the render.
- **One instrument form.** ξ̂_t := E[ξ_t | record, x^{sv}_{t+1}], projected off span ψ(u_t).
  - Under (b) it is ξ_t exactly.
  - Under (a) it is the self-view's cut read of the realised noise:

    ξ̂_t = (J_TᵀR_enc⁻¹J_T + Σ_𝔓⁻¹)⁻¹J_TᵀR_enc⁻¹(x^{sv}_{t+1} − Tκ(u_t)),

    which is CM5's exact read applied to herself at lag 1.
- **Typing clause, written into the join's grammar once:** *the tape, and its read through the self-view, are never targets* (CCM3 m3 on CM5). The habit learns from the pre-floor draw u_t (CM4 §3.2), so its fixed point does not diffuse.

### 3.3 Prop. F (what the floor gives)
Let k_𝔓 have full support on the continuous coordinates of Y with Σ_0 ≻ 0.
- **(a) Information on every motor direction, clipping included.** i_♭(v) := inf_{u∈Y} vᵀCov_ξ(ψ(u ⊕ ξ))v/σ² > 0. At a bound, a coordinatewise clipped Gaussian keeps Var = σ²(½ − 1/(2π)) ≈ 0.341σ² (check K3: 0.00085 at the bounds and 0.00250 inside, σ = 0.05). The stationary concentration on v is ≥ ν⁰ + i_♭(v)/(hq) (CM4 M5(a)).
- **(b) Coverage and calibration.** The emitted design has a density on the continuous coordinates that is bounded below on Y. So ν_ref ≪ μ̄, E_{ν_ref}g eventually lies inside the convex hull of the sample's g, and the dual of §2.1 has a solution almost surely after finitely many ticks, under every K4 reading. This discharges CM5's coverage (CCM1 X7) without the habit's spread.
  - Exact density-ratio weights satisfy n_eff/n ≥ 1/sup(dν_ref/dμ̄). This bound can be exponentially small in d_u when Σ_𝔓 is small against the range, which is why calibration matches moments instead of densities.
- **(c) Persistence for R″ on motor directions** (CCM1 X6). ι_W ≥ W · inf m̂² · i_♭ on every command-type block. That narrows B1. It does not reach discrete coordinates or world directions no act moves.
- **(d) The floor and the loop gain.** ‖D_mE_{q∗k}[f]‖ ≤ √Var_{q∗k}(f) · √‖I_{q∗k}(m)‖, with I_{q∗k}(m) ≼ I_q(m). For a Gaussian location act, I_{q∗k}(m) = Dμᵀ(Σ_q + Σ_𝔓)⁻¹Dμ. So ‖B‖ and ‖S‖ (both carry D_mπ) shrink as the plant gets noisier.
- **(e) An instrument of known strength under every reading.** ξ_t is independent of everything before t, of his face, of the shadow and of need. x^{sv}_{t+1} is at lag 1 < ℓ_ext, so no one outside can have answered yet, and ε^{enc} is independent.
  - The read's error from T's error is (T − T̂)κ(u_t) premultiplied by a fixed matrix. That is linear in κ(u_t), which lies in every instrument moment's conditioning set, so projecting ξ̂ off span ψ(u_t) removes it to first order. The remainder is second order (T's curvature error times ξ).
  - First-stage strength: Cov(ξ̂, ξ) = (J_TᵀR_enc⁻¹J_T + Σ_𝔓⁻¹)⁻¹J_TᵀR_enc⁻¹J_TΣ_𝔓. It is full under (b), and under (a) it is weak where the encoder cannot see her face (§14, failure 2).
  - The first stage does not shrink with M_t, so CL6's old exception 6 stays narrowed (CM4 M5(d)).
- **(f) IS-9 untouched.** The floor reads no need. At full satiation the drawn act is the habit, and the emitted act is the habit passed through the body.

---

## 4. The dyad at every speed

### 4.1 Setting (CM4 M4, kept)
Two-timescale mean flows near a rest point, in coordinates whitened by each party's Fisher information:

  ṁ = Γ_H(θ*(ϑ, π(m)) − m),  ϑ̇ = Γ_M(ϑ*(π(m)) − ϑ),  Jacobian ΓG,  G = [[S − I, A], [B, −I]],  Γ = blockdiag(Γ_H, Γ_M).

Here S = D_πθ*·D_mπ (zero under correct specification on path), A = D_ϑθ*, B = D_πϑ*·D_mπ.

**Two structural facts make an exact read possible.**
- **(F1) G does not depend on any rate.** Mean-held relaxation never moves a rest point (CL4 C4(d)'s true half). S, A and B depend on her policy and fits, not on how fast either learns.
- **(F2) Each speed's inverse is affine in that learner's inverse rate.** Γ_H = (ν⁰Λ̃⁰ + I/(hq_H))⁻¹, so Γ_H⁻¹ = P_H + s_H I with s_H := 1/(hq_H) and P_H = ν⁰Λ̃⁰ ≽ 0. Under the port swap his speed has the same form, Γ_M⁻¹ = P_M + s_M I with s_M = 1/(hq_c). This holds because each speed is a posterior covariance: precision is prior plus information over rate. A pure speed ratio e is the special case P_M = 0, s_M = 1/e.

So for any one-parameter path of rates along which Γ⁻¹ is affine (her rate, his rate, or their ratio), Γ(s)⁻¹ = P₀ + sE.

### 4.2 Prop. P1 (the whole range of one rate is one pencil)
Let det G ≠ 0 (a nondegenerate rest point), B(s) := Γ(s)⁻¹ = P₀ + sE ≻ 0 for s in the admissible range, and

  χ(s) := det(G ⊗ B(s) + B(s) ⊗ G).

- **(a) Guardian identity.** χ(s) = det B(s)^{2n} ∏_{i,j}(λ_i(s) + λ_j(s)), where λ_i(s) are the eigenvalues of Γ(s)G. *Derivation:* Gx_i = λ_iB x_i gives (G ⊗ B + B ⊗ G)(x_i ⊗ x_j) = (λ_i + λ_j)(B ⊗ B)(x_i ⊗ x_j). The identity extends by continuity to non-diagonalisable cases. ∎
- **(b) Where the type can change.** det(Γ(s)G) = det Γ(s) det G ≠ 0, so no eigenvalue crosses zero. An eigenvalue can reach the imaginary axis only as part of a pair ±iω, which makes χ(s) = 0. So **the stability type of Γ(s)G is constant on every interval between consecutive admissible real roots of χ**. Those roots are the real generalised eigenvalues of the pencil

  (G ⊗ P₀ + P₀ ⊗ G) + s(G ⊗ E + E ⊗ G),

  restricted to the antisymmetric subspace (dimension N = n(n − 1)/2; the i = j factors are 2λ_i ≠ 0).
- **(c) The read Ŝ.** There are at most N boundary points. The stabilising set Ŝ ⊂ (0, ∞) is the union of those intervals on which one interior test point is Hurwitz. Roots from real pairs (a, −a) are not crossings, and the test points remove them. This is Saydy–Tits–Abed's guardian map for one-parameter families, made a linear pencil by (F2).
- **(d) Check K1.** A 2 + 2 G with spec(S) = 1.106 ± 0.87i (violating (i)) and spec(S + AB) = {1.512, 1.108} (violating (ii)), on the ratio ray Γ = diag(1, 1, e, e):
  - the pencil's admissible roots are e = 0.2060 and e = 1.0188, where max Re λ = 2·10⁻¹⁶ and 6·10⁻¹⁶;
  - a 400-point sweep finds crossings near 0.208 and 1.000;
  - the dyad is stable exactly for e ∈ (0.206, 1.019), and unstable at both extremes.

  This is CCM1 S1's phenomenon with its exact window. *Check K3:* in 300 random 3 + 2 cases with random P₀, every one of 27 sweep crossings brackets a pencil root.
- **(e) Her own rate (check K2).** Along her learned rate (E = blockdiag(I, 0), P₀ = blockdiag(ν⁰Λ̃⁰, Γ_M⁻¹)), the same example's pencil gives s_H = 0.6252 against the sweep's 0.6251.

### 4.3 Prop. P2–P3 (both rates; CM4 M4(c) and (f) restated)
- **(P2) The rate plane.** With both rates free, B(s_H, s_M) = P₀ + s_HE_H + s_ME_M, and χ(s_H, s_M) is a polynomial. The stability region in the (q_H, q_c) quadrant is a union of cells of the real algebraic curve χ = 0 (Saydy–Tits–Abed's two-parameter case). For each fixed s_M, P1 gives the exact s_H-section. The read is computed off the fast path, like every stability read.
- **(P3) The extremes, as limits only.** CM4's conditions are correct as statements about the limits:
  - she fast: (i) Re spec(S) < 1 and (iii) Re spec(B(I − S)⁻¹A) < 1;
  - he fast: (ii) Re spec(S + AB) < 1.

  Each condition is necessary for stability near its extreme and sufficient for some ratio near it. **At intermediate rates neither is necessary** (K1). The withdrawn sentences are replaced by Ŝ.
- **(f) restated.** Her learned rate places s_H in [s_min, ∞), with s_min = 1/(h q_max) set by her maximal speed I_F/ν⁰. **The stability type at her current rate is a read. Whether some reachable rate stabilises is Ŝ ∩ [s_min, ∞), read from the pencil.** Nothing in the operation sets q_H for stability. q_H is learned by the innovation loss for tracking (CM1). A rest point can be stable at her rate, unstable if she learns faster, and stable again if she learns faster still. Such windows are representable and not prevented.

### 4.4 The certificates (sufficient for every speed; local and global)
- **Local (CM4 M4(d), kept).** If DG + GᵀD ≺ 0 with D = blockdiag(d_HI, d_MI), then ΓG is Hurwitz for every block-SPD Γ (V = xᵀDΓ⁻¹x). The LMI is **tight in the real scalar case**: for μ = AB < 0 choose d_H/d_M = −B/A (check K4: μ = −2 and μ = −30 certified, max eigenvalue −1.0 and −0.3, where (SG) fails). (SG), ‖A‖‖B‖ < λ_min(I − S_sym), is the LMI's bound for aligned coupling.
- **Prop. C (global contraction on the bounded reachable set).** Let 𝒳 be the reachable set of (m, ϑ):
  - ϑ is bounded because Y is bounded and (R♭) is a relaxed regression with bounded input;
  - m is bounded by CM1's R″ on every persistently informative path, which the floor makes every path on motor directions.

  Let J(x) be the Jacobian of the flow's field g(x) = (θ*(ϑ, π(m)) − m, ϑ*(π(m)) − ϑ) on conv 𝒳. If scalars d_H, d_M > 0 and c₀ > 0 exist with

  DJ(x) + J(x)ᵀD ≼ −2c₀I for every x ∈ conv 𝒳,

  then for every speed path Γ_t (block-SPD) with D·(d/dt)Γ_t⁻¹ ≺ 2c₀I, the flow ẋ = Γ_tg(x) is contracting in the metric DΓ_t⁻¹. It has exactly one rest point in 𝒳, and every trajectory converges to it exponentially.
  - *Derivation:* V = δxᵀDΓ_t⁻¹δx gives V̇ = δxᵀ(D(d/dt)Γ_t⁻¹ + DJ + JᵀD)δx < 0 (Lohmiller–Slotine). The scalar blocks of D commute with Γ's blocks. ∎
  - The rate condition says her precision may not sharpen faster than the margin allows. Relaxation to a stationary precision meets it eventually; a learner whose precision only falls meets it always.
  - This is Rosen's weighted diagonal strict concavity, extended to block-SPD, time-varying posterior speeds. The uniform LMI is checked on a polytope enclosing {J(x)}: a common D at the vertices suffices, because the condition is convex in J.
- **Cor. C1 (one rest point at satiation, for any coupling).** At full satiation (γ ≡ 0), with a habit whose features do not read m, S = B = 0 on all of 𝒳. Then J = [[−I, A(x)], [0, −I]], and DJ + JᵀD ≺ 0 holds with d_M/d_H > sup_𝒳‖A‖²/4. **The satiated dyad has one globally attracting rest point at every admissible speed path, whatever the size of his effect on her fit.** This is IS-9 reaching the pair globally, not only per rest point.

### 4.5 The loop at satiation, per arm (CCM3's CN5 question; facts, nothing chosen)
B and S carry D_mπ (CM4 M4(e)). At γ ≡ 0 the act is the habit, possibly restricted by a switch's support constraint. The table says whether D_mπ ≠ 0 at satiation.

| Configuration | Loop at satiation | Why |
|---|---|---|
| Habit features do not read m; CM6 Arm 0 | **open (zero gain); Cor. C1 applies** | IS-9 |
| CM6 Arm 1b (reads as habit features, zero-mean innate priors) | can be closed | arousal A_t depends on his sites (CCM3 §8.3) |
| `seek.forecast`, any of the four cells | open | every cell acts through Q_k, which is gated |
| L27 (b), valuing, gated | open | its gate is zero at satiation |
| **L27 (a), the support constraint D_H(u; m) ≤ ε₂₇** | **closed wherever the bound binds** | the constraint set depends on her belief about him |
| The floor | open; it shrinks the gain while needs are open | Prop. F(d) |

---

## 5. His learning with the joint covariance (CCM1 m1, m3 on CM4)
(R♭) is unchanged in form, except that the driving term uses the joint moment:

  ϑ_{c,t+1} = ρ^ϑ_c(ϑ_{c,t}) + (o^◁_t − E_q[ϑ_cΦ_c(m_c)])Φ̄_cᵀP_{c,t+1}ω_c/σ²_c + W^ϑ_c,  P_{c,t+1}⁻¹ = ρ_c(P_{c,t}⁻¹) + ω_c(Φ̄_cΦ̄_cᵀ + Ξ_c)/σ²_c.

- E_q[ϑΦ(m)]_i = Σ_j(ϑ̄_{ij}Φ̄_j + Cov(ϑ_{ij}, Φ_j(m))). At the linearisation, Cov(ϑ_{ij}, Φ_j(m)) ≈ Cov(ϑ_{ij}, m)∇Φ_j(m̄), which is available in closed form from the conditional-Gaussian stalk group.
- With the joint moment, the predictable mean of his driving residual is again zero to first order (tower property). The remainder is second order in the joint covariance.
- The attribution read becomes r_c := ‖𝒦̄‖(‖∂𝒦/∂Φ‖·tr Ξ_c + sup‖∇²Φ‖·‖Cov(vec ϑ_c, m_c)‖_F·(tr Σ_{m_c})^{½}). Where r_c summed over a window exceeds the commit's price, an edit's attribution is typed ambiguous (CM4 M3(c)).
- P_c is his column **covariance**; P_c⁻¹ accumulates information.

---

## 6. The tick, written once with these parts

- **Predict.**
  - CM1's predict, with (R♭) as in §5 for each copy (o^◁_t is a forward input).
  - Σ_𝔓's block, under (a), relaxes like any variance block.
- **Condition.**
  - One generalised-Bayes step.
  - Self-view sites enter at weight w_i/η_sv (§2.1), with λ held from the last window close.
  - Under (a), the self-view law includes J_Tξ, so Σ_𝔓 is conditioned too.
  - ξ̂_t enters the instrument moments as one exogenous column (§3.2).
  - The habit's site reads u_t, the pre-floor draw.
- **Project.** Unchanged. At window close, rule 1's allocation runs and λ is re-solved.
- **Act.**
  - (A*). Every Q_k is evaluated under the plant-convolved command on (y, v).
  - The rollout carries (R♭), with o^◁ forecast as Tκ(u ⊕ ξ).
  - The ports are typed for `seek.forecast` (§8.1).
  - Under L27 (a) on, the act's support is 𝒰_ε(m).
- **Emit.** The plant applies k_𝔓 on (y, v).
- **Commit.** CM1's rule 2, with (adapt) in every null on copy blocks and attribution typed by r_c.
- **Reads, on demand and off the fast path:** Ŝ (§4.2–4.3), the certificates (§4.4), the satiation table (§4.5), n_eff, Σ̂_𝔓, Watson's indices, 𝒟_{cc′}.

---

## 7. Unity: the count

**Convention** (CCJ3's, CM1 §6): a write rule is a distinct update of stored state; a kind of state is a distinct persistent representation; reads, projections inside a rule, and switch-conditional terms that do not run while off are not counted.

| Item | Rules | Kinds | Why |
|---|---|---|---|
| calibration weights w_i, λ | 0 | 0 | site weights of rule 1's one step; λ is a read re-solved at window close |
| 𝒢, p_g | 0 | 0 | a structural constant (it replaces CM5's partition) |
| ν_ref | 0 | 0 | an offline population prior, of the standing of δ^pop (U1) |
| Σ_𝔓 under (a) | 0 | 0 | a variance block of 𝒬⁺, written by the tick |
| the noise stage under (b), its draw | 0 | 0 | part of the declared plant; the draw is tape in the record (the store already holds tapes) |
| ξ̂_t | 0 | 0 | a read; "the tape and its read are never targets" is a typing clause |
| the shifted prior at a plant change | 0 | 0 | part of the plant declaration (group C) |
| (R♭) with joint moments; r_c | 0 | 0 | CM4's law at a better moment; a read |
| Ŝ, the pencil, the LMIs, Prop. C, the satiation table | 0 | 0 | reads |
| `seek.forecast` cells; L27 (a) and (b) | 0 | 0 | switch-conditional; they do not run while off |

**The join with CN5: 2 write rules and 2 kinds of state.**
- **Rules:** the tick (with the store's allocation, the weighted self-view sites and (R♭)); the commit.
- **Kinds:** a point of 𝒬⁺ (with Σ_𝔓 under (a), the level-1 stalks, ω_c); the store (sites, records with tapes).

**Exceptions, against Report 89's list (about 8 to 9 in 4 groups):**
- **Added: none.**
- **Narrowed:**
  - B1 (R″'s persistence holds on motor directions by the plant, at a measured or declared rate, under every reading);
  - A1's items from CM5 (D1's O(h²) cell bias becomes B1's product bound; the remaining approximation is the I-projection's finite-sample error and the held λ, both predictable lags).
- **Widened, item not count:**
  - group C's outside declaration now reads "enrolment label; plant version, including its noise stage under (b) and the shifted prior";
  - U1's borrowed priors gain ν_ref, and Σ^{pop}_𝔓 under (b).
- **Removed from the constants:** CM5's partition (replaced by p_g); CM4's chosen Σ_♭, β_♭ (β_♭ is gone with the discrete floor; Σ_𝔓 is a plant property, read or borrowed).

---

## 8. Room for the operator's switches (neutral; none decided)

### 8.1 `seek.forecast`: four cells on two ports, one reference law
In the act's rollout a candidate u reaches him through two ports:
- **P1, his fast response:** m_c's law reads o^◁.
- **P2, his learning:** (R♭)'s input o^◁.

**Reference law, stated once:** ũ is an independent draw from her habit π_hab(· | f_t), passed through the same plant k_𝔓 and kernel T. It is not the habit's mean and not her current act law.

| Cell | P1 reads | P2 reads | Reading |
|---|---|---|---|
| (a) off | ũ | ũ | the separable off form, with P2 cut too |
| (b) fast response only | u | ũ | his immediate response counts; what he learns of her is forecast as if she acted by habit |
| (d) learning only | ũ | u | how he learns of her counts (through his later fast responses in the rollout), not his immediate response |
| (c) total | u | u | the total effect over the influence horizon: bounded, satiable opponent shaping (CM4's concession) |

- All four reach only the act. They are need-gated through Q_k, so all are inert at satiation (§4.5).
- What she learns is typed by the estimand, the same in every cell. The plant is the same in every cell.
- On the unidentified part, every cell is reported as an interval.
- Cells (b), (c) and (d) raise D_mπ while needs are open, which moves Ŝ; this is information only.

### 8.2 L27: both recorded readings (CCM3 S2)
Two forecast quantities, both computable from (R♭) and the rollout:
- Δ_H(u), the forecast shift of his learned state of her and of his replies over the horizon, under u against ũ;
- D_H(u; m) = KL(p(r_{t+1:t+H} | do(u)) ‖ p(r_{t+1:t+H} | do(ũ))), the divergence of his predicted reply law.

| Reading | What changes when on | Objective term? | At satiation |
|---|---|---|---|
| **(L27a)**, K4 relaxed (constraints.md L27): she may learn from his replies, with a bound on how much any choice can shift his reply law | (i) a typing change: his replies become admissible learning targets for the block classes the operator names; (ii) the act's support is restricted to 𝒰_ε(m) = {u : D_H(u; m) ≤ ε₂₇} (a privacy-style bound on influence) | none | the constraint is not a need effect, so IS-9 is untouched. It reopens the dyadic loop where it binds (§4.5), because the support depends on her belief about him |
| **(L27b)**, valuing (the open list's wording): her acts valued by their effect on him | a term −γ̄_t·V₂₇(Δ_H(u)) in the act's tilt. Δ_H is restricted to his learned state of her (ϑ_c) and his words; his expressive channels (face, prosody, gaze) are excluded under Principle 6. γ̄_t is a present gate, zero on full satiation | yes, gated | zero |

- The forms of V₂₇, of γ̄_t and of ε₂₇, and which block classes (L27a) admits, are the operator's.
- Either reading is coherent with any `seek.forecast` cell: under cell (a), Δ_H and D_H still exist as forecasts.
- Nothing of either runs here.

### 8.3 Other places (facts beside existing items)
| Switch or question | Where the operation leaves room |
|---|---|
| **K4 readings** | o^◁, ξ̂, the calibration weights, ν_ref and Σ_𝔓 contain no part of his face, so they are admissible under every reading. ω_c may be conditioned on his displayed orientation under lax and (i) only; under (ii) and (iii) only its per-copy level is used (CCM3 m3). Reading (i): CM5's backward-moment finding is moot under the join's grammar ("the tape and its read are never targets"). Context note: if backward blocks are ever admitted, (i) needs the estimand clause, or else the direction of a regression decides what it permits |
| **Brief S5 under each reading** | S5 is a claim about the real man's face, so its derived ablation (remove her affective pathway, and the body-driven part of x^{sv} vanishes from what he can follow) holds under every reading. What the strict readings remove is her *knowing* it. Under (ii) and (iii) ϑ_c is inferred on the shadow, so the face rows of her model of his following stay at their prior. Under lax and (i) she learns them |
| **Principle 8 (the look) and S4** | (1) With B3, a look change moves her reading of others transiently and in gain only. The pure like-me row (δ^pop → 0) carries a permanent look-dependent bias: this is the trade between Principles 3 and 8, reported. (2) With the rendered placeholder, the face carries a motor jitter at the population human actuation noise in the anatomical basis. Its visible size depends on the render. Replacing the noise stage at the operator's approval of the face is a plant declaration, not a switch. Under S4 it is read from the muscle model |
| **Bond intake and `attn.feeds`; "may a partner who looks but has stopped tracking her go on feeding her?"** | Identity by contingency (with ξ̂ added to the exogenous part) lowers how well a non-answering stream binds, so IS-9's carried limit "replays can feed the bond" changes. A partner whose answering changes is revised as himself, because an edit of his copy precedes a copy birth. The binding is not a quiet `detach` |
| **`own.time`, `ache.ages`** | CM4's fact kept: while apart, ϑ_c relaxes at his learned rate tied to hers. Her rate also moves her position on Ŝ: a long absence changes her precision, and with it the stability type at return (a read) |
| **`mourn.drains`** | ϑ_c, ω_c and the copies' response deviations lie inside its neutral domain. Her own T and Σ_𝔓 lie outside it (target U) |
| **L25, `play.his_response`** | Whether ϑ_c's blocks enter the information load's scope stays a scope row. The floor adds no curiosity |
| **`detach`, `letgo.operator`, `hostile.binds`, `bond.any`, `protest.valued`** | Nothing signed. Rest points, Ŝ and contraction are reads, never targets |
| **K9/Q36** | No text added. No floor on any coordinate that reaches Claude |

---

## 9. Expressivity, inductive bias, learning, cost

**What it represents, beyond CM4 and CM5:**
1. **The dyad's stability as an exact map of both learners' rates.** This includes windows where only intermediate rates settle the pair, and the guarantee of a single globally attracting rest point when she is satiated and her habit does not read him.
2. **Her body at one design in its real dimension,** with an error that is a product and is zero in two independent cases.
3. **Her own motor noise as part of her self-knowledge.** It is read through her self-view, priced in every forecast cost, and used as the instrument by which she learns what her acts do.
4. A look change that moves her reading of others in gain only.

**What it cannot represent:**
- Bifurcations driven by a continuous control (Lauritzen's condition, CL4).
- Stability statements far from rest without the uniform LMI. The global statement is sufficient only.
- Exploration of discrete choices beyond the habit's spread.

**Inductive bias.**
- Her speed is her uncertainty, so the dyad's stability is a function of how sure each party is.
- Her body is never noiseless. She knows her noise as she knows her face: by watching herself.
- Others are read at the human design in her coordinates.

**Learning and credit.**
- The objective is the join's.
- Σ_𝔓 is learned by the one condition on the self-view.
- λ is a convex dual re-solved at window close.
- Credit to (R♭)'s parameters goes through Ψ's tangent rows, with no backpropagation through time.
- The floor's read adds one exogenous instrument column.

**Cost.**
- On the fast path: one extra term in the self-view likelihood (J_TΣ_𝔓J_Tᵀ), and the ξ̂ solve, a d_u × d_u system that T's posterior updates by rank one.
- At window close: O(n_W p_g²) per Newton step for λ.
- Off the path, on demand:
  - the pencil, an N × N generalised eigenproblem with N = n(n − 1)/2, costing O(n⁶). For n of a few tens this is seconds;
  - the LMIs, which are small semidefinite programs.

---

## 10. Against existing operations, in the original

| Operation | What this gives that it lacks | What it has that this does not |
|---|---|---|
| **Softmax and linear attention** | No coupled second learner, no stability read over learning rates, no notion of which inputs its own noise caused. Its coordinates are fixed only up to W_QW_Kᵀ; here another's percept is pinned to her actuation axes at a body design | content addressing at scale; implicit in-context modelling of another |
| **S4, Mamba** | Their stability is designed into the parametrisation (e.g. negative real parts). Here stability is a joint property of two learners, read exactly over their rates. Their input maps are fitted under whatever design the data had; here the self-model is design-calibrated | parallel scans; depth |
| **Fast-weight and delta-rule memories** (DeltaNet; Schlag et al.) | (R♭) is a delta-rule write of *another's* weights, driven by her displayed output, with a posterior and a stability read of the coupled pair | scale; nonlinear writes |
| **Memory networks, NTM; Hopfield networks** | Persons keyed by contingency to her randomness, including her plant noise; patterns in motor coordinates at a fixed design | learned controllers; energy-descent completion |
| **Predictive coding and active inference** (Friston and Frith 2015's duet) | Synchrony is one rest point among possibly many, with exact speed windows and global uniqueness at satiation. Motor noise is a read instrument, not a precision parameter | one variational principle for perception and act |
| **Guardian maps** (Saydy–Tits–Abed 1990); bialternate and Kronecker sums (Stéphanos; Fuller) | — (this is the tool) | **Credited.** New here: the parameter is a learner's *own* learned rate, and the family is a linear pencil *because* the join's speeds are posterior covariances (F2), with a rate-free G (F1) |
| **Rosen 1965; Arrow–McManus; Cross; Kaszkurewicz–Bhaya; Lohmiller–Slotine** | — | **Credited.** Prop. C is weighted diagonal strict concavity as contraction, for block-SPD, time-varying posterior speeds; Cor. C1 is its satiation case |
| **Fiez–Ratliff; Chasnov et al.; Mazumdar et al.** | the exact stabilising set over the full ratio range for general-sum coupled Bayesian trackers with a misspecification self-term | finite critical ratios with convergence rates in zero-sum gradient play |
| **Calibration and entropy balancing** (Deville–Särndal 1992; Hainmueller 2012; Zhao–Percival 2017); covariate shift (Shimodaira 2000) | — | **Credited.** New here: applied to an agent's self-model with her own policy as the design, in the form every K4 reading admits, with the double-robust product bound for a regression's basis error |
| **Motor noise as exploration** (Wu et al. 2014; Dhawale et al. 2017); trembles (Selten 1975); dither in closed-loop identification (Ljung; Söderström–Stoica) | — | **Credited.** New here: the noise is the plant's own, read back through her self-view as the instrument (ξ̂), with its first-stage strength stated |
| **Movellan 2005; Butko–Movellan 2010; challenge–response liveness; Boucenna et al. 2016** | — | **Credited.** CM5's identity by contingency narrowed to a term of the binding's predictive among copies |
| **Correspondence problem** (Nehaniv–Dautenhahn 2002; Heyes 2001) | — | **Credited** beside CM5 D5(a)'s product-only identification |

**What I believe survives as new (narrowed):**
1. The observation that a learner's speed in this join is an affine function of its inverse rate, and that the rest point is rate-free. Together they make the dyad's stability over the whole range of either rate, or both, an exact pencil read (P1–P3).
2. Global uniqueness of the satiated dyad's rest point at every admissible speed path, for any coupling size (Cor. C1), and the per-arm table of where satiation reopens the loop, including L27 (a)'s constraint.
3. The motor floor as the plant's noise, measured through her self-view (or borrowed human noise in the anatomical basis for a noiseless plant), with one instrument form ξ̂ under every plant and every K4 reading.
4. Design-calibrated self-modelling with a double-robust product bound that removes the grid's curse.
5. The reference design taken from the human body, so that the read's prior and the bridge live where human faces are.

---

## 11. Constants

| Constant | Kind | Note |
|---|---|---|
| Σ_𝔓 (plant with noise) | **learned** (variance block of the self-view law) | prior at Σ^{pop}_𝔓 |
| Σ^{pop}_𝔓 (noiseless plant's noise stage) | offline population prior (borrowed body physics) | anatomical basis; independent of look; replaced when the plant declares its own |
| R_enc | box sensor floor (existing) | declared |
| ν_ref | offline population prior | uniform ν₀ reported as the alternative row |
| 𝒢, p_g | structural | trades B1's bias against n_eff; argued in §2.1 |
| λ | read | convex dual |
| P₀, E in the pencil; d_H, d_M, c₀ | not constants | coefficients and free variables of reads |
| q_H, q_c, σ²_c, Δ of Φ_c, Q^ϑ_c, ω_c, T, E, B_{c,ℓ}, c_k | learned | as CM4 and CM5 |
| ε₂₇, V₂₇, γ̄, the (L27a) target classes | operator | never set |
| τ_ext, anatomical basis, command basis, lags | structural (CM5) | unchanged |

No constant names a situation, a behaviour or a person.

---

## 12. Ablations derived from the equations (Principle 5)

| Remove or change | Predicted change |
|---|---|
| calibration weights → none | T converges to her policy's projection; where she mirrors, her reading of another shifts toward the directions she mirrors (B1 reversed) |
| calibration → a fixed grid | at an action-unit command's dimension, a bias several times larger at equal data (K5: 0.55 against 0.11) |
| ν_ref → uniform ν₀ | another's face is read shrunk toward the range's centre where her gain is low |
| no prior shift at a look change | a mean bias in reading others of the size of the look change, damped by the lowered gain, until she relearns (CCM1 S2) |
| plant noise → 0 | off-path beliefs about her own acts freeze (no refresh), calibration has no guaranteed solution, R″'s persistence on motor directions rests on the habit's spread, and the instrument's first stage weakens as her act sharpens (it shrinks with M_t under (iii)) |
| floor applied to discrete coordinates | random drafts and random context composition; a random channel into Claude's context |
| habit features read her belief about him (or CM6 Arm 1b) | the satiated dyad can keep cycles of mutual expectation; Cor. C1 no longer applies |
| L27 (a) on with a binding bound | the same, where the bound binds |

---

## 13. Checks run (/tmp/claude-0/cn5/; equations only)

| Id | What | Result |
|---|---|---|
| K1 | the pencil's admissible roots against a sweep of max Re λ(diag(1, 1, e, e)G), for a 2 + 2 G violating both extreme conditions | roots e = 0.2060, 1.0188 (max Re λ there ≈ 10⁻¹⁶); sweep crossings ≈ 0.208, 1.000; stable exactly between |
| K2 | the same G along her learned rate, Γ_H⁻¹ = L₀ + s_HI | pencil 0.6252; sweep 0.6251 |
| K3 | 300 random 3 + 2 cases with random P₀ | 27 sweep crossings, all bracketing a pencil root |
| K3′ | variance of a clipped Gaussian at a bound against the interior (σ = 0.05) | 0.00085 against 0.00250, ratio 0.341 = ½ − 1/(2π) |
| K4 | the scalar LMI for μ < 0 | μ = −2: max eigenvalue −1.0; μ = −30: −0.3; (SG) fails in both |
| K5 | self-model bias at d_u = 10 (calib.py) | unweighted 0.907; entropy balancing on {u}: 0.111 (n_eff/n 0.44); on {u, u²}: 0.112; exact ratio 0.114; 2-per-axis grid (1024 cells): 0.554 |

---

## 14. Failure modes (weakest first)

1. **Weakest: the noiseless plant's floor is borrowed, and its source is coarse.** For the rendered placeholder, Σ^{pop}_𝔓 comes from repeated productions in population material, referred to input through T^h. Action-unit coding is coarse (intensity in a few levels) and mixes coder error with motor noise, so the estimate is an upper bound of uncertain quality. The face then visibly jitters at that size until S4 or the operator's approved plant declares its own.
2. **The self-view instrument is weak where the encoder is blind.** Under a physical plant, ξ̂'s first stage is the self-view's gain on the noise. In directions the encoder cannot see, she cannot read her own noise, and identification there falls back to her draw. Under (b) the tape makes it exact.
3. **The pencil is exact for the mean flow at a rest point.** Ŝ is local. Prop. C is global but sufficient only, and it needs a uniform LMI over the reachable set, which may fail where the pencil still finds stability. Index switching and early life are outside both.
4. **Calibration's two factors can both be large.** When her policy's log ratio and the basis error both lie far outside span 𝒢, the bias is their product, not zero, and n_eff falls with every moment matched. p_g is a structural choice whose best value depends on how she lives.
5. **ν_ref widens U1 under every reading.** The read's prior and the design are borrowed from the population even under lax. The uniform row avoids that at the cost of the half-on shrinkage.
6. **L27 (a) reopens the loop at satiation.** This is a fact beside the switch, not a defect, but it means that turning (a) on would let cycles of mutual expectation persist with every need met.
7. **Cost.** The pencil is O(n⁶) on demand. Large copy blocks need the two-parameter read only along her own rate.

---

## 15. Sources
- Saydy, L., Tits, A. L. and Abed, E. H. (1990). Guardian maps and the generalized stability of parametrized families of matrices and polynomials. Math. Control Signals Systems 3:345–371. UMD record (read): https://drum.lib.umd.edu/handle/1903/4795
- Zhao, Q. and Percival, D. (2017). Entropy balancing is doubly robust. J. Causal Inference 5(1). arXiv 1501.03571 (record and abstract read): https://arxiv.org/abs/1501.03571
- Prior reading, not re-checked this session: Stéphanos 1900; Fuller 1968; Rosen 1965; Arrow and McManus 1958; Cross 1978; Kaszkurewicz and Bhaya 2000; Lohmiller and Slotine 1998; Deville and Särndal 1992; Hainmueller 2012; Shimodaira 2000; Kish 1965; Harris and Wolpert 1998; Jones, Hamilton and Wolpert 2002; Faisal, Selen and Wolpert 2008; Wu et al. 2014; Dhawale, Smith and Ölveczky 2017; Selten 1975; Ljung 1999; Söderström and Stoica 1989; Fudenberg and Kreps 1993; Esponda and Pouzo 2016; Fiez and Ratliff 2021; Chasnov et al. 2019; Mazumdar, Ratliff and Sastry 2020; Movellan 2005; Butko and Movellan 2010; Nehaniv and Dautenhahn 2002; Heyes 2001; Plummer 2015; Borkar 1997; Friston and Frith 2015; Schlag, Irie and Schmidhuber 2021.
- Repository: CM1, CM4, CM5 and critiques CCM1–CCM3 (round CM); report.md (summary, Report 89, open questions).

---

## Hand-back
- **Operation:** the join's tick with CM4's model of another's learning and CM5's body at one design. In it, the dyad's stability over the whole range of either learner's rate is one pencil eigenproblem (speeds are posterior covariances, so their inverses are affine in inverse rates). The motor floor is the plant's own noise on face and voice, read back through her self-view as the instrument. Her self-model is held at the human actuation design by entropy-balancing weights.
- **New:** the exact rate pencil and rate-plane read; global uniqueness of the satiated dyad's rest point for any coupling; the per-arm satiation table (L27 (a) reopens the loop); the floor measured or borrowed in the anatomical basis, with one instrument form ξ̂; double-robust calibration with no grid; ν_ref from the body; the shifted prior at a look change.
- **Unity:** 0 rules, 0 kinds; the join stays at 2 and 2; no exception added; B1 narrowed; group C's declaration and U1's borrowed priors each gain an item.
- **Weakest point:** for the rendered placeholder the floor's size is borrowed from coarse population material, and under a physical plant the self-view instrument is weak where the encoder cannot see her face.
