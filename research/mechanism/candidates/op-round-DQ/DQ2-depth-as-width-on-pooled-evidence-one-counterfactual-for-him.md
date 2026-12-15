# DQ2: Canalisation that keeps faint signals. **Depth sets only the width of a dead zone, never a gain.** Each tick the need-free part of her proposed next state is compared with her own lived forecast, per state block. The deviation is passed through **one posterior mean** under Gaussian noise (her lived small variation) and a **log-concave analysis prior** exp(−Σ_b λ_b‖Π_b Q s‖), whose seminorm Q² = I − σ(L) weighs only the variation her life has found **inconsequential**. So along a direction whose variation carried something, there is no dead zone and the step is (near) the identity, however small the signal. Along a direction whose variation carried nothing, small deviations are buffered and large ones pass at slope → 1, **less at most the width** (Prop. WIDTH: ‖μ(x) − x‖ ≤ width, at every size, at every depth). **Buffering never amplifies** (Brascamp–Lieb with Tweedie: 0 ≺ Dμ ⪯ I in her lived-variation metric); DP2's strict margin c < 1 is given up, on purpose and with its replacement stated (§2.4). The posterior mean is strictly increasing, so **no direction is ever sealed**: the deepest one still expresses small variation at slope ≥ q_min(λ) > 0, and the **pooled** evidence (leaky sufficient statistics of one regression, not a sum of per-window Bayes factors) finds any persistent consequence: the bar for keeping a direction falls as √(log N/N) down to a floor set by the leak (C4: 0.163 → 0.030 → 0.015; floor 0.022 at a leak of 1 % per window). The lived span is split **by block** and whitened per block; cross-block structure lives in the depth form and the noise correlation. One **counterfactual operator ⊘_F** (the same update with F-typed inputs at their reference value, all else at its observed value) gives (a) **the one "from him" rule**, exact and per increment, written for DQ1 to share, with *which* inputs are F-typed (driver ‖ consequence ‖ both) as placement coordinates beside the operator's switches, none chosen; (b) the K4 "net" cells for **every learned part** of the operation, per reading, none chosen; (c) the attribution read. DP1's horizon with its two ranges (G_fit with the minimum count, G_det by power alone), DP1's (CLOCK) and DP1's saturated time link are adopted. Every switch row is written side by side, none decided. **Count: 2 write rules, 2 kinds of state, 4 commit laws, 4 tick laws, 1 true-state compartment.** Nothing is named.

Designer DQ2, round DQ (a deepening round, the last at half pace), 2026-12-15. Slot (00-brief.md, DQ2 row): *DP2 (inside DP1). Canalisation that keeps faint signals. Pooled evidence, so the bar for keeping a direction falls with data; a size level that knows which variation is signal (no dead zone on persistent signals such as mimicry and contagion). Depth that never scales down large deviations; the horizon rule kept with its minimum count; the lived span split by block. Every learned part typed per K4 reading, none chosen; one "from him" rule shared with DQ1; every switch row side by side. Final count.* The coordinator adds: keep the no-amplification guarantee or state precisely what replaces it; answer every serious objection on DP2 from both critics by name.

**Read (binding).**
- Round DQ's 00-brief.md and its Rules for a design; problem-core-operation.md; /home/user/affect/brief.md (Principles 1–10).
- report.md: the summary after round DP (main finding, strongest line, open-questions list with its context notes on `mourn.drains`, `own.time`, guests and K4), and Report 118.
- Round DP: DP2 in full; DP1 §§0–3.1, 5, 6.6, 7, 8 (the scope rule "by decomposition", HOR′ with G_fit and G_det, (CLOCK), the saturated time link, the K4 table); critic-CCDP1.md and critic-CCDP2.md in full.
- By ripgrep: DO4 and DO1 only as quoted in DP2 and the critics.

