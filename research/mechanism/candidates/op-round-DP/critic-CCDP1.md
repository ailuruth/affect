# Critic CCDP1, round DP: mathematics and internal consistency, with originality and expressivity

Critic CCDP1, round DP (a deepening round at half pace), 2026-12-15. My angle (00-brief.md, Critique):
- **(a) Mathematics and internal consistency:** shapes, well-definedness, claimed derivations and special cases re-derived, stability, and what is learned versus set.
- **(b) Originality against prior work read in the original:** what is new, and expressivity against attention, SSMs, memories and each field's own standard operations.

## Summary table

| Design | Serious | Minor | Fatal |
|---|---|---|---|
| DP1 one branch-true reading on a per-block atlas | 4 | 9 | no |
| DP2 canalisation on one consequence evidence, one clock, decomposed scope | 5 | 9 | no |

**Most original: DP2.**
- It keeps a learned buffer on *her own state step* and proves that buffer cannot amplify: a log-concave posterior mean (gain ≤ c < 1 by Tweedie and Brascamp–Lieb), times a spectral gate σ(L) of one depth form, released by a global–local change filter whose belief is used one tick late so that the tick map stays fixed and non-expansive.
- Its depth learns from one predictive consequence vector that includes her own later deviations from her forecast, so a direction that tracks a persistent cause stays plastic without any cause being named.
- The parts have ancestors (MMSE denoisers under log-concave priors are non-expansive: Xu et al. 2020, Gribonval 2011; Adams–MacKay's run-length filter; the Bayesian lasso). None of them shapes a living state's own write by evidence of what followed, with release as "her lived law stopped holding". The combination is new.
- What breaks: the lived span cannot be split into blocks as written (S1); the size level erodes exactly the small persistent signals KEEP promises to keep (S2); the per-window evidence pays the Occam penalty every window, so its threshold never falls (S3); depth became a gain on large deviations, which the stated lemma does not force (S4); G_det with a minimum count contradicts HOR (S5).

**Boldest: DP1.**
- Everything from outside enters as the kernel embedding of the whole law of her own body coordinates that would make it, never its mean. The branch count of that law is located by the critical values of her body map's normal endpoint map, per sensor block. The same singularity machinery is run on her latent's equilibrium map (RD-Z′) and, per K4 column, on what returns from outside after her acts.
- The cost of that boldness:
  - the branch partition and the proposal are discontinuous exactly where branches are born (S1);
  - Prop. BIF misses count changes on a stratified source and misdefines the singular strata's normal space (S2);
  - branches made by the state link and the slot-mixture prior are in no atlas (S3);
  - the exact read's gain is O(1/noise) on the Maxwell set, where admission does not act (S4).

**Read (binding).**
- Round DP's 00-brief.md; problem-core-operation.md; /home/user/affect/brief.md (Goal, Long-term goal, Principles 1–10).
- report.md: the summary after round DO and Report 117.
- DP1 and DP2 in full.
- Round DO: 00-brief.md; critic-CCDO1.md (format, predecessor, and the objections both designs answer).

**Primary sources checked this session (web search records and abstracts; nothing downloaded):**
- **Xu, Sun, Liu, Wohlberg and Kamilov, *Provable convergence of plug-and-play priors with MMSE denoisers*, IEEE SPL 2020, [arXiv 2005.07685](https://arxiv.org/abs/2005.07685).** The MMSE denoiser's implicit regulariser is convex iff the smoothed prior is log-concave. A Bernoulli–Gaussian (spike-and-slab) prior gives "an expansive denoiser". That is DO4's edge gain and DP2's Prop. GAIN, stated for image denoisers. DP2 must credit it (DP2 m7). What DP2 adds is the use (her own state step), the direction level and the release, not the bound.
- **Gribonval, *Should penalized least squares regression be interpreted as maximum a posteriori estimation?*, IEEE TSP 59 (2011) 2405–2410, [record](https://hal.archives-ouvertes.fr/inria-00486840), with Gribonval and Nikolova, [arXiv 1807.04021](https://arxiv.org/pdf/1807.04021).** An MMSE estimator under Gaussian noise is the solution of a penalised least-squares problem (a proximity operator). DP2's size level is therefore a proximal map, and its non-expansiveness under log-concavity is classical.
- **Granger and Newbold, *Spurious regressions in econometrics*, J. Econometrics 2 (1974) 111–120, [record](https://econpapers.repec.org/RePEc:eee:econom:v:2:y:1974:i:2:p:111-120).** Trending or integrated series regressed on each other give apparently significant relations. DP1's "trend alone scores 19–26 nats" is this phenomenon. Its repair (detrend by each series' own model, then correlate residuals) is classical prewhitening. DP1 must credit it (DP1 m4).
- **Focal set as the critical values of the normal endpoint (normal exponential) map; the squared distance from a is Morse iff a is not a focal point** ([survey on taut submanifolds](https://library.slmath.org/books/Book32/files/terng.pdf); [arXiv 2409.02643](https://arxiv.org/html/2409.02643)). This is Milnor's endpoint-map theorem, and it is the ground of DP1's Prop. BIF on open strata (DP1 m7).
- **Goresky and MacPherson, *Stratified Morse Theory* (1988), [chapter](https://link.springer.com/content/pdf/10.1007%2F978-3-642-71714-7_4.pdf); manifolds with corners as stratified spaces ([arXiv 0801.2554](https://arxiv.org/pdf/0801.2554)).** A critical point on a stratified space is a critical point of the restriction to a stratum, and whether it is a local minimum depends on *normal* Morse data. That is the missing half of DP1's Prop. BIF (DP1 S2).

**Prior reading, not re-checked:** Tweedie and Efron (2011); Brascamp–Lieb (1976); Prékopa–Leindler; Song et al. (2009) and Fukumizu et al. (2013) on kernel embeddings; Rahimi and Recht (2007); Bruce, Giblin and Gibson (1985); Adams and MacKay (2007); Kass and Raftery (1995); Ville's inequality; the drifted-Brownian first-passage law; Kuznetsov on flip and Neimark–Sacker bifurcations of maps; Box and Jenkins on prewhitening.

**No validation.** I ran no simulation of her, no scripted partner, gate or benchmark. The equation checks are in /tmp/claude-0/CCDP1/chk.py and chk2.py, with output in chk.out and chk2.out. Each counts minima of a fixed function on a grid, integrates a fixed one-dimensional density, evaluates a closed form, or takes eigenvectors of a fixed 3×3 matrix.

| Id | What | Result |
|---|---|---|
| K1 | DP1 C4's law V_o(y) = (o − y²)²/(2w) + y²/2, w = 10⁻³: Morse-basin weights and Σ^btw across the birth at o = w/2 | o = 0.00049: one branch, Σ^btw = 0. o = 0.00051: two branches at **0.5/0.5 at once**, Σ^btw = 1.07·10⁻² of a total 1.51·10⁻² (71 %). The total is continuous; the split is not |
| K2 | Laplace mass exp(−V)/√H of the minimum born at a fold, V = y³/3 − ay | 1.28, 2.24, 7.07, 22.4 at a = 10⁻¹, 10⁻², 10⁻⁴, 10⁻⁶: it **diverges** at birth; it is not zero |
| K3 | minima of ½‖o − F(u)‖² for the arc F(u) = (cos u, sin u), u ∈ [0, π] | o = (−0.5, +0.01): 1; (−0.5, −0.01): **2**; (0.5, ±0.05): 1, 2. The count changes on the normal lines at the arc's endpoints, which are critical values of no E_{b,Q} |
| K4 | exact read E_Π[u] for F(u) = (u, u²), o = (ε, 0.8), on the Maxwell line ε = 0 | ∂E[u]/∂ε = 2.7, 27.8, 298 at w = 10⁻¹, 10⁻², 10⁻³ (predicted (u₁ − u₂)²/(4w) = 3, 30, 300). Both branches are well seeded there, so ESS is healthy |
| K5 | detection probability β(K) at c = 20 (both designs' formula) | 0.126, 0.434, 0.552, 0.644, 0.773, 0.882 at K = 1, 2, 2.5, 3.0, 4, 5.56; K_det = 0.726, 0.914, 1.228 at β = 0.05, 0.1, 0.2. **Both designs' closed form and numbers are right**; β is increasing (chk2: the only flat steps are underflow at K ≤ 0.05) |
| K6 | DP2 KEEP: sum of N per-window log BFs (fresh effect prior each window) against the pooled log BF, n = 200, g = v = 1 | r = 0.10: per-window sums −1.7, −16.6, −82.8, −414 at N = 1, 10, 50, 250; pooled −1.7, **+6.2, +45.4, +245**. Pooled threshold r* = 0.163, 0.062, 0.030, 0.015; the per-window threshold stays 0.163 |
| K7 | 1-D elastic posterior mean (τ² = 9, c = 0.9), ratio μ(x)/x at a small and a large deviation | λ = 0: 0.90, 0.90. λ = 4 (in |s|/τ units): **0.36 at x = 0.3**, 0.78 at x = 10. DP2's own C1 gives slope 0.095 at 0 for λ = 4 in its units |
| K8 | DP2 two-tick gain through the predicted change belief, one block, Σ^br = 9, birth gain 0.5, deep gain 0.018, hazard 0.01 | cross gain ∂ŝ_{t+1}/∂x_t = 0.04–0.41 for x_t = 2.5–3, x_{t+1} = 1–3; with c̄ = 0.9 the two-tick gain reaches **1.03–1.31** |
| K9 | eigenvectors of a lived deviation covariance with cross-block covariance (coordinates 1, 2 in block A, 3 in block B) | every eigenvector loads on both blocks (e.g. (−0.74, 0.18, 0.65)): **no partition of 𝓛 by block exists** |

None models her, another party or a situation.

---

## 0. Cross-design facts (re-derived)

- **Both horizons are the same closed form, and it is right.** For log-evidence increments with drift K and variance 2K (the Gaussian mean-shift case), P(sup log E ≥ log c) = Φ((K − log c)/√(2K)) + c·Φ(−(K + log c)/√(2K)), because the exponent 2μa/σ² equals a = log c. K5 reproduces both designs' numbers. That the discrete walk detects less than the continuous bound is right: the walk is the Brownian path sampled at integer times.
- **The two designs disagree on G_det.** DP1 splits G_fit (minimum count) from G_det (power alone, so one gap may extend it and no row acts where one gap could detect). DP2 puts both conditions into G_det, so a row acts where one gap detects it with probability 0.88 (DP2 S5). DP1's form is the consistent one.
- **The two designs disagree on (CLOCK).** DP1: Δ_eff = ρ̂·min(g, G_det) + ρ_long·(g − G_det)₊, with admitted ticks counted through r^U and r^B. DP2: Δ_eff = n_live + ρ̂·min(g, G_det) + …, and its depth update also carries r^B n_W. Live time is counted twice in DP2 unless r^W is meant per second of gap only (DP2 m9). One statement must be kept for the join.
- **RD-Z is restated by both, with the same four cases.** DP1 locates the folds with FOLD on χ. DP2 shows that canalisation moves them outward (HYST). In the join, FOLD should run on the *buffered* flow, which is smooth because the size map is a posterior mean. Both inherit one gap: a fold-only atlas misses period-doubling and Neimark–Sacker changes of a map (DP1 m6, DP2 m6).
- **DP2's consequence vector reads DP1's 𝓡.** If 𝓡 is DP1's D-dimensional embedding, block F of c should be a few bank functionals wᵀ𝓡, not all D features. Otherwise p_F, and with it the −(p/2)log A term, dominate the evidence.
- **Hand-coding and switches.**
  - Neither design names a situation, a behaviour or an emotion category in its mechanism. DP2's "contagion" and "self-regulation" name consequence blocks by causal type (self, plant, F, W, Z), not by situation. Its §15 illustrations are marked as illustrations.
  - Neither design decides a switch. DP1's clip of the time link at G_det is structural, but it leaves every beyond-range effect to the rows and writes the continued-hazard alternative beside `ache.ages`. DP2's ℓ₀ ≥ 0 is a hyperparameter of learning, not a row.

---

## 1. DP1: one branch-true reading on a per-block atlas

### 1.1 Strongest form

- **The reading.** 𝓡_v(x) = E_{Π_v(·|x)}[φ_v(β)], where Π_v is her generator's posterior at the reference law (habit slot and identity marginalised jointly) and φ_v is random Fourier features of a Gaussian kernel whose metric is her resolution unit. Every downstream law reads 𝓡 only through linear functionals E_Π[f_w].
- **Admission** reads only within-branch spread, ESS and remainder. Between-branch spread is a read and enters the key's Σ.
- **Per-block atlas.** Shown and felt blocks are certified apart (interlacing). Response blocks lie outside her body map, with response atlases per K4 column.
- **Prop. BIF** (branch counts change on the critical values of the normal endpoint map), the uniform root step, RD-Z′ on the equilibrium map, HOR′ by detection probability, the time link clipped at G_det.
- **Closure tokens** on whitened 𝓡 coordinates, class W, with a detrended coupling score and an across-window jet e-process, and four body units including the onset compensator 𝒯.
- **Count:** 2/2/4/4/1.

**Re-derived correct:**
- **Law of total variance** for any measurable partition, so Σ^in + Σ^btw = Cov_Π exactly.
- **Interlacing:** σ_k([M_shown; M_felt])² = λ_k(M_sᵀM_s + M_fᵀM_f) ≥ λ_k(M_sᵀM_s). So a joint stratum at order k is a stratum of every block. The per-block atlas is forced.
- **Prop. BIF on an open stratum.** It is Milnor's endpoint-map theorem: the Hessian of V_o at a stationary point is singular iff o is a critical value of E. Both of C1's cases (F(Σ) inside the image, the focal set off it) are right.
- **The uniform root step.** δt = −t₀ ± √(t₀² + 2aᵀδo/κ) solves κ(t₀δt + δt²/2) = aᵀδo exactly, tends to aᵀδo/(κt₀) = J⁺, and gives Q6's −0.1 and −0.5.
- **RD-Z′(b):** the normal form ż = (u − u_c) + √3(z − z_c)² of z − z³ + u at z_c = −1/√3 gives π/√(√3(u − u_c)), as C6 uses.
- **HOR′** (K5).
- **Prop. TP:** E[−ln(1 − R²)] = ψ(ν/2) − ψ((ν − 1)/2) ≈ 1/(ν − 1) under the Beta(½, (ν − 1)/2) null, so E[s − b] ≈ ½ − ½ ln ν.
- **Tau coupling.** τ_i = kτ_j gives (ℓ̇_i, ℓ̈_i) = k⁻¹(ℓ̇_j, ℓ̈_j), DP1's jet constraint with κ = 1/k.
- **π^sim for a mixture.** d(g²)/dt = 2Σ_j w_j g_j ġ_j, so ρ̄ = Σ w_j g_j h_U/g², as written.
- **Closure time.** The smallest positive root (C8).

**Its strongest fact** is the one rule downstream: every law reads a branch-weighted expectation of a fixed function. That keeps Prop. FR (data processing, the contingency null, RI-X) for a reading that no longer collapses folds. And because the kernel is characteristic, the reading is injective on laws (up to D). DO1's reading and DO3's mixture are thereby one object.

### 1.2 Serious

**S1. The branch partition and the proposal are discontinuous exactly where branches are born.**
- **The problem:**
  - Branches are Morse basins of V_x. At a birth the new basin is not born empty. In 1-D, basins are the intervals between maxima, so a new minimum–maximum pair takes over the whole interval on one side. At a symmetric birth (K1), the weights jump from (1) to (0.5, 0.5), and Σ^btw jumps from 0 to 71 % of the total spread, between o = 0.00049 and 0.00051.
  - BR(d) ("branch weights merge or appear at zero") and §3.5 ("a branch born on 𝔅_b enters with weight proportional to its Laplace mass, which is zero at birth") are therefore false. The Laplace mass exp(−V)(det H)^{−1/2} of a degenerate minimum **diverges** at birth (K2: 1.3 → 22 as a → 10⁻⁶). The newborn component takes over the proposal rather than entering at zero.
  - 𝓡 itself (the total law) is continuous, as BR(d) says. But Σ^in (the admission gate), Σ^btw (a read, and part of every key's Σ) and the proposal weights jump. §3.5's continuity claim, on which §9's "sup‖∂𝓡‖ exists" for the *estimate* rests, fails at 𝔅_b.
- **Repair (keeps the core):**
  - Make the spreads partition-free. Within-branch spread := E_Π[(∇²_β V_x(β))₊⁻¹], the posterior-averaged local Laplace covariance, a fixed function averaged over Π. Between-branch spread := Cov_Π − that. Both are continuous in x, and on well-separated branches both reduce to DP1's.
  - Keep the Morse partition only for counting (BAR).
  - Give proposal weights a smooth birth ramp: ω_j ∝ Laplace mass × s(λ_min(H_j)/h₀), with s smooth and s(0) = 0, or a fixed defensive mixture weight per predicted branch. Then q_x is continuous, and importance sampling stays unbiased for any proposal.

**S2. Prop. BIF is incomplete on a stratified source, and its singular strata use the wrong normal space.**
- **The problem:**
  - **Faces.** On a box (a manifold with corners), a constrained minimum on a face exists only while its Lagrange multiplier keeps its sign. The count also changes where the multiplier is zero: where o − F(u), for u on the face's boundary, is normal to the whole range of J(u). That set is E_int(∂U × ℝ^{p−n}), the image of the box boundary under the *interior* normal endpoint map. It is a hypersurface, and it is a critical value of none of the E_{b,Q}. K3: for the half-circle arc, the count goes 1 → 2 across the normal line at each endpoint. For a 0-dimensional face, E_Q is the identity and has no critical values.
  - **Singular strata.** On u ∈ S, stationarity requires o − F(u) ⊥ range J(u), which has dimension rank J. DP1 takes N_Q normal to F(S), whose tangent is smaller, so E_{b,S} counts points that are not stationary. Its image is open, and its "critical values" are not bifurcation points of V.
  - So the "coverage certificate" (§4.2: seed exactly N_b(o) branches) is wrong near every face of the command box, and near the frontier of her image, which is exactly where DO3's "beyond her image" case lives. The remainder catches the miss, so the read survives. The certificate does not.
- **Repair (Goresky–MacPherson):**
  - Use normal endpoint maps E_Q only for strata of the *source decomposition by faces*, with the normal space taken to range(J restricted to T U_α).
  - Define 𝔅_b := ⋃_Q [CV(E_Q) ∪ E_Q(∂Q × ·)], the stratified critical values of the closures.
  - Add the multiplier-sign cone, so that only constrained minima are counted.
  - Singular Boardman strata need no endpoint map of their own: they are where the open stratum's E degenerates, which CV(E_int) already holds (F(Σ) inside the image).

**S3. Branches made by the state link and the prior are in no atlas.**
- **The problem:**
  - For the gen link, β = (z, û, r_b), and π^ref = Σ_c f_c ν_ref(dz) habit(û | z, c). Π is multimodal whenever:
    - the habit inverts many-to-one (two states of hers show one command);
    - ν_ref is multimodal (her double-well latent, which RD-Z′ itself relies on);
    - identity slots disagree.
  - The atlas covers only F_b (commands → return). So N_b(o) undercounts the branches of Π, and "branch counts certified" in the header is true of one factor of the gen link only.
- **Repair:**
  - Run FOLD on the composite state-to-display map z ↦ E[F_b(û) | z, c] per slot. It is a learned smooth map like any other, and U4 already runs FOLD on χ.
  - Bound the prior's own modes by the slot count times ν_ref's certified basins (from the equilibrium-map atlas, which DP1 already has).
  - Alternatively, define branches on û only, with z and c marginalised inside each branch, and say so.

**S4. The exact reading's gain is O(1/noise) on the Maxwell set, where admission does not act.**
- **The problem:**
  - §9 says the gain of the exact read grows near 𝔅_b and that ESS-based admission removes those frames. But the steep place is the Maxwell (equal-value) set, where two healthy branches trade dominance: ∂w₁/∂x = w₁w₂∇_x(V₂ − V₁), of size ‖ΔF‖/(4w).
  - K4: ∂E[u]/∂ε = 2.7, 28, 298 at w = 10⁻¹, 10⁻², 10⁻³. Both branches are Laplace-good there, so ESS is high and the frame is admitted.
  - DP1 classifies the Maxwell set as "changes dominance without a change of count" (§4.2) and then forgets it in the stability budget. So the ℓ∞ small-gain product's sup‖∂𝓡‖ over admitted samples scales with the inverse of her return noise. It is finite but uninformative.
- **Repair:**
  - Floor the reading's likelihood at her resolution unit: W_b^read := W_b + W_res, with W_res the return-space image of the same unit as the kernel metric (structural, no new scale). The Maxwell gain is then ≤ ‖Δφ‖‖ΔF‖/(4w_res), a number fixed per version.
  - Or compute the gain from the atlas per commit: the symmetry set is computable from the same normal-endpoint data, and its strip of width w is a known place. Put that number in the ℓ∞ product, and let U3 refuse births whose loop would break it.

### 1.3 Minor

- **m1. "No read returns that command's value" (BR(a)) is false as stated.** On a compact set, a linear read-out of random Fourier features approximates any continuous function, the identity included, so some wᵀ𝓡 ≈ μ̄. What holds is injectivity (BR(e)) and that no *forced* collapse occurs. "No law reads μ̄" is a constraint on which readers may be born, not a property of the features. *Repair:* say so, and if wanted, make it a BAR item (no reader fitted to the identity on β).
- **m2. Two gap definitions.** §6.1 defines g = ‖AΣ^{−1/2}(r − c)‖ with r a vector of linear functionals of 𝓡 (a norm of an expectation). Two paragraphs later, g² = E_Π‖AΣ^{−1/2}(f(β) − c)‖² (an expectation of a square). INV is argued for the first, "contact means every branch arrived" for the second. Also, the Gaussian RKHS contains no polynomials, so BR(b)'s "F_b in the RKHS" is an approximation on a compact set. *Repair:* keep the second definition, state that it is a linear functional of 𝓡 up to row-1 error, and restate INV for it.
- **m3. ψ is undefined at zero jets,** which is exactly RD-W's held-input case (ℓ̇ = ℓ̈ = 0). *Repair:* ψ := atan2(−ℓ̈, ℓ̇² + ε_ψ), or declare a token with zero jets missing.
- **m4. The across-window e-process needs a predictable null.** "Gap i's lived jet law, fitted in U2" is a plug-in. The ratio is an e-value only if the denominator is fixed before the window (fitted on earlier windows). Separately, differencing ℓ gives MA(1) noise, so the Beta null of R²_res holds only with the GLS projector. *Repair:* a prequential lived law, and M built in the noise metric. Credit Yule (1926), Granger and Newbold (1974) and Box–Jenkins prewhitening: the within-window repair is theirs.
- **m5. The uniform step's credit when aᵀδo < −κt₀²/2 is unspecified.** *Repair:* δt = −t₀ (step to the fold, the least-squares solution), with the remaining error as a read.
- **m6. RD-Z′ is fold-only.** χ's folds catch saddle-nodes. But a one-tick map also loses stability through eigenvalue −1 (flip) and complex pairs on the unit circle (Neimark–Sacker), without any fold of χ. Then a held input can produce a cycle, and dwell reaches a Z channel without bound. (a)'s T_ε,b assumes convergence to a fixed point. *Repair:* certify the spectral radius of D_zΦ along each equilibrium branch (DO1's contraction certificates), and add the flip and Neimark–Sacker loci (codimension one in input space) to the equilibrium atlas.
- **m7. Credits.** Prop. BIF on open strata is Milnor's endpoint-map theorem (focal points as critical values of the normal exponential map), and the stratified repair is Goresky–MacPherson's. Neither is cited.
- **m8. In the regime where BIF is exact (W → 0), a newborn off-dominant branch carries weight ~exp(−ΔV/w).** So the count changes that matter for Σ^btw are the Maxwell set's, not the focal set's. N_b is a seeding certificate, not a forecast of spread. *Repair:* read the weight of the smallest seeded branch, against δ_b.
- **m9. "𝓡 reduces to DO1's reading at a near-linear face" (§8) is not exact.** With one branch, 𝓡 is the embedding of a unimodal law, which carries its covariance too. It equals DO1's mean only through a read-out that approximates the identity. *Repair:* "reduces to the embedding of DO1's (unimodal) posterior".

### 1.4 Originality and expressivity

- **Against prior work.**
  - The embedded posterior is Song et al. (2009) and Fukumizu et al. (2013). The branch geometry is Bruce–Giblin–Gibson and Milnor. Detrended coupling is prewhitening. Detection probability is Wald and Ville. DP1 credits the first two and should credit the rest (m4, m7).
  - What is new: one per-sample reading whose posterior is her own generator's at a reference law, whose kernel is her resolution unit, and whose branch count is certified from her body map's normal endpoint geometry, under one typing. Also new: the onset compensator 𝒯 as a body unit for closures she cannot move.
- **Expressivity.**
  - Against softmax attention, DP1 is exact: attention with keys F(u_i) and values u_i returns the branch mean, while 𝓡 keeps the law.
  - Against an MDN, DP1 adds the certified count and the typing guarantees.
  - Against S4/Mamba: a constant-rank input map has no singular set to certify.
  - Against Hopfield and predictive coding: those fall into one basin; 𝓡 keeps all of them.
  - Its limits are honest. No state reach is added over DO1, and the D-dimensional embedding costs K_𝓡 renders per sample.

---

## 2. DP2: canalisation on one consequence evidence, one clock and a decomposed scope

### 2.1 Strongest form

- **The step.** ŝ = (I − H̄)^{1/2}σ(L)(I − H̄)^{1/2}μ(x) + σ(ℓ₀)H̄^{1/2}C^brH̄^{1/2}x, written back as z° = m(z°) + AS_σ^{1/2}ŝ + P_⊥δ. It has:
  - a size level μ that is a posterior mean under a radial elastic (log-concave) prior;
  - a direction level σ(L) that is a spectral function of one depth form;
  - a change belief h̄ that is predicted one tick ahead.
- **The depth form** learns from a trace-exact evidence matrix on one consequence vector (self, plant values, F per K4 column, world and words, her own later deviations), with NO-SEAL kept.
- **The rest of the operation:**
  - source components for every lasting quantity;
  - one clock;
  - HOR by detection probability;
  - RD-Z restated, with HYST derived;
  - every switch row side by side.
- **Count:** 2/2/4/4/1.

**Re-derived correct:**
- **Prop. GAIN(a).** The posterior's −log Hessian is ⪰ I + T⁻¹, so Brascamp–Lieb gives Cov(s | x) ⪯ T(I + T)⁻¹. Tweedie gives Dμ = Cov(s | x). Hence 0 ⪯ Dμ ⪯ c_b·I, at every λ.
- **Prop. GAIN(b).** With H̄ block-scalar and Dμ block-diagonal, (I − H̄)^{1/2} commutes with Dμ, so ∂ŝ/∂x = RZRᵀ with RRᵀ = I, and ‖∂ŝ/∂x‖ ≤ max(‖σ(L)Dμ‖, σ(ℓ₀)‖C^br‖) ≤ c̄. σ(L) need not commute with anything for this bound.
- **Lemma NO-FREE-PLATEAU, both parts.** ψ(δ) = ∫_a^δ ψ′ ≤ δ − a. For the second part, κδ ≤ δ − a forces δ ≥ a/(1 − κ).
- **Prop. EVIDENCE(a).** Per output column, log BF = −½ log det(I + gXᵀX) + ½ g n² C_jᵀA⁻¹C_j. Summed over columns, this is tr 𝔅.
- **Prop. KEEP's threshold.** Release beats deepening at every q iff r² > (1 + x)log(1 + x)/(n x) at x = gnv. The right side increases in x, so q = 1 is the binding case, and r* = 0.163 at n = 200.
- **Prop. POWER** (K5).
- **C3.** σ(L) is analytic through eigenvalue crossings.
- **C7.** Decomposition and mixing differ in content but agree in trace.

**Its strongest fact** is Prop. GAIN with the one-tick-late belief. DO4's edge amplification is explained in one line (the edge gain *is* the posterior variance), and it is removed by a theorem rather than by a cap. Using the filtered belief would make ŝ a mixture posterior mean again, with Tweedie gain > 1. The design sees this and pays one tick of delay instead.

### 2.2 Serious

**S1. The lived span cannot be partitioned into blocks as written.**
- **The problem:**
  - 𝓛 is spanned by the top eigenvectors of the whole deviation second moment Σ_δ, and y = Bᵀδ with B = U_𝓛Λ^{−1/2}.
  - The size level, H̄ (block-scalar) and GAIN(b) (H̄ commutes with Dμ) all need x = (x_b)_b, "a partition of 𝓛 by the block of the join that writes the coordinate".
  - Eigenvectors of Σ_δ mix blocks whenever blocks covary (K9: (−0.74, 0.18, 0.65) loads on both). So the partition does not exist, x_b is undefined, and the commutation in GAIN(b) has no domain.
- **Repair (keeps the core):**
  - Whiten per block: 𝓛 = ⊕_b 𝓛_b, B = blockdiag(B_b), with each B_b from that block's own Σ_δ,bb.
  - Carry cross-block structure in L (the depth form is already a full matrix) and in the evidence.
  - The size model's noise is then n ~ 𝒩(0, R), with R the lived cross-block correlation. Brascamp–Lieb still gives Cov ⪯ (R⁻¹ + T⁻¹)⁻¹, and Tweedie gives Dμ = Cov·R⁻¹. That is non-expansive in the R⁻¹ metric, and G becomes that metric.
  - Or model the noise block-diagonally and list the neglected correlation in row 1.

**S2. The size level erodes the small persistent signals that KEEP promises to keep.**
- **The problem:**
  - KEEP protects the *direction* level only. Every deviation also passes through the size level, which is fitted by EM to x's marginal, not to consequence. Its dead zone shrinks any small total deviation of a block, however predictive it is.
  - At DP2's own λ = 4, the slope at 0 is 0.095 (DP2 C1). In K7's units, a deviation of 0.3 noise units is passed at 0.36 of its size, against c = 0.9.
  - So "small expressions of his that persist … are kept, however small, because the test is on correlation, not size" is false. So is the derived ablation "above the KEEP threshold, CAN on equals CAN off within the size level's factor c": the factor is the dead-zone slope, not c.
  - This is CCDO2's S1 on DO4 (buffering erodes contagion) returning through the level DP2 separated off.
- **Repair (keeps the core):**
  - Let the size model know which variation is signal. In x = s + n, the noise n is the non-consequential part, so along consequential directions there is no dead zone.
  - Coherently: the hierarchical form in which the direction level sets the size prior's Laplace rate per direction, λ(L) := λ₀(I − σ(L)) as a matrix norm weight in p_b, so the dead zone vanishes along consequential directions. Or the simpler gate ŝ = σ(L)^{1/2}C_Wσ(L)^{1/2}x + (I − σ(L))^{1/2}μ((I − σ(L))^{1/2}x), with C_W the Wiener factor. Its Jacobian is RZRᵀ with R = [σ(L)^{1/2}, (I − σ(L))^{1/2}] and RRᵀ = I, so ‖∂ŝ/∂x‖ ≤ max(‖C_W‖, ‖Dμ‖) ≤ c, by DP2's own GAIN(b) argument.
  - Both stay log-concave, so GAIN survives.

**S3. Per-window evidence pays the Occam penalty every window, so the threshold never falls and L is not a posterior log-odds of her life.**
- **The problem:**
  - E_W is a fresh Bayes factor per window, with a fresh effect prior 𝒩(0, g). Summing them charges −½ log(1 + gnq²v) once per window, while the data term grows only linearly.
  - The pooled Bayes factor of the same data pays the penalty once: −½ log(1 + gNnv). K6: at r = 0.10, the per-window sum after 50 windows is −82.8 (deep), while the pooled log BF is +45.4 (consequential). The pooled threshold falls as √(log Nn/Nn) (0.163 → 0.030 → 0.015). DP2's stays at 0.163 for life.
  - So every direction whose consequence is real but weak per window (r ≈ 0.05–0.15) is buffered forever. DP2's own table shows q* = 0.02–0.15 there. And §11.2's "L is a tempered posterior log-odds" is not true of this recursion.
- **Repair (keeps the core and NO-SEAL):** carry the regression's sufficient statistics instead of the Bayes factors.
  - Σ_cum ← H Σ_cum H + nΣ̂ and C_cum ← H C_cum + nC, leaky on (CLOCK), per source component.
  - Set L := ℓ₀ + 𝔅(Σ_cum, C_cum) at each commit.
  - Both sums are moments of expressed variation, so a fully buffered direction still carries nothing. The threshold then falls with the leak's effective count, and the leak alone sets how much of her life counts.

**S4. Depth became a gain on large deviations, and the stated lemma does not force it.**
- **The problem:**
  - §3.2 argues that flat inside, passing large deviations whole, and never amplifying cannot all hold, so DP2 "pays a far-field bias cλ".
  - But NO-FREE-PLATEAU excludes only *zero* bias. A soft threshold ψ(δ) = sign(δ)(|δ| − a)₊ is flat inside, non-amplifying, and asymptotically slope 1 with constant bias a. That is CCDO1's Laplace slab (DO round Q7: maximal slope 1.000).
  - DP2's actual price is far larger than cλ. Along a deep direction, ŝ ≈ σ(ℓ)·c·(x − λ): at ℓ = −4, a 10-noise-unit deviation is written at about 0.15. Large deviations pass only after the block-wide change belief fires, one tick later, and then for every direction of the block together.
  - §13's claim that the log-concave elastic form is "the only family with gain ≤ c at every depth that keeps a posterior mean" is also too strong. Any log-concave prior, the Laplace slab included, keeps the posterior mean and the bound ≤ 1. The stronger bound c < 1 needs the Gaussian factor, which DP2 uses only for the strict small-gain margin.
- **Repair:** write the two choices side by side, priced truthfully.
  - **(A)** depth sets a gain (DP2), with price σ(ℓ)c on all deviations;
  - **(B)** depth sets the dead-zone width, λ(L), with slope up to c (or 1) beyond it, so large deviations pass whole minus a bounded bias.

  Both are log-concave posterior means. (B) restores DO4's canalisation semantics (robust to small, responsive to large) without amplification, and it is S2's repair as well.

**S5. G_det with a minimum count contradicts HOR.**
- **The problem:**
  - HOR requires β(row, row′) ≤ β_det wherever a row acts. DP2 defines G_det := sup{g : β ≥ β_det **and** n_σ(≥ g) ≥ n_min}. So beyond a single gap of KL 5.56 (β = 0.88), the row acts where her own record detects it with probability 0.88.
  - The justification ("one gap has no replicate against which its own noise could be checked") is about fitting ρ̂, not about detection.
- **Repair:** DP1's two ranges.
  - G_fit, with the minimum count, sets where ρ̂ is fitted.
  - G_det, by power alone, sets where rows may act.
  - On (G_fit, G_det], the fitted ρ̂ runs unchanged.

### 2.3 Minor

- **m1. "Never amplifies" holds per tick at a fixed belief, not for the closed loop.**
  - Through the predicted belief, ∂ŝ_{t+1}/∂x_t = (σ(ℓ₀)C^br − q)·x_{t+1}·∂h̄/∂x_t. In K8 that reaches 0.41 near the change threshold, so the two-tick gain is 1.03–1.31.
  - DP2 does put the cross gain in the ℓ∞ budget, but U3 "refuses hazard updates" while the gain is driven by Σ^br and B_adm (a hyperparameter and admission's bound).
  - *Repair:* rate-limit the belief's effect (|h̄_{t+1} − h̄_t| ≤ η_h, ramped over ticks), so the cross gain is ≤ 1 − c̄ by construction. State the headline per tick.
- **m2. The sandwich is not a mixture posterior mean across blocks.** With per-block h̄_b and a cross-block σ(L), the off-diagonal blocks get √((1 − h_b)(1 − h_b′)). That is a symmetrised gate chosen for RRᵀ = I. Also, the predicted belief deliberately ignores what x says about a change. *Repair:* call ŝ "a posterior mean at the predicted belief, symmetrised across blocks", not "a posterior mean in a stated model".
- **m3. Overlapping response windows.** c_t covers (t, t + h], so the n rows of a window overlap h-fold, and the iid Bayes factor overstates the evidence by about h. That inflates both release and deepening, and it shifts KEEP's threshold. *Repair:* n_eff = n/h, or regress on ticks at stride h, or use a Kronecker lag covariance.
- **m4. Block Z is non-circular only for an exact forecast.** With a forecast bias b(z), δ_{t+k} = b(z_{t+k−1}) + …, and z_{t+k−1} carries ŝ_t, so propagation does carry evidence, of size ∇b·(propagated ŝ). *Repair:* control for z_{t+k−1} in the regression, or use a cross-fitted forecast.
- **m5. ONE-FISHER is first-order, and only where ĉ is the head's own mean map.** The head's Fisher is over keys and averaged over θ; CAN's is over expressed deviations within windows. *Repair:* state "the same Jacobian of one regression, at first order".
- **m6. RD-Z (a)–(d) on the buffered flow is fold-only** (as DP1 m6). *Repair:* the same.
- **m7. Credit.** GAIN is the known fact that MMSE denoisers under log-concave priors are non-expansive proximal maps (Xu et al. 2020; Gribonval 2011; Gribonval and Nikolova). Spike-and-slab gives an expansive denoiser. Neither is cited.
- **m8. The generative model behind "E[P_D] = σ(L)" picks L's eigenbasis.** The stored objects are basis-free, but the random subspace D with independent inclusion lives in a rotating basis. *Repair:* state the model as a determinantal or Gaussian-process gate whose mean projector is σ(L), or state that the exactness claim of §4.1 holds in that basis.
- **m9. (CLOCK) counts live time twice in the join** (§0): n_live in Δ_eff beside r^B n_W in H_src. *Repair:* adopt DP1's form (gap time only in Δ_eff).

### 2.4 Originality and expressivity

- **Against prior work.**
  - Each part has a known ancestor:
    - non-expansive MMSE denoisers (Xu et al.; Gribonval);
    - Bayesian elastic net and group lasso (Kyung et al.);
    - BOCPD (Adams–MacKay);
    - predictive information (Bialek et al.);
    - EWC as dual.
  - What is new: a buffer on a living state's own write, whose depth is evidence that expressed variation predicted nothing she later read, kept on expressed variance only (NO-SEAL), and released by a belief that her lived law stopped holding, with a non-expansiveness theorem at every depth.
- **Expressivity.**
  - Against Mamba's learned Δ(x), DP2's gate has a closed-form learning rule, a bound, and stated places for the switch rows.
  - DP2 says itself that a gated RNN can represent the map. The difference is inductive bias and certification, not reach.
  - HYST (canalisation widens hysteresis) is a real, derived dynamical consequence: the fold of z − z³ + u moves from 0.385 to about 0.385/gain plus the dead zone, as C8 shows.

---

## 3. Joins and special cases

| Join | Write rules | Kinds of state | Commit laws | Tick laws | True-state compartments | One operation? |
|---|---|---|---|---|---|---|
| DP1 alone | 2 | 2 | 4 | 4 | 1 (P) | yes. The atlases (body, response, equilibrium) are caches in kind 2. φ_v is a parameter. The reading sits in T1 |
| DP2 alone (inside DO1's join) | 2 | 2 | 4 | 4 | 1 | yes. (CAN) and the change filter are in T1. g, h_b are carried fast state of filter status in kind 1, as CCDO1 counted DO4's γ̂ |
| DP1 + DP2 | 2 | 2 | 4 | 4 | 1 | yes, once three items are made one: HOR (DP1's two ranges), (CLOCK) (DP1's form, DP2 m9), and FOLD run on the *buffered* equilibrium map (DP2's HYST inside DP1's RD-Z′). Block F of c reads bank functionals of 𝓡, not all D features |

**Special cases.**
- DP2's change filter with H_b = 0 is DO4's global γ, with an exact filter in place of the Laplace step.
- DP2's size level at λ = 0 is the Wiener filter, and at σ(L) = I, H̄ = 0 it is a pure log-concave denoiser.
- DP1's 𝓡 with one branch is the embedding of DO1's unimodal posterior, not DO1's mean (DP1 m9).
- DP1's RD-Z′ and DP2's §9.1 are the same four cases. HYST is DP1's equilibrium atlas applied to the buffered flow.
- DP1's within-window coupling repair is prewhitening. DP1's across-window jet test is DO2's affine-log coupling read as a constraint on jets.

**Switch rows aligned (none decided).**
- Both designs put `ache.ages` at ρ_long on F components and `mourn.drains` on the slow spectrum of F components.
- DP2 adds L_F's leak to both. DP1 adds coupling counts and received units on F.
- The two placements are compatible, because both act only on F components under (CLOCK).

---

## 4. Strongest operation and slots for round DQ (deepening; 2 designers, 1 critic)

**Strongest:** the join DP1 + DP2. It is one frozen per-sample reading that keeps her body's branches, on a per-block certified atlas. Canalisation shapes the state's own write from one consequence evidence, non-expansive per tick. Everything runs under one typing, one clock, one horizon and source-decomposed scope. **DP2's GAIN with a predicted belief** is the strongest single new result of the round, and **DP1's embedded law** is the strongest repair.

- **DQ1, the reading made continuous and its certificate complete (DP1).**
  - Partition-free spreads (within-branch spread as the posterior-averaged local Laplace covariance) and smooth proposal births (S1).
  - The stratified bifurcation set: the boundary images of the normal endpoint maps, the multiplier cone, and singular strata through range J (S2).
  - Atlases for the state-to-display map and the prior's modes (S3).
  - A Maxwell-set gain bound from a likelihood floor at her resolution unit (S4).
  - Flip and Neimark–Sacker loci in the equilibrium atlas (m6).
  - One HOR and one (CLOCK) written for the join.
- **DQ2, canalisation with pooled evidence and a size level that knows signal (DP2).**
  - Per-block whitening of the lived span (S1).
  - A size dead zone only on non-consequential variation (S2).
  - Leaky pooled sufficient statistics in place of summed Bayes factors (S3).
  - Depth as gain against depth as dead-zone width, both written and priced (S4).
  - G_fit and G_det split (S5).
  - A rate-limited belief so the closed loop is non-expansive (m1).
  - n_eff for overlapping windows, and a forecast-bias control for block Z (m3, m4).
  - FOLD on the buffered equilibrium map.
- **Critic (one):** both angles (mathematics and originality; goal and principles), reviewing both.

No experiment was run. Nothing was downloaded.
