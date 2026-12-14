# CO4: Calibrated tail transport. Before any exact-conditioning copy takes in an observation, its innovation is moved along its own ray to the radius whose surprise under her model equals the surprise her record certifies for it: unchanged inside a threshold that adaptive conformal inference keeps at a fixed long-run exceedance rate under any tails, and beyond it transported by a generalised-Pareto excess law and capped at the rarity her calibration memory can certify. One extreme observation moves her live belief, and so her act, by a bounded amount; a cluster of extremes opens the threshold and the change registers exactly

Designer CO4, round CO (widening; full pace), 2026-12-14. Slot (00-brief.md, CO4 row): *new field: extreme value theory and conformal calibration (Fisher–Tippett–Gnedenko; Pickands; Vovk, Gammerman and Shafer's conformal prediction; Gibbs and Candès on adaptive conformal inference). Heavy tails in the live belief: the live belief and the act under heavy-tailed evidence as a calibration problem, so one extreme observation cannot move her act without bound while real regime changes still register (U2); its relation to the commit's typed scores.* The critics' versions of the slot were also read and are answered: CCN2's (a coverage guarantee for the living copy under any tails without moving an expectation; relation to the commit's e-processes and to CN2's "calibration, not bias" failure) and CCN3's (equal treatment of hope and dread in the tail; zero at satiation; the count; whether U2 closes; no named "shock" state).

**Read.** Round CO's 00-brief.md; problem-core-operation.md; brief.md (Goal, Long-term goal, Principles); problem-internal-state-v2.md; constraints.md §1–3 with the 2026-12-01 annotations (K5 is withdrawn; K4 replaced; IS-9's "zero at satiation" carried); report.md's summary, Report 90 and the open-questions list; round CN: CN1 §§0–6 and its U2 text, CN4 §0 and §3 headings, all three critiques' summaries, CCN1 §§1–3 (Y1–Y8 and the objections to CN1), the CO slot tables of CCN1, CCN2 and CCN3; CL5 §§0–4 (the tilt 𝔰, the weight, and the typing clause "perception changes only through a commit"); CM1's U2 text.

