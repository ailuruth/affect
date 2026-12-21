# Critic CCEG1, round EG: mathematics and depth

Critic CCEG1, 2026-12-21. This review covers EG1–EG6 against op-round-EG/00-brief.md (its Critique section followed as written) and the operator decision of 2026-12-21: at most three equations; learned, not derived; trained end to end on real interaction data; no named situations or behaviours; every objection with a repair. I also read Report 131, the EF parents (EF1, EF2, EF4, EF5, EF6; EF3 where the harness touches the mathematics) and CCEF1. I consulted CCEF2 and CCEF3 only through Report 131 and the designers' citations.

**My angle.** I re-derive the equations, check the identities and nestings, and place each operation against attention, SSMs, linear attention and fast weights, gated cells, memory networks, Kalman/Bayesian fast weights, latent-cause and changepoint models, volatility filters, and TD and successor models.

**Method and limits.**
- Every identity marked ✓ was re-derived by hand in this review.
- Private algebra checks in /tmp/claude-0/CCEG1/ are not evidence:
  - c.py: Gaussian expectations of the volatility bracket at each singular-evening level;
  - len.py: one token count for all display lines.
- **Read in the original this round:**
  - **Kalman Delta Networks** (Bui, Huang and Ying, arXiv 2609.07816v3, HTML): eqs. 11, 12, 13, 17, 18, 21, 22 and 25; Appendix A.1, "We set r_min = 0.01", W_ω = 0 at initialisation, and a learned scalar initial covariance per head; Appendix B on Gated KalmaNet: process noise "places a floor under the uncertainty, so the gain never vanishes", and without it "the covariance contracts monotonically, the gain along observed directions shrinks toward zero". **EG5's quotations are confirmed.** One clarification: the floor sentence is in the appendix's comparison with GKA, not in the main text.
- **Taken as cited:**
  - Mathys et al. 2011, eqs. 27–34, as EG4 quotes them from the PMC text. They agree with CCEF1's derivation and with mine.
- **From memory, and said so where used:**
  - Huber's Proposal 2 consistency constant;
  - Sobel 1982 and Tamar et al. 2016 (the variance Bellman equation);
  - Geist and Pietquin 2010 (Kalman TD);
  - Geerts, Stachenfeld and Burgess 2020 (Kalman TD for the successor representation);
  - Modayil, White and Sutton 2014 (nexting).

---

## Equation count first (one footing), and longer or shorter

**Counting convention.** CCEB1's, as kept through CCEF1:
- one rule on a stacked state counts once;
- a recurrence, or a selection that changes state, is an equation;
- a ring buffer, a cumulative sum and a stated MLP are primitives;
- a per-setting table of closed forms counts as part of its line.

**One token footing.** The designers counted in four conventions:
- EG1 and EG2: their own scripts, one token per symbol;
- EG3: whitespace splitting;
- EG4: atoms with their indices counted as one;
- EG5: LaTeX tokens.

So I ran **one script** (len.py) over the LaTeX of every EF and EG display line. It counts commands and single symbols, and drops braces, spacing and decoration. Both columns are reported below. **Ratios to the parent are the comparable quantity.** Absolute counts differ by convention, but no conclusion changes between conventions except EG3's and EG4's sign.

| Design | Count | Parent | Designer's figure | Common footing (len.py) | Serious | Minor | Out? |
|---|---|---|---|---|---|---|---|
| **EG1** code base v2 | **3 per setting** (S, C, each hosted setting) | EF1 | S, C/slot identical; C (delta) +7 % (253/237); hosted settings +0.4 % to +1 %; td-C +10 % against EF1-C/slot | S identical (273); **C (delta) +15 %** (354/307; the additive (2C) is 94 against 47 tokens); cause +3 %, vol −2 %, td −3 % against their EF parents | 1 | 5 | no |
| **EG2** one cause per moment | **3** (ruled below) | EF4 | +9 % (135/124) | **+6 %** (287/271); line (1) +40 %, line (2) −8 % | 1 | 4 | no |
| **EG3** TD futures calibrated | **3 per setting** (C, V, A) | EF6 | C +10 %, V +1 %, A +19 % | **C −7 % to 0 %, V −1 %, A +13 %**, with the per-setting table counted. The table moves the entry gain out of line (1), so the displayed lines alone are shorter (C 223 against 264) | 1 | 3 | no |
| **EG4** HGF step keyed | **3** | EF5 | +3 % (94/91) | **−4 %** (271/283). The κ² factor replaces EF5's eligibility φ_h m K̂; τ enters inside κ | 1 | 4 | no |
| **EG5** familiarity or precision | **3 per arm** (o, V, n) | EF2 | count +3.3 %, kdn +2.7 % | **count +2 %, kdn +1 %** (298 and 295 against 292) | 1 | 3 | no |
| **EG6** harness v6 | exempt | EF3 | — | — | 0 | 3 | — |

**Verdicts on the count.**
- **None is out.** Every operation is three lines per setting.
- **Shorter than its parent:** EG4 on the common footing; EG3's main arm in its displayed lines.
- **Longer:**
  - EG1's C (delta), by +7 % to +15 %. The certainty line is written out additively. Naming the leave-one-out gain G^{(−j)} would bring it back to EF1's length.
  - EG2, by +6 % to +9 %. The carried prior in line (1) is the cause.
  - EG3's changeability arm, by +13 % to +19 %.
- **EG2's line (1) as a recurrence: still one equation.**
  - In EF4, line (1) was a function. In EG2 it is a stored recurrence over one moment's bins: a(h) from a(h − 1).
  - Under the convention a recurrence *is* an equation, so line (1) now assigns state. It was already one of the three lines, so the count stays 3: table, η, read.
  - Its storage is a circular table indexed by the schedule's moment index. That is the same primitive as EE1's ring; it is not a pointer of its own.