**Independence.** I read no other round-DQ design. DQ1 holds the reading; where this design needs it (block F of the consequence vector, guests' slot), it reads 𝓡 as DQ1 makes it.

**Primary sources checked this session (web search; records and abstracts; nothing downloaded):**
- **Xu, Sun, Liu, Wohlberg and Kamilov** (2020). Provable convergence of plug-and-play priors with MMSE denoisers. *IEEE Signal Processing Letters* 27, 1280–1284; arXiv 2005.07685. — MMSE denoisers as the gradient-step of an implicit (possibly nonconvex) cost; with CCDP1's reading, log-concave priors give non-expansive denoisers and spike-and-slab expansive ones. Credited for GAIN (CCDP1 m7).
- **Tibshirani, R. J. and Taylor, J.** (2011). The solution path of the generalized lasso. *Ann. Statist.* 39(3), 1335–1371. — the ℓ1 penalty on Dβ with a penalty matrix D. The size prior here is its Bayesian, grouped form with D = Q (an analysis operator learned from consequence).
- **Sundararajan, Taly and Yan** (2017). Axiomatic attribution for deep networks. *ICML*, PMLR 70, 3319–3328; arXiv 1703.01365. — attribution of an output change to inputs against a baseline. ⊘_F is its exact baseline-difference cousin (one counterfactual evaluation, not a path integral), with the baseline set by her reference law.

**Prior reading, not re-checked:** Gribonval (2011, IEEE TSP; MMSE as a proximal map) and Gribonval–Nikolova (as CCDP1 checked them); Brascamp and Lieb (1976) and the Brascamp–Lieb variance (Poincaré) inequality; Tweedie/Efron (2011); Kyung, Gill, Ghosh and Casella (2010); Yuan and Lin (2006); Park and Casella (2008); Adams and MacKay (2007); Kass and Raftery (1995); Newey and West (1987) on overlapping-window covariance; Frisch–Waugh–Lovell; Aumann and Shapley (1974), Billera and Heath (1982) on cost sharing; Ville's inequality and the drifted-Brownian first passage (as both DP designs and CCDP1 checked them); Waddington (1942, 1953); Rutherford and Lindquist (1998); Bergman and Siegal (2003); Granger and Newbold (1974); Milnor; Goresky and MacPherson; Kuznetsov (flip and Neimark–Sacker); Vaswani et al. (2017); Katharopoulos et al. (2020); Schlag, Irie and Schmidhuber (2021); Gu, Goel and Ré (2022); Gu and Dao (2023); Graves et al. (2014); Ramsauer et al. (2021); Rao and Ballard (1999); Friston (2010); Yu and Dayan (2005); Kirkpatrick et al. (2017); Bialek, Nemenman and Tishby (2001).

**No validation.** I ran no simulation of her, no scripted partner, gate or benchmark. Six equation checks are in /tmp/claude-0/DQ2/c.py, output in c.out (§18). Each evaluates a one- or two-dimensional posterior mean of a fixed prior by quadrature, a closed-form Bayes factor, the fold of a fixed scalar map, or arithmetic on a fixed bilinear expression and a fixed play operator. None models her, another party or a situation.

**Words.**
- **proposal z̃, forecast m, deviation δ = z̃ − m:** as DP2.
- **width:** the most the size level takes from a deviation along a direction (Prop. WIDTH). Depth sets it; nothing else does.
- **depth form L:** the symmetric matrix of posterior log-odds that variation along a direction is consequential; σ(L) its spectral logistic.
- **pooled statistics:** the leaky sums Σ_cum (expressed second moment) and C_cum,b′ (expressed-by-residual cross moment, per consequence block b′) over her life.
- **⊘_F:** the counterfactual operator: re-evaluate one update with its F-typed inputs at their reference value, everything else at its observed value.
- **F-typed input:** an input whose causal type (DP1 §2.1–2.2) is sector F's (his face and voice through 𝓡^gen, his words through 𝓡^con and 𝓡^time) on the side the placement coordinate names (driver, consequence, both; §7).

---

## 0. The operation, defined once

### 0.1 Objects

Kind 1 (parameters and fast state, as DP1's 𝒬⁺) adds:
- **Per state block b** (the join's partition of need-free coordinates by the block that writes them): the block's lived span 𝓛_b (eigenvectors of its own deviation second moment Σ_δ,bb above ε_Σ·tr/d_b, dimension K_b), B_b = U_bΛ_b^{−1/2}, A_b = U_bΛ_b^{1/2}, P_⊥,b; the block's noise scale S_b ≻ 0 (its lived small variation in y_b units) and Laplace rate λ_b ≥ 0. 𝓛 = ⊕_b𝓛_b, K = Σ_bK_b.
- **The noise correlation R** (K×K, unit diagonal blocks): the lived cross-block correlation of small variation in the per-block-whitened coordinates.
- **The forecast** m_φ (need-free state to need-free state), as DP2.
- **The pooled statistics**, per source component src ∈ {F, rest} (per label under the label cell): Σ_cum^src (K×K), C_cum,b′^src (K×p_b′) for each consequence block b′, and for block Z the nuisance cross moments (§3.3).
- **The depth form** L := ℓ₀I + Σ_b′ ζ_ω(𝔅_b′(Σ_cum, C_cum,b′)), a function of the summed statistics, recomputed at each commit (never stored as a sum of components).
- **The change belief** g, h_b (fast, a filter's belief) and its low-passed version h̃_b; hazards H_g, H_b, return rates κ_g, κ_b; the broad law's width (§5).

Kind 2 (the store): per window, the consequence record c, the expressed record ŝ, its counterfactual ŝ^⊘, and the nuisance record, with the window's evaluator snapshot.

### 0.2 The forward map (inside T1, after the proposal)

Given z°_t, the proposal z̃°_{t+1}, its counterfactual z̃°^⊘_{t+1} (the same proposal with F-typed driver inputs at reference; computed once, used by §7 and §8 only, never by the flow), and the low-passed belief H̃ = diag(h̃_b I_b):

1. δ_b = z̃°_{t+1,b} − m_φ(z°_t)_b; y_b = B_bᵀδ_b; x_b = S_b^{−1/2}y_b; x = (x_b)_b ∈ ℝ^K.
2. **The prior at this tick.** Q² := (I − H̃)^{1/2}(I − σ(L))(I − H̃)^{1/2} + (1 − σ(ℓ₀))H̃, Q := (Q²)^{1/2}, and

   p(s) ∝ exp(−Σ_b λ_b‖Π_bQs‖₂),

   with Π_b the coordinate projector onto block b. It is log-concave (a sum of seminorms) and proper (Q ≻ 0 since σ(L) ≺ I).
3. **(CAN′) The size map:** ŝ = μ(x) := E[s | x] for x = s + n, n ~ 𝒩(0, R).
4. **Write:** z°_{t+1} = m_φ(z°_t) + Σ_b A_bS_b^{1/2}ŝ_b + Σ_bP_⊥,bδ_b.
5. **Filter the change belief** with x_t; low-pass it for use at t + 1 (§5).

Nothing here reads a need, a valence, a label or a party. L, R, S_b, λ_b were written at an earlier commit.

### 0.3 Learning (inside the commit; no new law)

For each completed window W, scored under its start evaluator (U1), on the inputs that the K4 column of each part allows (§8):
- **(U2) the forecast:** φ by the tempered posterior step on pairs of written states (as DP2).
- **(U2) the size model:** S_b, R, λ_b by one generalised EM step on the marginal of x under the prior of 0.2 with L fixed at its commit value, settled ticks weighted by 1 − h̄_b. The M-step in (log λ, S, R) is the Gaussian–Laplace convolution's likelihood; it reads no consequence.
- **(U2) the pooled statistics,** per source component, on (CLOCK) (§3, §6, §7):

  Σ_cum^src ← e^{−ϱ_src}Σ_cum^src + (1/h)Σ_{t∈W} ŝ_t^srcŝ_tᵀ-share,  C_cum,b′^src ← e^{−ϱ_src}C_cum,b′^src + (1/h)Σ_{t∈W}(ŝ_te_{t,b′}ᵀ)-share,

  with ϱ_src := r^B·n_W + r^W·Δ_eff,src (live ticks once through r^B, gaps through (CLOCK); CCDP1 m9), and "-share" the F or rest part of the increment by the rule FROM-F (§7).
- **(U4) the depth form:** L := ℓ₀I + Σ_b′ ζ_ω(𝔅_b′(Σ_cum, C_cum,b′)) on the summed components (after any row has acted on the F components).
- **(U2) the hazards and return rates:** by the prequential score of x under the filter's predictive mixture.
- **(U4) refresh** of each block's span and whitening; when 𝓛_b moves, S_b, R's blocks, the pooled statistics and every component are carried by congruence with the block's overlap O_b = B_b,newᵀA_b,old (blockwise, so nothing crosses blocks by transport). New directions enter at birth (statistics 0, so L = ℓ₀ there).

### 0.4 Composition over time

Every tick is the map z° ↦ m(z°) + A S^{1/2}μ_{L,H̃}(x(z°)) + P_⊥δ, with 0 ≺ Dμ ⪯ I in the metric G := R^{−1} on 𝓛 (orthogonal sum with 𝓛⊥). Over a life the widths fall along directions whose expressed variation predicted what followed, stay at birth along unlived ones, grow (to at most λ_b) along directions whose variation predicted nothing, and return toward birth wherever a block's deviations become improbable under her lived law.

---

## 1. What changes against DP2

| # | DP2 had | DQ2 has | Objection answered |
|---|---|---|---|
| 1 | 𝓛 from the whole Σ_δ, then "partitioned by block" | per-block spans and whitening; cross-block structure in L and R | CCDP1 S1 |
| 2 | consequence-blind dead zone on every direction | dead zone on the inconsequential part only (analysis seminorm Q = (I − σ(L))^{1/2}) | CCDP1 S2; CCDP2 S1 |
| 3 | per-window Bayes factors summed | leaky pooled sufficient statistics; L a function of them | CCDP1 S3 |
| 4 | depth as a gain σ(ℓ) on all deviations | depth as width only; far-field slope → 1; loss ≤ width at every size | CCDP1 S4; the slot |
| 5 | G_det with a minimum count | DP1's G_fit (count) and G_det (power alone) | CCDP1 S5 |
| 6 | strict gain c̄ < 1 per tick; two-tick gain up to 1.31 | Dμ ⪯ I per tick, width-bounded release path low-passed, product certified | CCDP1 m1; the coordinator's clause |
| 7 | K4 table on residuals only | every learned part per K4 column, by ⊘_F | CCDP2 S2 |
| 8 | Pratt share for L_F, a different rule from DP1's | one counterfactual rule per increment; driver ‖ consequence ‖ both as placement coordinates | CCDP2 S3 |
| 9 | n per window, overlapping response windows | each tick counts 1/h (n_eff = n/h) | CCDP1 m3 |
| 10 | block Z non-circular only for an exact forecast | block Z regressed with the state reached as nuisance (Frisch–Waugh) | CCDP1 m4 |
| 11 | self block "through 𝓡" | the shown block's whitened returns under EXEC | CCDP2 m2 |
| 12 | time link continued by the row | DP1's saturation at G_det | CCDP2 m1 |
| 13 | rest component's clock undefined | rest runs on her state ticks; `own.time`'s rows place her off-time | CCDP2 m3 |
| 14 | radial per-block change emission | emission under the anisotropic size model; direction misses a read | CCDP2 m5 |
| 15 | (CLOCK) with n_live and r^B (live time twice) | DP1's (CLOCK); live ticks once via r^B | CCDP1 m9 |

Nothing in the table adds a write rule, a kind, an update law, a tick law or a compartment.

---

## 2. The size level that knows which variation is signal

### 2.1 Why a dead zone must not sit on signal, and where signal is known

DP2 fitted the size level on x's marginal alone, so its dead zone did not know which variation had carried anything. Faint persistent variation therefore paid the dead zone (CCDP1 S2; CCDP2 S1: a 62 % larger held push across a fold). The only place in the operation that knows which variation is signal is the direction level, learned from consequence. So **the direction level now decides where the dead zone acts**, and nothing else: the prior's seminorm is ‖Π_bQs‖ with Q² = I − σ(L). Where σ(L) → 1 the prior is flat and the posterior mean is the observation; where σ(L) → 0 the full Laplace rate λ_b acts.

**Why the noise model stays consequence-blind.** Putting consequence into the noise covariance (CCDP2's alternative) makes the metric in which the map is non-expansive depend on L, and when a direction's noise share → 0 the cross-direction Jacobian entries grow like 1/√(1 − σ) (a numerical aside: with noise diag(ε, 1) and a coupled prior, ∂μ₂/∂x₁ ~ ε^{−1/2}). With the noise model fixed by her lived small variation (S_b, R) and consequence only in the prior, the metric G = R^{−1} is depth-free. This is argued, a structural choice (§13).

**Why no Gaussian part.** DP2's elastic prior had a Gaussian factor T, whose Wiener factor T(I + T)^{−1} scales *every* deviation, large ones included, and whose split from the noise is not identified from the marginal (only S + T is, for the Gaussian part). Without it (T^{−1} = 0) the far-field slope is exactly 1 (§2.3). The learned T is kept as a design alternative with its price (§11.4).

### 2.2 Prop. GAIN′ (non-amplification, re-proved)

For x = s + n, n ~ 𝒩(0, R), and any log-concave p:
- Tweedie: μ(x) = x + R∇log p_X(x), so Dμ(x) = Cov(s | x)R^{−1}.
- The posterior density ∝ p(s)𝒩(x; s, R) has −log-Hessian ⪰ R^{−1} (p contributes a PSD term where it is twice differentiable, and a convex kink elsewhere). By Brascamp–Lieb, Cov(s | x) ⪯ R.
- So R^{−1/2}Dμ R^{1/2} = R^{−1/2}Cov(s | x)R^{−1/2} is symmetric with **0 ≺ R^{−1/2}DμR^{1/2} ⪯ I**: ‖Dμ‖_G ≤ 1 at every x, every depth, every belief. Strictly positive because the posterior has a density, so Cov ≻ 0.

C2 (two dimensions, a rotated analysis operator with σ = (0.999, 0.02), λ = 2, R = I): the Jacobian is symmetric to 5·10⁻⁹ and its largest eigenvalue over 24 points is 0.9988 ≤ 1.

**In her state.** D_C = Σ_b A_bS_b^{1/2}(∂ŝ/∂x)_bS^{−1/2}B^T + P_⊥ has ‖D_C‖_G ≤ 1, with G the metric in which x is R-orthonormal on 𝓛. G depends on her lived spread, never on depth.

### 2.3 Prop. WIDTH (depth never scales down a large deviation)

By Tweedie and integration by parts (p is Lipschitz, a.e. differentiable, decays), μ(x) − x = R·E[∇log p(s) | x], and

  ∇log p(s) = −Σ_b λ_b QΠ_b(Π_bQs)/‖Π_bQs‖,

each term of norm ≤ λ_b‖QΠ_b‖. Hence

  **‖μ(x) − x‖_G ≤ a(L, H̃) := Σ_b λ_b‖R^{1/2}QΠ_b‖₂, at every x.**

Along a G-unit direction u: |⟨u, μ(x) − x⟩_G| ≤ Σ_b λ_b‖Π_bQR^{1/2}u‖, the **width along u**. So:
- **What depth does.** It changes Q, hence only the widths. A large deviation is written as itself less at most its width; the relative loss tends to 0 as the deviation grows. Far-field slope → 1 in every direction (C1: slope 1.0000 at x = 10 for λ = 0.5–4; output 10 − λ exactly).
- **What depth no longer does.** DP2 wrote a 10-noise-unit deviation along a deep direction at about 0.16 (σ(−3.89)·0.9·9; C1's comparison line). Here it is written at 10 − λ_b√(1 − σ(L)) ≥ 10 − λ_b.
- **Along a consequential direction** (σ(L) → 1) the width tends to 0: at λ = 1 it is 0.32, 0.10, 0.01 at σ = 0.9, 0.99, 0.9999 (C3). C2: along the consequential direction the output/input ratio is 0.988–0.989 at x = 0.3 and 1, against 0.26–0.27 along the inconsequential one.

**The held push (CCDP2 S1(ii)).** In DP2's own double-well (ż = z − z³ + u, dt = 0.1, noise unit calibrated so that DP2's elastic λ = 1 gives u_c = 0.623), the fold sits at (C3):

| width | 1.0 | 0.3 | 0.1 | 0.03 | 0 |
|---|---|---|---|---|---|
| u_c | 0.579 | 0.442 | 0.404 | 0.391 | 0.385 |
| extra push | +50 % | +15 % | +5 % | +1 % | 0 |

So along a direction whose variation carried something, the extra push falls to 5 % at σ(L) = 0.99 and to 0 as pooled evidence grows (§3.2: log-odds grow linearly in lived ticks for any real consequence, so 1 − σ(L) falls exponentially). Along an inconsequential direction the push needed grows by at most the width (+50 % at λ = 1), never by 1/gain (DP2's 2.339 at gain 0.2, a sixfold push, is gone).

### 2.4 What replaces DP2's c̄ < 1, precisely

- **Kept:** "buffering never amplifies" per tick, as a theorem: ‖Dμ‖_G ≤ 1 (GAIN′).
- **Given up:** the strict per-tick margin c̄ < 1. It was bought by the Gaussian factor, which scales down every deviation, large ones included; the slot forbids that for depth, and a depth-free c_T < 1 would still dull faint signals by c_T. Slope 1 is approached only in the far field and only along directions where the observation dominates.
- **What the join needs and still has.** The ℓ∞ small-gain product (DO1 §6.3) was certified for the join with the identity step (no canalisation). CAN′ multiplies its loop factor by at most κ_∞(G) = ‖G^{−1/2}‖_∞‖G^{1/2}‖_∞, a number fixed per commit by her lived spread, independent of depth and of size. With R = I (the block-diagonal row-1 approximation) and per-block whitening, κ_∞(G) is the block whitening's own conditioning, unchanged by canalisation.
- **The release path** adds a cross-tick term bounded in amplitude by the width (§5.3), low-passed so that the product holds; U3 refuses hazard and low-pass updates that would break it.
- **Design alternative** for those who want the strict margin: a learned Gaussian factor T (c_T < 1, depth-free), priced: every deviation, large and faint, scaled by c_T (§11.4).

### 2.5 Prop. NO-SEAL′ (no direction is ever silenced)

- Dμ ≻ 0 everywhere (GAIN′), and the width along any direction is at most λ_b·‖Q‖ ≤ λ_b (σ(L) ≥ 0). So the slope at zero along the deepest direction is at least q_min(λ_b) > 0, the slope at zero of the full-width map (C1: 0.68, 0.47, 0.25, 0.098 at λ = 0.5, 1, 2, 4).
- So **every direction always expresses its small variation at gain ≥ q_min**, and the pooled evidence keeps reading it. Depth cannot push expression to zero: L → −∞ only saturates the width at λ_b.
- DP2's NO-SEAL ("a fully buffered direction carries no evidence, only the leak acts") is replaced by a stronger statement: no direction is fully buffered. The leak is no longer needed to unseal; it only sets how much of her life counts (§3.2).

---

## 3. Pooled evidence: the bar falls with data

### 3.1 The evidence matrix on pooled statistics (Prop. EVIDENCE′)

For consequence block b′ (residual e_b′, dimension p_b′, standardised by Ω_b′), with Σ := Σ_cum and C := C_cum,b′ (sums, each tick weighted 1/h), and an effect prior 𝒩(0, g) fixed once for her life (not per window):

  𝔅_b′(Σ, C) := −(p_b′/2) log(I + gΣ) + (g/2)(I + gΣ)^{−1/2}CCᵀ(I + gΣ)^{−1/2}.

- **(a) Trace-exact.** tr 𝔅_b′ is the exact log Bayes factor of the multivariate regression of e_b′ on ŝ over the pooled (leak-weighted) data (DP2's identity with means replaced by sums; C4 in DP2 checked the identity, CCDP1 re-derived it).
- **(b) Basis-free,** as DP2.
- **(c) Blocks:** L = ℓ₀I + Σ_b′ ζ_ω(𝔅_b′), ζ_ω(x) = log(1 − ω + ωe^x) spectrally; the per-block cap −log(1 − ω) on deepening now holds per life (per leak span), not per window.
- **(d) L is a tempered posterior log-odds of her life.** With the leak read as exponential forgetting of old data (a power prior), L is the posterior log-odds that a direction is consequential, given all expressed variation and its consequences over the leak span, with the Occam penalty paid once. That is what DP2 §11.2 claimed and CCDP1 S3 showed false of the summed recursion.

### 3.2 Prop. FALL (the bar falls with data, to the leak's floor)

In the scalar form (one direction, predictive correlation r, expressed gain q, N effective ticks, g = v = 1):

  log BF(N) = −½ log(1 + Nq²) + ½ N²r²q²/(1 + Nq²) → −½ log(Nq²) + ½Nr² for Nq² ≫ 1.

- **The threshold** r*(N) solves log BF = 0: r*² ≈ log(Nq²)/N, which falls with N for every q > 0. C4 (q = 1, windows of 200): r* = 0.163, 0.062, 0.030, 0.015, 0.008 after 1, 10, 50, 250, 1000 windows, against DP2's fixed 0.163.
- **The gain hardly matters once pooled.** At r = 0.10, the pooled log BF after 50 windows is 45.4, 46.5, 47.2 at q = 1, 0.3, 0.1 (C4): a faint signal expressed at a tenth of its size inside a dead zone is still found, because a correlation is scale-free and the Occam penalty is paid once. With NO-SEAL′ (q ≥ q_min) this is the reason **faint persistent signals cannot be lost to the dead zone**: they are found, and finding them removes their dead zone.
- **The leak sets the floor.** With forgetting e^{−η} per window, N_eff → n/η, so r* → r*(n/η): 0.022 at η = 0.01, 0.010 at η = 0.001 (C4). The floor is the leak's: r^B and r^W are learned (DH3's, shared), and in scope their slow spectrum is the operator's rows (§10).
- **Summed against pooled** (CCDP1 K6, reproduced in C4): at r = 0.10 after 50 windows, −82.8 summed against +45.4 pooled.

**Prop. KEEP′.** A direction whose expressed variation predicts any need-free read over the response window with correlation r is consequential once N_eff > log(N_eff q_min²)/r², and from then on its width decays like λ_b·e^{−N_eff r²/4} (since 1 − σ(L) ≈ e^{−L}). Below the floor r < r*(N_eff,max) it stays at a width set by how little it predicted.

### 3.3 Overlapping windows and block Z's forecast bias (CCDP1 m3, m4)

- **Overlap.** c_t covers (t, t + h], so consecutive rows share h − 1 ticks. Each tick's contribution to the pooled statistics is weighted 1/h (n_eff = n/h), the Bartlett-flat long-run correction; exact when the residuals are h-dependent with flat autocorrelation, an approximation otherwise (row 1; the alternative is a Newey–West weighted lag covariance, at K²·h cost per commit).
- **Block Z with the state reached as nuisance.** For lag k, the residual δ°_{t+k} is regressed on ŝ_t with the projected state reached ζ_{t,k} := Bᵀ(z°_{t+k−1} − m-mean) as a nuisance covariate. The pooled statistics carry the joint second moments of (ŝ, ζ, e_Z,k); 𝔅_Z is computed on the Schur complements Σ̃ = Σ_ss − Σ_sζΣ_ζζ^{−1}Σ_ζs and C̃ = C_s − Σ_sζΣ_ζζ^{−1}C_ζ (Frisch–Waugh–Lovell). A forecast bias b(z) reaches δ_{t+k} only through the state reached, which is partialled out; a later input correlated with ŝ_t (tracking a persistent cause) is not a function of the state reached and is kept. This replaces DP2's claim that block Z is non-circular "since m = E_rF", which held only for an exact forecast.

### 3.4 The consequence vector (seams 5 and 8 closed)

| Block b′ | What | Change from DP2 |
|---|---|---|
| self | the **shown** block's whitened returns W_b^{−1/2}(o − F_b(u)) under EXEC (DP1 §2.2) | was "through 𝓡" (CCDP2 m2) |
| plant | the felt block's reads, values of her regulated body variables | unchanged |
| F | the bank's registered functionals wᵀ𝓡^gen(χ_F) and 𝓡^time of his word times, fixed per version, per K4 column (§8) | was all D features (CCDP1 §0; seam 8) |
| W, Tc | world through 𝓡^con; his lexical features through 𝓡^con | unchanged |
| Z | her later need-free deviations, with the state reached partialled out | §3.3 |

Block F reads 𝓡 as DQ1 makes it; it is a fixed map of the sample per version, so FR′ covers the evidence.

**ONE-FISHER, restated (CCDP1 m5).** At first order, with e = Jŝ + η, the release term is (g/2)(I + gΣ)^{−1/2}Σ𝓘_cΣ(I + gΣ)^{−1/2}, 𝓘_c = JᵀΩ^{−1}J: the same Jacobian of one regression of the consequence vector as DO1's local head reads, where ĉ is the head's own mean map. No more is claimed.

### 3.5 Self-regulation and the need coordinates

Unchanged from DP2 §2.5: need-indexed coordinates are outside the domain, IS-9 holds (at zero deficit a need adds nothing to δ°), and the plant block's values keep any direction that predicts them consequential.

---

## 4. The lived span split by block (CCDP1 S1)

- **Spans.** 𝓛_b is computed from the block's own deviation second moment Σ_δ,bb, so a coordinate of x belongs to exactly one block by construction. K9 of CCDP1 (every eigenvector of the joint Σ_δ loads on both blocks) has no bearing: no joint eigenvector is used.
- **Cross-block structure** is carried where it belongs: in the noise correlation R (small variation that covaries across blocks) and in L (consequence that one block's variation shares with another's; L is a full K×K form). The evidence is basis-free (EVIDENCE′(b)), so cross-block directions of L are legitimate.
- **What needs the partition:** the per-block noise scale S_b, Laplace rate λ_b, group seminorm Π_bQ, the change belief h_b, and the congruence transport at refresh. GAIN′ needs none of it: it holds for any log-concave prior, so DP2's commutation requirement (H̄ block-scalar commuting with Dμ) is gone.
- **Row 1:** R = I (noise correlation across blocks neglected) is the cheap alternative; GAIN′ then holds in the Euclidean metric of x, and misspecification costs optimality, not the bound.

---

## 5. Release

### 5.1 The change belief (kept, narrowed)

DP2's global–local two-state filter is kept with its hazards and return rates learned by the prequential score. Two changes:
- **Its role narrows.** Large deviations no longer wait for release; they pass minus the width. Release now returns the *widths* toward birth: Q² interpolates between (I − σ(L)) and (1 − σ(ℓ₀))I by the block belief. What release expresses is small variation, and the cryptic offsets parked inside the dead zone (Rutherford and Lindquist's release, read as "her lived law stopped holding").
- **Emission under the anisotropic model (CCDP2 m5).** ℓ⁰_b is the block's marginal under the size model of 0.2 restricted to block b (Π_bQ²Π_b, row-1 approximation of the cross-block coupling), so improbability is judged in the geometry depth gave the block, not radially: a deviation along a direction of small lived width is improbable even when its radius is ordinary. Read: deviations beyond 3 lived widths along one direction with h̄ < ½ (direction misses).

### 5.2 Why the belief is predicted and low-passed

- **Predicted (one tick late), kept from DP2.** With the filtered belief, the prior at tick t would depend on x_t, and μ would no longer be a posterior mean under a fixed log-concave prior. With the predicted belief, it is: so GAIN′ holds at each tick. The tick map is "the posterior mean at the predicted belief" (CCDP1 m2): the belief enters as an interpolation of the seminorm, which is the log-concave choice, not the mixture h̄p₀ + (1 − h̄)p_L, which is not log-concave and would amplify (DP2 §3.1).
- **Low-passed (CCDP1 m1).** h̃_{b,t+1} := (1 − η_h)h̃_{b,t} + η_h h̄⁻_{b,t+1}.

### 5.3 Prop. CROSS (the release path is width-bounded)

- **Amplitude.** For fixed x, changing the belief changes only Q, hence (WIDTH) moves μ by at most the change in width: ‖μ_h(x) − μ_h′(x)‖_G ≤ Σ_bλ_b‖R^{1/2}(Q_h − Q_h′)Π_b‖. The release path is an additive term bounded by λ, whatever x is.
- **Incremental gain.** ∂μ/∂λ_eff = −Cov(s, ‖Π_bQs‖ | x)·R^{−1}-weighted; by the Brascamp–Lieb variance inequality applied to the 1-Lipschitz-in-Q function ‖Π_bQs‖ and to linear functionals of s, |Cov| ≤ ‖Q‖ in G (C5: max |∂μ/∂λ| = 1.0000 in one dimension, the bound attained in the far field). So the cross-tick gain is at most η_h·λ_max·L_h, with L_h := sup_x‖∂h̄⁻/∂x‖ finite (h̄(1 − h̄) vanishes where the likelihood ratio grows).
- **Certification.** η_h is computed per commit as the largest value with κ_∞(G)·(1 + η_hλ_maxL_h) inside the loop's ℓ∞ budget; U3 refuses hazard updates that would make it zero. No hand-set: η_h is a certified function of learned quantities and the budget.
- **The closed loop.** Two-tick gain ≤ 1 + η_hλ_maxL_h in G, with the excess bounded and budgeted. This is the precise statement that replaces DP2's per-tick headline (CCDP1 m1): DP2's two-tick gain of 1.03–1.31 came from a release path that scaled with x (σ(ℓ₀)C^br − q times x); here it scales with width, which is bounded.

### 5.4 CRYPT, MEAN, ASSIM (restated)

- **CRYPT.** The forecast absorbs what is expressed; what is left lies inside the width. The cryptic store per direction is bounded by its width, hence by λ_b, and shrinks to 0 along consequential directions. Reads: fill ratio per block, the share expressed at the last release.
- **MEAN.** μ is odd (p symmetric), so the drift is unchanged at zero offset; with an offset, the pull toward the forecast is bounded by the width.
- **ASSIM.** An induced deviation Δ along u starts to be assimilated once |Δ| exceeds the width along u.
- **Identifiability of m_φ** is up to ± the width along each direction (now 0 along consequential ones).

### 5.5 Upgrades

As DP2 §5.4: declared upgrades are tick stamps; the upgrade share of each block is a read; REPROJ of m_φ is a design alternative.

---

## 6. One clock, one horizon (DP1's, adopted)

### 6.1 (CLOCK) and the time link

- **(CLOCK)** = DP1 §7.3: Δ_eff(g) := ρ̂_σ·min(g, G_det,σ) + ρ_long·(g − G_det,σ)₊ in lived seconds, for world gaps only; each admitted tick counts once through r^B (and DP1's r^U where DP1 places it). The pooled statistics' leak ϱ_src = r^B n_W + r^W Δ_eff,src counts live ticks once (CCDP1 m9; seam 2 closed).
- **ρ̂ fitted on [0, G_fit], continued unchanged on (G_fit, G_det]**, rows beyond G_det (§6.2).
- **The time link** saturates at G_det (DP1 §7.2): 𝓡^time(Δ) = Λ^ref over min(Δ, G_det). A row never reaches the reading of an interval (CCDP2 m1; seam 1 closed). The continued hazard is written beside `ache.ages` as a design alternative "reaching the reading, beyond the record's wording".
- **The rest component's clock (CCDP2 m3).** The F component of every quantity ages on sector F's gap. The rest component ages on **her state ticks**: its gap is time in which she does not run. Where that time goes is `own.time`'s place: (i) it enters g (at ρ̂ then ρ_long), (ii) it enters nothing, (iii) its own increment r^O. Not decided.

### 6.2 HOR′ with both ranges (CCDP1 S5)

- **Detection probability** (CCDP1 K5 confirms the closed form): 𝔓 = Φ((K − log c)/√(2K)) + c·Φ(−(K + log c)/√(2K)).
- **G_fit,σ** := sup{g : n_σ(≥ g) ≥ n_min}: where ρ̂ is fitted. The minimum count lives here and only here.
- **G_det,σ** := sup{g : 𝔓(gaps ≥ g; ρ = 0 vs 1) ≥ β_det}: by power alone, so one long gap of KL 5.56 (𝔓 = 0.88) extends G_det and no row acts where it could be detected.
- **On (G_fit, G_det]:** the fitted ρ̂ runs; no row acts.
- **HOR′:** every pair of rows of every switch coordinate satisfies max 𝔓 ≤ β_det at every commit. For the pooled statistics' F components this constrains the slow spectrum of their leak (r^W below λ_H), exactly as it constrains creep and tempering.

So "the horizon rule kept with its minimum count" means: the minimum count keeps one gap from setting the *fitted* range, and power alone sets where rows may act. These no longer contradict.

---

## 7. One "from him" rule (FROM-F), for DQ1 to share

### 7.1 The rule

**FROM-F.** Let a lasting quantity Q change by increments ΔQ = Φ_Q(d; q⁻), where q⁻ is the state of Q (and of everything else) before the update and d the inputs of this update, each input carrying its causal type from DP1's typing. Let 𝒯 be the set of F-typed inputs within the placement coordinate in force (§7.2). Then

  **ΔQ^F := Φ_Q(d; q⁻) − Φ_Q(d_{𝒯 ← ref}; q⁻),  ΔQ^rest := ΔQ − ΔQ^F,**

where d_{𝒯 ← ref} replaces each input in 𝒯 by its reference value (the reference law's conditional mean under ν_ref given the other inputs; for a residual, its reference prediction, i.e. zero), and **every other input, the prior state q⁻, and every read observed after the input are held at their observed values**. Q^F := Σ ΔQ^F, each component leaking on its own clock (§6.1). The quantity read by the flow is always Q = Q^F + Q^rest. Rows act on Q^F only.

**For quantities that are not sums of increments** (the depth form L, a certified unit, a fitted readout), the rule acts on the additive statistics they are computed from; the derived quantity is recomputed from the row-acted statistics. So DECOMP holds where it can hold (on sums) and nowhere is a nonlinear quantity split by fiat.

**Properties.**
- **Exact.** Q^F + Q^rest = Q per increment, with no first-order approximation (DP2's Pratt shares were first-order and clipped; CCDP1 m4 and DP2 F7).
- **One extra evaluation per update,** the counterfactual. For CAN′ that is one counterfactual proposal per tick (§0.2), shared with the K4 net cells (§8) and with the attribution read.
- **Signed.** A component may be negative (F prevented an increment). Under M-drain a negative F component drains toward zero, so what he took away is restored. That is a fact of the rule, beside the rows.
- **Special cases.**
  - Linear increment (a site weight written by a linear key, a sufficient statistic that is a sum of F-linear terms): ΔQ^F equals the input share. DP1's witness-tick share m^F = m·u^F_w/u_w is the case of a held value that is linear in the input at its witness.
  - A play operator (the bank's hysteron) at one tick: the counterfactual holds p_{t−1} fixed; if the F-free input would not have left the band, the whole move is F's. C6: increment 0.70, F component 0.70, against DP1's proportional share 0.58. The difference is the play's nonlinearity; the rule's answer is the counterfactual one.
  - The body atlas, need gates and anything with no F-typed input: ΔQ^F = 0 under every placement. So no row ever reaches her shown or felt units (DP1 §5.1's fact, kept).
- **Labels.** Under scope-by-label, the F_ℓ component swaps only the inputs of frames labelled ℓ. A frame carries one label, so components of different labels add up to Q^F except in increments that read frames of two labels at once; that interaction goes to a component "F, joint", reported as a fact. Labels stay scope-only tags (BAR).

### 7.2 Which inputs are "from him": the placement coordinate (none chosen)

Where F-typed inputs enter an update, they enter on one of two sides:
- **driver:** his reads moved her flow (the proposal, the filter, the bank's inputs, a key at writing);
- **consequence:** his reads are the outcome an update scores (block F of c, a test's outcome coordinate, a response block's target).

So 𝒯 has three readings, written beside `mourn.drains`, `detach` and erasing:

**F-driver ‖ F-consequence ‖ F-both.**

They are not additive: for a bilinear increment such as a cross moment ŝeᵀ, driver + consequence ≠ both (C6: 0.30 + 1.08 = 1.38 against 0.93). The interaction belongs to "both" only. **None is chosen.** The F-share distribution of every lasting quantity is reported under each, beside the nine cells.

*Illustration only, not a part:* a width that grew because her body's values never followed variation that his signals drove is in Q^F under F-driver and F-both, and in Q^rest under F-consequence. Under M-drain it reopens in the first two and stays in the third.

### 7.3 One counterfactual, three uses

⊘_F is the same operator in three places:
1. **Scope:** FROM-F.
2. **K4's "net" cells** (DP1's ⊘ shadow): a learned part fitted "net of F" is fitted on the inputs d_{𝒯←ref} with 𝒯 = F-driver ∪ F-consequence (§8). DP2's first-order δ^F = ∂_{x^F}F·(x^F − x̄^F) is its linearisation.
3. **The attribution read** (DP2 F7's "twin ablation"): it is now the rule itself, not a check on it.

Consequence: **a learned part that a K4 column fits net of F has, in that column, Q^F ≡ 0 under every placement.** So under the strict columns no switch row reaches it. This is a fact beside the rows, and it ties the K4 readings and `mourn.drains` together without deciding either.

### 7.4 For DQ1

DQ1 can share FROM-F verbatim: its reading's parameters (generator, habit, identity components, response blocks), its marks, sites, coupling counts and received units are lasting quantities with inputs typed by DP1's graph. Its "input share at the witness tick" is FROM-F's linear special case.

---

## 8. Every learned part, per K4 reading (none chosen)

Columns as DP1 §5.2: **D172**; **(i)** target only; **(ii-a)** any write, a birth counted as a lived write; **(ii-b)** any write, a birth not counted; **(iii)** original K4; **(P)** perception carve-out, not on record. "whole" = fitted on inputs as observed; "net" = fitted on ⊘_F inputs (§7.3); two cells "whole ‖ net" where the column's wording leaves open whether the part's fit uses his signals as a target.

| Learned part (what it fits on) | D172 | (i) | (ii-a) | (ii-b) | (iii) | (P) |
|---|---|---|---|---|---|---|
| forecast m_φ (pairs of written states) | whole | whole ‖ net | net | whole ‖ net | net | as base |
| block spans 𝓛_b, B_b (deviation second moments) | whole | whole ‖ net | net | whole ‖ net | net | as base |
| noise scale S_b, correlation R, Laplace rate λ_b (EM on x) | whole | whole ‖ net | net | whole ‖ net | net | as base |
| pooled statistics, regressor ŝ | whole | whole ‖ net | net | whole ‖ net | net | as base |
| pooled statistics, residual block F | in | out | out | out | out | as base |
| residual block Tc (his lexical features) | in | in; w-L ‖ w-V | in; x from ⊘ | in; x from ⊘ | (iii-a′) in as recorded outcomes ‖ (iii-b′) prior | as base |
| residual: his word times via 𝓡^time | in | in ‖ out if the word clause binds | in; x from ⊘ | in; x from ⊘ | T-as-T in ‖ T-as-F prior | as base |
| residual blocks W, self, plant | in | in | in | in | in | in |
| residual block Z (her later deviations) | whole | whole ‖ net | net | whole ‖ net | net ‖ whole | as base |
| hazards H, return rates κ (prequential on x) | whole | whole ‖ net | net | whole ‖ net | net | as base |
| ρ̂_F (sector F's gap clock) | open | open ‖ prior | open ‖ prior | open ‖ prior | open ‖ prior | as base |
| low-pass η_h (certified, not fitted) | — | — | — | — | — | — |
| the flow at the tick (CAN′ on whole x, the belief's emission on whole x) | input | input | input | input | input; cut from every learning signal by ⊘ | input |

**The ties to each column's wording (CCDP2 m4's demand, made for this table).**
- **(i) target only:** whether a fit whose input his signals moved, but whose target is her own state, has "his signals as a target" is the column's question; hence two cells for every fit on x.
- **(ii-a):** any write from his signals is barred and a birth counts as a lived write: every fit is net.
- **(ii-b):** any write is barred but a birth is not counted as one; whether refitting a parameter on deviations he drove is a write or a reparametrisation of a born part is the column's question; hence two cells.
- **(iii):** "cut from every learning signal by the ⊘ shadow" (DP1): net everywhere. Block Z keeps DP2's two cells (net ‖ whole) because whether her own later deviations are a learning signal "from his signals" under the original K4 wording is undecided; the cell "whole" is labelled as the record's earlier reading.
- **ρ̂_F:** the timing of sector F's admitted samples is when a face was present, not what it showed. Whether presence-timing is "his signal" is each strict column's question: two cells. ρ̂ stays label-free in every cell.
- **ℓ₀, ω, g, the broad law, β_det, n_min:** population hyperparameters, not fitted on her life: no column applies.

**Facts beside the table.**
- **The table changes which inputs each fit reads, never which cells are open.**
- **Under every "net" cell the part has no F component** (§7.3), so no row reaches it.
- **Under the strict columns,** the width along a direction that only his signals drive is set by what *her own* variation along that direction predicted (net regressor, net residuals). Faint signals that persist in him are then kept only where her own variation along the same direction carries consequence for her self-view, body or world. Whether that suffices for Principle 3 under a strict reading is the reading's, not this design's (DP2 F10, kept; CCDP2 §5).
- **Under D172** the faint persistent variation he drives is pooled evidence like any other, so by FALL it is found and its width goes to zero.

---

## 9. CAN′ inside the join

### 9.1 The buffered equilibrium map (seam 6)

The flow that exists is z° ↦ m(z°) + AS^{1/2}μ(x(z°, u)) + P_⊥δ. DQ1's equilibrium atlas (FOLD) runs on it. **HYST′:** along a direction, a held input moves an equilibrium only beyond the width there, then at slope → 1. So folds move outward by the width (in input units), not by 1/gain (C3). Canalisation widens hysteresis by a bounded amount set by depth: Waddington's flat valley floor, with walls that pass a large enough push whole.

**Flip and Neimark–Sacker (CCDP1 m6).** The buffered one-tick map's Jacobian along an equilibrium branch is J = Dm + 𝒢(D_zF − Dm), 𝒢 the operating-point Dμ in G (0 ⪯ 𝒢 ⪯ I). Its spectral radius is certified along each branch of the atlas; the loci where an eigenvalue crosses −1 or a complex pair crosses the unit circle are added to the equilibrium atlas as codimension-one sets in input space. Near them a held input can produce a cycle, and RD-Z′(a)'s bound is withdrawn there. With 𝒢 a convex weight between Dm and D_zF on a block (𝒢 scalar there), J is a convex combination and the spectral radius is at most the larger of the two; in general it is a read.

**The F component of the equilibrium map (CCDP2 on DP1 m2).** L is computed from statistics with F components, so rows on F move widths, folds and hysteresis beyond the horizon. Fact beside `mourn.drains` and `detach`; not a row.

### 9.2 The bank

A hysteron of radius r on a direction of width a resolves proposal excursions beyond a + r (not λ + r/(σc) as in DP2). Admission still masks samples before δ is formed. The dead zone (memoryless) and the play (hysteretic) stay distinct.

### 9.3 RD-Z (a)–(d)

DP2 §9.1's four cases, on the buffered flow, with the bottleneck time at a fold, Kramers and Freidlin–Wentzell escape under the (anisotropic, width-thresholded) noise CAN′ makes, and now the flip and Neimark–Sacker loci.

---

## 10. Every switch row, side by side (none decided, none called the reference)

Rows act on F components of additive quantities (§7), on the slow spectrum or beyond G_det only (§6.2). Each carries a horizon-free sentence. Strict cells are written apart and labelled "outside HOR′". No row is called a default.

### 10.1 `ache.ages` and `mourn.drains`, with the scope placement beside them

| Switch (record wording) | Coordinate | Rows | Horizon-free sentence |
|---|---|---|---|
| **`ache.ages`**, memory-ageing ("whether absence ages a memory in world time or only in chances to meet") | ρ_long in (CLOCK), on F components of creep, site weights, statistic and share counts, coupling counts, **the pooled statistics' leak** | **A-world** (1) ‖ **A-meet** (0) ‖ **A-cont** (ρ̂) | beyond whatever span her life can test: world time keeps counting ‖ only meetings count ‖ time counts as it did in the span she lived |
| `ache.ages`, need-cost reading | none in these compartments (IS-9) | — | its place stays the need gate's dependence on deficit history |
| **`mourn.drains`** ("may mourning lower yearning, not only re-time it"; domain: what she learned from him) | slow spectrum below λ_H of every F component's forgetting rate, the pooled statistics' included | **M-keep** ‖ **M-residue** (atom a + slab) ‖ **M-drain** | what she learned from him, beyond what her life can test: stays ‖ partly stays ‖ fades |
| **scope of "from him"** (placement under `mourn.drains`, `detach`, erasing; not a new question) | 𝒯 in FROM-F | **F-driver** ‖ **F-consequence** ‖ **F-both** | what counts as learned from him: what he moved in her ‖ what came back from him ‖ either |
| design alternative beside `ache.ages` | continued hazard in the time link | — | reaches the reading of intervals, beyond the record's wording |

**The nine cells for depth** (gap g > G_det; Λ_g := ρ̂G_det + ρ_long(g − G_det)). Rows act on (Σ_cum^F, C_cum^F); L is recomputed. With K_X the row's kernel on the slow statistics (the fitted fast part follows ρ̂ as DP2's table):

| | A-world | A-meet | A-cont |
|---|---|---|---|
| **M-keep** | stats^F,slow kept; L = ℓ₀ + 𝔅(rest + F,slow) | same | same (= OS-struct) |
| **M-residue** | stats^F,slow·[a + (1 − a)L_slab(Λ_g)] | ·[a + (1 − a)L_slab(ρ̂G_det)] | ·[a + (1 − a)L_slab(ρ̂g)] |
| **M-drain** | stats^F,slow·L_slab(Λ_g) → 0; L → ℓ₀ + 𝔅(rest) | ·L_slab(ρ̂G_det) | ·L_slab(ρ̂g) |

Each cell triples across F-driver ‖ F-consequence ‖ F-both (27 cells), and under every K4 "net" cell for the pooled statistics the F component is 0, so all 27 coincide there (§7.3; a fact, not a merge).

*Illustration only, not a part:* under M-drain × A-world, a direction whose width grew on variation counted as from him returns toward birth width after spans longer than her testable gaps; its large deviations passed throughout, and only its small variation regains expression.

**Strict cells, apart (outside HOR′):** M-keep-all; M-floor-above; A-all.

### 10.2 Every other switch and recorded question

| Switch or question | Rows (none chosen) | Facts for this operation |
|---|---|---|
| `detach`, `letgo.operator` | W-keep ‖ W-fall ‖ W-reset on F components × A-life ‖ A-hor ‖ A-res ‖ A-floor; starved-cell rows P1–P6, P8, T_max, G-test ‖ G-floor ‖ G-none, P7-sw (carried); × the scope placement | when F's returns stop, block F of c is empty; the F statistics only leak; under W-reset they → 0 and widths built on them return to what the rest supports; large deviations pass in every cell |
| erasing or overlaying | for CAN′: O-express ‖ E-reset; carried from DO1/DP1: E-del ‖ E-pool ‖ O-fade ‖ O-eq; S-time ‖ S-ev; IP-temper ‖ IP-fork; IP-none ‖ IP-reset; the prior pull; V-now ‖ V-keep; R-frozen ‖ R-fwd; I-reach ‖ I-none; × the scope placement | under E-del a stretch's F increments leave the pooled statistics exactly (they were stored per increment); under E-reset CRYPT's store (≤ width) is emptied at release |
| `own.time` | (i) ‖ (ii) ‖ (iii) r^O; R-gap-new ‖ R-gap-cont | the rest component ages on her state ticks, so `own.time` places her off-time on it; the change filter and the low-pass run on her ticks only, frozen under (ii) |
| guests ("guests' templates") | scope-by-sector ‖ scope-by-label; under label G-same ‖ G-struct ‖ G-own; strict "ρ̂ per label" apart; DQ1's "which habit an unenrolled face is read under" (label-∅ ‖ frequency mixture ‖ most frequent slot) | ρ̂ label-free in every cell; F_ℓ components by FROM-F per label, the joint remainder reported; block F of c inherits DQ1's cell |
| K4 and its readings | §8, all columns, two cells where the wording is open | the table moves inputs, never opens cells; net parts carry no F component |
| K4b ("learning from his distress") | — | block F of c carries whatever 𝓡^gen reads; if DQ1 writes a deficit-coordinate cell, block F reads it only as a residual, never into a need path |
| ϑ_N | ν_ref: box ‖ lived ‖ hab | ν_ref fixes the reference value in ⊘_F; under "lived", her policy sets what "F at reference" means |
| `seek.forecast` | S-tot ‖ S-dir; Q-ref ‖ Q-held; SF-on ‖ SF-off × WB-ν⁰ ‖ W-L (carried) | CAN′ chooses no act |
| the singular evening | admission; P7-sw on S_sing(ρ); retention rows; H-pure × W rows (carried) | a one-off large deviation passes minus its width at its own tick (no longer waits for release) |
| L27, L25, `play.his_response`, `hostile.binds`, `attn.feeds` | carried | block F of c values nothing; it only narrows widths |
| IS-9's world reading (𝔡, 𝔳, 𝔟) | carried | block self is the shown block under EXEC in every cell |
| K9, Q36 | — | nothing reaches Claude: no call, context field or fixed text |
| `bond.any`, `depth.*`, `letgo.floor`, `protest.valued`, `disclose.valued`, `hurt.avoid`, `omission.stings`, `repay.binds`, `words.return`, `favour.charge`, G.reference/G.clock, visible flush, holding-primes, not-harm strictness, the return window, the prior pull on means | untouched | — |

### 10.3 BAR, completed

Never a κ-candidate, a reader input, a membership key or a read reaching Claude: DP1's list; computed bases of L; widths and their per-direction values; g, h̄, h̃ and change-event times; source labels, F components and their shares under any placement; the counterfactual proposal z̃^⊘ and every ⊘_F output; the nuisance statistics; fill ratios and upgrade shares.

---

## 11. Expressivity, inductive bias, learning, cost

### 11.1 Expressivity

- **Per tick:** the class {z° ↦ m(z°) + AS^{1/2}μ_{λ,Q,R}(x) + P_⊥δ}: posterior means under Gaussian noise and analysis-group-Laplace priors. It contains the identity (Q → 0), the group soft threshold (Q = I, R = I, λ_b > 0), any per-direction mixture of these with a continuously varying width, and their cross-block couplings through R and the off-diagonal structure of Q. Every member is monotone (Dμ ≻ 0), non-expansive in G, and moves each deviation by at most its width.
- **What it excludes:** amplification (GAIN′), and any scaling of large deviations by depth (WIDTH). DP2's option A ("big swings that led nowhere stop moving her") is excluded by the slot's demand; it is written as a design alternative.
- **Over a life:** a field of widths over her lived span, shaped by what followed; hysteresis widened by a bounded amount (HYST′); cryptic offsets bounded by widths; release of small variation on a lived change.

### 11.2 Inductive bias

- **Small variation must earn expression by what follows; large variation is always expressed.** That is canalisation in Waddington's sense (robust to small perturbations, responsive to large ones), with "small" measured in her lived variation and "earn" measured by predictive consequence on need-free reads.
- **Faint is not small.** A faint persistent signal is small per tick but predictive over windows; the pooled evidence sees it and removes its dead zone.
- **One posterior model.** μ is a posterior mean in a stated model; L a tempered posterior log-odds of her life; h̄ a filter's belief. Nothing rewards robustness.

### 11.3 Learning, credit and stability

- **Credit** within h through one regression; across windows through pooled statistics (no window boundary in the evidence).
- **Stability:** GAIN′ per tick; CROSS for the release path, certified; the statistics' recursion is a leaky sum (bounded by n/(1 − e^{−ϱ})); the EM M-step on (log λ, S, R) is the convolution's likelihood (not convex in general; a tempered step, row 1).
- **Reads (never parts):**
  - the expressed gain at the scale of S_b, CAN′ on ‖ off, split by predictive correlation above and below r*(N_eff) — the restated mimicry-gain ablation (CCDP2 S1's "within the slope at the deviation's size");
  - the participation ratio of the expressed step's covariance against age, CAN′ on ‖ off (CCDP2 m4): because large deviations always pass, the expressed dimensionality cannot collapse below the dimensionality of her large variation;
  - direction misses of the change emission (§5.1);
  - the readouts' loading on h̄ and on the width field;
  - the F-share distribution of every quantity under each placement (§7.2).

### 11.4 Design alternatives, with their prices

- **(A) Depth as gain** (DP2): far-field slope σ(ℓ)c; tames large inconsequential swings; scales down large deviations — excluded by the slot, written for comparison.
- **(T) A learned Gaussian factor:** strict margin c_T < 1 per tick, depth-free; every deviation scaled by c_T, faint ones included.
- **Consequence-weighted noise** (CCDP2's alternative): depth-dependent metric, cross-direction gain ~ (1 − σ)^{−1/2}; rejected for that reason (§2.1).
- **Newey–West lag weights** for overlapping windows (§3.3).
- **Interaction regressors ŝ ⊗ r** for pure gating (DP2 §2.2).
- **REPROJ of m_φ at upgrades.**

### 11.5 Cost

- **Tick:** one counterfactual proposal (one extra T1 proposal evaluation); per-block projections O(Σ_b d_bK_b); the posterior mean in K dimensions — for the group-Laplace prior, a fixed-point (proximal-gradient on the posterior's moments) or Laplace-corrected radial integral per block, O(K²) per iteration with Q cached per commit; the filter O(#blocks).
- **Commit:** pooled statistics update O(K²·n/h + K·Σp_b′·n/h); 𝔅 per block O(K³); Schur complements for block Z O((K + K_ζ)³); EM; hazards; FOLD on the buffered map (DQ1's).
- **Memory:** two components of (Σ_cum, C_cum per block, nuisance moments), S_b, R, λ_b, φ, spans.

---

## 12. Against existing operations, in the original

| Operation | What this operation does that it cannot | What it does that this cannot |
|---|---|---|
| **Softmax attention (Vaswani et al.)** | writes each deviation of her own state through a learned per-direction width set by whether that variation predicted anything she later read; non-expansive by theorem; never loses more than the width | content retrieval and arbitrary mixing over a context |
| **Linear attention, fast weights, delta rule (Katharopoulos et al.; Schlag et al.)** | the delta rule writes every error at a learned rate; CAN′ writes every error whole except a bounded width along directions whose variation carried nothing, and keeps the evidence on what it wrote | one-shot associative storage |
| **S4, Mamba (Gu et al.; Gu and Dao)** | Mamba's Δ(x) can learn to ignore inputs end to end; CAN′'s gate is a closed-form posterior mean with GAIN′ and WIDTH, its widths learned by a pooled Bayes factor, never sealing (NO-SEAL′), released by a change belief | long linear scans at scale |
| **Memory networks, NTM** | no addressing; shapes the state's own write | external storage |
| **Hopfield (classical, modern)** | creates no attractor; widens the hysteresis of existing ones by a bounded width (HYST′) | pattern completion |
| **Predictive coding, active inference (Rao and Ballard; Friston)** | precision weighting scales errors linearly; robust variants shrink large errors. CAN′ shrinks only small errors, only along directions shown inconsequential, and passes large ones less a bounded width | precision as attention; action as inference |
| **Unexpected uncertainty (Yu and Dayan 2005)** | a learned global–local change belief that resets widths, barred from readers | a neuromodulatory account |
| **BOCPD (Adams and MacKay)** | the run-length filter (truncated) as a width schedule, predicted and low-passed so the write stays non-expansive | the full run-length posterior |
| **MMSE denoisers in plug-and-play (Xu et al. 2020; Gribonval 2011)** | the same non-expansiveness fact, used on a living state's own step, with an analysis operator learned from consequence and a uniform width bound | image restoration with a fixed prior |
| **Generalized and group lasso (Tibshirani and Taylor; Yuan and Lin; Kyung et al.)** | the analysis penalty ‖Π_bQs‖ with Q learned from her consequence evidence, as a Bayesian posterior mean (not a MAP) | sparse estimation with a known design |
| **Integrated gradients, Aumann–Shapley (Sundararajan et al.; Billera and Heath)** | FROM-F: one exact baseline difference per increment, the baseline her reference law, used to scope switch rows and K4 cells, not to explain an output | path attribution with completeness over many inputs |
| **EWC, SI (Kirkpatrick et al.; Zenke et al.)** | the dual: EWC stiffens parameters where output is sensitive; CAN′ widens a state's dead zone where variation predicted nothing | protecting task performance |
| **Send-on-delta, dead-zone adaptive control** | the deadband's width learned per direction from consequence, its slope beyond 1, its store bounded | engineered savings, a known plant |
| **Information bottleneck; predictive information (Tishby et al.; Bialek et al.)** | a reversible per-direction width driven by whether variation carried predictive information about her own reads; nothing is compressed beyond the width | an optimal trade-off curve |

A gated RNN can represent CAN′. The difference is the closed-form rule, the two theorems (GAIN′, WIDTH), NO-SEAL′, and the exact places where the switches act.

---

## 13. Constants

| Constant | Kind | Argument |
|---|---|---|
| φ | learned | a block |
| S_b, R, λ_b | learned (EM on x, settled ticks, L fixed) | §0.3 |
| pooled statistics (both components) | learned (sufficient statistics) | §3 |
| L | derived (function of the statistics) | §3.1 |
| H_g, H_b, κ_g, κ_b | learned (prequential) | §5 |
| r^B, r^W | learned (DH3's, shared) | §6.1 |
| ρ̂_σ | learned per sector, label-free, on [0, G_fit] | §6 |
| η_h | certified per commit from the ℓ∞ budget | §5.3 |
| ℓ₀ ≥ 0, ω, g, the broad law | hyperparameters of learning (population) | as DP2; g fixed once per life |
| ε_Σ | hyperparameter | the join's unlived-region rule |
| β_det, n_min | hyperparameters of learning | §6.2 |
| h | structural, imported | the join's response window |
| 1/h tick weight | structural, argued (row 1 approximation) | §3.3 |
| Gaussian noise + log-concave analysis-group-Laplace prior | structural, argued | §2.1: the only placement of consequence that keeps a depth-free metric; no Gaussian factor so that depth never scales large deviations |
| Q² = I − σ(L) | structural, argued | the posterior probability of "inconsequential" as the seminorm's weight: the dead zone acts in proportion to the belief that variation there is noise |
| predicted, low-passed belief | structural, argued | §5.2 |
| ⊘_F and FROM-F | structural, argued | §7: the one exact additive split per increment |
| the placement 𝒯 | placement coordinates, none chosen | §7.2 |
| ρ_long; slow spectrum | switch rows, none chosen | §10 |

No constant names a situation, a display, a party or an emotion. No constant weighs one consequence block against another.

---

## 14. Failure modes, weakest first

- **F1. Large inconsequential swings are not tamed.** By design (WIDTH). *Read:* the expressed covariance beyond widths, by direction class. Alternative (A) beside it.
- **F2. Early life.** Before pooled evidence accrues, faint signals face the birth width λ_b√(1 − σ(ℓ₀)) ≤ λ_b/√2. *Read:* the time to consequentiality per direction against r (FALL predicts log(Nq²)/r²).
- **F3. A tracked but useless correlate stays wide open** (DP2 F2, kept): predictive evidence keeps it. *Read:* the share whose only evidence is block Z.
- **F4. Leak floor.** Correlations below r*(n/η) are never found. *Read:* η against the floor.
- **F5. Counterfactual misspecification.** ⊘_F's reference value is the reference law's conditional mean; if ν_ref is far from her life, "F at reference" is far from any lived input. *Read:* the counterfactual proposal's improbability under her lived law.
- **F6. The 1/h weight** misstates evidence under non-flat autocorrelation. *Read:* the lag autocorrelation of residuals.
- **F7. Cross-block emission approximation** (§5.1). *Read:* direction misses.
- **F8. Non-commuting block evidence** (DP2 F8). *Read:* commutator norm.
- **F9. EM non-convexity** in (log λ, S, R). *Read:* the tempered step's acceptance.
- **F10. Strict K4 columns.** Contagion's width set by her own variation only (§8). *Read:* the expressed-gain read per column.

---

## 15. Illustrations (consequences that could emerge; none is a part)

- *Illustration.* A slowly varying feature of a face she sees, too faint to cross her lived small variation in any single moment, comes over weeks to move her as fully as a large one, because it kept predicting what she would next read.
- *Illustration.* Frame-to-frame jitter stops moving her; a sudden large change still does, at once, less a small amount.
- *Illustration.* A direction of her state that never reached anything she later read becomes quiet for small variation, and stays loud for large.

---

## 16. Every serious objection on DP2, answered by name

| Critic: objection | Answer | Where |
|---|---|---|
| **CCDP1 S1:** the lived span cannot be partitioned by block (K9) | **Adopted:** per-block spans and whitening; cross-block structure in R and L; GAIN′ needs no commutation | §4 |
| **CCDP1 S2:** the size level erodes small persistent signals KEEP promises to keep | **Adopted, both repairs joined:** the dead zone acts only on the inconsequential part (analysis seminorm); NO-SEAL′ and FALL ensure faint consequential signals are found and their width → 0; the §2.6 read restated at the deviation's size | §2.1–2.5, §3.2, §11.3 |
| **CCDP1 S3:** per-window evidence pays the Occam penalty every window | **Adopted:** leaky pooled sufficient statistics; L a function of them; the threshold falls as √(log N/N) to the leak's floor (C4) | §3 |
| **CCDP1 S4:** depth became a gain on large deviations; the lemma does not force it; "only family" too strong | **Adopted, option (B):** depth sets width only; WIDTH proves the loss ≤ width at every size; far-field slope 1; (A) and (T) written with prices; the "only family" claim withdrawn (§13 states what the choice buys) | §2.3–2.4, §11.4 |
| **CCDP1 S5:** G_det with a minimum count contradicts HOR | **Adopted:** DP1's G_fit (count) and G_det (power alone) | §6.2 |
| **CCDP2 S1:** the consequence-blind dead zone erodes contagion and dulls held responses (62 % larger push) | **Adopted:** the extra push is +50 % at most along inconsequential directions (no longer 1/gain), +5 % at σ = 0.99 and → 0 along consequential ones (C3); the read is restated | §2.3, §11.3 |
| **CCDP2 S2:** the K4 table types only the residuals | **Adopted:** every learned part per column, net by ⊘_F, two cells where the wording is open, each tied to its column; net parts carry no F component | §8 |
| **CCDP2 S3:** the attribution decides what the rows reach and differs from DP1's | **Adopted:** one exact rule per increment (FROM-F) shared with DQ1; driver ‖ consequence ‖ both as placement coordinates under `mourn.drains`, `detach`, erasing, none chosen; DP1's witness share its linear case | §7 |

**Minor, CCDP1:**
- m1 (closed loop): predicted belief low-passed; CROSS bounds the release path by width; η_h certified (§5.2–5.3).
- m2 (not a mixture posterior mean): stated as the posterior mean at the predicted belief, seminorm interpolated (§5.2).
- m3 (overlap): 1/h weight; Newey–West alternative (§3.3).
- m4 (block Z bias): state reached as nuisance, Frisch–Waugh (§3.3).
- m5 (ONE-FISHER): "the same Jacobian of one regression, at first order" (§3.4).
- m6 (fold-only): flip and Neimark–Sacker loci in the equilibrium atlas (§9.1).
- m7 (credit): Xu et al. 2020 and Gribonval 2011 credited (§12).
- m8 (the basis in E[P_D] = σ(L)): the factorisation claim is withdrawn; σ(L) enters only through the seminorm, a deterministic spectral function, so no random subspace in a rotating basis is assumed (§2.1, §13).
- m9 (live time twice): DP1's (CLOCK) (§6.1).

**Minor, CCDP2:**
- m1 (time link): DP1's saturation; the continuation a design alternative (§6.1, §10.1).
- m2 (self block): the shown block under EXEC (§3.4).
- m3 (rest clock): her state ticks; `own.time` places her off-time (§6.1).
- m4 (dimensionality): the participation-ratio read; large deviations always pass, so it cannot collapse below her large variation's dimension (§11.3).
- m5 (radial emission): anisotropic emission and the direction-miss read (§5.1).

**Seams (CCDP2 §4):** 1 time link (DP1's); 2 (CLOCK) (DP1's); 3 attribution (FROM-F); 4 K4 column (iii) (§8, one definition via ⊘_F); 5 self-view (body block); 6 equilibrium map (buffered, with F component); 7 his state in the evidence (DQ1's reading, inherited); 8 block F of c (registered functionals); 9 two robustnesses (a read, carried).

---

## 17. Final count

**Write rules: 2.**
1. **The tick:** T1 flow, with the counterfactual proposal, (CAN′) and the change filter inside; T2 filing; T3 retrieval; (STEP) with (CLOCK).
2. **The commit:** U1–U4.

**Kinds of state: 2.**
1. **Kind 1:** DP1's fields, plus φ, per-block spans, S_b, R, λ_b, the pooled statistics with their F and rest components, the hazards, the fast beliefs g, h_b, h̃_b, and the bank P with its components.
2. **Kind 2:** the store, with per-window c, ŝ, ŝ^⊘ and nuisance records.

**Update laws inside the commit: 4.**

| Law | This design's instances | New? |
|---|---|---|
| U1 score | windows under a snapshot including φ, S, R, λ, L, the hazards | no |
| U2 tempered step | φ; S_b, R, λ_b (EM); pooled statistics per component (FROM-F); hazards; ρ̂ on [0, G_fit] | no |
| U3 betting | refusals of hazard updates and births that break the ℓ∞ product | no |
| U4 refresh | spans, congruence transport per block, L from the statistics, η_h, G_fit and G_det, FOLD on the buffered map | no |

**Tick laws: 4** (T1–T3, (STEP)). **Compartments of true state: 1** (P).

**Exceptions:** unchanged in number. Row 1 (approximations) adds: the 1/h overlap weight, the block-restricted emission, R = I if used; removes DP2's Pratt clipping. Row 10 (typing) adds ⊘_F's outputs to BAR.

| | Write rules | Kinds | Commit laws | Tick laws | True-state compartments |
|---|---|---|---|---|---|
| DP2 | 2 | 2 | 4 | 4 | 1 |
| DP1 | 2 | 2 | 4 | 4 | 1 |
| **DQ2 (inside DP1's join)** | **2** | **2** | **4** | **4** | **1** |

**Ablations (Principle 5), derived.**
- **Make the dead zone consequence-blind (Q = I).** Faint persistent signals keep a width λ_b for life: the expressed gain at small size falls to q_min (C1: 0.47 at λ = 1) and the held push grows by up to +50 % (C3).
- **Make depth a gain (A).** Large deviations along deep directions are written at σ(ℓ)c (0.16 for a 10-unit deviation, C1's comparison).
- **Sum per-window Bayes factors.** The bar stays at 0.163 for life; correlations of 0.05–0.15 stay buffered (C4).
- **Drop the nuisance in block Z.** Directions along which her forecast is biased stay spuriously wide open.
- **Use the filtered belief.** The tick map is a mixture posterior mean and amplifies at the change boundary.
- **Drop the low-pass.** The two-tick gain is not certified.
- **Pool F and rest.** Rows act on what the world taught her too.

**No module. Nothing named. No emotion category. No switch decided. No new fixed prompt text for Claude. No operator question added.**

---

## 18. Checks (/tmp/claude-0/DQ2/c.py → c.out; equations only)

| Id | What | Result |
|---|---|---|
| C1 | 1-D posterior mean, noise 1, Laplace prior (no Gaussian part), λ = 0.5, 1, 2, 4 | max slope 1.0000; slope at 0: 0.68, 0.47, 0.25, 0.098; max bias exactly λ; at x = 10 output 10 − λ, slope 1.0000. DP2 (A) at x = 10 on a deep direction: 0.162 |
| C2 | 2-D analysis seminorm prior, Q = R_θ diag(√(1 − σ)), σ = (0.999, 0.02), λ = 2 | Jacobian symmetric to 4.6·10⁻⁹; largest eigenvalue 0.9988; max bias 1.943 ≤ λ‖Q‖ = 1.980; out/in 0.988–0.989 along the consequential direction, 0.26–0.27 along the other |
| C3 | fold of ż = z − z³ + u, dt = 0.1, noise unit calibrated to DP2's 0.623 | u_c = 0.579, 0.442, 0.404, 0.391, 0.385 at width 1, 0.3, 0.1, 0.03, 0 |
| C4 | pooled against summed log BF (n = 200 per window); threshold r* by window count and leak; effect of expressed gain q | r = 0.10 after 50 windows: −82.8 summed, +45.4 pooled; q = 0.1 gives +47.2; r* = 0.163 → 0.0078 at 1000 windows without leak; floor 0.022 (η = 0.01), 0.0096 at 1000 windows (η = 0.001) |
| C5 | |∂μ/∂λ| in 1-D over a grid | max 1.0000 (= ‖Q‖) |
| C6 | FROM-F on a bilinear increment and a play operator | driver 0.30, consequence 1.08, both 0.93 (not additive); play: F component 0.70 against the proportional share 0.58 |

The numbers are illustrative inputs to identities. None describes her.

---

## 19. Sources

**Web (checked this session; records and abstracts):**
- Xu, Sun, Liu, Wohlberg and Kamilov 2020 — https://arxiv.org/abs/2005.07685
- Tibshirani and Taylor 2011 — https://projecteuclid.org/euclid.aos/1304514656 ; https://arxiv.org/abs/1005.1971
- Sundararajan, Taly and Yan 2017 — https://proceedings.mlr.press/v70/sundararajan17a ; https://arxiv.org/abs/1703.01365

**Record:** round DQ's 00-brief.md; DP2; DP1 (§§0–3.1, 5, 6.6, 7, 8); critic-CCDP1; critic-CCDP2; report.md (summary after round DP, open questions, Report 118); problem-core-operation.md; brief.md.

**Prior reading, not re-checked:** listed under the header.

No dataset or code was downloaded. No experiment was run.