**Primary sources.**
- *Read this round, in the original (HTML text):* Gibbs and Candès, "Adaptive conformal inference under distribution shift", NeurIPS 2021 (arXiv 2106.00170v3): the update α_{t+1} = α_t + γ(α − err_t) (their eq. 2); Lemma 4.1, α_t ∈ [−γ, 1 + γ] almost surely; Proposition 4.1, |T⁻¹Σ_{t≤T}err_t − α| ≤ (max{α_1, 1 − α_1} + γ)/(Tγ) almost surely, "no constraints on the data generating distribution"; the only assumption on the sets is that the quantile function is non-decreasing, −∞ below level 0 and +∞ above level 1.
- *Read this round (abstract and summary pages):* Angelopoulos, Candès and Tibshirani, "Conformal PID control for time series prediction", NeurIPS 2023 (arXiv 2307.16895): quantile tracking is online gradient descent on the quantile loss and covers in the long run if scores are bounded; an error-integration term covers with unbounded scores; ACI returns infinite sets after runs of miscoverage and quantile tracking does not. Zhou et al., "Robust indoor localization via conformal methods and variational Bayesian adaptive filtering", arXiv 2505.08639 (2025 preprint): a Huber-weighted filter plus a sliding-window conformal threshold that inflates the noise covariance of flagged measurements, with coverage under within-window exchangeability. This is the closest prior work I found (§7).
- *From prior reading, not re-checked this round (bibliographic):* Fisher and Tippett 1928; Gnedenko 1943; Pickands, "Statistical inference using extreme order statistics", Ann. Statist. 3 (1975); Balkema and de Haan, "Residual life time at great age", Ann. Probab. 2 (1974); Leadbetter 1983 (the extremal index); Coles, *An Introduction to Statistical Modeling of Extreme Values* (2001); Hosking and Wallis 1987 (GPD estimation). Vovk, Gammerman and Shafer, *Algorithmic Learning in a Random World* (2005); Vovk, Nouretdinov and Gammerman, "Testing exchangeability on-line", ICML 2003 (conformal test martingales); Gibbs and Candès, "Conformal inference for online prediction with arbitrary distribution shifts", JMLR 2024 (DtACI: aggregating several step sizes by exponential weights); Gneiting, "Making and evaluating point forecasts", JASA 2011 (the quantile loss as the consistent scoring function for quantiles). Masreliez 1975 and Masreliez and Martin 1977 (IEEE TAC: the ψ-filter, Huber's ψ in a Kalman update); Huber 1964; Roth, Özkan and Gustafsson 2013 (Student-t filter); Särkkä and Nummenmaa 2009, Agamennoni, Nieto and Nebot 2012 (variational noise-adaptive and outlier-robust filters); Duran-Martin et al. 2024 (WoLF; via CL5); Creal, Koopman and Lucas 2013 and Harvey 2013 (score-driven filters with t innovations). Laughlin, "A simple coding procedure enhances a neuron's information capacity", Z. Naturforsch. 36c (1981) (a sensory response curve equal to the cumulative distribution of its input); Brenner, Bialek and de Ruyter van Steveninck, Neuron 26 (2000) (adaptive rescaling to stimulus statistics).

**No validation was run.** No simulation of her, no scripted partner, no gate, no benchmark. Six short checks of equations (C1–C6, §12) are in /tmp/claude-0/co4/checks.py, output in checks.out. Each evaluates a closed form, a Lipschitz constant of the map on a grid, or a known tail-index identity on draws from a fixed law. None is a model of her.

**Independence.** I read no other round-CO design.

---

## 0. The operation in one paragraph

Every copy of the join that conditions a fast Gaussian layer *exactly* on an observation (the living copy, the carried need-free filter of CCN1 Y1, and under K4 (ii)/(iii) the shadow) computes, per channel group and configuration J, the whitened innovation u = S_J^{−½}(y − ŷ_J) and its **model surprise** e = R_d(‖u‖) := −log F̄_{χ²_d}(‖u‖²), the negative log of the probability her own model gives to an innovation at least this far out. Under her model e ~ Exp(1) exactly. The operation replaces u by

  𝒯_t(u) = u·ϱ_t(‖u‖)/‖u‖,  ϱ_t(r) = R_d⁻¹( Ē_t(R_d(r)) ),
  Ē_t(e) = e if e ≤ ε_t;  ε_t + min( Λ_t(e − ε_t), ζ_t ) if e > ε_t,   (CTT)

and conditions exactly on the transported innovation (mean m⁺ = m⁻ + K_JS_J^{½}𝒯_t(u); covariance unchanged; configuration weights by the Gaussian density at 𝒯_t(u)). Three calibration quantities, all blocks of the carried point and all written by rule 1 from the need-free channel only, set the map:
- the **threshold** ε_t = −log α^c_t, where the level α^c_t is adaptive conformal inference on her own probability integral transform (ε_t = +∞ when α^c_t ≤ 0): the long-run share of exceedances is the nominal α^c_* under any sequence whatever, so the region where she conditions exactly is calibrated with no tail condition;
- the **excess law** Λ_t, the cumulative hazard of a generalised Pareto law of the excess e − ε_t (Pickands–Balkema–de Haan), clipped to discount only; it is the identity (her model's own Exp(1) excess) until a tail edit commits;
- the **cap** ζ_t = log(1 + α^c_*/γ^c), the excess rarity her calibration memory can certify: ACI with step γ^c remembers about 1/γ^c ticks, in which about α^c_*/γ^c exceedances fall, and no record of k exceedances certifies an excess rarer than 1/(k + 1).

**What it does, in one line each.** Inside the threshold she is exact Bayes, as now. One extreme observation is believed exactly as surprising as her record can certify and no more, so its effect on her mean is at most ‖K_JS_J^{½}‖·ϱ_max,t. Extremes that keep coming lower the level by γ^c(1 − α^c_*) each; after about α^c_t/γ^c of them in excess of the nominal rate the threshold opens to +∞ and she conditions exactly on everything, so a real change of regime registers fully in a bounded number of ticks. The map is radial and reads no need, so a hopeful and a dire extreme of equal model surprise are moved equally; it is odd, so it moves no expectation under any centrally symmetric law, her model's included; it touches no covariance, so every second-moment read of the join (the sensor program, the Riccati recursion, the gates' smoothness bound) is unchanged.

**Count (§6): 2 write rules, 2 kinds of state; the exception list unchanged in number with C1 widened; one typing clause of the join narrowed (CL5 §3.3); U2(a) closed, U2(b) narrowed to non-radial tail shape, U2(c) improved by finite tail cells.**

---

## 1. Objects

### 1.1 Where it acts
The join's tick (CN1 §2) conditions copies of two types: **learning copies**, through weighted score-matching sites at the predictable weight m̂ (bounded influence already, CN1 §2.3), and **exact copies**, which condition the conditional-Gaussian fast layer exactly. CN1 lists one exact copy, the living copy on y = C_to + v. Round CN's settlement adds the carried need-free filter (CCN1 Y1; CN4 Theorem S); strict K4 readings add the shadow. U2(a) lives in every exact copy. (CTT) is the one transform of the innovation for exact copies; nothing else in the tick changes.

### 1.2 Shapes
Per channel group g of dimension d_g (face, voice, words' embedding, self-view, and so on, the join's existing groups; nothing named):
- innovation u ∈ ℝ^{d_g} per configuration J, in that copy's own whitening S_J = C_JΣ⁻_JC_Jᵀ + V_J (its sensor included);
- model surprise e ∈ [0, ∞);
- the calibration block 𝔠_g of the carried point: the level α^c_{g,t} ∈ [−γ^c, 1 + γ^c] (a Gaussian block whose precision is held at 1/γ^c, §3.1); the excess-law block, a Gaussian posterior over θ^G_g = (ξ_g, log σ_g) on the admissible box 𝔊 = [0, ξ̄] × [log σ̲, log σ̄] (§3.2); the step index ι^c_g over a finite grid Γ of step sizes (§3.1);
- the **calibration draw** J′_t, one configuration drawn from her posterior responsibilities, written to the tape (§2.1).

### 1.3 Typing
- The calibration block is written only from the **need-free channel's** surprises (the carried need-free filter at γ ≡ 0; the shadow's under K4 (ii)/(iii)). The living copy reads it and never writes it. So need never writes calibration.
- 𝔠's sites are **prequential**: computed against the predictive before this tick's condition, written live, never recomputed in replay (CN1 C1, widened, §6).
- J′_t is a tape entry: an exogenous input, never a target (CN1 §1.2).
- **The narrowed clause.** CL5 §3.3 says "perception changes only through a commit", because 𝔰 is a hypothesis about her model's error and must be tested before it may move what she perceives. (CTT) keeps that clause for every hypothesis (the tilt's shape, the excess law Λ) and narrows it in one place: the threshold and the cap move the exact copies' innovation **without a commit**, because they are not hypotheses about the world's law. The threshold carries Proposition 4.1 of Gibbs and Candès, which needs no assumption on the data; the cap is a fixed function of two constants. Before any commit, (CTT) is the clip u ↦ u·min(1, ϱ_max/‖u‖) with ϱ_max set by calibration alone (Prop. B).