- **The η = (Λ, H) count (ruled).** One equation.
  - Line (2) applies one rule (one ρ, one input π ⊙ (1, y), one responsibility) to a stacked natural-parameter state.
  - This is linear attention's [S; z] device, and the round-EF ruling stands unchanged.
  - EE1-C/slot written in natural parameters would count the same, so the comparison against 104 tokens is fair.
- **EG5's γ̄ (ruled): a primitive.** It is a ratio of two cumulative sums without gradient, read only by the override, like linear attention's normaliser. Count 3.
- **EG1's percentile trackers:** without gradient and harness-owned, they are inputs like ℓ. Count 3. The population-table fallback is not needed.

---

## EG1: the map code base v2

### Strongest form

**One code base and four exact three-line operations, now numerically final at J = 2. Four further settings are hosted behind one typed interface.** I re-derived:

- **The gain without a square root.**
  - (I + ΠB)Π = Π(I + BΠ), so G = (I + ΠB)⁻¹Π = Π(I + BΠ)⁻¹ ✓.
  - Where Π > 0, G = (Π⁻¹ + B)⁻¹ ✓, symmetric ✓.
  - The spectrum of ΠB is non-negative: similar to Π^½BΠ^½ on the active writers, with a zero row elsewhere. So det(I + ΠB) ≥ 1 ✓.
  - G is rational in π with a denominator ≥ 1, so it is smooth at π_i = 0: row and column i vanish and the derivative is finite ✓. **Finiteness at π = 0 holds.**
- **The additive certainty line.**
  - B = B^{(−j)} + Σ̄_j a_j a_jᵀ.
  - Sherman–Morrison gives q_j = x_j/(1 + Σ̄_j x_j), with x_j = a_jᵀG^{(−j)}a_j ≥ 0.
  - Hence Λ̄_j/(1 − Σ̄_j q_j) = Λ̄_j + x_j on unheld entries ✓. It is exact and never cancels in the identity itself.
- **The closed form at J = 2.**
  - With Π⁻¹ + B^{(−j)} as a 2 × 2 matrix, multiplied through by π₀π₁:

    x_j = [π₀a₀² + π₁a₁² + π₀π₁(a₀²b₁₁ + a₁²b₀₀ − 2a₀a₁b₀₁)] / [1 + π₀b₀₀ + π₁b₁₁ + π₀π₁(b₀₀b₁₁ − b₀₁²)].
  - Lagrange's identity turns the numerator bracket into Σ_{k≠j} Σ̄_k(a₀a_{1k} − a₁a_{0k})² ✓. The k = j term vanishes by itself, so the restriction is automatic there.
  - Cauchy–Binet turns the denominator bracket into Σ_{k<l; k,l≠j} Σ̄_kΣ̄_l(a_{0k}a_{1l} − a_{0l}a_{1k})² ✓. Here the restriction to k, l ≠ j matters, and the code's `excl=True` applies it.
