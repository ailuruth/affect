# Critic CCEH1, round EH: mathematics and depth

Critic CCEH1, 2026-12-21. This review covers EH1–EH6 against op-round-EH/00-brief.md (its Critique section followed as written) and the operator decision of 2026-12-21: at most three equations; learned, not derived; trained end to end on real interaction data; no named situations or behaviours; every objection with a repair. I read the decision, the EH brief, all six EH files, CCEG1 in full (and its token convention), the EG parents where the EH files change them (EG1 hosted settings, EG2 lines and where-list, EG3 §5 and its A row, EG4 lines, EG5 lines), and the top of report.md.

**My angle.** I re-derive the equations, check identities and nestings, and place each operation against attention, SSMs, linear attention and fast weights, gated cells, memory networks, Kalman/Bayesian fast weights, latent-cause and changepoint models, volatility filters, and TD and successor models.

**Method and limits.**
- Every identity marked ✓ was re-derived by hand in this review.
- Private algebra checks in /tmp/claude-0/CCEH1/ are **not evidence**:
  - len.py, len2.py: CCEG1's token script, unchanged, run over every EG and EH display line;
  - j10.py, j10b.py, j10c.py: the J = 10 certainty increment against a 50-digit reference (mpmath), with two dominant writers sharing a slot (EH1-S1 below), and the guarded repair;
  - zf_ar.py: the exact mean of EH4's z_f² under AR(1) features with an oracle predictor (EH4-S1 below);
  - an inline quadrature of c_ℓ (dilute closed form; Student-t centre by adaptive quadrature against 32- and 64-point Gauss–Hermite).
- **From memory, and said so where used:** Opper 1998 (Bayesian on-line learning by assumed-density filtering); Minka 2001 (expectation propagation); Fox, Sudderth, Jordan and Willsky 2011 (sticky HDP-HMM); Gershman, Norman and Niv 2015 (latent causes in RL); Geist and Pietquin 2010 (KTD); Huber 1964/1981 (Proposal 2); the EI field sources named in that section. No web pages were read this round; nothing below rests on a quotation.

---

## Equation count first (one footing), and longer or shorter

**Convention.** CCEB1's, as kept through CCEG1: one rule on a stacked state counts once; a recurrence, or a selection that changes state, is an equation; a ring buffer, a cumulative sum, a histogram count and a stated MLP are primitives; a per-setting table of closed forms counts as part of its line. **One new ruling (c_ℓ):** the level-consistent centre is a per-level constant table, so it counts as part of the line that uses it (about 16 tokens), wherever it is written. EH5 writes it inline; EH1 and EH4 put it in the where-list. I count it in all three, so the three files are comparable.

**One token footing.** CCEG1's len.py, unchanged, over every display line of EG1–EG5 and EH1–EH5 (len2.py prints per line). Ratios to the parent are the comparable quantity.