---

## 2. The operation

### 2.1 The surprise and its calibration draw
For copy h, group g, configuration J: u_J, e_J = R_d(‖u_J‖). Every configuration's innovation is transported by the same map (§2.2), so each configuration's mean update and weight use 𝒯_t(u_J).

For calibration one scalar per tick is needed whose law under her model is known exactly. The tape draw J′_t ~ r_t(· | y) (posterior responsibilities under the model) gives it: if (J, O) is drawn from her predictive mixture and J′ from the posterior given O, then (J′, O) has the same joint law as (J, O), so ‖u_{J′}‖² ~ χ²_d and

  π_t := F̄_{χ²_d}(‖u_{J′_t}‖²) ~ U(0, 1),  e_t := −log π_t ~ Exp(1)  under her model.   (PIT)

A Rao–Blackwell row (π_t := Σ_J r_J F̄(‖u_J‖²)) removes the draw's noise at the cost of exactness under the null; the exact form is the one stated.

### 2.2 The map
(CTT) as in §0, with three properties used throughout:
- **Radial and equivariant.** 𝒯_t(Qu) = Q𝒯_t(u) for every orthogonal Q of the whitened space; in particular 𝒯_t(−u) = −𝒯_t(u).
- **Discount only.** Λ̃_t := min(Λ_t, id), so Ē_t(e) ≤ e and ϱ_t(r) ≤ r.
- **Saturating.** ϱ_t(r) ≤ ϱ_max,t := R_d⁻¹(ε_t + ζ_t) whenever ε_t < ∞.

Before a tail edit commits, Λ_t = id, so Ē_t(e) = min(e, ε_t + ζ_t) and 𝒯_t is the Euclidean projection of u onto the ball of radius ϱ_max,t: Huber's ψ applied radially (Masreliez and Martin's filter), with its radius set by calibration rather than by hand.

After a tail edit commits, Λ_t(z) = ξ⁻¹log(1 + ξz/σ) (σ⁻¹z at ξ = 0), the cumulative hazard of the committed generalised Pareto excess law. Then −log of the world's tail probability of the observation, as the record estimates it, is what she uses as its surprise: Ē_t(e) is the *world's* surprise of the observation in her model's units, capped at certification. (Check C3: for a Student-t world with ν degrees of freedom and a Gaussian model, the excess of e is generalised Pareto with ξ = 2/ν; a fit on t₃ draws gives ξ̂ = 0.61 against 0.67; on Gaussian draws with the right model, ξ̂ = −0.001, σ̂ = 1.000, the null.)

### 2.3 The condition step of an exact copy
  m⁺_J = m⁻_J + Σ⁻_JC_JᵀS_J^{−½}𝒯_t(u_J),  Σ⁺_J = Σ⁻_J − Σ⁻_JC_JᵀS_J⁻¹C_JΣ⁻_J,
  w⁺_J ∝ w⁻_J·|S_J|^{−½}exp(−½‖𝒯_t(u_J)‖²).   (C)

The covariance line is the Kalman line, data-free as before. The weight line is the Gaussian likelihood read at the transported innovation, a Huber-type loss on configurations: one tick changes any configuration log-odds by at most ½ϱ²_max,t + ½|log(|S_J|/|S_{J′}|)| (check C6: 4.03 nats at the reference constants), whatever the observation.

