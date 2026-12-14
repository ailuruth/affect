# CP2: Censored conditioning on calibrated cells. Each tick, every exact-conditioning copy of the join receives each channel group's observation either as a point or, beyond a calibrated radius, as a cell: a ray from the need-free predictive, of which only the direction and the fact "at least this far out" are kept. The copy then conditions exactly (Bayes) on that cell, configuration weights included, so its belief is a martingale under its own predictive under switching configurations, with no symmetry assumption. The radius is set by a level that adaptive conformal inference keeps at a fixed long-run exceedance rate on every sequence; the level's own rings are part of every copy's observation, which is what keeps the coarsening ignorable. One observation moves belief and act by at most the world's tail quantile in her model's units plus what her calibration memory certifies; a cluster opens exact conditioning for at most ⌈1/α*⌉ ticks at a time. A committed tail is not a transport: it is new scale configurations of the join's own family, typed by where the tail lives (sensor or transition), which tells a lasting change from a passing extreme. The same operation runs on durations, so her timing race carries heavy-tailed latencies. 2 write rules, 2 kinds of state, 8 exceptions

Designer CP2, round CP (deepening; full pace), 2026-12-14. Slot (00-brief.md, CP2 row): *heavy tails as censored conditioning; deepens CO4. Exact Bayes on the coarsened innovation with the adaptive level; the martingale under switching configurations; the observation model after a tail edit commits; the level split into a conditioning copy and a write copy under the strict K4 readings; the bound on how far one extreme moves belief and act, with its world-quantile form; heavy-tailed latencies for the timing race; credit to quantile-tracked clipping and innovation gating.* The three CO critics' CP2/CP4 rows for CO4 were also read and are answered (CCO1 §11 CP2; CCO2 §10 CP2; CCO3 §13 CP4's tail half).

**Read.** Round CP's 00-brief.md; problem-core-operation.md; brief.md (Goal, Long-term goal, Principles); problem-internal-state-v2.md (IS-9 as carried); constraints.md §1–3 with the 2026-12-01 annotations (K4 replaced; K4b; K9; K13); report.md's summary, Report 91 and the open-questions list (with the round CM–CO context notes on K4 readings, ϑ_N, the prior pull, `own.time`); round CO: CO4 in full; CO6 §§0–6, 8–10 (the host: the carried point, the gates, (GB), the projection, Theorem S, Prop. W, the count and exceptions, the switch table); CO5's latency and pipeline passages (§§1, 2.1, 3.1–3.2, 4.1–4.2, A1 item 3, failure 6); critic-CCO1.md §§1, 2 (Z1–Z8), 6, 9, 11; critic-CCO2.md summary, §§1, 5, 8, 10; critic-CCO3.md §§1, 5, 8–13.

**Primary sources.**
- *Checked this session (abstract, listing or bibliographic record):* Gibbs and Candès, "Adaptive conformal inference under distribution shift", NeurIPS 2021 (arXiv 2106.00170; CO4 read the text: update α_{t+1} = α_t + γ(α − err_t), Lemma 4.1, Prop. 4.1); Allik, Miller, Piovoso and Zurakowski, "The Tobit Kalman filter: an estimator for censored measurements", IEEE Trans. Control Systems Technology 24(1):365–371, 2016 (a Kalman filter conditioning on Tobit type-1 censored measurements; identical to the Kalman filter without censoring); Lewis, MacEachern and Lee, "Bayesian restricted likelihood methods: conditioning on insufficient statistics in Bayesian regression", Bayesian Analysis 16(4):1393–1462, 2021 (update the prior with a chosen insufficient statistic, e.g. an M-estimator, for robustness; exact Bayes on less data); Miller and Dunson, "Robust Bayesian inference via coarsening", JASA 114(527):1113–1125, 2019 (condition on a neighbourhood of the empirical distribution; relative-entropy neighbourhoods give a tempered likelihood); Heitjan and Rubin, "Ignorability and coarse data", Ann. Statist. 19(4):2244–2253, 1991 (coarse data as observations in the power set of the sample space; ignorability under coarsening at random and distinct parameters; censoring, grouping, rounding as cases); O'Hagan and Pericchi, "Bayesian heavy-tailed models and conflict resolution: a review", Braz. J. Probab. Stat. 26(4):372–401, 2012 (under heavy tails the posterior favours one source and rejects the other as the conflict grows); Fox, "Outliers in time series", JRSS-B 34(3):350–363, 1972 (additive outliers, which affect one observation, against innovational outliers, whose effect carries into later observations; likelihood-ratio tests between them); Feldmann and Whitt, "Fitting mixtures of exponentials to long-tail distributions to analyze network performance models", Performance Evaluation 31(3–4):245–279, 1998 (hyperexponential approximation of Pareto and Weibull tails, fitted recursively over time scales from the largest); Andrew, Thakkar, McMahan and Ramaswamy, "Differentially private learning with adaptive clipping", NeurIPS 2021 (clip at a target quantile of update norms, estimated online).
- *From prior reading, not re-checked (bibliographic):* Angelopoulos, Candès and Tibshirani, "Conformal PID control for time series prediction", NeurIPS 2023 (ACI returns infinite sets after runs of miscoverage; quantile tracking as online gradient descent on the pinball loss); Gibbs and Candès, JMLR 2024 (DtACI); Seetharaman et al. 2020 (AutoClip: gradient clipping at a percentile of recent norms); Bar-Shalom and Fortmann, *Tracking and Data Association* (1988) (χ² validation gates on the innovation); Masreliez 1975 and Masreliez and Martin 1977 (ψ-filter); Huber 1964; Dawid, "Posterior expectations for large observations", Biometrika 60 (1973); O'Hagan, "On outlier rejection phenomena in Bayes inference", JRSS-B 41 (1979); Doksum and Lo, "Consistent and robust Bayes procedures for location based on partial information", Ann. Statist. 18 (1990); West 1981 and Kitagawa 1987 (non-Gaussian state-space filtering); Diebold, Gunther and Tay, "Evaluating density forecasts", Int. Econ. Rev. 39 (1998) (one-step PITs of a correct predictive are i.i.d. uniform); Gneiting, Balabdaoui and Raftery, JRSS-B 69 (2007), and Kuleshov, Fenner and Ermon, ICML 2018 (PIT recalibration); Gneiting 2011 (the pinball loss as the consistent score for a quantile); Imhof 1961 and Davies 1980 (distribution of quadratic forms in Gaussian variables); Pickands 1975, Balkema and de Haan 1974 (excess over threshold); Leadbetter 1983 (extremal index); Ville 1939 (maximal inequality); Laughlin 1981.

**No validation was run.** No simulation of her, no scripted partner, no gate, no benchmark. Seven short checks of equations (K1–K7, §14) are in /tmp/claude-0/cp2/checks.py with output in checks.out: closed forms against quadrature, two Monte Carlo expectations of one update step under a fixed two-component law, a Jacobian by finite differences, and an adversarial bit sequence through the level's recursion. None is a model of her.

**Independence.** I read no other round-CP design.

---

## 0. The operation in one paragraph