| Design | Count | Parent | Designer's figure | Common footing (this review) | Serious | Minor | Out? |
|---|---|---|---|---|---|---|---|
| **EH1** code base v3 | **3 per setting** (S, C, cause, vol, td, td-C, **vol × td** new) | EG1 | S, C identical; cause +10 %, vol +4 %; all shared sets +2.3 % | **S 273 = 273; C 354 = 354** (identical). cause 300 vs 278 (+8 %; +4.5 % vs EG2's 287). vol 278 vs 278, **+6 % with c_ℓ counted**. td 257 =, td-C 193 =. vol × td 297, new (+13 % vs EG3-A's displayed 263; ≈ +2 % with EG3's A table row). Shared blocks 1,499 vs 1,477, **+1.5 %** | 1 | 4 | no |
| **EH2** causes, safe and scale-free | **3** (λ table, η, read) | EG2 | +1.7 % (292/287) | **+1.7 %** (292/287) ✓ | 0 | 3 | no |
| **EH3** causes of discounted futures | **3** (a is a function; η; read) | shorter of EG2 (287) and EG3-C (223 displayed, 262 with its table) = **EG3-C** | +14 % (with table), +34 % (displayed) | **299: +14 % vs EG3-C with its table, +34 % vs its displayed lines; +4 % vs EG2** ✓ | 1 | 3 | no |
| **EH4** TD on the lived part | **3 per setting** (C, V, A) | EG3 | 0 %; (2A) +1 token | C 223 =, V 253 = (identical); **A 264 vs 263, +6 % with c_ℓ counted** | 1 | 3 | no |
| **EH5** changeability and precision | **3 per family and arm** (V; P count, kdn, fwd) | EG4; EG5 | V +5.9 %; P count 0, kdn 0, fwd +7.1 % vs kdn | **V 287 vs 271, +5.9 %**; P count 298 =, kdn 295 =; **fwd 316, +7.1 %** vs kdn ✓ | 0 | 4 | no |
| **EH6** harness v7 | exempt | EG6 | — | — | 0 | 3 | — |

**Verdicts on the count.**
- **None is out.** Every operation is three lines per setting.
- **None is shorter than its parent.** The lines EG1 owns (S, C, read) and EG3's C and V lines are identical token for token, and EH5's two old P arms are identical. That is the strongest possible result for a deepening round whose repairs are numerical and statistical.
- **Longer:** EH3 (+14 % against its shorter parent: the price of the join, all from EG2's side); EH1's hosted cause (+8 % vs EG1's interim, +4.5 % vs EG2); the c_ℓ-bearing sets (EH5-V, EH4-A, EH1-vol: ≈ +6 % each); EH5's new forward-KL arm (+7 %).
- **EH4's "+1 token" is a convention artefact.** c_ℓ is a per-level table (dilute closed form; learned quadrature). Counted as EH5 counts it, EH4-A is +6 %, like EH5-V. No conclusion changes.
- **EH2's log carry: one equation.** log softmax(λ + ℓ) = log(softmax(log a + ℓ)) exactly; the same recursion in its natural coordinate, already one of the three lines ✓.
- **EH3's line (1): a function, evaluated three times** (filing, the bootstrap q̄, the read q). Like attention's softmax used at two layers, three evaluations of one stated function are one equation ✓. Under `target = lived` (the EG2 corner) it becomes EH2's recurrence; still 3 per setting.
- **Trackers as state without gradient (EH1 where-list 6; EH4, EH5): count stays 3, with conditions.** The update is a histogram count (a listed primitive), no learned parameter enters it, it carries no gradient, and its output enters the lines only as a rank threshold. Under those four conditions it is a primitive like EG5's γ̄, and the count is 3. **If a later file gives the tracker a learned parameter, or uses its output as a continuous normaliser inside a line, it becomes a fourth recurrence**, unless written as a no-gradient ratio of linear running sums (the brief's "linear recurrence" primitive, which is what my EH4 repair below uses).
- **EH5's key-only ring with `searchsorted`:** a ring of cumulative sums and a rank over it, all primitives; τ is stored per record without gradient ✓. Count 3.

---

## EH1: the map code base v3, frozen

### Strongest form

**One frozen code base on which every family of the competition is a three-line setting, with the lines EG1 owns unchanged token for token and every numerical defect the EG critics found removed or bounded.** Re-derived:

- **The fp32-built B is the defect, and its scale is as stated.** With Bp = B(1 + e), one dominant writer and b′ = 0: 1 − Σ̄_j q̃ = (1 + πΣ̄a²e)/(1 + πΣ̄a²(1 + e)), so the increment is off by ≈ 1 + πΣ̄a²e ✓. EH1's own table (negative in 105 of 300 cases at 10⁸) matches CCEG1's estimate.
- **Identity 10 (the exclusive Cauchy–Binet sum by additions only)** ✓: S_j = Σ_{l<j} r_l + Σ_{k>j} R_k + Σ_{k<j} U_{k,j+1} partitions the pairs {k < l; k, l ≠ j} into (l < j), (k > j) and (k < j < l). Every term is a sum of non-negative squares. It removes the cancellation of "total minus pairs with j".
- **Identity 11 (tiny writers at first order)** ✓: G = Π − ΠBΠ + O(π³), so G_ii = π_i + O(π_i²) and ∂G_ii/∂π_i → 1. No reciprocal of a tiny π is formed.
- **Identity 13 (td_evidence's clock)** ✓, re-derived again: for i.i.d. f, Var(return) = (1 − γ)/(1 + γ)·Var f, so the fresh part's variance (1 − γ)²Var f = (1 − γ²)V* ✓; π = (1 − γ)/ω accrues 1/ω per τ_h ✓.
- **Identity 14 (c_ℓ)** ✓: (ςZ)² = min(Z², ℓ²); E = (2Φ(ℓ) − 1) − 2ℓφ(ℓ) + 2ℓ²(1 − Φ(ℓ)) = 0.92054 at ℓ = 2, 0.99988 at 4, 1 − 3·10⁻¹⁴ at 8 (my quadrature agrees).
- **Birth context at closing.** G1 holds live exactly: with frozen weights the recomputed logits equal the stored ones. The repair gives the far-bin heads gradient on the 60 % of streams where EG1's had none.
- **vol × td is three assignments** (M, A, read) ✓. A replaces V.

**Against the originals.** (1C) remains Longhorn's proximal step for J writers in a carried diagonal metric; (2C) is the forward-KL (moment-matched) marginal, which EH5 now confirms is the J = 1 kinship with its arm F.

### Serious objection

**EH1-S1. fp64 is necessary but not sufficient at J > 2: two dominant writers on one slot next to a held or very certain slot still give a wrong, sometimes negative, increment. Identity 9's bound omits the condition number.**

*What identity 9 claims.* "The residual relative error is about 10⁻¹⁶ · πΣ̄ · cond(I + ΠB), which is ≤ 10⁻⁷ at 10⁸." That holds only if cond(I + ΠB) ≈ 1. The subtraction 1 − Σ̄_j q_j has size 1/(1 + Σ̄_j x_j); q_j carries the solve's forward error ε·cond; so the relative error of the increment is ≈ ε · cond(I + ΠB) · (1 + Σ̄_j x_j). With **one** dominant writer, cond multiplies nothing along the relevant direction (EH1's checks). With **two** dominant writers whose keys load on the same slot, B restricted to them is nearly rank one and cond(I + ΠB) ≈ πΣ̄. The two factors then multiply to ε(πΣ̄)².

*Private check (j10b.py; not evidence).* J = 10, 16 slots; writers 0 and 1 both put weight w and 1 − w on slot 0 and slot 1 (keys 10⁻² apart), slot 1 held (Σ̄ = 0); B built in fp64 from fp64 inputs exactly as EH1 specifies; reference by a 50-digit leave-one-out solve:

| πΣ̄a² per dominant writer | q/(1 − Σ̄q), fp64 (EH1 as specified) | negative increments | direct leave-one-out solve, fp64 |
|---|---|---|---|
| 10⁶, slot 1 held | 2.4·10⁻⁴ | 0 / 40 | 2·10⁻¹⁶ |
| 10⁸, slot 1 held | **31×** | **13 / 40** | 2·10⁻¹⁶ |
| 10⁸, no held slot | 6·10⁻⁷ | 0 | 7·10⁻⁸ |

*Why it matters.* Two replayed kept moments with similar keys, closing on one row in one step beside a held slot, is the keep-and-hold regime itself (the store's replays are drawn because they resemble the present). T26″ at 10⁻⁶ would also fail at 10⁶ in this configuration, so phase 0 could pass or fail depending on its random cases.

*Repair (no line added; about ten code lines).* Line (2C) as displayed **is** the leave-one-out form. Compute it directly where the subtraction is ill-posed:
- for every (row, slot j) with Σ̄_j q_j > 0.99, solve x_j = a_jᵀ(I + ΠB^{(−j)})⁻¹Π a_j in fp64 (B^{(−j)} = B − Σ̄_j a_j a_jᵀ formed from the same fp64 inputs, or rebuilt with Σ̄_j = 0), batched over the flagged pairs;
- elsewhere keep q/(1 − Σ̄_j q).
- Private check (j10c.py): worst relative error 6·10⁻¹⁵ (held) and 5·10⁻⁸ (no held slot) at every πΣ̄ ∈ {10⁴, 10⁶, 10⁸}.
- Cost: the flag fires only where one slot's variance shrinks 100× in one step; at most s ≤ 16 extra J × J solves on such rows; negligible against the LU.
- **T26‴:** two dominant writers with fractional, nearly parallel keys beside a held slot, πΣ̄ ∈ {10⁶, 10⁸}, against a 50-digit reference, tolerance 10⁻⁸. **Identity 9 restated:** relative error ≲ ε·cond(I + ΠB)·(1 + Σ̄_j x_j), with the guard bounding it.

### Minor objections

- **EH1-m1. T49′'s "bit for bit" needs the birth logits computed from the fp16-cast context.** The record stores c in fp16; if birth computed its logits from the fp32 c, the recomputed logits differ by ~10⁻³ relative, and live parity fails. *Repair:* cast c to fp16 before the birth heads (one line), so stored and recomputed logits are the same function of the same numbers.
- **EH1-m2. Recomputing at closing creates an O(learning-rate) train-time dependence of a moment's far-bin weight on its own earlier bins.** Between birth and the bin-6 closing (a later chunk) an optimiser step uses gradients that include this moment's bins 0–5 targets. So in training the bin-6 weight logit is a function of parameters that saw part of the moment's future. Live it is exact (frozen weights), and the magnitude is one step of one stream's gradient. *Repair:* state it in G1's column as "live exact; training O(lr/B)"; T40′ reports the logit change across one optimiser step with the moment's own loss terms masked against unmasked (a code test).
- **EH1-m3. vol × td has two where-lists in the round, and both read the whole TD residual.**
  - EH1: Z = (y − M̄_j)√((1 − κ)π), π = m ⊘ ((1 − γ²)ω) (EG3-A's), `floor_𝒜`, ς in the bracket. EH4-A: noise s^A = (1 − γ²)ω + γ²Ŝ^A(k_t), `clip_𝒜`, ς̃ read on Z, and `W.gain` says π = `td_evidence` (with φ^TD) for every setting. These are different operations: X = e^{A}Δtπ differs by up to 1/((1 − γ)(1 − γ²)) ≈ 10⁷ on the slowest row.
  - Both centre a bracket on the **whole** per-entry error, which on slow rows carries successor dispersion (EH4 §7's own 10²–10³), and TT33 tests only an i.i.d. stream.
  - Level 3 also lacks an evidence clock: successive TD targets share their bootstrap, so A receives ≈ 1/(1 − γ) correlated brackets per independent return, and κ ≈ 1 on slow rows does not damp them.
  - *Repair:* one vol × td where-list, owned by EH4 and imported verbatim by EH1 (a single module, as `td_evidence` is); X's π without φ^TD (the HGF gain is a steady state, not an accumulator) and the bracket's step multiplied by φ^TD (the level-3 clock), or μ initialised ∝ (1 − γ_h); TT33 extended to the switching-key case of TT31.
- **EH1-m4. The learned-level centre is "without gradient" here, "differentiable in ν" in EH4, EH5 and EH6, and computed by 32 points in EH4 and EH6 but 64 in EH5.** At ν = 1 the 32-point value is 0.6236 against 0.6227 (my adaptive quadrature; EH5's 64-point value agrees), so two modules would disagree by 10⁻³. *Repair:* one `vol_centre` (EH5's, 64 points) imported everywhere, evaluated at **sg(ν)**. Reason: with a gradient, ν becomes a second knob on every association's changeability, so it can lower A's bias by moving the centre. That confounds "the learned singular level" with "a volatility offset", which is exactly what c_ℓ exists to separate.

### Expressivity

Unchanged from CCEG1: EH1 nests GDN-λ/γ/κ, Longhorn and EE1 by flags. It is the only entrant with the exact joint J-writer step and the leave-one-out marginal in closed form. Limits: no exact recall of one moment from the map; no continuous-time intensities; no explicit coupling structure between the two people (see EI).

---

## EH2: causes, numerically safe and scale-free

### Strongest form

**A per-moment online latent-cause E-step with a conjugate M-step: the Gershman et al. 2017 filter as a trainable layer, now numerically exact in the regime that matters (certain, well-fitting causes) and with an operator level that means the same at every age.** Re-derived:

- **The expanded-square finding** ✓. Each of ΣOΛ̃y², 2ΣOΛ̃yM and ΣOΛ̃M² has size ~ Σ_p OΛ̃y²; fp32 rounding gives an absolute error ≈ 6·10⁻⁸ · 130 · Λ̃ · y². At Λ̃ = 10⁴ with y ≈ 5 SD that is ≈ 2 nats; at 10⁶, ≈ 200; at 10⁶ with y ≈ 20 SD, ≈ 3,000. These are EH2's 1.6, 216 and 3,300 nats. **This is a real serious defect of EG2 that CCEG1 missed;** the residual-first form bounds the error by the misfit ✓.
- **The log carry** ✓: λ stays finite and the Jacobian of log softmax is I − softmax, finite everywhere. The bypass at `lik = off` makes the EE1-C/slot nesting exact by construction ✓.
- **Tempering** ✓: Σ_i w_i = 1 over co-closing moments, so the pooled observation is counted once across the posteriors, as in the write. It is a power likelihood with exponent w_i.
- **Scale-free overlay** ✓: P(new | equal fit) = (K_free/K) · A_rel(N + 1)/(N + A_rel(N + 1)) → (K_free/K) · A_rel/(1 + A_rel), independent of N. The erase bar is log(K/α_rel,floor) = 18.67 nats at every N ✓.

### Minor objections

- **EH2-m1. The overlay level acts only near ties.** The prior enters line (1) as log(ñ_j + α/K), a term of O(log KN) ≈ 10–20 nats. The likelihood terms are O(Λ̃R²) per row over 130 rows, up to 10³–10⁶ nats for certain causes. So "the level means the same in the first hour and after months" is true of the prior, not of filing outcomes: as causes grow certain, the level decides a shrinking share of births. *Repair (a log, no line):* the **prior-decisive share**, the fraction of filings whose winning margin is below |log(α_level/α_other level)|, reported per level and per age decile. It shows where the operator's row has any effect.
- **EH2-m2. Under scale-free α the pool saturates, and overlay then recycles.** With a constant birth probability at ties, occupied causes grow linearly in tied moments rather than logarithmically (CRP). At K_free = 0, "overlay" files a misfit into the weakest cause, which is an in-place revision of that cause: erase by the back door (EH2 risk 5 names this). *Repair:* a capacity log keyed to the level, plus a stated expected saturation time per A_rel from the gate's tie rate. The K = 32 ablation stays.
- **EH2-m3. The stated "remaining sensitivity" has a repair.** When competing causes share Λ̃ on a row, the difference of their row terms is Λ̃(M_ref − M_j)(2y − M_j − M_ref). It is computed from M differences, with no large common term. *Repair:* evaluate line (1)'s per-row term as its difference against a reference cause (the current argmax), Λ̃_jR_j² − Λ̃_refR_ref², factored as above wherever Λ̃_j = Λ̃_ref, and directly otherwise. log softmax is shift-invariant, so this changes no value in exact arithmetic.

### Expressivity

Same function class as EG2: a finite Dirichlet mixture of conjugate per-association Gaussians, filtered per moment. Against the latent-cause literature it is Gershman's online E-step plus a learned context code, prototypes and forgetting. It still has no transition structure between causes (sticky HDP-HMM, Fox et al. 2011, from memory) and no changepoint run length (Adams–MacKay); both are fourth states.

---

## EH3: causes of discounted futures

### Strongest form

**The CRP-mixture of successor-like outlooks, as one trainable layer: every moment is filed once, by one posterior, over its context and its whole discounted future for both people, and the filing is conjugate in natural parameters.** Re-derived:

- **One cause per moment by construction** ✓: under TD a moment's only write is at t + 1, so a = softmax(log prior + ℓ_ctx + ℓ_fut) is the exact one-shot posterior given the state before the write. No table, no refiling, no wait.
- **The per-hypothesis KTD variance** ✓: δ_j = (1 − γ)f + γΣ_l q̄_l m_l − m_j has coefficient vector (γq̄_l − δ_lj) on m, so Var = Σ̄_j(1 − γq̄_j)² + γ²Σ_{l≠j}Σ̄_lq̄_l² + (1 − γ²)ω = Σ̄_j(1 − 2γq̄_j) + γ²Σ_lΣ̄_lq̄_l² + (1 − γ²)ω ✓, non-negative.
- **The write in natural form** equals EG3-C's slot write with the posterior in place of the key, forgetting included ✓. The hull and the non-negative Jacobian carry over ✓.
- **The square of four corners** (EE1-C/slot ⊂ {EG2, EG3-C} ⊂ EH3) is exact by flags. The bypass makes the key corner bit for bit ✓.

**Originality.** The idea "TD with inferred latent causes / several successor maps under a CRP" exists (Gershman, Norman and Niv 2015, from memory; Madarasz and Behrens 2019, as EH3 cites). EH3's contribution is the trainable conjugate form with a per-association certainty, an evidence clock and seven learned discounts for two people. **It is the boldest design of the round.**

### Serious objection

**EH3-S1. On slow rows the E-step scores the present context twice, so filing becomes self-confirming. The fix is the principle EH2 applied: one observation model for E and M.**

*The algebra.* On a row with γ ≈ 1 the TD target is y ≈ M̄q̄_t, the mixture forecast of the **present** context. For the hypothesis j* that dominates q̄, the bootstrap cancels: the variance is ≈ Σ̄_{j*}(1 − γ)² + (1 − γ²)ω, so Λ̃ is very large. For any other cause k: δ_k ≈ m_{j*} − m_k, with variance ≈ Σ̄_k + γ²Σ̄_{j*}q̄²_{j*} + (1 − γ²)ω. The log-likelihood penalty is ≈ ½(m_{j*} − m_k)²/(Σ̄_k + Σ̄_{j*} + (1 − γ²)ω) per slow row. With certain causes and (1 − γ²)ω ≈ 5·10⁻⁴ω on the slowest row, that is 10²–10⁴ nats per row, over up to 6 × 130 slow rows.

*What it does.*
- The slow rows carry **no new data about moment t − 1** beyond (1 − γ)f_t. They re-express q̄_t, which is an inference from the present context x̃_t.
- So line (1) files moment t − 1 where moment t's context is filed: a transition prior "cause_{t−1} = cause_t" at a weight of hundreds to thousands of nats, which swamps the moment's own code and fast rows.
- The loop closes through the write: filing t − 1 into j* moves j*'s context rows toward x̃_{t−1}, which raises the chance that t + 1's context is filed into j*.
- **A contradicting outlook cannot open a cause.** A new cause's slow prototype W₀ differs from M̄q̄ and is penalised on every slow row, so births are driven only by context novelty and the fastest row. EH3's "In words" claim that a contradicting outlook can go to another cause then fails on exactly the rows that hold the outlook.
- EH3 names the risk (§8.3, risks 1 and 3) and calls the E/M mismatch deliberate. The size above makes it the default behaviour, not a risk: the learned temperatures τ_{y,g} would have to fall by 10²–10⁴ on slow row groups before the moment's own evidence counts.

*Repair (no line; a where-list definition).* Make `lik_temper = phi` the **main arm**: O ← φ^TD ⊙ O on future rows, so the E-step uses the M-step's evidence clock. This is CCEG1 EG2-m2's "one observation model for E and M", which EH2 applied to pooling shares. A slow row then contributes (1 − γ) of its nats, about one return's worth per discount-length, matching what it adds to Λ.
- Keep `lik_temper = none` and `lik_rows = fast` as the arms.
- Add **TX27 (code test):** on a two-cause synthetic state with identical contexts and distinct slow outlooks, a moment's posterior moves by less than 1 nat when q̄_t is switched from one cause to the other under `phi`, and by the full slow-row margin under `none` (reported).
- Log the **self-filing share**, the fraction of moments filed into argmax q̄_t, per level.

### Minor objections

- **EH3-m1. The read's between-cause variance is mapped by B(τ), not through A(τ).** The law of total variance at horizon τ needs Var_j(LA(τ)M_j), which differs from B(τ)[Σq_jM_j² − (Mq)²] unless A(τ) is one discount per horizon: (A M_j)² ≠ A(M_j²), and A has signed weights. *Repair:* σ² = (L⊙L)B(τ)[Λ̃⁻¹q] + Σ_j q_j(LA(τ)(M_j − Mq))² inside line (3). This is one K-contraction per horizon, adds no assignment, and makes X9 exact at τ.
- **EH3-m2. ŝ² scales the epistemic and between-cause parts by η₁.** EH3 writes ŝ² = (1 + γ₁)/(1 − γ₁) · v̄ with v̄ the mixture's total predictive variance. The conversion (1 + γ)/(1 − γ) applies only to aleatoric noise; uncertainty about the mean maps one to one. That over-scales by ≈ 2/(1 − γ₁) early in life and after births, so z_f is under-dispersed exactly where filing is unsure. *Repair:* EH4's form, ŝ² = Σ_j q̄_jΛ̄⁻¹_{1j} + Σ_j q̄_j(M̄_{1j} − M̄_1q̄)² + η₁ω₁ (epistemic and between-cause unscaled), and EH4-S1's repair below.
- **EH3-m3. Pool capacity at overlay** (EH2-m2 carries over), on long chained streams where every frame files a moment: births at ties are ≈ 10× more frequent than under EG2's per-moment-per-bin schedule. *Repair:* the capacity log and K = 32 ablation, both already listed, keyed to the level.

---

## EH4: TD on the lived part

### Strongest form

**EG3's TD-futures map, unchanged in every displayed line, with the singular-evening statistic moved to the one part of the TD error that is new data: the present frame against the fastest row's one-step outlook, on one per-frame scale on every row.** Re-derived:

- **The split** δ_h = (1 − γ_h)(f_t − M̄_hk_t) + (M̄_hk_t − M̄_hk_{t−1}) ✓. On slow rows the outlook shift dominates by 1/(1 − γ).
- **The fixed-point bias of the per-row fresh form** ✓: E[(f − M_hk_t)² | s] = σ² + (g(s) − M_h(s))², because at the TD fixed point M_h(s) is a discounted future, not E[f | s].
- **ŝ²_f = err_var_{h=1}(k_{t−1}, k_{t−1})/(1 − γ₁)² = Σ_jΣ̄_{1j}k² + η₁ω₁** ✓. The epistemic part is unscaled and only the aleatoric part is converted by η₁ = (1 + γ₁)/(1 − γ₁). That is correct, and better than EH3's form.
- **Calibration under a switching key with i.i.d. within-regime features:** E[z_f²] = 1 + pΔμ², the same on every row (1.004 at p = 10⁻³, Δμ = 1 with jitter 0.0035). EG3's whole statistic is 10²–10³ off ✓. **CCEG1's EG3-S1 is repaired, and more than repaired:** EH4 also shows that CCEG1's own per-row form keeps a context bias.
- **Huber's consistency constants** ✓ (Proposal 2, from memory): 0.9205 at ℓ = 2 (closed form), 0.99988 at ℓ = 4. The **learned** level's Student-t centre is not Huber's constant but the same construction: 0.6227 at ν = 1 (my adaptive quadrature), 0.6156 at 2, 0.6678 at 4, 0.8954 at 30. EH4's 0.624 is the 32-point value.
- **The lower envelope for B(τ)** and **the invariance diagnostic** (JVPs at λ = 1) are sound.

### Serious objection

**EH4-S1. z_f is calibrated only for features that are i.i.d. within a regime. Under the autocorrelation real 100-ms features have, η₁ overstates the per-frame variance, so z_f is under-dispersed by a channel-dependent factor, and a level's ℓ no longer means the same SD units on every channel.**

*The algebra.* Let f be AR(1) with lag-one coefficient φ at 100 ms, and give the predictor oracle knowledge of f_{t−1}. The fastest row's forecast of the return is (1 − γ)φ/(1 − γφ) f_{t−1}. The residual f_t minus that forecast has variance (φγ(1 − φ)/(1 − γφ))²σ² + (1 − φ²)σ². The model's own Var(R | f_{t−1}) is the weighted sum of future innovations. I computed the ratio E[e_f²] / (η₁ Var(R | ·)) exactly (zf_ar.py; not evidence):

| τ₁ (γ₁ at Δt = 0.1 s) | φ = 0 | 0.5 | 0.8 | 0.9 | 0.95 |
|---|---|---|---|---|---|
| 0.1 s (0.37) | 1.00 | 0.68 | 0.51 | 0.45 | 0.43 |
| 0.2 s (0.61) | 1.00 | 0.52 | 0.29 | 0.22 | 0.19 |
| 0.4 s (0.78) | 1.00 | 0.42 | 0.19 | 0.12 | 0.08 |

*Consequences.*
- Prosody, pose and gaze channels at 100 ms are strongly autocorrelated, and φ differs by channel. So E[z_f²] ranges from about 0.1 to 1 across channels.
- Rank-based levels (keep at a percentile) are unaffected. Absolute levels are not: dilute ℓ and the learned ν read z_f in SD units, so "ℓ = 2" bounds about 4–8 % of frames on one channel and almost none on another.
- EH4 §2.2 names the direction ("the autocorrelation that η₁ ignores grows with τ₁") and makes calibration a gate condition. But it offers no repair, and the claim "calibrated on every row" stands in the file without the i.i.d. qualifier.
- This is far smaller than EG3's 10²–10³, and it is the same on all rows of (o, c), so the row-wise defect CCEG1 found stays repaired.

*Repair (no line; one where-list item; no fourth recurrence).* Replace the aleatoric part η₁ω₁ by a **no-gradient running estimate of the realised fresh residual**: ŝ²_f = Σ_jΣ̄_{1j}k² + ŵ_f, with ŵ_f = S_e/S_n per stream and (o, c), the ratio of two exponentially decayed sums of m·e_f² and m (decay 1/hour of lived time; reset at a life's start; read at t from sums after t − 1; held and kept frames excluded).
- This is a ratio of linear running sums without gradient, the same primitive as EG5's γ̄, so the count stays 3.
- It is calibrated by construction for any autocorrelation, and still per-frame and identical on every row.
- Keep η₁ω₁ as its warm-up value until S_n ≥ 100 frames.
- **TT31′:** an AR(1) feature (φ ∈ {0.5, 0.9}) with a switching mean; mean z_f² = 1 ± 0.02 per discount after warm-up; η₁ω₁'s value reported beside it.

### Minor objections

- **EH4-m1. A's bracket reads the whole per-entry error,** so A tracks successor dispersion on slow rows (EH4 §7's stated limit, 10²–10³). It also gets ≈ 1/(1 − γ) correlated brackets per independent return (EH1-m3). *Repair:* the bracket's step multiplied by φ^TD; Z's noise floor raised to a no-gradient running mean of δ² per row group, so that A moves when changeability rises **relative to the row's baseline**. That keeps "outlook changeability" (EH4's intent) and removes the level-free inflation.
- **EH4-m2. c_L by 32 points, differentiable in ν.** 0.6236 against 0.6227 at ν = 1 (EH5's own check: 1.4·10⁻³ at ν = 1, 1.5·10⁻² at ν = ½). *Repair:* EH5's `vol_centre` (64 points, ν ≥ 1) at sg(ν) (EH1-m4).
- **EH4-m3. The fixed-point argument for e_f needs the fastest row near a one-step forecast.** If τ₁ is learned upward, M̄_{h=1}k_{t−1} becomes a smoothed outlook, and e_f regains the context bias EH4 removed from CCEG1's per-row form (excess (g(s) − M₁(s))²). *Repair:* bound τ₁ ≤ 2Δt at the parametrisation (a box on the first discount), or add the 0-lag row (γ = 0) as an eighth discount used only by z_f. The first is free; the second costs 1/7 of the rows.

---

## EH5: changeability and precision, consistent at every level

### Strongest form

**Two short families made level-consistent and choosable.** In Part V, the HGF's level-3 step has a centre that is unbiased at every level by definition. In Part P, the window memory has three precision arms (count, mean-field reverse-KL, moment-matched forward-KL), whose relations are now theorems, and a pre-registered rule that can return each outcome. Re-derived:

- **Arm F** ✓. By Sherman–Morrison on diag(n̄) + μβââᵀ: [P⁻¹]_jj = (1/n̄_j)(1 + μβs_{−j})/(1 + μβs). So the moment-matched precision is n̄_j + μβâ_j²/(1 + μβs_{−j}), which is line (3f) exactly. At J = 1 it is EF1-C's (2C) with π = μβ, a = â, Σ̄ = 1/n̄ ✓. **CCEG1's EG5-S1 is repaired as asked.** It is Opper's assumed-density filter with a diagonal Gaussian (forward-KL projection), and KDN eq. 17 is its reverse-KL mean-field sibling (from memory for Opper and Minka).
- **n₀ ≤ n_F ≤ n_K by induction** ✓. F's increment is ≤ μβâ² and decreases as n̄ falls (through s_{−j}); the harmonic predict is increasing in n.
- **The stationary gains** ✓: at the one-hot stationary point the prior at the write is n* − μβ, so the gain is μβ/(n̄ + μβ) = μβ/n*. 3.5/4.22 = 0.83 ✓.
- **"Forward-KL amplifies more than mean-field"** ✓ in mechanism. The diagonal moment-matched posterior is **under**-confident along the written direction (ADF discards the posterior correlation that concentrates along â), so its gain there stays high and the implicit ridge weakens. Mean-field is over-confident there and damps. The probe's ordering C < K < F follows. EH5 is right to withdraw "K's overconfidence causes amplification", and to keep F for calibration, not as an amplification repair.
- **Part V's centre** ✓ (closed form and 64-point values match my quadrature to 10⁻⁴). The **learned bound** (ςz)² ≤ (ν + 1)²/(4ν) at z² = ν ✓.
- **τ from both seats** ✓: with two seats offset by half a period, the interval halves, and the small-gain κ ∝ √X falls by √2.

### Minor objections

- **EH5-m1. The centre is differentiable in ν.** This gives ν a path to bias A (EH1-m4). *Repair:* c_L(sg ν). It is one call, and the "learned" level then means one thing: the learned bound on one moment.
- **EH5-m2. The two-stage rule compares C against a representative chosen on the same evaluation data.**
  - In the null branch the choice is by rule (F if eligible), so there is no selection there.
  - In the "pooled winner" branch, stage 1 picks the better of F and K at a 0.05 pooled test on the same chains that stage 2 then uses. Stage 2's C-against-KDN contrast then carries a winner's-curse bias toward KDN of about the stage-1 pooled difference.
  - *Repair:* stage 2 compares C against **both** F and K whenever stage 1 is not a W-only outcome, and C wins only if it beats each (the Bonferroni α_c already budgets three comparisons). Or run stage 1 and stage 2 on the two complementary pre-registered halves of the `eval_disjoint` chains.
- **EH5-m3. Two different choice rules in one round.** EH5 P.4 uses Bonferroni cells, four outcomes and a pooled branch. EH6 Rule A uses simultaneous max-|t| intervals over powered cells and a global margin. They can disagree on "winner". *Repair:* EH6's Rule A binds, as the harness rule for every arm choice. EH5's cell list, MDDs and stage order become its file-specific inputs (cells, eligibility, null tie-break), and the pooled branch is dropped or moved into Rule A for every file.
- **EH5-m4. Far-bin regrad has the same O(lr) train-time dependence as EH1-m2.** *Repair:* the same G1 column note and code test.

### Expressivity (Part P)

Arm F is a Bayesian fast-weight memory with ADF's diagonal projection: KDN's step with a different projection. Like Gated KalmaNet without the process-noise floor, F's precision still contracts. The OU predict supplies the floor, as in KDN.

---

## EH6: harness v7 (exempt; only where it touches the mathematics)

- **EH6-m1. The centre column (§5.6) gives the learned level by 32-point Gauss–Hermite, "differentiable in ν".** It disagrees with EH5's 64 points and with EH1's "without gradient". *Repair:* EH5's `vol_centre` at sg(ν), named as the one source of c (EH1-m4).
- **EH6-m2. T-TD3 (§7) states z_f² = (f − M̄_hk_t)²/ŝ²_h, CCEG1's per-row form,** which EH4 showed keeps a context bias. EH4's form is f − (M̄k_{t−1})_{h=1} on one per-frame scale. *Repair:* rebind T-TD3 to EH4's form, and add TT31′ (AR(1), EH4-S1).
- **EH6-m3. Rule A (§11.2) and EH5 P.4 are two rules** (EH5-m3); and **§12 does not price EH1-S1's guard or EH3-S1's main-arm change.** Both are negligible (the guard is a few extra solves on store-tier rows; `lik_temper = phi` is a definition). *Repair:* one line each in §12.2's contingency rows.
- **Checked and correct:** 1 − 0.975⁴⁰ ≈ 0.64 ✓; EH5's 0.986 for any unsigned flip over 185 cells at a 2-SE true difference ✓ (1 − 0.9772¹⁸⁵); MDD ≈ 3.99·SE at α_c = 0.05/60 ✓; the td_evidence ceiling Λ ≤ Λ₀ + 2n(1 − γ_min)/(ω_min(1 − e^{−r_minΔt})) ✓.

---

## Expressivity across the round (one table)

| Family | EH1 (maps, C) | EH2 (causes, lived) | EH3 (causes, TD) | EH4 (TD) | EH5-V (changeability) | EH5-P (window + precision) |
|---|---|---|---|---|---|---|
| **Attention** | consolidated items with certainty; attention has neither | per-moment filing | as EH2 | outlooks beyond the window | per-association change rate | **contains** windowed attention (line 1) |
| **SSMs (S4, Mamba)** | key-addressed, joint J-writer step; SSMs have none | discrete inferred states | inferred states over outlooks | discounted futures **as** state, bootstrapped | input-dependent gain from a learned rate | — |
| **Linear attention / fast weights (DeltaNet, GDN)** | nests GDN-λ/γ/κ | mixture of fast-weight maps with births | the same over TD targets | TD-delta fast weights | gain from the association's own interval | contains linear attention as its far memory |
| **Gated cells (LSTM, GRU)** | gates are rates; no certainty | no births | — | — | — | — |
| **Memory networks (NTM, DNC)** | evidence-counted writes; exact hold | allocation by inference, not usage | as EH2 | — | — | usage-free window |
| **Kalman / Bayesian fast weights (KDN, Longhorn, GKA)** | forward-KL leave-one-out, exact, J writers | conjugate per cause | conjugate per cause, KTD variance | KTD (Geist–Pietquin) with an evidence clock | HGF level 3 at the Riccati point | **F = ADF/forward-KL; K = KDN** |
| **Latent-cause / changepoint (Gershman; Adams–MacKay)** | — | online E-step with learned codes; no run length | latent-cause TD (Gershman 2015 kin; Madarasz–Behrens 2019) | — | — | — |
| **Volatility filters (HGF; Behrens 2007)** | — | — | — | A arm | **HGF level 3, level-consistent** | — |
| **TD / successor (KTD, SR, GVFs/Horde)** | — | — | mixture of discounted futures | GVFs at seven learned discounts | — | — |

**What no entrant represents** (input to EI): continuous-time event intensities and hazards; explicit coupling between the two people (who moves whom, at what lag); intrinsic slow dynamics of a state that persists without being a forecast cache; any second-order state (what he expects of her).

---

## Most promising and boldest

- **Most promising: EH1.** It is the code base every family runs on, its own lines are unchanged, and every EG numerical defect is closed except the one EH1-S1 finds, which has a ten-line guard. With the store off it can be coded today; with the store on, after T26‴.
- **Boldest: EH3.** It joins latent causes and TD in three lines with one cause per moment by construction. Its main risk is structural, not numerical (EH3-S1), and the repair is a definition that the round's own principle (one observation model for E and M) already demands.

---

## Joins and special cases (each at most three equations)

1. **J1, td-C/delta: EH1's (1C)/(2C) with `target = td`** (new). The two seats' previous moments are J = 2 writers on the TD target, with π from `td_evidence` and the exact joint step plus the leave-one-out marginal.
   - Three lines: EH1's (1C), (2C) and (3·tC).
   - It nests EH4-C at `write_form = slot`.
   - At J = 1 its certainty line is EH5's arm F in the KTD metric.
   - It is Kalman TD (Geist–Pietquin) with ADF's diagonal projection and an evidence clock: the TD family's analogue of the forward-KL arm. It needs no new code beyond allowing `write_form = delta` under `target = td`.
2. **J2, one vol × td.** EH1's (1·tA)–(3·tA) and EH4-A are the same three lines with two where-lists (EH1-m3). That is a merge, not a join: one module, owned by EH4, imported by EH1.
3. **J3, EH3 as the hub.** {EH2 at `target = lived`; EH4-C at `prior = key`} ⊂ EH3, with `lik_temper = phi` as the main arm (EH3-S1). Under `phi` the E-step's slow rows are worth one return per discount-length, so EH3 interpolates between EG3-C (filing by key) and EG2 (filing by lived bins) on one code base.
- **Special cases kept from CCEG1:** EE1-C/slot ⊂ EH2 (exact by bypass); EF1 C at J = 1 ≅ EH5-F (testable kinship; n beside Λ would be a fourth state); VOL-off ⊂ EH5-V.
- **Refused:** cause × td × vol, cause with the store, and n beside Λ: each is four assignments.

---

## For the home desktop (proposed, not decided): picks from all rounds since EA

GPU-hours are EH6 §12's (estimates from the files, not measured), central with ranges.

1. **EH1, the map family on code base v3, store gated** (EF1 → EG1 → EH1), with the EH1-S1 guard and T26‴. P1 lean ≈ **45** (32–59).
2. **EH2 inside EH1** (EF4 → EG2 → EH2): log carry, direct likelihood, scale-free levels. P2 lean ≈ **33** (23–42).
3. **EH5 Part P, three arms** (EF2 → EG5 → EH5-P), under Rule A with EH5-m2's repair: the only non-map family, so the comparison has breadth. P4 lean ≈ **23** (15–31).
- **Shared arm at small cost: EH4-C pair** (EG3-C repaired, with EH4-S1's running normaliser), P3 lean ≈ **7** (5–9).
- **Set:** EH6's C-lean, ≈ **132** (93–171) GPU-hours central with H and E; ≈ 108 (A-lean) if EH5-P moves to the second wave.
- **EH3 is the first slot of the second wave,** after EH1's cause and td-C settings have passed their gates; EH6 prices it at ≈ 6–11 GPU-hours as an arm.

---

## Slots for round EI (a widening round)

**New fields, and what each could add that the map, cause, TD, volatility and precision families cannot** (sources from memory):
- **Continuous-time event models**: temporal point processes (Hawkes 1971; the neural Hawkes process, Mei and Eisner 2017) and neural controlled differential equations (Kidger et al. 2020). They add **when**: hazards and intensities for each person's next change, and exact handling of irregular gaps and day-long absences. Today's families forecast "what, in fixed windows" and see time only through exponential forgetting. Events must be learned (marks from a learned head on the loader's features), not named.
- **Dyadic dynamics from relationship science and econometrics**: coupled damped oscillators of two people's states (Ferrer and Helm 2013), temporal interpersonal emotion systems (Butler 2011), the actor–partner interdependence model (Kenny, Kashy and Cook 2006), time-varying-parameter VARs (Primiceri 2005). They add an explicit, readable **coupling state**: who moves whom, at which lag, how strongly now. The maps hold joint forecasts, not influence structure.
- **Persistent internal states from systems neuroscience**: approximate line attractors (Nair et al. 2023, an aggression-related persistent state in mouse hypothalamus) and low-rank recurrent networks (Mastrogiuseppe and Ostojic 2018). They add **intrinsic dynamics**: persistence without input, ramping, hysteresis, a state that outlasts its cause through its own eigen-structure rather than as a forecast cache. Readable as slow modes; testable against SSMs, which are the same function class with a different objective and analysis.
- **Theory of mind and recursive modelling**: I-POMDPs (Gmytrasiewicz and Doshi 2005), Machine Theory of Mind (Rabinowitz et al. 2018), Bayesian ToM (Baker et al. 2017). They add a **second-order state**: her model of what he expects of her, trained by predicting his responses to her own behaviour. Violations of his expectation are distinct from violations of hers, and no family separates them.
- (Data-limited, named only) **homeostatic and allostatic RL** (Keramati and Gutkin 2014): set-point states with drives. Seamless has no interoceptive signal and the need input is zero there, so this field needs other data before it can be trained.

### Six designers, three critics (if EI starts before 2026-12-23 03:00 KST)

| Slot | Start | Task |
|---|---|---|
| **EI1** (deepening) | EH1 | **Code base v4, frozen:** EH1-S1's guard and T26‴; one vol × td module (J2); `vol_centre` at sg(ν), 64 points; J1 (td-C/delta) as a supported setting; the fp16 parity fix; the G1 note on train-time O(lr); plus the harness's entry template updated for new families (taking over EH6's template, re-pricing deferred to EJ). |
| **EI2** (deepening) | EH3 + EH4 | **Causes of discounted futures, one observation model:** `lik_temper = phi` as the main arm with TX27; the read's between-cause variance at τ (EH3-m1); z_f with EH4-S1's running normaliser and the τ₁ box (EH4-m3); A's bracket with the level-3 clock (EH4-m1). |
| **EI3** (new field) | continuous-time event models | three lines: a learned flow between irregular events, intensities for both people's learned marks, and the read; trained by point-process likelihood plus the harness's forecast NLL; written on EI1's interface. |
| **EI4** (new field) | dyadic dynamics | three lines: a time-varying cross-person coupling state (lead–lag coefficients with their certainty, written by a delta or Kalman rule), the two persons' states, and the read; compared with EH1's joint map at equal parameters. |
| **EI5** (new field) | persistent-state neuroscience | three lines: a low-rank recurrent state with learned slow modes and input-gated integration, trained end to end on the harness objective, with an eigen-structure readout; compared with Mamba and GDN as the same class with a different parametrisation. |
| **EI6** (new field) | theory of mind | three lines: a first-order map, a second-order map (his expectation of her, written from his responses to her acts as features already in the loader), and the read; no act path wired (the `seek.forecast` guard imported). |

Four of six start from new fields. Critics: mathematics and depth; trainability (with the re-pricing of EI1–EI2); goal and principles (with the provenance of each new field).

### Two designers, one critic (if EI starts after 2026-12-23 03:00 KST)

| Slot | Start | Task |
|---|---|---|
| **EI-a** (new field) | dyadic dynamics (EI4 above) | the coupling-state operation in three lines on EH1's interface. It is the most direct use of both people's streams, readable, and trainable on Seamless as is. |
| **EI-b** (deepening) | EH1 + EH3/EH4 repairs | code base v4 (EI1's list) with EI2's three definitions folded in as settings, so the picks stay codable. |

One of two starts from a new field. If the operator prefers both to be new, EI-b becomes theory of mind (EI6), and the code-base repairs wait for EJ. The single critic covers all three angles.

---

## Statement

No experiments, training, simulations or data access were run for this review; the private algebra checks in /tmp/claude-0/CCEH1/ are not evidence. No operator switch is decided here: levels, rows and readings are named only as the files name them. No fixed text for Claude is proposed.