### 2.4 The act
The act (CN4's exact Poisson-thinned draw at π_hab·e^{−Σγ_kQ_k}) reads the living belief. Since (C) moves the living mean by at most ‖Σ⁻C ᵀS^{−½}‖ϱ_max,t per tick, the act's log-density moves by at most L_act·‖Σ⁻CᵀS^{−½}‖ϱ_max,t, with L_act the Lipschitz constant of the habit's features and of Σγ_kQ_k in the living mean over the reachable set (a read; at satiation only the habit's term remains, IS-9).

---

## 3. How its parameters and state change with experience

### 3.1 The level: ACI as a generalised-Bayes site
Write err_t := 1{π_t < α^c_t} (= 1{e_t > ε_t}). Gibbs and Candès's update is

  α^c_{t+1} = α^c_t + γ^c(α^c_* − err_t).   (ACI)

It is exactly a step of the join's one generalised-Bayes rule. The quantile (pinball) loss of the α^c_*-quantile of π_t evaluated at α^c_t is ℓ(α^c_t; π_t) = (π_t − α^c_t)(α^c_* − 1{π_t < α^c_t}), whose subgradient in α^c_t is err_t − α^c_*. A Gaussian block with this loss as its site, whose precision is held at 1/γ^c by the join's one-sided relaxation (a pinball loss has no curvature to add), moves its mean by −γ^c(err_t − α^c_*): (ACI). The pinball loss is the consistent scoring function for a quantile (Gneiting 2011), so the level's site is a proper-score step like every other site of rule 1. α^c_t is her running estimate of the level, under her own model, that the world crosses with probability α^c_*.

**Its guarantee (Gibbs and Candès, Prop. 4.1, needing only that the set is everything below level 0 and nothing above level 1, which (CTT) meets: ε = +∞ at α^c ≤ 0, ε = 0 at α^c ≥ 1).** On every sequence of observations, every tail, every dependence, adversarial included:

  |T⁻¹Σ_{t≤T}err_t − α^c_*| ≤ (max{α^c_1, 1 − α^c_1} + γ^c)/(Tγ^c),  and α^c_t ∈ [−γ^c, 1 + γ^c].   (Cov)

**The step size is learned**, as DtACI does: γ^c is an index root over a finite grid Γ, its weights updated by the same generalised-Bayes step with the pinball loss of each grid point's level (exponential weights; the join's IMM over index roots). The cap ζ_t reads the posterior-mean step.

### 3.2 The excess law: peaks over threshold as a block
At each exceedance (err_t = 1), the excess z_t = e_t − ε_t enters a site of the block θ^G: the negative log generalised Pareto density, conditioned by Gauss–Newton (A1), prior centred on the null (ξ, σ) = (0, 1). Under her model the excess of an Exp(1) variable over any threshold is Exp(1) (memorylessness), so **the null is the same at every threshold**, which is why a moving ACI threshold and one pooled excess block are compatible. By Pickands–Balkema–de Haan, for any world law of e in a max-domain of attraction, the excess over a high threshold is approximately generalised Pareto; so two numbers describe the tail misfit of her model on that group, without the dictionary that limits 𝔰 (U2(b)). The block relaxes toward its prior (one-sided, means held) like every block.

The block does **not** reach (CTT) until a tail edit commits (§4). Before that it is a read: ξ̂ > 0 says her model's tails are too light on this group, and by how much.

### 3.3 What is fixed and what is learned
α^c_*: hyperparameter of learning (§10). γ^c: learned over a grid. ζ_t: derived from both, no new constant. (ξ, σ): learned, enters only by commit. The calibration draw: tape. The radial form and the per-group split: structural (§10).

---

## 4. Relation to the commit's typed scores

**(a) The tail edit as finite cells.** CN1's commit (T″) uses the log score on a finite sample space and the weighted Hyvärinen score on ℝ^d; density cells lose power in the tails because m̂ discounts there (U2(c)). Extreme value theory turns the tail question into finite sample spaces:
- the **exceedance cell**: Ω = {0, 1} for err_t. Under her model err_t is Bernoulli(α^c_t) given the past exactly (π_t is uniform and α^c_t predictable), so the null is her model and the increment log(p_null(err)/p_plug(err)) is bounded whenever the plug-in rate is bounded away from 0 and 1;
- the **excess cell**: Ω = {0, 1, …, J_ζ} for the binned excess ⌊z_t⌋ ∧ J_ζ, J_ζ = ⌈ζ⌉; null probabilities e^{−j}(1 − e^{−1}) (last bin e^{−J_ζ}), plug-in from θ^G. Both sides positive on every bin, so B_s is finite and read before o_s.

The tail edit commits by (T″) on these two cells in CJ2's precedence (finite first), with the same Ville bound (CN1 Prop. T″). Its power is not discounted by m̂: an exceedance is counted whatever its size. This is a new cell type for an existing edit, not a new rule.