Every copy of the join that conditions a fast conditional-Gaussian layer *exactly* (the living filter p, the carried need-free filter p⁰, and under K4 (ii)/(iii) the shadow's need-free filter p⁰Σ) takes in each channel group g's observation o_g through one predictable **coarsening** 𝒦_t:

  h_t(o) = S̄_t^{−½}(o − ȳ_t),  r = ‖h_t(o)‖,  û = h_t(o)/r,
  𝒦_t(o) = {o}  if r < ϱ̃_t;   𝒦_t(o) = h_t⁻¹{ s·û : s ≥ ϱ̃_t }  if r ≥ ϱ̃_t,
  ι_t(o) = the index of the ring of r among the radii ρ^{(1)}_t < ⋯ < ρ^{(|Γ|)}_t < ϱ̃_t,   (CEN)

and **conditions exactly on the event {o ∈ 𝒦_t(o_t)} jointly with ι_t**, followed by the join's one moment-conserving collapse:

  q⁺_t(x, J) ∝ q⁻_t(x, J)·P(o_t ∈ 𝒦_t(o_t), ι_t | x, J).   (CC)

Here (ȳ_t, S̄_t) is the mean and covariance of the need-free conditioning filter's predictive for o_g (a mixture over configurations), so the chart h_t is predictable and need-free; the cap ϱ̃_t = F̄_t⁻¹(exp(−(ε_t + ζ + δ_t))) is the radius whose predictive tail probability is the rarity her calibration memory can certify, with ε_t = −log α^c_t, ζ = log(1 + α*/γ), and a small tape dither δ_t; the rings ρ^{(i)}_t = F̄_t⁻¹(α^{(i)}_t) are the thresholds of the levels on the step-size grid Γ; F̄_t is the predictive survival of r. The level α^c_t is written by rule 1's pinball site from the rings alone (ACI). Nothing else in the tick changes.

**What it does, one line each.** Inside the cap every copy is exact Bayes on the point, as before. Beyond the cap, the copy knows the direction and "at least ϱ̃ out", conditions on exactly that, and is still exact Bayes, so its mean *and its configuration weights* are martingales under its own predictive (Prop. 1; CCO1-S1 and CCO2-S1 answered by construction). The coarsening is ignorable because every quantity that chooses the next partition is in every copy's observation (Lemma M; a gap in CO4 and in the critics' repair, closed here). One observation moves her belief by at most a bounded amount whose world form is the world's tail quantile of her model surprise plus ζ (Prop. 2), and her act's log-density by at most 2c_t·(½KL)^{½} plus the gates' term, which is zero at satiation. A cluster of exceedances opens exact conditioning, for at most ⌈1/α*⌉ consecutive ticks before censoring returns (Prop. 3). A committed tail edit adds **scale configurations** to the join's own family, on the sensor noise or on the transition noise, and the two are told apart by a persistence cell (§3.4): a passing extreme is rejected, a lasting change is followed (O'Hagan's conflict resolution, typed by evidence). On durations (her pipelines' latencies, §6) the same operation is right-censoring, and a committed tail is a hyperexponential scale mixture (Feldmann–Whitt).

**Count (§8): 2 write rules, 2 kinds of state, 8 exceptions** (A1, B1, C1 widened; CL5 §3.3 no longer narrowed, because a predictable coarsening is a garbling of the sensor's class; 9 if a critic counts the long-run intake booking of censored ticks apart). Under K4 (ii)/(iii) the write level α^{cΣ} and the shadow's chart join E1 (shown, uncounted). U2(a) closed in its world-quantile form; U2(b) narrowed to non-radial shape with two reported rows; U2(c) improved.

---

## 0.1 Objection ledger: every objection the CO critics raised against CO4

| Critic, item | Objection | Answer here | Where |
|---|---|---|---|
| **CCO1-S1; CCO2-S1** (serious) | The weight line w⁺_J ∝ w⁻_J\|S_J\|^{−½}exp(−½‖𝒯(u_J)‖²) is not Bayes; E_model[w⁺_J] ≠ w⁻_J (0.50 → 0.46; 0.558 vs 0.5); the mixture mean moves an expectation | Transport is removed. Every exact copy conditions on the coarsened event with its exact probability under each configuration (CEN, CC). The weights are posterior probabilities on a coarser σ-algebra, so they are martingales; the mean too; with switching (IMM) and after the moment-conserving collapse. Check K3: E[w⁺₁] = 0.5002 (and 0.5402 for CO4's line in the same setting); asymmetric case E[m⁺] = 0.5006 against 0.5 | §2.3, Prop. 1, K3 |
| (new, found here) | The critics' repair defines the cell by each configuration's own whitening ("{‖u_J‖ ≥ ϱ, direction}"), and CO4's calibration uses a posterior draw J′ on the raw innovation. A coarsening that differs per configuration is not one event in observation space, and a partition chosen by a statistic the copy does not observe is not ignorable: the martingale then fails | One chart per group per tick, from the need-free predictive mixture (configuration-free); the calibration statistic is the ring index, which every copy observes; J′ is no longer needed | §1.3, Lemma M |
| **CCO2-S2** (serious) | Quantile-tracked clipping (Andrew et al. 2021; AutoClip) and χ² gating pre-empt the threshold-tracking part | Credited; novelty narrowed to §9.3's list. Under censoring, the closest prior work is also the Tobit Kalman filter and restricted-likelihood Bayes, both credited | §9 |
| **CCO3-S1** (serious) | Under K4 (ii)/(iii) the level on his face and voice channels never adapts, so a real change in him never registers exactly | Two levels and two charts. α^c (conditioning state, read only by conditioning copies, may see his face under every reading per K4b) and α^{cΣ} (from the shadow, read only by writes: the excess block, the exceedance and persistence cells, the shadow's own censoring). They coincide under lax and (i) | §5 |
| CCO1-m1 | The bound of Prop. A is a random function of the world, infinite when α ≤ 0 | Stated in world-quantile form (Prop. 2(c)), with the open stretch bounded deterministically: at most ⌈1/α*⌉ consecutive ticks (Prop. 3(c); K5: 19 against 20) | Props. 2, 3 |
| CCO1-m2; Z2 | Theorem S with two runs that each write their own level; err_t discontinuous in the belief | Both runs read the realised run's level and chart (pathwise, with a sharper contraction family than CO4's); or each its own chart, in mean over the cap's tape dither | Prop. 5 |
| CCO1-m3 | The living copy's whitening reads need | The chart is the need-free filter's predictive; the living copy conditions on the same cells. Nothing in (CEN) reads a gate | §1.3, Prop. 6 |
| CCO1-m4; CCO3-m3; CCO2 §5.6 | Count the CL5 §3.3 narrowing where it can be seen | It disappears: a predictable coarsening is a garbling (class 1, the sensor's class), which the clause already admits; it moves no expectation (Prop. 1). Count 8 | §8 |
| CCO1-m5; CO4 failure 3 | Wide groups: the radial score is blind to one coordinate; the max-coordinate row's oddness against mixtures | Under censoring the martingale needs no symmetry at all (any predictable partition is exact), so the per-coordinate (Tobit) partition and the max-coordinate partition are admissible rows; symmetry is needed only for equal treatment, which both keep under coordinate sign flips | §2.6 |
| CCO2-m1, m2 | Credit PIT recalibration; credit "opening after runs" to Angelopoulos et al. | Credited, with the opening stated as a deliberate use of ACI's documented behaviour | §9 |
| CCO2-m3 | Radial blindness is χ² gating's known weakness | Same as CCO1-m5 | §2.6 |
| CCO3-m1 | Skewed tails bias toward the lighter side | A reported row: per-half-space caps along a learned need-free split direction, exchanged under reflection. Censoring keeps the martingale under it | §2.6 |
| CCO3-m2 | The arousal read is capped too | The raw surprise e_t of the need-free observation is reported beside A_t (a read) | §4 |
| CCO3-m4 | The level's off-time clock belongs with `own.time`, not `ache.ages` | Placed with `own.time`'s per-group clock type only | §11 |
| CCO2 seam 3; CCO3 §8.4 | Chart (CO3) and tail compete for the same misfit; order | Order fixed: chart, then (CEN), then condition. A single extreme cannot be learned away by the chart (its site is m̂-bounded); a persistent tail is absorbed by whichever hypothesis pays at the commit | §7 |
| CCO2 seam 4; CO5 A1 item 3, failure 6 | Heavy-tailed latency beyond the last phase-type stage | §6: censoring on durations, hyperexponential tail edits, the horizon cell of the projection | §6 |
| CCO1 §11 CP2 | How the level and Prop. W's bad-window rate interact on world directions | ACI's any-sequence identity gives exactly the sliding-window count Prop. W says suffices: censored ticks in any interval ≤ α*·length + (1 + 2γ)/γ | Prop. 4 |
| CO4 failure 6 | The calibration draw adds noise | Removed: the ring index is the calibration statistic | §2.4 |

---

## 1. Objects

### 1.1 Where it acts
The join's tick (CO6 §2) has two kinds of copies: **learning copies** (weighted score-matching sites at the predictable weight m̂, bounded influence already) and **exact copies**, which condition the conditional-Gaussian fast layer exactly. The exact copies are p, p⁰ and, under strict readings, p⁰Σ (CO6 §1.3). (CC) is the one form of the condition step of every exact copy. Learning copies, the store, the commit's density cells, the act and the speech handler are unchanged; they see censoring only through what the exact copies hand them (gates, forecasts, configuration weights).

### 1.2 Shapes
Per channel group g of dimension d_g (the join's groups; nothing named), per tick:
- o_g ∈ ℝ^{d_g} (in CO3's chart coordinates when that chart is in place, §7);
- the need-free predictive mixture Σ_J w⁰_J 𝒩(ŷ⁰_J, S⁰_J) of o_g, with moments (ȳ_t, S̄_t), predictable;
- the chart h_t: ℝ^{d_g} → ℝ^{d_g} (affine, invertible), radius r ∈ [0, ∞), direction û ∈ 𝕊^{d_g − 1};
- F̄_t(ρ) = Σ_J w⁰_J P(‖S̄_t^{−½}(Y_J − ȳ_t)‖ ≥ ρ), Y_J ~ 𝒩(ŷ⁰_J, S⁰_J): a mixture of generalised (non-central, non-isotropic) χ survivals; with one configuration and ȳ = ŷ, S̄ = S it is the χ_d survival;
- the calibration block 𝔠_g of the point: levels α^{(i)}_{g,t} ∈ [−γ_i, 1 + γ_i] for γ_i ∈ Γ (grid), their exponential weights, the aggregate α^c_{g,t} = Σ_i ϖ_iα^{(i)}; the excess block θ^G_g = (ξ_g, log σ_g) on the box 𝔊; under strict readings a second block 𝔠Σ_g;
- the ring index ι_t ∈ {0, 1, …, |Γ|, ⊤}: which of the grid thresholds r exceeds, ⊤ when r ≥ ϱ̃_t (censored);
- the cap dither δ_t ~ 𝒰[−δ̄, δ̄], a tape draw.

### 1.3 Typing
- **One chart per group per tick, configuration-free and need-free.** h_t is built from p⁰'s predictive (the need-free conditioning filter on the full observation). Every conditioning copy (p and p⁰) uses the same h_t and the same radii. Under K4 (ii)/(iii) the shadow filter p⁰Σ uses its own chart hΣ_t from its own predictive on o^Σ and its own level α^{cΣ} (§5).
- **The ring index is observed by every copy that uses the chart.** It is part of the copy's observation, never a hidden input. At B_in = ∞ (the reference row) it is a function of the observed point on uncensored ticks and of the cell on censored ones, so it adds nothing; at B_in < ∞ it adds a known truncation (§2.5).
- **The level is a block written by rule 1 from ring indices only** (pinball sites, §3.1). Need never writes it: rings are computed in p⁰'s chart and p⁰ never reads γ.
- **Prequential (C1, widened).** 𝔠's sites are formed live against the predictive before this tick's condition; replay never recomputes them, and replay's exact copies read the recorded cell and ring, which are stored with the entry beside the raw o.
- **Tape.** δ_t is a tape entry: an exogenous input, never a target. CO4's calibration draw J′ is withdrawn.
- **Censoring is a coarsening, not a hypothesis.** It changes what a copy takes in, not what she believes about the world's law; it is predictable and is exact Bayes on what it keeps. It is in the sensor's class (CO6 §2.5, class 1: a garbling chosen by a predictable rule). Every hypothesis about the world's tail (the excess law, the scale configurations, their source) is still a commit.

---

## 2. The operation

### 2.1 Radii from the level
With F̄_t as in §1.2 (continuous and strictly decreasing on (0, ∞)):

  ρ^{(i)}_t = F̄_t⁻¹(α^{(i)}_t) (= +∞ if α^{(i)}_t ≤ 0; = 0 if α^{(i)}_t ≥ 1),
  ϱ̃_t = F̄_t⁻¹( α^c_t·γ̄/(γ̄ + α*)·e^{−δ_t} )  if α^c_t > 0;  ϱ̃_t = +∞ otherwise,   (R)

with γ̄ the posterior-mean step, so that the cap's predictive tail probability is exp(−(ε_t + ζ + δ_t)) with ε_t = −log α^c_t and ζ = log(1 + α*/γ̄). ζ is CO4's certifiable excess rarity: ACI with step γ̄ remembers about 1/γ̄ ticks, in which about α*/γ̄ exceedances fall, and no record of k exceedances certifies an event rarer than 1/(k + 1) of them. If a grid threshold exceeds ϱ̃_t, its ring is merged into ⊤ for this tick.

### 2.2 The cell and its likelihood per configuration
For a censored tick (r ≥ ϱ̃), write the ray o(s) = ȳ + sS̄^{½}û, s ≥ ϱ̃. Under configuration J of a copy whose predictive for o_g is 𝒩(ŷ_J, S_J), the exponent along the ray is quadratic in s:

  −½(o(s) − ŷ_J)ᵀS_J⁻¹(o(s) − ŷ_J) = −½a_J(s − μ_J)² − ½c_J,
  a_J = ûᵀS̄^{½}S_J⁻¹S̄^{½}û,  μ_J = ûᵀS̄^{½}S_J⁻¹(ŷ_J − ȳ)/a_J,  c_J = (ŷ_J − ȳ)ᵀS_J⁻¹(ŷ_J − ȳ) − a_Jμ_J².

The cell's likelihood (density in û on the sphere times the probability of the radial event) is

  L_J(û, ⊤) = |S̄|^{½}(2π)^{−d/2}|S_J|^{−½}e^{−½c_J}·M^J_{d−1},  M^J_k := ∫_{ϱ̃}^∞ s^k e^{−½a_J(s − μ_J)²}ds,   (L)

with the exact recursion (check K2: relative error 5·10⁻¹⁶)

  M_0 = (2π/a)^{½}Φ̄(a^{½}(ϱ̃ − μ)),  M_1 = μM_0 + E/a,  M_k = μM_{k−1} + (k − 1)M_{k−2}/a + ϱ̃^{k−1}E/a,  E = e^{−½a(ϱ̃ − μ)²}.

The ring index of a censored tick is ⊤ (all grid thresholds below ϱ̃ are exceeded), so (L) is the whole likelihood of the coarsened observation.

### 2.3 The condition step of an exact copy
On an uncensored tick (ring i < ⊤) at B_in = ∞: the Kalman step on the point, unchanged (the ring is implied).

On a censored tick: conditional on J and s, the copy's latent update is the Kalman step on the point o(s); s given (û, ⊤, J) has density ∝ s^{d−1}e^{−½a_J(s − μ_J)²} on [ϱ̃, ∞). So the exact posterior is a one-dimensional continuous mixture of Gaussians, whose moments are

  m⁺_J = m⁻_J + G_J(ȳ + ŝ_JS̄^{½}û − ŷ_J),  ŝ_J = M^J_d/M^J_{d−1},
  Σ⁺_J = Σ⁻_J − G_JC_JΣ⁻_J + v_J·G_JS̄^{½}ûûᵀS̄^{½}G_Jᵀ,  v_J = M^J_{d+1}/M^J_{d−1} − ŝ_J²,
  w⁺_J ∝ w⁻_J·L_J(û, ⊤),   G_J = Σ⁻_JC_JᵀS_J⁻¹,   (C⊤)

followed by the join's one moment-conserving collapse of each configuration's line mixture to a Gaussian with these moments (A1 gains this remainder; first and second moments exact). Check K1: at the reference constants (α* = 0.05, γ = 0.005) and one centred configuration, ϱ = 2.84 / 3.61 / 4.71 for d = 1 / 3 / 8, ŝ = 3.13 / 3.89 / 4.97 and v = 0.076 / 0.066 / 0.059.

Two consequences used throughout:
- **The covariance is no longer data-free on censored ticks.** It gains a rank-one term v_J along the observed direction: censoring is honest about what it threw away. v_J ≤ 0.08 at the reference constants, so the term is small; its dependence on the belief enters Theorem S (Prop. 5).
- **The weight line is exact Bayes.** Configurations whose predictive puts more mass on the ray beyond ϱ̃ gain weight by exactly that likelihood ratio; one tick's log-odds change is the log ratio of two continuous positive functions of û on the compact sphere, so it is bounded (Prop. 2(b)).

### 2.4 The calibration statistic
Under p⁰'s predictive, P(r ≥ ρ^{(i)}_t | past) = α^{(i)}_t exactly (definition of ρ^{(i)}), so err^{(i)}_t := 1{ι_t ≥ i} is Bernoulli(α^{(i)}_t) given the past, under her model, with no draw. On a censored tick a grid level whose threshold lay beyond the cap has an unobserved indicator; its pinball site then uses the predictive conditional expectation P(r ≥ ρ^{(i)} | r ≥ ϱ̃) = α^{(i)}/P(r ≥ ϱ̃) (a Rao–Blackwell site, still exact in expectation under the model). This replaces CO4's posterior-draw PIT and its noise (CO4 failure 6), and, more importantly, makes the level a function of what every copy observes (Lemma M).

### 2.5 The living copy at B_in < ∞
When the intake budget binds, p conditions on the need-chosen garbling y = C_to + V_t^{½}ζ_t and p⁰ on y⁰ (CO6 §2.2). With (CEN):
- on uncensored ticks each copy conditions on (its sensor output, ι_t). The ring adds a known truncation of o to a spherical shell in the shared chart. Its moment correction E[x | y, ι] − E[x | y] = Cov(x, o | y)·∇_{μ}log P(r ∈ shell | y) is computed from the same generalised-χ machinery, and the collapse conserves first moments (A1 gains "the ring truncation at B_in < ∞", whose size is of the order of the cap mass α*γ/(γ + α*));
- on censored ticks each copy conditions on the cell itself on that group (C⊤). The sensor program is not run on that group on that tick. The intake budget is then met in the long run rather than per tick (μ^in is already a predictable lagged dual, A1); censored ticks are at most α* + O(1/(Tγ)) of all ticks on every sequence (Prop. 4).
B_in = ∞ is the reference row (CO6: p⁰ = p there), and there (CC) has no truncation term.

### 2.6 Partition rows (structural, reported; none preferred by being cheaper)
Because exactness holds for **any** predictable partition (Prop. 1), the radial partition is one row of a family, each with its equal-treatment group:
- **radial** (reference): rays beyond one cap; equivariant under every orthogonal map of the chart, so a hopeful and a dire extreme of equal radius move her equally;
- **per-coordinate (Tobit)**: each chart coordinate is a point inside its own cap and a half-line beyond it; equivariant under coordinate sign flips and permutations; repairs radial blindness in wide groups (CO4 failure 3; CCO1-m5; CCO2-m3); Allik et al.'s filter is this row with fixed limits and one configuration;
- **split-skew**: two caps on the two half-spaces of a split direction learned from need-free data, exchanged under reflection (CCO3-m1). It calibrates a world that is heavier on one side before a skew edit commits.

---

## 3. How its parameters and state change with experience

### 3.1 The level: ACI as a pinball site of rule 1
Per grid point, α^{(i)}_{t+1} = α^{(i)}_t + γ_i(α* − err^{(i)}_t) (Gibbs and Candès, eq. 2): the subgradient step of the pinball loss of the α*-quantile (Gneiting 2011), a Gaussian block with precision held at 1/γ_i by the join's one-sided relaxation (A1: Gauss–Newton/Laplace for a piecewise-linear loss, CCO1 §6.2). The grid weights ϖ_i are an index root updated by exponential weights on the same losses (DtACI). Lemma 4.1 gives α^{(i)}_t ∈ [−γ_i, 1 + γ_i]; Prop. 4.1 gives |T⁻¹Σerr^{(i)}_t − α*| ≤ (max{α^{(i)}_1, 1 − α^{(i)}_1} + γ_i)/(Tγ_i) on every sequence.

### 3.2 The excess block (evidence, not a map)
At each exceedance of the aggregate threshold, the excess z_t = e_t − ε_t of the need-free surprise e_t = −log F̄_t(r_t) enters θ^G's generalised Pareto site (Gauss–Newton, prior at the null (0, 1)). Under her model the excess of Exp(1) is Exp(1) at every threshold, so a moving threshold and one pooled block agree. On censored ticks the excess is itself censored at ζ + δ_t and enters the site through the GPD survival (exact). θ^G no longer reaches any conditioning: it is the plug-in for the tail edits of §3.3 and the alternative in the excess cell.

### 3.3 The tail edit commits a scale mixture, typed by source
A Gaussian base whose radial surprise has a GPD excess with ξ > 0 has a radius tail P(r > ρ) ~ ρ^{−2/ξ}, the tail of a multivariate t with ν = 2/ξ (CO4 check C3: ξ̂ = 0.61 on t₃, 2/ν = 0.67). A t law is a Gaussian scale mixture with a Gamma(ν/2, ν/2) precision; quadrature on that law with K nodes gives K scales (λ_k, π_k). The edit then has two **typed** forms, each a structural edit of a kind rule 2 already makes (configuration births on an index root with i.i.d. transitions):

  (sensor source)  o = Cx + v,  v | k ~ 𝒩(0, λ_k⁻¹R),  k ~ π i.i.d. per tick;
  (transition source)  x⁺ = Ax + w,  w | k ~ 𝒩(0, λ_k⁻¹Q_g),  k ~ π i.i.d. per tick, Q_g the transition noise on the blocks that drive group g.   (TAIL)

After the commit the model is again a conditional-Gaussian mixture, so (CC) conditions exactly under it (the martingale is under the committed model), the chart and F̄ are recomputed with the new configurations, and the excess block re-centres at its null relative to the new model. The cap stays: censoring is the model-free outer layer at every stage, so Prop. 2 holds before and after every commit.

**What the two forms do (Dawid 1973; O'Hagan 1979; O'Hagan and Pericchi 2012).** Under the sensor form, as one observation's conflict with the predictive grows, the posterior weight moves to the widest sensor scale and the observation's pull on the latent goes to zero (rejection of the datum). Under the transition form, the weight moves to the widest transition scale and the latent goes to the datum (rejection of the prior). These are Fox's additive and innovational outliers (1972), now as configurations of one filter. Censoring alone (pre-commit) takes neither side: it keeps direction and "far", moves the latent by a bounded amount, and waits for evidence.

### 3.4 The cells that decide the edit
All on the need-free (or, under strict readings, the shadow) filter's rings, with nulls exact under its predictive (Diebold–Gunther–Tay: a correct predictive's PITs are i.i.d. uniform):
- **exceedance cell** {0, 1}: err_t, null Bernoulli(α_t) (CO4, kept);
- **excess cell** {0, …, J_ζ}: binned censored excess, null e^{−j}(1 − e^{−1}) (CO4, kept);
- **persistence cell** {−1, 0, +1}, formed on the tick after an exceedance: s_t = err_t·sign⟨û_{t−1}, û_t⟩, with û_t the direction in the current chart and û_{t−1} the direction of the last exceedance (both known from the cells). Its null probabilities are the predictive masses of the two half-shells beyond the threshold (α_t/2 each for a single centred configuration), predictable and exact.

Under a sensor-source misfit, exceedances do not repeat in direction (the censored filter was not moved far, and the next innovation is ordinary): the excess cell bets, the persistence cell does not. Under a transition-source misfit, the latent moved further than the censored filter followed, so the next innovation is large in the same direction: both bet. Rule 2 commits whichever typed edit's product of bets crosses its price first (CN1's (T″), CJ2's precedence, Ville's bound). A new cell type for existing edits, not a new rule.

### 3.5 What is fixed and what is learned
α*, Γ: hyperparameters of learning. ζ: derived. δ̄: structural (§10). The chart: derived from p⁰ (a read). α^{(i)}, ϖ, θ^G, the committed (λ_k, π_k) and their source: learned. K (scale nodes): structural range. The partition row: structural, reported (§2.6).

---

## 4. Propositions

### Lemma M (ignorability needs the copy to observe what chooses its partitions)
Let ℱ^h_t be the σ-algebra of copy h's observations up to t (cells and rings). If the partition 𝒫_{t+1} used at t + 1 is ℱ^h_t-measurable and the copy's model gives the cell's probability exactly, then sequential conditioning on cells is the exact posterior given ℱ^h_{t+1}, and for every integrable f(x), E_{q^h_t}[E(f | ℱ^h_{t+1}) | ℱ^h_t] = E(f | ℱ^h_t).
*Derivation.* A deterministic partition known before the observation is coarsening at random in Heitjan and Rubin's sense (the probability of reporting cell A is 1 for every o ∈ A), so the coarsening likelihood factors out; the tower property gives the martingale. ∎
*Why it binds.* CO4's level is driven by err_t = 1{e_{J′,t} > ε_t}, with J′ drawn from the posterior given the raw innovation; at B_in < ∞ the raw PIT is not in the living copy's observation either. Then 𝒫_{t+1} carries information about o_t the copy never conditioned on, and ignoring it is not exact Bayes on any filtration the copy holds. (CEN) puts the ring index in every copy's observation and drives the level by rings alone, so the hypothesis holds.

### Prop. 1 (exact Bayes and the martingale under switching configurations)
For every exact copy, every configuration graph and every switching law (IMM transitions included):
(a) each step of (CC) is exact Bayes on ℱ^h; (b) the configuration posterior w⁺ and the mixture mean m⁺ = Σw⁺_Jm⁺_J satisfy E_{q⁻_t}[w⁺_J] = w⁻_J and E_{q⁻_t}[m⁺] = m⁻ exactly; (c) the moment-conserving collapse and the IMM predict conserve the mixture's first moment, so the carried (projected) filter's mean is a martingale increment by increment under its own predictive; (d) none of this uses symmetry of the partition, oddness, or a centred predictive.
*Derivation.* (a) Lemma M. (b) Tower property on the coarser σ-algebra. (c) CO6 §2.5: the collapse matches first and second moments; IMM mixing is a moment-matched merge; predict is linear per configuration. (d) Nothing in (a)–(c) refers to the partition's shape. ∎
*Checks.* K3: two configurations with innovation s.d. 1 and 4, weights ½, chart from their mixture, cap at the predictive tail 0.0045: E[w⁺₁] = 0.5002 under censoring (exact 0.5), 0.5402 under CO4's transported weight line in the same setting; K3b with unequal means −1 and 2: E[w⁺₁] = 0.5002, E[m⁺] = 0.5006 against the prior mean 0.5 (Monte Carlo error about 10⁻³).
*What it answers.* The first-moment line of the join (CO6 §0: need and calibration never bias an expectation) holds for the tail operation exactly, by construction, under switching configurations; CO4's Prop. D(a) holds in its corrected form.

### Prop. 2 (how far one extreme moves belief and act)
Let α^c_t > 0.
(a) *Mean.* For every observation o, ‖m⁺_J − m⁻_J‖ ≤ ‖G_JS̄^{½}‖·max(ϱ̃_t + ‖S̄^{−½}(ȳ − ŷ_J)‖, sup_û ŝ_J(û) + ‖S̄^{−½}(ȳ − ŷ_J)‖), and the mixture mean moves by at most the maximum over J. For one centred configuration this is ‖GS^{½}‖·ŝ_d(ϱ̃) with ŝ_d(ϱ) = E_{χ_d}[R | R ≥ ϱ] = ϱ + (d − 1)/ϱ + O(ϱ⁻³)·(…) (K1: 3.13, 3.89, 4.97). The posterior depends on o only through (û, ⊤) beyond the cap, so the influence function is bounded and constant along each ray.
(b) *Configurations.* One tick changes any configuration log-odds by at most sup_{r<ϱ̃}|log(𝒩_J/𝒩_{J′})| ∨ sup_û|log(L_J(û, ⊤)/L_{J′}(û, ⊤))|, finite because both are continuous on compact sets.
(c) *World-quantile form.* If the need-free surprise sequence is stationary and ergodic with a continuous law, the aggregate level fluctuates about the point where the world's exceedance rate is α*, so ε_t is near ε^W := the world's (1 − α*)-quantile of her model surprise and the cap radius near ϱ^W = F̄⁻¹(exp(−(ε^W + ζ))). The bound in (a) is then ‖GS̄^{½}‖·ŝ_d(ϱ^W) up to the level's fluctuation: finite for every world law, not uniform across worlds (CCO1-m1). K4 (d = 1, Gaussian model, α* = 0.05, γ = 0.005): for a t₃ world ε^W = 6.53, ϱ^W = 3.82, ŝ = 4.06; t₅: 4.59, 3.31, 3.58; t₁₀: 3.65, 3.04, 3.32; a right model: 3.00, 2.84, 3.13.
(d) *Information.* For a cell of positive probability, KL(q⁺ ‖ q⁻) ≤ −log P(cell) (conditioning on an event). For the radial part this is ε_t + ζ + δ_t nats (plus log 2 per side in d = 1): the cap is literally the number of nats her calibration memory can certify. For a ray cell in d ≥ 2 the angular part adds a term finite on the compact sphere. K7 (d = 1, P = R = ½): KL = 2.53 nats against −log P(cell) = 6.09 = ε + ζ + log 2.
(e) *The act.* The act's law π_t(u) ∝ π_hab(u)exp(−Σ_kγ_kQ_k(u)) reads the living belief through Q_k(u) = E_P Q_k(u | T), with Q_k(u | T) ∈ [Q^min_k, Q̄_k] (CO6 §2.8). By data processing and Pinsker, |ΔQ_k(u)| ≤ (Q̄_k − Q^min_k)(½KL(p⁺ ‖ p⁻))^{½}, so for fixed gates

  sup_u |Δ log π_t(u)| ≤ 2c_t·(½KL(p⁺ ‖ p⁻))^{½},  c_t = Σ_kγ_{t,k}(Q̄_k − Q^min_k),

the act's own Poisson rate; the gates' move adds at most 2Σ_k|Δγ_k|(Q̄_k − Q^min_k) with |Δγ_k| ≤ ℓ_k‖C_{θ,k}Δm⁰‖ (CO6 Thm. S(b)), Δm⁰ bounded by (a). At satiation c_t = 0 and Δγ = 0 at every deficit-free coordinate: one extreme cannot move her act at all through need, and moves it through the habit only where the habit reads the belief (CP5's territory). ∎

### Prop. 3 (what opens, and for how long)
(a) A single exceedance lowers each level by γ_i(1 − α*). (b) The aggregate threshold opens (α^c ≤ 0) at t only after at least α^c_{t₀}/γ̄ + α*(t − t₀) exceedances in (t₀, t]; no single observation opens it while α^c > γ̄(1 − α*). (c) **While open, err ≡ 0, so the level rises by γ̄α* per tick; since α ≥ −γ̄ (Lemma 4.1), an open stretch lasts at most ⌈1/α*⌉ consecutive ticks** (20 at α* = 0.05), after which censoring resumes at a high cap (ε ≥ −log(γ̄α*), 8.3 nats at the reference). (d) While open, (CC) is exact Bayes on every point. (e) From 0 back to α* takes 1/γ̄ ticks without exceedances. K5 (adversarial sequence that exceeds whenever allowed, 20 000 ticks): longest open run 19 against the bound 20.
*Illustration only, not a part:* a single startling frame need not overturn what she takes to be going on, while a pattern that keeps arriving is taken in whole within a few beats; the operation names neither.

### Prop. 4 (censored ticks on every interval; the sliding-window form)
Summing the level's recursion over any interval (j, n]: N_{(j,n]} − α*(n − j) = (α_{j+1} − α_{n+1})/γ, so on **every** sequence

  N_{(j,n]} ≤ α*(n − j) + (1 + 2γ)/γ.   (SW)

Censored ticks are a subset of exceedances, so they obey (SW). This is exactly the sliding-window form CO6's Prop. W names as sufficient ("bad count on [j, n] ≤ β(n − j) + b₀ for all j, β < β*"), with β = α* and b₀ = (1 + 2γ)/γ, deterministically. Hence: for any error recursion of an exact copy in which a censored tick multiplies the error by at most G_c and an uncensored window contracts by e^{−a}, sup_t ϑ_t ≤ G_c^{b₀}[ϑ_0 + B/(1 − e^{−δ})], δ = (1 − α*)a − α* log G_c > 0 iff α* < a/(a + log G_c). On world directions, where Prop. W's p is the world's, censoring adds nothing probabilistic: its contribution to the bad-window count is bounded on every path. (Learning copies are untouched, so Prop. W's p on their directions is unchanged.) K5's window of 400 ticks: 30 exceedances against the bound 222 (the bound is loose; it holds for adversaries).

### Prop. 5 (Theorem S with censoring, switching weights and one calibration block)
Setting as CO6 §5.1: two need-free beliefs translated by e_0, same o and tape. Both read **the realised run's level and chart** (CCO1 Z2's repair, extended from the level to the chart).
(a) *Per configuration, on a censored tick,* the error map is

  e⁺ = (I − G_J[I − v_J S̄^{½}ûûᵀS̄^{½}S_J⁻¹]C_J)e⁻,

because ŝ_J's derivative in the natural parameter a_Jμ_J is the truncated variance v_J (the line law is an exponential family in s). So the contraction family is {I − G(I − V)C : 0 ⪯ V ⪯ v̄·S̄^{½}ûûᵀS̄^{½}S⁻¹}, with v̄ ≤ 0.08 at the reference: almost the Kalman map. This is sharper than CO4's {I − KS^{½}JS^{−½}H : 0 ⪯ J ⪯ I}, because a common chart fixes the cell while the belief moves.
(b) *Covariances and weights* now differ between the runs on censored ticks: v_J and L_J depend on μ_J, which depends on the belief; both are Lipschitz in e⁻ with constants set by the truncated law's third cumulant and by a_J. The departures enter the gains, contract at the Riccati memory θ < 1 (CO6 (S3)), and are summable under Doeblin on the joint configuration–stalk kernel (CCO1 Z2). Statement: CO6 Theorem S(c)–(d) hold with K₀ enlarged by a censored-tick term proportional to the censored share, which (SW) bounds on every path.
(c) *If each run used its own chart,* the map is CO4's radial one (K6: Jacobian I − (ŝ/r)GS̄^{½}(I − ûûᵀ)S̄^{−½}C, finite differences agree to 2·10⁻¹⁰), and the cell is discontinuous in the belief where r straddles the cap. The tape dither δ_t makes the straddle probability at most L_δ‖S̄^{−½}C e_t‖ per tick, so (c)–(d) hold in mean over the dither.
Under K4 (ii)/(iii) the same holds for p⁰Σ with its own chart and α^{cΣ}.

### Prop. 6 (need, hope and dread, IS-9)
(a) (CEN) reads ȳ, S̄ and F̄ from p⁰ and the level from p⁰'s rings; p⁰ never reads γ. So no gate, need forecast or deficit enters the partition, and IS-9 holds trivially: every effect of a need on (CEN) is zero at every deficit. (b) The radial row is equivariant under every orthogonal map of the chart: reflecting the predictive and the observation together reflects the update, so a hopeful and a dire extreme of equal radius move her equally, in opposite directions, per tick; over a stream, Theorem S (Prop. 5) carries it. (c) The living copy's need-chosen precision acts only inside the cap, as in CO6; the partition itself is common to p and p⁰ (CCO1-m3 answered). (d) A world heavier on one side is the world's asymmetry, not need's; the split-skew row calibrates it, and a skew edit removes it. (e) Arousal (CO6 §4) is computed on p⁰, which is censored; the raw surprise e_t of the need-free observation is reported beside A_t, so the testbed can tell an observation the body registered as extreme from a belief that moved boundedly (CCO3-m2; a read, writes nothing).

### Prop. 7 (the price at the calibrated null)
If her model is right, (CC) differs from the Kalman step only on censored ticks, whose share is the cap mass α^c γ̄/(γ̄ + α*) ≈ γ̄ (0.45 % at the reference; K3's realised share 0.46 %), and there it keeps direction and "beyond ϱ" and loses the exact radius: per censored tick the information lost is the conditional entropy of r given (û, ⊤), about ½log(2πe·v) + … nats, with v ≈ 0.07. In return, every claim of Props. 1–6 holds on every sequence.

### Prop. 8 (the committed model, typed)
After a sensor-source edit, as an observation's radius grows with direction fixed, the posterior weight concentrates on the widest sensor scale λ_K and m⁺ → m⁻ + G_{(K)}(…) with ‖G_{(K)}‖ = O(λ_K) (the datum's pull falls with the scale's spread); after a transition-source edit, on the widest transition scale, with G → C⁺ on the driven blocks (the latent follows). In both cases the cap still bounds what one tick can deliver (Prop. 2), so a committed model can never make one observation decisive by itself; it decides, by evidence, which way the bounded move leans.

---

## 5. The level split under the strict K4 readings

The general statement (CCO3 §8.3) is: **every quantity that only conditions is a component of the fast state and may see his face under every reading (K4b); every quantity a law learns from reads the shadow under (ii)/(iii).** For this operation:

| Quantity | Written from | Read by | Under lax and (i) |
|---|---|---|---|
| chart (ȳ, S̄, F̄) | p⁰'s predictive on the full o | p, p⁰ (their cells) | as left |
| α^c (with its grid) | rings of the full o in that chart | the cap and rings of p, p⁰ | as left |
| chart Σ | p⁰Σ's predictive on o^Σ (his F-typed channels at neutral) | p⁰Σ's cells | not run |
| α^{cΣ} (with its grid) | rings of o^Σ in the chart Σ | p⁰Σ's cap; the exceedance, excess and persistence cells; θ^G; every tail edit | = α^c |

**Why α^c is conditioning state, not a write in K4's sense.** It is a sufficient statistic of how often the filter's own predictive has been exceeded, read only to choose a coarsening of what the conditioning copies take in. No learning site, law, store weight, replay weight, (CE) target, commit cell or score reads it; it is of the same type as the filter mean, which conditions on his face under K4b. Under (iii) ("nor anything H_F writes"), α^c reaches the act only through p⁰ and the gates, which already condition on his face under K4b, so the act's declassified leak (CO6 E1, π̄_s ≤ M_s/2) is unchanged.

**What each reading then costs.** On his F-typed groups under (ii)/(iii): α^c adapts, so a real change in his displays opens exact conditioning in the living copy and in p⁰ within Prop. 3's count (CCO3-S1 repaired); α^{cΣ} sees a constant neutral channel and stays at its prior, so no tail edit ever commits for his face groups, and on those groups the conditioning copies run the pre-commit model (censor, open on clusters) for life. His word-time groups (T-typed) are learned under every reading. Under lax and (i), one level and one chart. Nothing is chosen.

---

## 6. Heavy-tailed latencies for the timing race (CO5)

**The object.** CO5's channel pipelines: a launch on channel k starts a duration D_k (launch → ready) whose law is a phase-type block fitted to her own plant record; the projection over lags up to L values launches at each channel's latency. CO5 books "beyond the last stage, launches are mis-valued" (A1 item 3; failure 6). The same operation applies, with durations as the observation and a one-dimensional chart:

  h^lat_t(D) = Φ⁻¹(F^lat_t(D)) (the normal score of the duration under its predictive given the launch), r = |h|, û = sign h.

- **Per tick while pending**: the observation "not ready by τ" is already a finite cell; the pipeline's stage posterior conditions on it exactly (survival likelihood), so the readiness hazard given elapsed time is the predictive's conditional hazard. Nothing new.
- **On completion**: a completion with r ≥ ϱ̃^lat_t enters the latency block's site as right-censored, "D ≥ (F^lat)⁻¹(Φ(ϱ̃))" (the survival likelihood at the cap; lower-tail completions likewise as left-censored). One extreme call therefore moves her latency law by a bounded amount (Prop. 2(a) with d = 1), while a run of slow calls opens the level and registers fully (Prop. 3).
- **Level and cells**: per channel, α^{lat} by ACI on the duration rings; the exceedance and excess cells on the duration surprise; nulls exact under F^lat.
- **The tail edit**: a phase-type law has an exponential tail. A committed GPD excess with ξ > 0 on the duration surprise corresponds to a Pareto tail P(D > t) ~ t^{−1/ξ′}; the edit adds **exponential branches at geometrically spaced rates**, fitted from the largest time scale down (Feldmann and Whitt 1998). These are scale configurations of the pipeline chain, the same structural edit as (TAIL), on a duration instead of a Gaussian channel. A finite hyperexponential mixture has a decreasing hazard.
- **The projection's horizon**: the mass of "not ready by L" is one terminal cell of the projection with its exact probability under the committed tail, so the cost-to-go of a launch is valued with the right survival mass beyond L instead of a misspecified phase-type tail. L stays structural (CO5 §4.1); the censored terminal cell removes the mis-valuation, not the horizon.

*Illustration only, not a part:* once a heavy latency tail has committed, the conditional readiness rate of a pending call falls as the wait grows, so the value of keeping a launch against abandoning and relaunching, or of acting on a faster channel meanwhile, changes with elapsed time; whatever she comes to do then follows from CO5's race and her costs, not from anything named here.

What this does not do: it does not touch the act's exact law on occupancy coordinates (the plug-in bias of CO5's HJB is CP1's and CP5's) and it adds no rate or term to the race.

---

## 7. Joins and seams

- **CO6 (host).** (CC) is the condition step of every exact copy; CO6 is its α^c ≤ 0 (always open) special case. It closes CO6's failure mode 1 (heavy tails through p⁰ to every gate): each gate moves by at most ℓ_k‖C_θ‖ times Prop. 2(a)'s bound per observation.
- **CO3 (chart).** Order: CO3's learned chart φ, then (CEN) in chart coordinates, then condition. Cells pulled back by φ⁻¹ are cells in sensor space, so Prop. 1 holds for any chart. Division of labour: the chart's site is m̂-bounded, so it cannot learn away a single extreme; a persistent heavy marginal is absorbed either by the chart (rule 1, slowly) or by a typed tail edit (rule 2), and the excess block reads ξ̂ ≈ 0 once the chart has absorbed it, which is correct and not double counting. CO3's declared noise floor on manifold channels is required before F̄ is defined on them (a degenerate predictive has no radius law).
- **CO2 / CO6's word key.** Frames stay out of p⁰ (CO2 P3), so they never move the chart or the level. The word key moves recall in the predict of every copy (CCO1 Z3); under CP4's likelihood-weighted repair it stays out of p⁰'s chart.
- **CO5.** §6. The pipeline chain's stage filter is an exact copy of the fast layer; its completions use (CEN) on durations.
- **CO1.** The level is a slow block with its own mean-reversion (to the quantile point, at rate γ); CO1's averaging applies to it as to any block. Its exceedance count is a read of the world's tail at the slow scale.
- **CP1's audit.** (CEN) adds rows to CO6 §5.9: "(CEN): class 1 garbling; need's form: none; gate: none; zero at satiation: yes (nothing to zero); reads a forecast's location? only p⁰'s predictive mean as the chart's centre, symmetrically".

---

## 8. Unity: rules, kinds, exceptions

**Convention** (CCJ3's): a write rule is a distinct update that changes stored state; a kind of state is a distinct persistent representation.

- **Write rules: 2, unchanged.** (CC) is rule 1's condition step for exact copies; the levels and θ^G are written by rule 1's generalised-Bayes step (pinball and GPD sites); the grid weights are an index root's update; the typed tail edits and the persistence cell belong to rule 2's commit (a new cell type for existing edits).
- **Kinds of state: 2, unchanged.** 𝔠, 𝔠Σ and θ^G are blocks of the point; committed scale configurations are configurations of the point's index roots; δ_t is tape in the store's records; recorded cells and rings sit in the entry beside the raw o.
- **Exceptions: 8** (CO6's groups A–D):
  - A1 widened: the per-configuration collapse of the line mixture (C⊤); the ring truncation at B_in < ∞ in moment form; the intake budget met in the long run on censored ticks; generalised-χ survivals by Imhof/Davies or saddlepoint; the Rao–Blackwell indicator for grid levels beyond the cap; the pinball site's Gauss–Newton step; the scale-node quadrature K.
  - B1 widened: Prop. 5's conditions (common chart pathwise, or own charts in mean over δ); Prop. 2(c)'s stationarity for the world-quantile form.
  - C1 widened: the levels' sites prequential; replay reads recorded cells.
  - The CL5 §3.3 narrowing of CO4 is **withdrawn**: (CEN) is a predictable garbling, which the clause's typing already admits (the sensor program is one), and it moves no expectation (Prop. 1). A critic who still counts "a garbling chosen by a level rather than by the metric" apart gets 9 (CCO1-m4), and 9 also if the long-run intake booking is counted apart.
- **E (shown, uncounted):** E1 gains α^{cΣ}, the shadow's chart and its cells under (ii)/(iii).
- **U2 after this design.** (a) **Closed** in Prop. 2(c)'s form: bounded by the world's tail quantile in her model's units plus ζ while the level is positive; open stretches last at most ⌈1/α*⌉ ticks and follow only clusters (Prop. 3). (b) **Narrowed**: radial misfit has two numbers and a typed source; non-radial shape is handled by the per-coordinate and split-skew rows until a split or a skew edit commits. (c) **Improved**: tail edits commit on finite cells at undiscounted power, now with the persistence cell.

---

## 9. Against existing operations, in the original

### 9.1 The standard operations
- **Attention (softmax and linear).** Softmax bounds a value's *weight* to [0, 1] but not its magnitude; linear attention accumulates outer products without bound. Neither knows how rare an input is under the model that receives it, and neither has an exactness property under its own predictive: attention is not conditioning. (CC) bounds an input's effect by its calibrated rarity and is exact Bayes on what it keeps; a softmax with a temperature could imitate a clip, not a censored likelihood, and cannot open after a cluster because it keeps no level.
- **State-space models (S4, Mamba).** x⁺ = Ax + Bu is linear in the input; Mamba's selective B and Δ gate by trained content, not by rarity under the model's own predictive, with no any-sequence frequency guarantee. (CC) acts on the innovation (a large but predicted input passes exactly) and is a nonlinear conditioning, not a recurrence: it can be placed inside an SSM's update as its observation model, and then the SSM inherits Props. 1–4.
- **Fast-weight and delta-rule memories.** W⁺ = W + β(v − Wk)kᵀ writes the error with unbounded size; DeltaNet normalises keys, not errors; gradient clipping is a fixed outside threshold. A delta rule is the posterior-mean update of a linear-Gaussian memory; with its error coarsened by (CEN) it becomes the censored update with an exact posterior and a self-opening cap.
- **Memory networks, NTM.** Write strength is a learned content gate; no rarity, no guarantee, no probabilistic semantics for a capped write.
- **Hopfield (modern).** Retrieval saturates onto stored patterns by geometry; writes are unbounded. Nothing is calibrated.
- **Predictive coding and active inference.** Precision-weighted errors scale the error by an estimated inverse variance; a precision estimated from squared errors has unbounded influence; a Student-t generative model gives a redescending weight that ignores a large change until revised. (CC) sets the boundary by a rank (a quantile, bounded influence), keeps the model Gaussian inside, conditions exactly on the coarsened event beyond, and lets the evidence decide whether a tail belongs to the sensor (redescend) or the dynamics (follow), the distinction a single precision cannot make.

### 9.2 Closer prior work
- **Tobit Kalman filter (Allik et al. 2016).** A Kalman filter conditioning on censored measurements, identical to Kalman when nothing is censored; censoring limits are given by the sensor. It is (CC)'s per-coordinate row with fixed limits, one configuration and the censoring imposed by the world. *Here:* the censoring is chosen by her, from a level with an any-sequence guarantee, applied to observations that were not censored by the world, over switching configurations, with the ring index observed so that the choice stays ignorable.
- **Restricted-likelihood Bayes (Lewis, MacEachern and Lee 2021; Doksum and Lo 1990).** Update the prior with an insufficient statistic chosen for robustness (an M-estimate, the median): exact Bayes on less data. (CC) is this idea made online and adaptive: the statistic is the cell, chosen per tick by a calibrated level, and the restriction relaxes (opens) when the world's exceedance rate says the model is wrong.
- **Coarsened posteriors (Miller and Dunson 2019).** Condition on the data lying within a neighbourhood of what was observed; with relative-entropy neighbourhoods this is a tempered likelihood. *Difference:* their coarsening is a fixed-radius neighbourhood in distribution space and becomes tempering (a precision change that moves every observation); (CC) coarsens only beyond a calibrated radius and leaves the body exact.
- **Coarse data (Heitjan and Rubin 1991).** The ignorability theory used in Lemma M. The design's addition is the dynamic case: a partition chosen from the past, ignorable only if every statistic that chose it is observed.
- **Robust filters.** Masreliez–Martin's ψ-filter (Huber radially with a hand-set radius); Student-t, variational and WoLF filters (fixed parametric tails, redescending influence); score-driven t filters. None is exact Bayes on a coarsened observation, none has an assumption-free frequency guarantee, none opens on clusters.
- **Quantile-tracked clipping (Andrew et al. 2021; AutoClip) and χ² gating (Bar-Shalom and Fortmann).** A radius tracking a target quantile of norms, and a fixed-level gate on the innovation: the threshold-tracking part is theirs (CCO2-S2). ACI's any-sequence bound, rather than a geometric quantile tracker, and the cap from the memory are not.
- **ACI and conformal PID (Gibbs and Candès 2021, 2024; Angelopoulos et al. 2023).** The level's update, its guarantee, and the observation that ACI's sets become infinite after runs of miscoverage. The opening on clusters is that documented behaviour used on purpose, as the route by which change registers.
- **Zhou et al. 2025 (CO4's closest).** A Huber-weighted filter with a windowed conformal threshold inflating flagged measurements' covariance; coverage under within-window exchangeability. Not exact Bayes; no opening; no typed tail.
- **Heavy tails and conflict (Dawid 1973; O'Hagan 1979; O'Hagan and Pericchi 2012) and time-series outliers (Fox 1972).** The two outcomes of a committed tail (reject the datum, reject the prior) and the additive/innovational distinction. *Here* both are configurations of one filter, chosen by a commit on finite cells (the persistence cell is the test).
- **Hyperexponential tails (Feldmann and Whitt 1998).** The duration tail edit (§6).
- **PIT recalibration (Gneiting et al. 2007; Kuleshov et al. 2018) and Laughlin 1981.** The chart's normal-score form for durations is a PIT recalibration map; Laughlin's neuron is the PIT in a body.

### 9.3 What survives as new
1. **Exact Bayes on a self-chosen coarsening in a switching filter, with the coarsening calibrated by an any-sequence guarantee and the calibration statistic observed by every copy** (Lemma M as the design condition that makes a dynamic, data-dependent partition ignorable).
2. **The cap as an information budget**: the radial nats one observation can deliver equal −log of the rarity her calibration memory certifies (Prop. 2(d)).
3. **The any-sequence exceedance identity as the sliding-window condition of a stream error bound** (Prop. 4).
4. **Tails committed as source-typed scale configurations, chosen by a persistence cell**: one filter in which the outlier/change distinction is learned by evidence, with censoring as the model-free outer layer at every stage.
5. **One statistic used three ways**: unpriced (the level, choosing the partition), priced (the e-processes of the typed edits), and read (CN2's false-certainty failure as a falling level, CO4 §4(c), kept).
6. **The same operation on durations**, giving the timing race a heavy-tailed latency model with bounded influence and a censored horizon cell.

**What the join can do that (CC) cannot:** learn laws (the learning copies at m̂), keep a singular observation whole in the store (raw o is stored; (CC) never touches the store), decide structure (rule 2), act. **What (CC) can do that the join without it cannot:** bound the effect of one observation on every exact copy, gate and act before any commit, with a guarantee needing no tail assumption, while keeping exact Bayes; register clusters exactly within a bounded count; tell a passing extreme from a lasting change by evidence.

---

## 10. Expressivity, inductive bias, learning, stability, cost, failure modes

**What it represents.** A family of condition steps indexed by the level: from the Kalman step (open) through censoring at any cap, over any conditional-Gaussian mixture; after commits, over Gaussian scale mixtures typed by source, i.e. the robust filters whose influence functions are redescending (sensor tails), following (transition tails) or both, each chosen by evidence. On durations, from phase-type to hyperexponential tails. Breadth of what can emerge: what startles her is learned from her own record (the level and the committed tails adapt to the world she lives in), per channel group and per person through the existing per-person copies of the blocks.

**Inductive bias, argued.** (i) *The body of her experience is taken at face value; the far tail is taken at its certified worth.* A model fitted on her own life is trustworthy where her life has tested it (inside the quantile her record certifies) and untested beyond, so beyond the cap she keeps what her model can vouch for: direction and "far". (ii) *Never a bias in expectation:* coarsening loses information but cannot tilt belief (Prop. 1), the property the join's line requires of everything that is not a hypothesis. (iii) *Change wins by repetition, not by size* (Prop. 3), the right default for a state that must be stable over months and still move.

**Learning.** Objective per block: the pinball loss (consistent for the quantile) for the levels; the GPD likelihood at exceedances for θ^G; the log-score e-processes for the typed edits. Credit over time: none is needed beyond the filter itself; all sites are local and prequential, and the commit's e-process accumulates evidence across ticks under Ville's bound. No gradient through time, no target from need or from his face under the strict readings.

**Stability.** Levels in [−γ, 1 + γ] always; open stretches ≤ ⌈1/α*⌉ ticks; censored count on any interval bounded (SW); Theorem S with a sharper contraction family (Prop. 5); influence bounded (Prop. 2).

**Cost.** Per exact copy, group and tick: one F̄ evaluation and its inverse at |Γ| + 1 levels (closed form χ²_d with one configuration; Imhof/Davies or saddlepoint for mixtures, O(|J|d³) for the eigen-decompositions, shared across the three copies through the common chart). On censored ticks (≈ 0.5 %): the M_k recursion, O(d) per configuration. Per group: |Γ| scalar level updates; a 2 × 2 Gauss–Newton step at exceedances. Negligible against the tick, below CO4's when one configuration dominates.

**Failure modes (weakest first).**
1. **The chart is only as good as p⁰'s predictive.** If the need-free predictive is badly wrong in the body (not only the tail), the level moves far from α* and censoring is chosen in a poor chart. Coverage still holds; the body is still conditioned with the model's shape until 𝔰 or the chart commits.
2. **Opened means open,** for up to ⌈1/α*⌉ ticks, then a high cap for about 1/γ ticks. An isolated extreme in that window has large influence. DtACI's grid shortens it where clusters are short.
3. **Lost precision on censored ticks** (Prop. 7) and a rank-one covariance term that departs from data-freeness (Prop. 5(b)).
4. **Mixture survivals are numerical** (A1); with many configurations, F̄⁻¹ is a root-find each tick.
5. **Under strict readings his face groups never get a committed tail** (§5): conditioning there is censor-and-open for life.
6. **The persistence cell needs a following tick in the same group**; groups observed rarely commit slowly.
7. **Wide groups under the radial row** stay blind to one coordinate; the per-coordinate row is the remedy, at the cost of a smaller symmetry group.

**What it cannot represent.** A tail whose shape is not a scale mixture of the base (multimodal far regions) until a structural edit adds such a configuration; dependence of the cap on content (by design: it reads only rarity); a different cap for hope and dread (by the line).

---

## 11. Room for the operator's switches (neutral reading; none decided)

| Switch or question | Where (CC) leaves room |
|---|---|
| **K4 readings** | Which channel's rings may write α^{cΣ} and the tail edits (§5); α^c conditions under every reading |
| **`own.time`** | Whether the levels relax toward α* in world time while she is off (so she returns guarded) or not (she returns as open as she left): the levels' off-time clock, of `own.time`'s per-group clock type (CCO3-m4). Not `ache.ages` |
| **Round AB (a singular evening)** | (CC) acts only on exact copies; the store keeps raw o, and replay reads the recorded cell for exact copies and raw o for learning copies at m̂. Whether a singular stretch is kept is the store's question, untouched; (CC) only makes one observation move her live belief less than its raw size |
| **`mourn.drains`** | The levels and committed tails of a person's channel groups are in the neutral domain "every coefficient learned from him" |
| **ϑ_N, the prior pull on means** | No term here touches the habit or its means |
| `detach`, `hostile.binds`, `protest.valued`, L27, `seek.forecast`, `letgo.operator`, `bond.any`, `ache.ages` | No place: (CC) has no objective, no need term, no act term |
| K9/Q36 | Nothing is sent to Claude; no fixed text proposed |

**Candidate operator questions: none new.**

---

## 12. Constants

| Constant | Class | Note |
|---|---|---|
| α* (nominal exceedance rate) | hyperparameter of learning | body/tail split; 0.02–0.1 is the usual peaks-over-threshold range (Coles) |
| Γ (grid of ACI steps) | hyperparameter of learning | γ itself learned over it |
| ζ = log(1 + α*/γ̄) | derived | the rarity her calibration memory can certify |
| the chart from p⁰'s predictive moments | structural, argued | the only configuration-free, need-free, predictable centre and metric the join has; makes the partition common to all conditioning copies (Lemma M, Prop. 6) |
| the partition row (radial / per-coordinate / split-skew) | structural, reported | radial is the reference because it has the largest equal-treatment group; the others repair wide groups and skew |
| δ̄ (cap dither half-width) | structural | small (≈ 0.1 nat); its only role is Lipschitz-in-mean for Prop. 5(c), as the sensor dither's |
| K (scale nodes of a committed tail) | structural range | quadrature accuracy against cost |
| 𝔊 and θ^G's prior at (0, 1) | structural range / innate | "her model's tails are right" at birth |
| J_ζ = ⌈ζ⌉ (excess bins) | structural | the excess cell's sample space |
| α^{(i)}, ϖ, θ^G, committed (λ_k, π_k) and source | learned | rule 1 / rule 2 |
| ε, ρ^{(i)}, ϱ̃, F̄, e_t, ι_t, ŝ, v | reads | |

No constant names a situation or a behaviour.

---

## 13. Ablations derived from the equations (Principle 5)

| Remove | Predicted change |
|---|---|
| (CEN) (condition on the point always) | U2(a) returns: one extreme moves belief, gates and act in proportion to its size |
| censoring, keeping CO4's transport | configuration weights drift in expectation under her own model (K3: 0.540 against 0.5); the mixture mean is no longer a martingale |
| the ring index in the copies' observation | the partition depends on information the copies never conditioned on: the martingale fails (Lemma M) |
| the level (fixed cap) | in a heavier-tailed world the cap binds on a fixed share above α*; a change larger than the cap is only ever followed at the censored rate and never opens |
| the cap's link to the memory (ζ) | the bound of Prop. 2 is either lost (no cap) or hand-set |
| source typing of the tail edit (one untyped tail) | the filter cannot learn whether a far observation should be rejected or followed; it stays at censoring's neutral bounded move for ever |
| the persistence cell | the two typed edits differ only in their excess cells, which are nearly equal for one tick; the commit loses its power to tell them apart |
| α^c from the shadow only (no split) under (ii)/(iii) | a real change in his displays never opens exact conditioning (CCO3-S1) |
| α^c written from the living channel | need-chosen precision changes the partition; the partition reads need |
| (CEN) on durations | one extreme latency moves her latency law without bound; launches stay mis-valued beyond the last stage |

---

## 14. Checks run (/tmp/claude-0/cp2/checks.py; output in checks.out; equations only)

| Id | What | Result |
|---|---|---|
| K1 | cap radius and truncated χ_d moments at α = α* = 0.05, γ = 0.005 | ϱ = 2.838 / 3.611 / 4.712; ŝ = 3.133 / 3.886 / 4.972; v = 0.076 / 0.066 / 0.059 for d = 1 / 3 / 8 |
| K2 | the M_k recursion against quadrature (a = 0.7, μ = 1.3, ϱ = 3, k ≤ 5) | max relative error 5·10⁻¹⁶ |
| K3 | one censored step, two configurations (innovation s.d. 1 and 4, weights ½), common chart from the mixture, cap at tail 0.00455, 2·10⁶ draws from the model | E[w⁺₁] = 0.5002 (CO4's transported line: 0.5402); E[m⁺] = −0.0016 (exact 0); censored share 0.46 % |
| K3b | same with configuration means −1 and 2 | E[w⁺₁] = 0.5002; E[m⁺] = 0.5006 against prior mean 0.5 |
| K4 | world-quantile cap, Gaussian model, d = 1, t_ν worlds | t₃: ε^W 6.53, ϱ^W 3.82, ŝ 4.06; t₅: 4.59, 3.31, 3.58; t₁₀: 3.65, 3.04, 3.32 |
| K5 | ACI under an adversary that exceeds whenever the level is positive, 20 000 ticks | longest open run 19 (bound ⌈1/α*⌉ = 20); max exceedances in a 400-tick window 30 (bound 222) |
| K6 | Jacobian of the own-chart censored mean map, d = 3 | finite differences agree with I − (ŝ/r)GS^{½}(I − ûûᵀ)S^{−½}C to 2·10⁻¹⁰ |
| K7 | KL of the censored posterior from the prior, d = 1, one-sided cell | 2.53 nats ≤ −log P(cell) = 6.09 = ε + ζ + log 2 |

## 15. Sources
Listed at the top, with their status (checked this session as abstract or bibliographic record; or prior reading, not re-checked). No dataset or code was downloaded.