- **Hold through zero prior variance** (EF1's identity) ✓.
- **The store-off identity, by construction** ✓.
- **The V6 argument.** Per-moment weights are taken from c_{w,s} at birth, and G's dependence on targets runs only through later keys, which are indices. Sound ✓.

**Against the originals.**
- **(1C)** is Longhorn's proximal step for J writers in a carried diagonal metric.
- **(2C)** is the forward-KL (moment-matched) marginal.
- **KDN eq. 17 is the reverse-KL, mean-field one, and I read it in the original this round.** The two differ exactly by the leave-one-out factor: see EG5-S1, where this becomes a join.

### Serious objection

**EG1-S1. At J > 2 (store on), the cancellation survives the fp64 solve, because B is formed in fp32.**

*What the code does.* `cert_write` computes `Sb = 1/Lb` in fp32 and `Bp = pair_contract(Sb, A)` in fp32. Only then does `kalman_joint` cast Bp to double. The certainty increment is q/(1 − Σ̄_j q), with q taken from that G.

*Why fp64 does not help.* The identity x = q/(1 − Σ̄_j q) is exact only if Bp equals B^{(−j)} + Σ̄_j a_j a_jᵀ exactly.
- With Bp rounded in fp32, Bp = B(1 + e) with |e| ≈ 6·10⁻⁸.
- Take one dominant writer and a one-hot key. Then

  1 − Σ̄_j q = (1 + πb′ + πB e)/(1 + πB̃).
- At b′ = 0 the numerator is 1 + πΣ̄a²e. **Relative error ≈ πΣ̄ · 6·10⁻⁸:**
  - 6 % at 10⁶;
  - order 1 at 10⁷;
  - the sign can flip at 10⁸, the largest evidence keep produces (n/ω_min).
- EG1 §14.2's margin ("fp64 covers πΣ̄ up to about 10¹³") assumes B in fp64.

*How the code would fail.* The asserted-positive denominator would then fire, or Λ would come out wrong in setting C, where Λ is the setting's whole content. T26′ tests the additive form at J = 2 only. T28′ checks values and gradients for finiteness at J = 10, not the marginal's accuracy.

*Repair (no line added; one code line):*
- Upcast Sb and A **before** `pair_contract` at J > 2, so B, q and Σ̄_j are all fp64 from the same Σ̄_j value. x does not depend on Σ̄_j (it is leave-one-out), so this is consistent by construction.
- Cost: about 58,240 rows × 100 pairs × ≤ 16 support ≈ 0.1 GFLOP per step in fp64, which is negligible beside the LU.
- **Add T26″:** at J = 10 with fp32 inputs, πΣ̄ ∈ {10⁶, 10⁷, 10⁸}, the increment equals the exact posterior marginal precision to 10⁻⁶ relative.

### Minor objections

- **EG1-m1. "Nothing cancels" at J = 2 holds up to the Lagrange differences.**
  - (a₀a_{1k} − a₁a_{0k}) cancels when the two seats' keys are nearly parallel.
  - The worst relative error of x is about 2ε√(πΣ̄): ≈ 10⁻³ at 10⁸ in fp32. Harmless, but T26′'s 10⁻⁶ tolerance would fail there.
  - *Repair:* state T26′'s tolerance as max(10⁻⁶, 4ε√(πΣ̄)), or form the differences with fused multiply-adds.
- **EG1-m2. The td-C interface has no evidence clock, so its certainty overcounts by up to 1/(1 − γ).**
  - (2·tC) adds π = mς/(ω + γ²v) every frame.
  - While v is large, π ≈ Λ̄/γ²|k|², so Λ roughly doubles per frame until v ≈ ω. After that it grows by 1/ω per frame.
  - On the slowest row, with 1 − γ ≈ 2.4·10⁻⁴, that is ≈ 4,000× more evidence per lived second than one return per discount-length. The gain freezes within seconds.
  - EG3 §5.5 found this and adds φ^TD = 1 − γ. Check: with ω on the return scale, π = (1 − γ)/ω accrues exactly 1/V* per τ_h lived under i.i.d. features ✓.
  - TT20 (mean ε̃² = 1 at the fixed point) cannot detect a rate error.
  - *Repair:* take EG3's π = m φ^TD ς ⊘ ((1 − γ²)ω + γ² v) as the one td-C interface. Add a rate test: on an i.i.d. stream, Λ − Λ₀ grows by 1/V* per τ_h lived.
- **EG1-m3. The vol interface is EF5 with the interim repair; EG4 supersedes it.**
  - (2·v) keeps φ_h m K eligibility **and** multiplies by κ². EG4 shows that κ² replaces the eligibility, because π and K already sit inside X.
  - (1·v) still uses the frame Δt and K̂ outside κ.
  - *Repair:* EG4's (1)–(2) behind the interface; TV1–TV9 replaced by EG4's tests.
- **EG1-m4. Refusing vol × td as "four assignments" (§2.6, §15) is a miscount.** EG3-A writes it in three: M, A, read. A replaces V; it is not added to V.
  - *Repair:* list vol × td as supported behind the interface (EG3's), with its tests.
- **EG1-m5. Hold's criterion and its tracker population.**
  - **The criterion.** Hold is always by accumulated deviation, whatever the criterion bit says (stated honestly). EG1 argues that provenance needs a fourth assignment.
  - **There is a closer criterion that needs no new state, in setting C.** A kept write adds n× evidence, so a percentile of Λ − Λ₀ (certainty gained) marks entries that keep or many confirmations made certain. Its units are the setting's own.
  - **The tracker's population is undefined.** Are held entries among the "touched entries"?
    - If they are, the level ratchets upward with the held set, because held entries do not decay.
    - Separately, the `chol_active` fallback differentiates through 1/π on tiny positive π. That is finite in fp64, but untested.
  - *Repair:*
    - add an arm `hold_stat = deviation | certainty` in C (S keeps deviation);
    - define the tracker over touched, unheld, pre-write entries;
    - add a gradcheck of `chol_active` at π = 10⁻³⁰.

### Expressivity

| Family | Can it do what EG1 does? |
|---|---|
| **Attention** | No: no consolidated item competing with episodes, and no per-association certainty. |
| **SSMs, GDN** | EG1 nests GDN-λ/γ/κ by flags. They have no certainty and no joint J-writer step. |
| **KDN, KLA, Longhorn** | KDN: one writer per step, reverse-KL marginal. Longhorn: Euclidean metric. EG1 has the exact joint step for J writers and the forward-KL leave-one-out marginal in closed form. |
| **NTM, DNC** | Slot writes by usage. EG1's are evidence-counted, with exact "known-constant" hold. |

The limits are unchanged: no exact recall of one moment from the map; no continuous-time intensities.

---

## EG2: one cause per moment

### Strongest form

**A finite Dirichlet mixture of conjugate per-association Gaussian causes. Each moment's cause posterior is filtered across its own seven horizons. Births happen by inference, with no birth move.** I re-derived:

- **Exact sequential Bayes.** With the states held fixed, softmax(log a_{h−1} + ℓ_h) iterated gives softmax(log prior + Σ_{h′≤h} ℓ_{h′}) ✓.
  - This is the joint posterior that one cause generated the moment's context and every bin lived so far.
  - Disjoint rows (C19) guarantee that no evidence is counted twice ✓.
- **The EE1-C/slot nesting with up to four closings per bin.**
  - Set prior = key, lik = off. For any probability vector, softmax(log a) = a, zeros included through the masked log. So a_{i,h} = sparsemax(ℓ_i/T) at every h ✓.
  - Under `pool`, π_{i,h} = w_i π̄_h, so Σ_i π_{i,h} ⊗ a_i = π̄ ⊗ Σ_i w_i sparsemax(ℓ_i/T): EE1's pooled step ✓.
  - The harmonic pool of ω reproduces EE1's pooled evidence ✓.
  - **Exact at C_max = 4.**
- **The erase level is exact.** With O on context rows only, at bin 0, the posterior is decided before the future is seen ✓. The 18.7-nat bar is log(128/10⁻⁶) = 18.67 ✓.
  - At erase, a contradicting *outcome* never files apart. A novel *context* still opens a cause.
  - So erase is reachable as "a contradiction revises in place", and the prior-only arm with α learned separates the α floor from the filing rule. That is the right control.
- **The read is the predictive mixture with the noise inside each cause:** the law of total variance ✓.
- **The dense carry** follows from chk 4: a top-8 carry loses causes. Accepted.

### Serious objection

**EG2-S1. The carry takes the log of a bf16 probability, so an underflowed cause turns the backward pass into NaN. The file's own safety note is wrong.**

*The claim and the code.* §2.5's note says log a_{i,h−1} is −∞ "only under `prior = key`". But the carry is `log(post.gather(...).float())`, where post holds softmax outputs cast to bf16.

*How the zero arises.*
- A cause's posterior becomes an exact zero once its log-odds fall below ≈ −92 nats: bf16's smallest subnormal, or fp32's at −103.
- That is reachable in a trained model. Λ̃ ≤ 1/ω_min = 10⁶ per row, over 130 future rows plus 64 context rows, and the temperatures are learned.

*How the zero becomes NaN.* At an exact zero:
- the forward pass is fine (softmax of −∞);
- the backward pass gives ∂lp/∂post = 1/0 = ∞, times an upstream gradient of exactly 0 (the next softmax's output at that entry is 0), so 0 · ∞ = NaN.
- This is the √π-at-0 class of bug that EG1 removed. C8 tests zeros under `prior = key` only.

*Repair (no line added):*
- Carry **log-posteriors**: store log_softmax(·) in the table, in fp32, or in bf16 clamped below at −10⁴. The table becomes 0.33 M fp32 numbers per stream (+0.65 MB; ≈ 42 MB at B = 64).
- The read and the write use exp(·) of the carried value.
- Line (1) is unchanged: log a is now stored instead of a.
- **Add C8′:** a forced 200-nat gap between causes at bin 0; forward and gradient finite over the following six bins.

### Minor objections

- **EG2-m1. "One cause per moment" is one *belief* per moment, filtered. Its writes still follow the belief as it moves.**
  - Bins 0…5 were written with a_{i,0}…a_{i,5}, and the context rows with a_{i,0} under `ctx_at = first`.
  - So cause j's far rows can hold futures of moments whose context went elsewhere: EF4-S1's consequence 1, reduced, not removed.
  - The exact partition would hold back every write to 60 s, which is EE1's waiting form. `ctx_at = last` is the right middle arm.
  - *Repair:*
    - state "assumed-density filtering of a per-moment cause; earlier bins are not refiled" in the identities;
    - log TV(a_{i,h}, a_{i,6}) per bin;
    - make `ctx_at = last` a gate arm, not a listed option.
- **EG2-m2. The E-step and M-step see different precisions.**
  - Line (1) scores a bin with O = m/τ_y and Λ̃. The write weights it with π = s m φ_h w_i ς/ω̄.
  - The evidence clock φ_h, the pooling share w_i and ς never enter filing. Under `pool`, a moment holding a 5 % share is filed at full strength by a target that is 95 % other moments' futures.
  - *Repair:*
    - temper the likelihood by w_i under `pool` (O ← w_i O), so that the E-step and the M-step use one observation model;
    - keep the learned τ_y for the rest;
    - `closing = split` stays exact.
- **EG2-m3. Filing reads the moment's own size at "off" (a G5 statement, not a G1 breach).**
  - The address a is a function of y. Addresses may vary under every reading.
  - But a large misfit opens a fresh column, where one moment's gain is π/(Λ₀ + π), against π/(Λ + π) in an established cause. **So at "off" a large moment persists more as its own cause.**
  - *Repair:* print this in the G5 column. Log the effective gain against |ε̃| at "off".
- **EG2-m4.** The read's prior uses the present α_t head, while filing uses each moment's α_i. That is consistent, and stated.
  - Under `pool`, the shared likelihood of moments closing together is counted in each moment's posterior; that is correct per moment.
  - Nothing to repair. It is recorded so that C2's "bit for bit" is read as "with pooled targets".

### Expressivity

| Family | Can it do what EG2 does? |
|---|---|
| **Latent-cause models** (Gershman, Blei and Niv 2010; Gershman et al. 2017) | Their online E/M step, with one cause per *trial*. EG2 is the first file in the search where a trial (a moment) is filed whole across seven horizons, inside a trained, differentiable state. |
| **BOCPD, MOCA** | Within a moment, line (1) is the forward message with the identity transition. EG2 keeps ended causes, which BOCPD and MOCA reset. |
| **Slot attention, MoE, DNC** | No outcome term in allocation, and no counted births. |
| **SSMs, GDN** | A contradiction always overwrites. |

---

## EG3: TD futures, calibrated and guarded

### Strongest form

**Nexting as a trained fast-weight state at seven learned discounts, with three second states on one map.** The settings are certainty (per-association Kalman TD), spread (the variance Bellman recursion) and changeability. EG3 also has the right evidence clock for bootstrapped targets. I re-derived:

- **The (1 − γ²) normalisation, and a stronger form of it.**
  - V's line has target δ² + γ²V̄k_t. Its fixed point at a constant key is V = E[δ²]/(1 − γ²).
  - So (1 − γ²)V = E[δ²] **identically, whether or not M is unbiased.** The return-variance reading needs unbiasedness; the calibration does not.
  - With moving keys, the exact one-transition residual is V̄k_{t−1} − γ²E[V̄k_t | k_{t−1}]. EG3's (1 − γ²)V̄k_{t−1} equals it when the spread is the same at both keys.
- **C's predicted error variance.** δ = (1 − γ)f − (k_{t−1} − γk_t)ᵀm in m, so Var = hᵀΣ̄h + (1 − γ²)ω, with h = k_{t−1} − γk_t: KTD's regressor ✓.
- **The evidence clock φ^TD = 1 − γ** gives one return's information per discount-length ✓ (EG1-m2). This is the finding that makes Kalman TD on certainty lines usable.
- **B(τ).**
  - The 5–17× overstatement is 1/s(τ) for s = 0.06–0.19 ✓ (the adjacent correlation 2√r/(1 + r) = 0.80 at r = 4 ✓).
  - B ≥ 0 can go below the diagonal sum.
  - Because B is learned per τ, it can also absorb a global overstatement of V, which matters for the objection below.
- **The hull in C** ✓, and the Jacobian ✓. Refusing the signed KTD write to keep the averager is the right call, given EF6's eigenvalue of 1.39.

### Serious objection

**EG3-S1. On slow rows the TD error is almost all outlook shift, not lived content, so the calibrated statistic measures key motion.**

*The split.* Write the TD error as

δ = (1 − γ)(f − M̄k_t) + (M̄k_t − M̄k_{t−1}): a fresh part plus an outlook shift.

*Sizes on the slowest row* (1 − γ ≈ 2.4·10⁻⁴):
- the fresh part is of order 2.4·10⁻⁴σ;
- sparsemax keys with support about 2 change their weights a little every frame, so a weight change of 0.05 across slots whose 410-s outlooks differ by 0.3σ gives a shift of about 1.5·10⁻²σ;
- **the shift is ~60× the fresh part, and their variances differ by ~4,000×.**

*Consequences.*
- **(i) In V,** the recursion folds the shift into V. V then reads key jitter, or function-approximation aliasing (EF6's R1), far above the return variance. B(τ) can absorb a global factor, so the read survives.
- **(ii) In C, worse.** hᵀΣ̄h is small for confirmed slots, so every key jitter on a slow row gives ε̃² ≫ 1.
  - At "learned" and every dilute level, ς then shrinks exactly the writes that carry outlook changes to the slow rows. That is the mechanism of TD.
  - At keep, the percentile picks key jitter, not singular moments.
- **(iii) Every singular-evening level** therefore acts on a different object on slow rows than on fast rows: the level comparison EF6-S1's repair was meant to make meaningful.
- **T17 cannot see this.** It uses a one-hot *constant* key.

*Repair (no line added; one where-list item):*
- The statistic reads the **fresh part on its own per-frame scale**: z_f² = (f − M̄_h k_t)² / ŝ²_h, where ŝ²_h is the per-frame residual variance:
  - in V: (1 + γ₁)/(1 − γ₁) · V̄_{row(o,1,c)}k_t + ω_min, from the fastest discount row of the same person and channel;
  - in C and A: the ω head on the per-frame scale.
- ς still multiplies the whole write.
- **The singular test is then "was this frame unusual for this row's outlook", on one scale on every row.**
- The outlook-shift share of δ, which EG3 already logs, becomes a gate log per row group.
- **Add T17′:** a two-state Markov-switching key with i.i.d. features; mean z_f² = 1 per discount, and mean ε̃² under the old statistic reported beside it.

### Minor objections

- **EG3-m1. EG1's hosted td-C and EG3's C must be one interface.** They differ in the evidence clock (EG1-m2). EG3's clock binds. The γ² bootstrap term belongs in the surprise denominator, as EG3 has it, and may also stay in π, as EG1 has it. Both together are consistent.
  - *Repair:* one function `td_evidence` shared by both files, tested by the rate test of EG1-m2.
- **EG3-m2. B(τ) is a function of τ only.** It cannot follow state-dependent cross-discount covariance, and the decoder can only add variance.
  - *Repair:* initialise B at a *lower envelope* (the 5th percentile of s(τ) over the τ grid, not the i.i.d. value), so that the decoder's one-sided correction has room. Calibration per horizon (PIT) is already a gate condition.
- **EG3-m3. The A arm inherits EG4-S1** (the volatility bracket's centre at each level): same repair.

### Expressivity

| Family | Can it do what EG3 does? |
|---|---|
| **Nexting, Horde, GVFs** | The algorithm. EG3 makes it a trained fast-weight state with learned discounts, keys and gains, a variance recursion, and both people as cumulants. |
| **Kalman TD** (Geist and Pietquin), **Kalman TD for the SR** (Geerts et al.) | EG3-C is per-association KTD on an averager address, with a stated tempering (φ^TD) that they do not need, because they assume independent observations. |
| **Successor features** | Linear SF with keys as features. |
| **Attention, SSMs, GDN** | No write whose target contains its own next forecast. |

What EG3 alone has in the round: reach to minutes with no ring.

---

## EG4: the HGF step, keyed and signed

### Strongest form

**A per-association local-level Kalman filter whose process noise is lived state, observed at each association's own interval. Its volatility is written by the HGF's level-3 mean step at the Riccati fixed point.** I re-derived:

- **The HGF step.**
  - Eq. 32 at the fixed point: P = (1 − κ)P + qτ, so w₂ = qτ/P = κ ✓.
  - Eq. 34: δ₂ = (1 − κ) + κ²δ²/P − 1, and δ²/P = Z²/κ, so δ₂ = κ(Z² − 1) ✓.
  - Eq. 30 on A = κ_cμ₃ + ω: ΔA = (κ_c²σ₃/2)·κ²(Z² − 1) ✓.
  - **EG4 states honestly what is not the HGF:** eq. 29's σ₃ update is dropped, so the volatility learning rate does not anneal with κ²-weighted evidence. μ, signed and set by context, stands in for σ₃.
- **The observation interval.**
  - For weak per-frame observations of precision επ, the exact steady prior variance is P ≈ √(qΔt/(επ)).
  - The τ rule with share ε gives X = q(Δt/ε)π, so P = √X/π = √(qΔt/(επ)) to leading order ✓.
  - **The heuristic matches the exact filter in the small-gain regime,** and checks (c) and (d) cover the two exact cases.
- **Fractional keys.** Z normalised by πK(1 − κ) gives E[Z²] = 1 for fractional keys ✓. Evidence conservation Σ_jκ_j² ≈ κ²_onehot for small gains ✓.
- **The log1p arm.**
  - c₁ = E[log1p(Z²)] = 0.53345 ✓ (c.py), variance 0.2683 ✓.
  - Sensitivity E[Z²/(1 + Z²)] = 1 − √(π/2)e^{½}erfc(1/√2) = 0.344 ✓.
  - Efficiency 0.344/√0.268 = 0.665 against 1/√2 = 0.707 ✓.
  - log(Z² + ε) has centre −ψ(½) − log 2 = 1.2704 ✓.
- **Signed μ** (s_g tanh, symmetric at initialisation): neither direction is favoured ✓.

### Serious objection

**EG4-S1. The volatility bracket is centred for "off" only. At "learned" and at ℓ = 2 its centre is wrong, which biases every association's changeability by level.**

*The problem.* (2) adds κ²[(ςZ)² − 1]. At calibration Z ~ N(0, 1), but ς ≠ 1 away from "off".

*How large the error is* (c.py; "mean" is the mean of (ςZ)² at calibration):

| Level | Mean of (ςZ)² | Mean of log1p((ςZ)²) |
|---|---|---|
| dilute 8 | 1.0000 | 0.5335 |
| dilute 4 | 0.9999 | 0.5334 |
| **dilute 2** | **0.9205** | **0.5211** |
| **learned, ν = 1** | **0.623** | 0.459 |
| learned, ν = 4 | 0.668 | 0.459 |
| learned, ν = 8 | 0.750 | 0.482 |
| learned, ν = 30 | 0.895 | 0.515 |

*Consequences.*
- At "learned" the bracket's mean is −0.25 to −0.38 at calibration. A settles where Var(Z) ≈ 1.3–1.6: **the changeability of every association is underestimated, and its gains are too small, at "learned" and, by 8 %, at ℓ = 2.**
- The singular-evening comparison, which the harness scores at every level side by side, then carries a level effect on *all* associations, not only on singular moments.
- The same bracket is in EG1's (2·v) and in EG3-A.

*Repair (no line added): Huber's Proposal-2 consistency constant.*
- Replace −1 by −c(level), with c(level) = E_{Z~N(0,1)}[(ς(Z)Z)²]:
  - 1 at off;
  - E[min(Z², ℓ²)] at dilute (closed form: P(|Z| < ℓ) − 2ℓφ(ℓ) + ℓ²P(|Z| > ℓ));
  - a 32-point Gauss–Hermite quadrature at "learned", differentiable in the learned ν.
- The same for log1p, with c₁(level).
- **Add V3′:** at the true q, the bracket's mean is 0 at every level.

### Minor objections

- **EG4-m1. τ counts only "the seat's earlier write keys".**
  - With one shared map (n_m = 1), association (p, j) is also observed by the other seat's writes.
  - So τ overstates the interval, and the gain is too high, wherever both seats key the same slot.
  - *Repair:* count both seats' key mass when the maps are shared; keep per-seat counting under `partner_maps`.
- **EG4-m2. τ is capped at the ring's 64-s span within a session.** A slot unkeyed for ten minutes in session reopens with a 64-s interval.
  - *Repair:* keep, per slot, the time of the last touch: a carried [2, K] cache, like the rates. It is not an equation, because it is a value read at the last write, like EF1's cached rates. Or state the cap and log the capped share.
- **EG4-m3. "Exact" in "CCEF1 S1's repair, exact" should read "exact at the Riccati fixed point".** Away from it, Z is normalised by the steady-state spread, not the filter's actual P.
  - *Repair:* say so, and log mean(ςZ)² − c(level) per association-age decile.
- **EG4-m4. κ² weighting and signed μ together make the sign of μ weakly identified on barely touched associations.** Their κ² ≈ 0, so no gradient reaches them.
  - *Repair:* report the sign of μ per row group only where Σκ² exceeds a fixed threshold. The table already has MOD-const as the decisive arm.

### Expressivity

| Family | Can it do what EG4 does? |
|---|---|
| **GDN, Mamba** | Rates from the present input; no lived, error-driven, per-association rate. |
| **Backpropamine** | Plasticity fixed within a life, and Hebbian. |
| **IDBD, Adam** | Per-weight rates from gradient statistics, not a filter's volatility. |
| **HGF, VKF** (Piray and Daw 2020) | EG4 is the HGF's steady-state level-3 step in a keyed, trained memory with OU-tied forgetting, at each association's own observation interval. That last part is new in the search, and to my knowledge in the literature on differentiable sequence operations. |

---

## EG5: familiarity or precision

### Strongest form

**Two weight-tied towers whose memory's delta write is KDN's diagonal Kalman step in its own metric. Two precision forms are written fully, and a pre-registered rule chooses between them.** I re-derived:

- **The gain and the posterior against KDN.** κ = μβ(â ⊘ n̄)/(1 + μβs) is KDN eq. 12 with p̂ = 1/n̄ and r = 1/(μβ) ✓. (3k) is eqs. 17–18 with μ′ = 1 ✓ (read in the original).
- **The OU predict.** Variance relaxing to p₀ is KDN eq. 11 with ω = (1 − α²)p₀ ✓. n ≥ n₀ ✓.
- **The stationary precision.** n² − (n₀ + μβ)n − μβα²n₀/(1 − α²) = 0, giving EG5's closed form ✓.
- **The scale tie.** At n̄ ≡ 1 on a one-hot key, β_eff = μβ/(1 + μβ) ✓.
- **The per-step bound** n̂ < n₀/(1 − α²) ✓. KDN's own boundedness with ω > 0 is confirmed in the original (Appendix B's sentence).
- **The amplification probe** is reported honestly as a probe, not a bound. Its finding that arm K is more amplification-prone has a mathematical cause (below).

### Serious objection

**EG5-S1. The tie-break's reason ("arm K's stored precision is the one its gain assumed, so every later statement about certainty is true as written") holds only in the reverse-KL mean-field sense, and that sense is what makes K prone to amplification.**

*What arm K stores.* KDN eq. 17 projects the posterior precision diag(n̄) + μβââᵀ onto its **diagonal**. That overstates the certainty on every column the key shares.

*The moment-matched (forward-KL) marginal precision,* by Sherman–Morrison exactly as in EG1's (2C), is

**n_j = n̄_j + μβâ_j² / (1 + μβ s_{−j}), with s_{−j} = Σ_{i≠j} â_i²/n̄_i.**

✓ (additive, never cancelling). It is ≤ the reverse-KL increment μβâ_j², and the excess is μβâ_j² · μβs_{−j}/(1 + μβs_{−j}).

*How this explains the probe.* On a dense φ-key, the mean-field form stiffens every shared column at full rate, while the difference direction between two near-parallel keys is not represented in a diagonal at all. That is EG5's probe result (0.66 against 0.34 at 1 − α = 1.6·10⁻²).

*What follows.* The tie-break argument is therefore not neutral. It favours the arm whose "certainty" is overconfident by construction.

*Repair (no line added):*
- Add **`precision_write = kdn_fwd`**: line (3) with the leave-one-out increment above, with the same OU predict.
  - It is self-consistent in the moment-matched sense, which is EG1-C's.
  - It is exactly EF1-C/delta's (2C) at J = 1 in the φ metric, with KDN's OU predict.
- Restate rule 4's tie-break as "the self-consistent arm in the forward-KL sense, if it passes eligibility; otherwise arm K, labelled mean-field".
- Report Â_h for all three arms.

### Minor objections

- **EG5-m1. The stationary gain in §2.3 should read μβ/n*, not μβ/(n* + μβ).**
  - At stationarity the prior precision at the write is n̄* = n* − μβ.
  - With n₀ = 0.05 at initialisation, the 1-s head's floor gain is ≈ 0.83, not 0.45. The 10-h head is unchanged at ≈ 0.011.
  - The qualitative contrast (a clock-set floor) stands. The numbers at fast heads change.
  - *Repair:* correct the table, and T-K's closed-form check.
- **EG5-m2. Rule 2's per-level sign test applies to a write that has no ς** (§2.4: neither arm reads the innovation). Different levels then reach the memory only through the override γ̄ and the keep columns, so level-dependence in EG5 would come from the towers' window and the gate.
  - *Repair:* state this in §3, so that a level-dependent result is read as the gate's.
- **EG5-m3. `kdn_mu = learned` at μ′ ≠ 1 is labelled not self-consistent; good.** The same label belongs on `kdn_noise = free` whenever the noise head makes ω differ from (1 − α²)p₀. In that case n no longer relaxes to n₀, and the lower bound n ≥ n₀ fails.
  - *Repair:* state the lost bound, and floor ω_free at 0 additively, keeping the tied term.

### Expressivity

| Family | Can it do what EG5 does? |
|---|---|
| **KDN** | EG5-K is KDN's diagonal step inside a two-tower read with an exact recent window, OU-tied noise and a separate value decay. |
| **Longhorn** | A metric that is lived state. |
| **GDN** | Nested at n₀ = 1. |
| **Forgetting Transformer** | The window, nested at W = ∞. |
| **Memory networks** | No precision-weighted fusion of window and memory. |

EG5 is still the only non-map family in the round.

---

## EG6: harness v6 (exempt; only where it touches the mathematics)

- **EG6-m1. ς's place per entrant (§5.1) should also list the bracket's centre per level for entrants that use ς squared** (EF5 and EG4, EG3-A, EG1's vol).
  - Without it, the level-by-level comparison carries EG4-S1's bias.
  - *Repair:* add a column "centre of the squared statistic" (c(level)), and a compliance test that the bracket is centred at every level on a calibrated stream.
- **EG6-m2. The td-C evidence clock** (EG1-m2 against EG3 §5.5) is unresolved between two files that v6 both cites.
  - *Repair:* v6 binds EG3's φ^TD as the one form, and adds the rate test.
- **EG6-m3. The 60–120-s band "reaches EF1 only through the decoder"** (§2.3). True for G_τ. But B(τ) and A(τ) in EG3 are learned functions of φ(τ), and are evaluated at 120 s only if τ_max covers it in training. Otherwise A(120 s) is an extrapolation of φ.
  - *Repair:* state that the band is in-distribution for A(τ) only in EF6's pair, which trains with the fifth horizon, as v6 already books.

No serious mathematical defect in EG6. Its budget arithmetic (≈ 83–148, central ≈ 115) reconciles with EG1's per-epoch figures.

---

## Expressivity across the round (one table)

What each operation represents that the families cannot:

| | attention | SSM, Mamba | lin. attn, fast weights, GDN | LSTM, GRU | NTM, DNC | KDN, KLA, Longhorn | latent cause, BOCPD | HGF, VKF | TD, SR, nexting |
|---|---|---|---|---|---|---|---|---|---|
| **EG1** | consolidated item against episodes | per-association certainty | nests GDN-λ/γ/κ | binding | evidence-counted slot write, exact hold | joint J-writer step, forward-KL leave-one-out marginal | — | — | (td hosted) |
| **EG2** | inferred causes, not items | — | no forced overwrite | — | allocation by posterior | conjugate per association | one cause per moment, filtered over 7 horizons; keeps old causes | — | — |
| **EG3** | — | — | bootstrapped target | — | — | per-association KTD with a TD evidence clock | — | (A arm) | nexting as trained state, with variance and certainty |
| **EG4** | — | lived per-association timescale | lived rate | — | — | process noise as state, at the association's own interval | — | steady-state level-3 step, keyed | — |
| **EG5** | window + memory | — | nests GDN | — | — | KDN in a two-tower read; tied OU noise | — | — | — |

---

## Most promising and boldest

- **Most promising: EG1.**
  - Every identity re-derives, including the J = 2 closed form through Lagrange and Cauchy–Binet. The square-root-free gain is finite at π = 0.
  - Its one serious defect is one code line (fp64 B).
  - It is the code base that EG2, EG3 and EG4 enter as settings.
- **Boldest: EG2.**
  - It is still the only design that changes the *representational* answer to a contradiction.
  - With the carry, a moment is now one belief across its whole minute: the first exact one-cause-per-trial latent-cause filter inside a trained recurrent state that I know of.
  - Runner-up: EG3, for Kalman TD with a correct evidence clock.

---

## Joins and special cases (each at most three equations)

**Accepted:**
1. **EG2 ⊂ EG1 as `second = cause`:** EG2's lines behind EG1's interface. **3 lines.** It needs the log-posterior table (EG2-S1).
2. **EG4 ⊂ EG1 as `second = vol`:** EG4's (1)–(2) replace EG1's (1·v)–(2·v) (EG1-m3). **3 lines.**
3. **EG3 ⊂ EG1 as `target = td`, `rows = discounts`, with `second ∈ {cert, spread, vol}`.** vol × td is three lines: M, A, read (EG1-m4). One `td_evidence` function (EG3-m1).
4. **EG5-K with forward projection ≡ EF1-C/delta's certainty line at J = 1** in the φ-feature metric, with KDN's OU predict (EG5-S1).
   - It is a kinship that can be tested. It is not a join into EF1, because n beside Λ would be a fourth state.
5. **New: causes of discounted futures (EG2 × EG3), 3 lines.**
   - Under `target = td`, every moment has exactly **one** closing: its TD write at t + 1.
   - So line (1) needs **no carry table**: a_t = softmax(log(ñ + α_t/K) + ℓ(code_t, y_t)) is a function, not a state.
   - Line (2) is EG2's conjugate write with the TD target y = (1 − γ)f + γM̄q_t and EG3's φ^TD.
   - Line (3) is EG2's mixture read on A(τ) and B(τ).
   - **One cause per moment holds by construction**, and EG2-S1 and EG2-m1 vanish. The price is reach by bootstrapping in place of lived 60-s targets (EG3's R1 aliasing).
   - I propose it for EH; nothing is decided.

**Refused (four or more assignments):**
- cause × vol (M, Λ, A, a-table, read);
- cause or vol with the store;
- EG5's n inside EF1;
- EG3 with V and Λ together.

---

## For the home desktop (proposed, not decided): picks from all rounds since EA

1. **EG1, the code base** (absorbs EE1, EE2 reduced, EF1).
   - First wave with the store gated: **≈ 40–75, central ≈ 57 GPU-hours**.
   - Store tier on its trigger: +20–36.
   - Prerequisite: EG1-S1's fp64 B and T26″, before phase 0 closes.
2. **EG2 inside EG1** (`second = cause`, `cause_per = moment`, the log-posterior table).
   - Gate about 12 runs, with `cause_birth` drawn; full runs: main, no births, prior-only, with C/slot shared; one long run.
   - **≈ 10–16, central ≈ 13 GPU-hours** (2.6–4.6 h per epoch by EG2's figures).
3. **EG5, with arms K, C and kdn_fwd**, the only non-map family.
   - **≈ 13–20, central ≈ 16.**
   - **Plus EG3-C as a cheap shared arm beside C/slot (≈ 3–5)**, with EG3-S1's statistic and the rate test.

**In all: about 66–116, central ≈ 89 GPU-hours** (≈ 3.7 days on one 24-GB GPU). With the store tier: ≈ 86–152, central ≈ 117.

- **Second wave:**
  - EG3's V and A arms with the 60–120-s band (≈ 20–35);
  - EG4 with EG4-S1's centring (≈ 21–36, by EG1's figure);
  - the cause × td join if EH writes it.
- I differ from v6 only in taking EG5 as the third pick (v6 prices EF2 or EF6 both ways), and in adding EG3-C at gate-plus-one-run cost.

---

## Slots for round EH (a deepening round)

### Six designers, three critics (if EH starts before 2026-12-23 03:00 KST)

| Slot | Kind | Content |
|---|---|---|
| **EH1** | deepens EG1 | **The code base v3, frozen:** B in fp64 at J > 2 with T26″ (EG1-S1); T26′'s tolerance (m1); one `td_evidence` with φ^TD (m2); EG4's vol lines behind the interface (m3); vol × td supported (m4); `hold_stat = certainty` in C, the tracker's population defined, `chol_active` gradcheck (m5). |
| **EH2** | deepens EG2 | **Causes, numerically safe:** the log-posterior table (EG2-S1); likelihood tempered by w_i (m2); `ctx_at = last` at the gate and the refiling log (m1); the G5 statement on filing by size (m3). |
| **EH3** | new join (EG2 × EG3) | **Causes of discounted futures:** one cause per moment by construction (join 5), in three lines; its harness entry and its nesting arms (EG2 with `target = lived`; EG3-C with K = 1 cause per slot). |
| **EH4** | deepens EG3 | **TD on the lived part:** the fresh-part statistic z_f (EG3-S1) with T17′ on switching keys; B at a lower envelope (m2); the A arm with level centring. |
| **EH5** | deepens EG4 + EG5 | **Precision and changeability, consistent at every level:** EG4's level-consistent bracket c(level) (EG4-S1), both seats in τ (m1), the last-touch cache (m2); EG5's kdn_fwd arm (EG5-S1), the corrected stationary gains (m1), the free-noise bound (m3). Two files under one designer, or one file per family; the coordinator chooses. |
| **EH6** | specification | **Harness v7:** the centre column for squared statistics; `td_evidence` bound; the cause × td entrant through the template; re-priced with the picks above. Exempt. |

### Two designers, one critic (if EH starts after 2026-12-23 03:00 KST)

| Slot | Kind | Content |
|---|---|---|
| **EH1** | deepens EG1 + EG2 | **One code base with causes, numerically final:** EG1-S1, m1–m5; EG2-S1, m1–m3 as `second = cause`; the nesting at C_max = 4 kept bit for bit. |
| **EH2** | deepens EG3 + EG4 | **TD with certainty or changeability, centred at every level:** EG3-C with the fresh-part statistic and φ^TD; the A arm with EG4's lines and c(level); join 5 (cause × td) written as an arm if it stays at three lines. |

The single critic covers mathematics, trainability and principles together, and checks both files against harness v6.

---

## Statement

No experiments, training or simulations were run for this review, and no data was opened. The private checks in /tmp/claude-0/CCEG1/ are algebra and token counts only, and are not evidence. No operator switch is decided, and no fixed text for Claude is proposed.