**(b) The level and the e-process read the same indicators.** Summing (ACI): α^c_{T+1} − α^c_1 = −γ^c Σ_{t≤T}(err_t − α^c_*). The exceedance cell's e-process with a constant bet λ is Π_t(1 + λ(err_t − α^c_t)). So the live level is the running sum of the indicators the cell bets on, centred at the nominal rate instead of the model's rate α^c_t, and scaled by γ^c instead of priced. One statistic has two uses: unpriced, it calibrates perception (assumption-free, no expectation moved, §5.4); priced, it tests a hypothesis (the tail edit) and commits. Vovk, Nouretdinov and Gammerman's conformal test martingales are the exchangeable-data version of the second use; here the reference law is her own predictive, not exchangeability.

**(c) CN2's "calibration, not bias" failure.** If her own words were ever read as evidence (CN2 P3′), her predictive would concentrate with no information behind it. On every channel that failure makes π_t small for typical observations: err_t → 1, the level falls by γ^c(1 − α^c_*) per tick and reaches 0 within ⌈α^c_t/(γ^c(1 − α^c_*))⌉ ticks (11 at the reference constants, check C5), and the exceedance cell's e-process grows geometrically. So the failure CN2 says a bias test cannot see is seen here twice, as a read (the level's fall) and as a test (the cell), on the join's own typed scores. (CTT) does not repair it: an overconfident predictive has a small gain, and the opened threshold conditions exactly. The repair is the dispersion edit the cell's evidence commits.

---

## 5. Propositions

### 5.1 Prop. A (bounded influence of one observation)
Let α^c_t > 0. For every observation y and every exact copy, ‖m⁺_J − m⁻_J‖ ≤ ‖Σ⁻_JC_JᵀS_J^{−½}‖·ϱ_max,t, with ϱ_max,t = R_d⁻¹(−log α^c_t + log(1 + α^c_*/γ^c)), and each configuration log-odds moves by at most ½ϱ²_max,t plus the log-determinant term. The covariance is unchanged by y. *Derivation:* ϱ_t ≤ ϱ_max,t by the cap; (C). ∎ Reference values (C1): at α^c_t = α^c_* = 0.05 and γ^c = 0.005 the cap's tail probability is 0.0045 and ϱ_max = 2.84, 3.61, 4.71 for d = 1, 3, 8.

### 5.2 Prop. B (what opens, and when)
(a) A single exceedance moves the level by −γ^c(1 − α^c_*). (b) The threshold opens (α^c ≤ 0) at tick t only if the number of exceedances in (t₀, t] exceeds α^c_{t₀}/γ^c + α^c_*(t − t₀). So no single observation opens it while α^c_{t₀} > γ^c(1 − α^c_*). (c) While it is open, (C) is exact Bayes on everything. (d) It closes again at rate γ^c·α^c_* per non-exceedance; from 0 back to α^c_* takes 1/γ^c ticks without exceedances (200 at γ^c = 0.005). *Derivation:* (ACI) and Lemma 4.1. ∎

**Consequence (what registers).** A change whose innovations stay inside the threshold registers exactly, at once, as now. A change larger than the cap moves the mean by up to ‖KS^{½}‖ϱ_max per tick before the threshold opens, then fully. A change among configurations her model already holds registers through (C)'s weight line at up to ½ϱ²_max nats per tick against the old configuration. An isolated extreme moves her by a bounded amount and the level recovers. Under serial dependence, extremes come in clusters of mean size 1/θ (θ the extremal index of her surprise sequence, Leadbetter 1983); a cluster longer than about α^c_*/γ^c opens the threshold and a shorter one does not. *Illustration only, not a part:* a single startling frame need not overturn what she believes is going on, while a pattern that keeps arriving does, after a few beats; nothing in the operation names either.

### 5.3 Prop. C (no assumption on tails for coverage)
(Cov) holds on every sequence. So whatever the world's tail, the share of observations she takes in exactly, rather than capped or transported, is 1 − α^c_* in the long run, to within (1 + γ^c)/(Tγ^c). The excess law and the commit need Pickands–Balkema–de Haan (a max-domain of attraction) only for efficiency and power, never for the bound of Prop. A or for (Cov).

### 5.4 Prop. D (no expectation is moved; hope and dread alike)
(a) *Under her model.* Each configuration's innovation is centrally symmetric under her model and 𝒯_t is odd, so E_model[𝒯_t(u) | past] = 0: her living mean stays a martingale under her own predictive at every calibration state. (CTT) changes how far one observation moves her (a second-moment property of the update), never where she expects to be. This is the join's first-moment line (CN1 §0) met by an operation on the innovation, not on a precision.
(b) *Under any centrally symmetric world law,* whatever its tails, the same holds (check C4: on t₂ draws, 10.5 % capped, transported mean −0.0009 against raw +0.0011).
(c) *Equal treatment.* (CTT) reads no gate γ_{t,k}, no need forecast and no location: it reads ‖u‖ and the calibration block, which need never writes (§1.3). Reflecting an innovation along any direction, a need's better-than-forecast and worse-than-forecast sides included, reflects the update exactly. A hopeful and a dire extreme of equal model surprise move her by equal amounts in opposite directions.
(d) *Zero at satiation.* (CTT) has no need term, so every effect of a need on it is exactly zero at every deficit, zero included (IS-9 trivially); the need effects that exist elsewhere in the join are unchanged.
(e) *What a skewed world does.* If the world's tail is heavier on one side, capping both sides equally moves the living mean toward the lighter side (the bulk's centre, not the mean). The direction is the world's, not need's: reflect the world and the shift reflects. A committed skew edit of 𝔰 re-centres the predictive and removes it. Stated as a cost, §8.

### 5.5 Prop. E (CN4's stream bound survives)
For two beliefs, the carried need-free filter's difference now evolves by e_{t+1} = (I − K_tS_t^{½}J_tS_t^{−½}H)Ae_t, J_t a mean-value Jacobian of 𝒯_t. 𝒯_t is radial with Lipschitz constant max(sup ϱ′, sup ϱ/r); pre-commit it is a projection onto a ball (constant 1); post-commit, on every admissible (ξ, σ) checked on a grid (C2, C2b; d = 1, 3; with and without the cap), the constant is 1. So J_t ∈ [0, I] (a conjecture for every admissible pair beyond the grid; a read in any case). Theorem S then holds with its need-free decay taken over the family {(I − KS^{½}JS^{−½}H)A : 0 ⪯ J ⪯ I}. That family decays wherever A contracts on the directions capped; otherwise the decay holds on windows where the threshold is open or nothing is capped, and Prop. B bounds how long capping can last before the threshold opens, so the bad-window form of CCN1 S1 carries the rest. Covariances, and hence the gains and the sensor program (S), are identical across the two beliefs, as Theorem S needs.

### 5.6 Prop. F (identity at the calibrated null, below the cap)
If her model is right, (CTT) differs from exact Bayes only on the ticks where e_t > ε_t + ζ_t, whose long-run share is about α^c_*/(1 + α^c_*/γ^c) ≈ γ^c (0.45 % at the reference, C4), and there only by a radial shrink. Post-commit with (ξ, σ) = (0, 1) the excess map is the identity, so only the cap remains. This is the price of the bound; Huber's estimator at that radius loses about one percent of efficiency under the Gaussian.

---

## 6. Unity: rules, kinds, exceptions

- **Write rules: 2, unchanged.** (CTT) is a transform inside rule 1's condition step for exact copies. The level and the excess law are written by rule 1's generalised-Bayes step (a pinball site with held precision; a generalised Pareto site); γ^c's weights are an index root's update. The tail edit is a rule-2 commit with two finite cells of a kind (T″) already has.
- **Kinds of state: 2, unchanged.** 𝔠_g is a block of the carried point 𝒬⁺. J′_t is a tape entry in the store's records. No record of past scores is kept: the threshold is her model's own quantile at the tracked level, so no empirical calibration set exists to store.
- **Exceptions.** C1 (prequential typing) widens to cover 𝔠's sites. A1 gains the excess block's Gauss–Newton step and the use of a level calibrated on the need-free channel by the living channel (exact when B_in = ∞, where the two sensors coincide). **One clause of the join's typing is narrowed** (CL5 §3.3, §1.3 above). I count it inside C1 (a typing clause about which sites may move perception live). A critic who counts it apart gets 9.
- **U2 after this design.** (a) **Closed:** one extreme observation moves the live belief and the act by a bounded amount before any commit (Prop. A), while clustered extremes open exact conditioning (Prop. B). (b) **Narrowed:** radial tail misfit is captured by two numbers with no dictionary; non-radial tail shape (a tail heavier along one direction of a group) is still averaged into the radius until 𝔰 or a split of the group resolves it. (c) **Improved:** tail edits commit on finite cells without m̂'s discount; density cells for the body are unchanged.

---

## 7. Against existing operations, in the original

**Attention (softmax and linear).** Softmax attention bounds each value's *weight* to [0, 1] but not the value's magnitude: one value vector of extreme size moves the output linearly. Linear attention and its state accumulate kᵥᵀ outer products, so one extreme input moves the state without bound. Neither has a notion of how rare an input is under the model that receives it. (CTT) rescales an input by its calibrated rank, which is invariant to the input's scale and carries a frequency guarantee. Softmax could imitate a clip only with a fixed temperature; it cannot open after a cluster, because it keeps no level.

**State-space models (S4, Mamba).** Linear recurrences x⁺ = Ax + Bu: an input's effect on the state is linear in its size. Mamba's selection makes B and the step Δ functions of the input's content, so it can learn to gate some inputs, but by trained content features, not by the input's rarity under the model's own predictive, and with no coverage guarantee on any sequence. (CTT) is a nonlinearity of the *innovation*, not of the input: what is bounded is surprise relative to the model's prediction, so a large but predicted input passes exactly.

**Fast-weight and delta-rule memories.** The delta rule W⁺ = W + β(v − Wk)kᵀ writes the prediction error with unbounded size; DeltaNet normalises keys, not errors. Training-time gradient clipping is a fixed threshold outside the model. (CTT) is the delta rule's error passed through a calibrated, self-opening clip; applied to a delta-rule memory's error it would give that memory Prop. A and Prop. B.

**Memory networks, NTM.** Write strength is a learned gate of content; one write's size is bounded only by the gate's range and the value's norm. No rarity, no guarantee.

**Hopfield networks (modern).** Retrieval is a softmax over stored patterns at an inverse temperature; an extreme query saturates onto the nearest pattern, which bounds the output but by retrieval geometry, not by calibration, and the patterns themselves are written without bound.

**Predictive coding and active inference.** Precision-weighted prediction errors scale the error by an estimated inverse variance. A precision estimated from squared errors is itself moved without bound by one outlier (a second-moment estimate has unbounded influence), and a Student-t generative model gives a redescending weight that ignores a large change until the model is revised. (CTT) sets the gain's tail by a *rank* (a quantile, which has bounded influence by construction), keeps the precision (covariance) untouched, and opens on clusters by a frequency guarantee rather than by model revision.

**Robust filtering.** Masreliez and Martin's ψ-filter with Huber's ψ is (CTT) before commit with a hand-set radius; Student-t filters and variational noise-adaptive filters (Roth et al.; Särkkä and Nummenmaa; Agamennoni et al.) are the post-commit case with a fixed parametric tail and a redescending influence; WoLF (Duran-Martin et al.) bounds influence by an IMQ weight on both mean and precision; score-driven t filters (Creal–Koopman–Lucas; Harvey) use the t score. None has a threshold with a distribution-free frequency guarantee, none opens after a cluster, and none ties its clip radius to its own calibration memory.

**Closest prior work: Zhou et al. 2025 (preprint).** A Huber-weighted filter plus a sliding-window conformal quantile of nonconformity scores, with flagged measurements' noise covariance inflated. Differences: their threshold needs within-window exchangeability (coverage 1 − α − O(w^{−½})), mine none (ACI, any sequence); they keep a window of past scores (a store), I keep one level because the threshold is the model's own quantile at a tracked level; they inflate covariance (which redescends the mean's influence and changes second moments), I transport the innovation (monotone, odd, covariance untouched); they have no excess law, no cap derived from the memory, no opening on clusters, and no relation to a test.

**Laughlin 1981.** A fly's contrast neuron uses the cumulative distribution of contrasts as its response curve: the probability integral transform in a body. (CTT) is that coding applied to surprise, with the curve fixed to her model's own law (identity) inside a calibrated threshold and transported beyond it. Brenner et al.'s adaptive rescaling is the same idea on a timescale set by the stimulus; here the timescale is the level's 1/γ^c, learned.

**What it can do that the join cannot:** bound the live belief's and the act's response to one observation before any commit, with a guarantee needing no tail assumption; register a cluster of extremes exactly after a bounded number of ticks; commit tail edits on finite cells at undiscounted power; see CN2's failure as a read. **What the join can do that it cannot:** learn the body's shape (𝔰 and its commits), weight learning sites (m̂), keep a singular observation whole in the store (the store never sees (CTT): raw o is stored, and replay conditions learning copies at m̂), and decide structure. (CTT) replaces nothing in the join; it fills the one place where the join conditions without bound.

---

## 8. Failure modes (weakest first)

1. **Opened means open.** After a cluster opens the threshold, an isolated extreme gets full influence until the level recovers (up to 1/γ^c ticks). That is the price of registering change exactly; DtACI's learned step shortens it on streams where clusters are short.
2. **Skewed tails bias toward the lighter side** (Prop. D(e)), until a skew edit commits.
3. **Radial score in a wide group.** In d_g = 50, one coordinate at 5σ barely raises ‖u‖ (χ²₅₀ has spread 10) and passes. *Repair, a structural row:* small groups, or the max-coordinate score (also equivariant under sign flips and coordinate permutations, so Prop. D survives with that smaller symmetry group).
4. **Clustered extremes bias the excess block** (exceedances are not independent); declustering by runs or an extremal-index factor in the site. It affects only efficiency after commit.
5. **Strict K4 readings.** On his face channels under (ii)/(iii) the shadow holds his face at neutral, so 𝔠 learns nothing there: the level stays at α^c_* and Λ at the identity. Prop. A (the bound) survives at the prior's radius; calibration and opening do not.
6. **The calibration draw adds noise** to err_t; the Rao–Blackwell row removes it at the cost of an inexact null.
7. **The threshold uses her model's quantile.** If her model is badly wrong in the body, the level tracks that by moving far from α^c_*, which is correct for coverage, but the body is still conditioned with her model's scale until 𝔰 commits (the join's division: body shape is a hypothesis).

---

## 9. Room for the operator's switches (neutral; none decided)

- **Round AB's singular-evening question; `mourn.drains`.** (CTT) acts only on the live belief; the store keeps raw content, so it gives no answer to whether a singular stretch is kept. It does make a singular observation move her live belief less than its raw size; whether that is wanted is not a design question this operation settles.
- **`own.time`, `ache.ages`.** The level moves only when observations arrive. Whether calibration memory ages while she is off (the level relaxing toward α^c_* in world time, so that after a long absence she is guarded again, or not, so that she returns as open as she left) is one place, the level's relaxation clock, left at those switches.
- **K4 readings.** Which channel's surprises may write 𝔠 is the reading's (failure mode 5).
- **`detach`, `hostile.binds`, `protest.valued`, L27, `seek.forecast`.** No term here touches them: (CTT) has no objective and no need term.

---

## 10. Constants

| Constant | Class | Note |
|---|---|---|
| α^c_* (nominal exceedance rate) | hyperparameter of learning | sets the body/tail split; peaks-over-threshold needs the threshold high enough for Pickands–Balkema–de Haan and low enough for exceedances; 0.02–0.1 is the usual range (Coles) |
| Γ (grid of ACI steps) | hyperparameter of learning | γ^c itself is learned over it (DtACI form) |
| ζ = log(1 + α^c_*/γ^c) | derived | no new constant: the rarity certifiable by the memory |
| the radial score R_d | structural, argued | the unique score invariant to every orthogonal change of the whitened basis; gives Prop. D(c) |
| channel groups | structural (the join's) | failure mode 3 |
| discount-only clip Λ̃ = min(Λ, id) | structural | as CL5's weight, which only discounts; keeps ϱ ≤ r |
| admissible box 𝔊, prior of θ^G at (0, 1) | structural range / innate | "her model's tails are right" at birth |
| excess bins J_ζ = ⌈ζ⌉ | structural | the finite cell's sample space |
| α^c_t, θ^G, γ^c's weights | learned | rule 1 |
| ε_t, ϱ_max,t, π_t, err_t, the Lipschitz constant | reads | |

No constant names a situation or a behaviour.

## 11. Ablations derived from the equations (Principle 5)

| Remove | Predicted change |
|---|---|
| (CTT) | U2(a) returns: one extreme observation moves her live belief and act in proportion to its size |
| the level (fixed threshold) | in a heavier-tailed world the clip binds on a fixed share above α^c_*; a change larger than the cap is only ever tracked at the clipped rate and never opens |
| the cap | the bound of Prop. A is lost; influence grows like √(log r) post-commit, linearly pre-commit |
| the excess law (stay pre-commit) | bound and opening unchanged; after a tail edit would have committed, moderately extreme observations are believed slightly less than the record supports |
| oddness (a signed map without a committed skew edit) | updates gain a nonzero mean under her own model: the live belief drifts |
| writing 𝔠 from the living channel | need-chosen precision changes the level, so calibration reads need |

## 12. Checks run (/tmp/claude-0/co4/; equations only)

| Id | What | Result |
|---|---|---|
| C1 | cap radius ϱ_max = R_d⁻¹(−log α + log(1 + α/γ)) | α = 0.05, γ = 0.005: body radius 1.96 / 2.80 / 3.94 and cap 2.84 / 3.61 / 4.71 for d = 1 / 3 / 8, cap tail probability 0.0045; γ = 0.001: cap 3.30 / 4.04 / 5.12 |
| C2, C2b | Lipschitz constant of the radial map on a grid, (ξ, σ) ∈ {(0,1), (0.05,1), (0.2,1.5), (0.5,1), (1,1), (1,2), (2,1)}, d = 1, 3, with and without the cap | max ϱ′ = 1.000 and max ϱ/r = 1.000 in every case (attained in the body) |
| C3 | generalised Pareto fit to excesses of model surprise over the 99 % quantile, t₃ world, Gaussian model; and the null | ξ̂ = 0.61 (theory 2/ν = 0.67); Gaussian world: ξ̂ = −0.001, σ̂ = 1.000 |
| C4 | mean of transported innovations under symmetric laws | Gaussian: −0.0015 raw, −0.0015 transported, 0.45 % capped; t₂: +0.0011 raw, −0.0009 transported, 10.5 % capped |
| C5 | exceedances needed to open from α = 0.05, γ = 0.005 | 11 |
| C6 | per-tick configuration log-odds bound ½ϱ²_max | 4.03 nats |

## 13. Cost
Per exact copy, group and configuration: one χ² survival and one inverse (closed form or a table), O(d_g) for the rescale. Per group per tick: one scalar update, a 2 × 2 Gauss–Newton step at exceedances, |Γ| pinball losses. Negligible against the tick.

## 14. Sources
Listed at the top. Read in the original this round: Gibbs and Candès 2021 (arXiv 2106.00170v3, text). Read as abstract or summary: Angelopoulos, Candès and Tibshirani 2023 (arXiv 2307.16895); Zhou et al. 2025 (arXiv 2505.08639). All others from prior reading, not re-checked.
