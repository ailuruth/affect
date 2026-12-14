# CK3: Her own model's misfit as one object. One learned spectral measure of how her model's moments depart from the world's, carried as one persistent block of the carried family. Its density at zero is CJ1's temperature, its one-step variance is CJ2's Rényi margin, and its atom at zero is CJ5's bias variance with a lifelong cap. Every block's write is CJ5's two-group loss with this block as the bias prior

Designer CK3, round CK (deepening), 2026-12-14. Slot (00-brief.md, CK3 row): *CJ1's tempering η, CJ2's misfit margin D̄ and CJ5's bias variance τ² as one persistent learned block of the carried family. CJ5's two-group loss (instrumented moments plus model-score moments with learned bias), generalised to every block's write. How this one object sets temperatures, commit thresholds and caps together, and what it learns from.*

**Binding sources read.** Round CK's 00-brief.md; problem-core-operation.md; brief.md (Goal, Long-term goal, Principles); the summary, Report 86 and the open-questions list of report.md; constraints.md §1–3 headings and IS-9's carried constraints in problem-internal-state-v2.md. Parents: CJ1-one-projected-tick.md §0–§5, §10–§13 (η, the semi-modular ledger, J4's forgetting, the count); CJ2-one-edit-test.md §0–§5 and §14 (D̄, the Rényi widening, Prop. 2–4, the weakest point); CJ5-his-effect-one-moment-loss.md in full. Critiques: critic-CCJ1.md §1–4, §7, §9–11; critic-CCJ2.md §1–3, §6, §9–10; critic-CCJ3.md §1, §2.5, §3.5, §6.5, §8–9.

**Read in the original this round:** Miller and Dunson, *Robust Bayesian inference via coarsening*, JASA 114(527):1113–1125, 2019 (arXiv 1506.06101, via its HTML rendering): the prior R ~ Exp(α) on the discrepancy, and the power posterior with ζ_n = (1/n)/(1/n + 1/α) = 1/(1 + n/α), their (3.4), which they describe as "adjusting the sample size from n to nζ_n". That nζ_n → α is my derivation from their formula; they do not state it.

**From prior reading or the bibliographic record, not re-read this round:** Box 1980 (model criticism by predictive checks); Wedderburn 1974 and McCullagh and Nelder 1989 (dispersion in quasi-likelihood); Kish 1965 (the design effect 1 + (n − 1)ρ); Kolmogorov 1941 and Szegő (the one-step prediction variance as the geometric mean of the spectral density); Berk 1974 (AR spectral estimation); Mehra 1970 and 1972, Särkkä and Nummenmaa 2009 (innovation-based noise learning); Patterson and Thompson 1971 and Dempster, Laird and Rubin 1977 (variance components); Grünwald 2012 and Grünwald and van Ommen 2017 (SafeBayes); Bissiri, Holmes and Walker 2016; Holmes and Walker 2017; Lyddon, Holmes and Walker 2019; Syring and Martin 2019; Wu and Martin 2023 (a comparison of learning-rate selection in generalised Bayes); Ibrahim and Chen 2000 (power priors); Friel and Pettitt 2008 (power posteriors); Hobbs, Carlin, Mandrekar and Sargent 2011 and Hobbs, Sargent and Carlin 2012 (commensurate priors); Conley, Hansen and Rossi 2012 (plausibly exogenous instruments); Kallus, Puli and Shalit 2018 (experimental grounding of observational estimates); Dey, Martin and Williams 2024/2026 (generalized universal inference); Gil, Alajaji and Linder 2013 and van Erven and Harremoës 2014 (Rényi divergences, Gaussian closed forms); Kulhavý and Kraus 1996 (regularised forgetting); Yu and Dayan 2005 (expected and unexpected uncertainty); Feldman and Friston 2010 (attention as precision); Mathys et al. 2011 (HGF); Murphy and Topel 1985.

**No validation was run.** No simulation of her, no scripted partner, no gate, no benchmark. Seven short checks of equations (C1–C7, §13) are in /tmp/claude-0/ck3/.

**Independence.** I read no other round-CK design. Where my slot touches another's (CK1's family and forgetting, CK2's learning null, CK4's curiosity), I state the interface and do not decide it.

---

## 0. The operation in one paragraph

Her state stays CJ1's: a point q of one carried family 𝒬 and a store 𝒮, changed by one projected tick and one priced structural commit. This design adds **no rule and no kind of state**. It makes **one block of 𝒬** carry what the line held in three currencies: *how far her own model's moments depart from the world's*. The object is a **spectral measure** F_k of the misfit of her model's whitened moments, per misfit class k (a channel group for prediction errors; a pooling class for interventional blocks):

  F_k(dω) = f_k(ω) dω + τ²_k δ₀(dω),

a continuous part f_k (misfit with finite memory) and an atom at frequency zero of mass τ²_k (misfit whose memory outlasts her life: a persistent bias). All three of the line's currencies are functionals of this one measure:
- **CJ1's temperature** η is the inverse of its **density at zero**, φ_k = 2πf_k(0): the long-run variance of her model's scores relative to what her model claims. This is the information-matching (sandwich, SafeBayes-type) temperature.
- **CJ2's misfit margin** D̄ is the order-α **Rényi divergence of the one-step conditional law** that F_k implies: one-step variance σ²_k = exp((1/2π)∫log 2πf_k) (Kolmogorov–Szegő), with a predictable conditional mean. Its order is tied to η: the test's temper is η/2. Then D̄ is finite exactly when it must be: **a Gaussian misfit with one-step variance σ² has finite Rényi order 1/(1 − η_test) iff η_test < 1/σ²** (Prop. M1).
- **CJ5's bias variance** τ² is the **atom**. Its integrated variance grows as n², so the information her model's score carries along directions no instrument reaches is capped at Ω̄/τ² for her whole life. That holds because the atom's bias δ_b is one persistent block, not a per-window draw (CCJ1 CJ5-S1, Prop. M3).

The window-sum variance of any model-score moment is then **one variance function**,

  v_k(n) = φ_k n + χ_b τ²_k n²,   (V)

whose effective temperature η_eff(n) = 1/(φ_k + χ_bτ²_k n) has SafeBayes's constant temperature as its small-n limit and Miller and Dunson's coarsened-posterior power 1/(1 + n/α) (with φ = 1, α = 1/τ²) as its whole curve (Prop. M2). χ_b ∈ {0, 1} is the block's **target type**: 0 when the block's target is the best predictor her model can be (pseudo-true), 1 when its target is interventional (what her act does). This is CJ1's typing sentence turned into a prior on the bias, as CJ5 §6 and CCJ2 proposed.

**What it learns from (Prop. M6), stated once:** the continuous part f only from her own prediction errors, live and prequential (an autoregression of her whitened innovations, conjugate, per channel group); the atom τ² **only from her own acts**, through the over-identification between moments her draw makes valid and her model's own score. No path of her own predictions can reveal a persistent bias, because her parameters absorb it. Only an exogenous reference can, and the one she owns is her draw.

**The one write, every block.** For every block b, the site of window w is the stacked moment loss of CJ5, with the misfit block as its bias prior:

  ℓ_{b,w}(θ_b, δ_b) = ½ [S¹_{b,w}(θ_b) ; S²_{b,w}(θ_b) − n_wχ_b δ_b]ᵀ Ω_{b,w}(φ)⁻¹ [ · ],  δ_b ~ 𝒩(0, τ²_{k(b)} Ω̄_b) persistent,   (M*)

with S¹ the world-valid moments (her draw as instrument; empty for blocks her draw does not reach), S² her model's score, and Ω_{b,w}(φ) the stacked covariance with group 2's block scaled by φ. Sites are additive in (θ_b, δ_b); the projection marginalises δ_b when θ_b is read. For world-type blocks (χ = 0, S¹ empty) (M*) is exactly CJ1's learning copy at η = 1/φ. For CJ5's (B, G) it is CJ5's loss with δ made persistent. For an interventional block with no instrument, certainty is capped lifelong.

**The one-line form** (the tick is CJ1's (O); what changes is which block holds misfit and what reads it):

  𝔪_k = (a_k, σ²_k ; τ²_k ; (δ_b)_{b∈k}) ∈ 𝒬,  η_b = 1 ∧ 1/λ_max(Ī_b^{−½} Σ_c φ_c Ī_{b,c} Ī_b^{−½}),  η^test_{(e,k)} = ½(1 ∧ 1/max_c σ²⁺_c)|_{k−1},  D̄_s = Σ_c 𝖣_α(μ_{c,s}, σ²⁺_c),  cap_b = Λ⁰_b + Ω̄_b/τ²_{k(b)}.

---

## 0.1 Objection ledger: every serious objection the critics raised that touches η, D̄, τ² or the cap

| Objection | Answer or repair | Where |
|---|---|---|
| **CCJ1 CJ5-S1:** J6's lifelong cap needs one persistent bias block; with a δ per window, kernel precision grows linearly in the number of windows | **Repaired as CCJ1 proposed, and placed.** δ_b is a Gaussian block of 𝒬 with prior 𝒩(0, τ²Ω̄_b), shared by every window; each window's group-2 moment is E[S²_w] = n_wδ_b; sites are additive in (θ_b, δ_b) and δ_b is marginalised at read. Check C5: persistent 25.1 → 45.6 → 49.6 → 50.05 against cap 50.1 at W = 1, 10, 10², 10³ windows; per-window δ gives 25.1 → 250 → 2500 → 25000. Under the variance-only ageing CCJ1 asks for, the cap becomes the stationary value Λ⁰ + 1/(τ² + q/i), stated and checked (C6) | §2.1, Prop. M3 |
| **CCJ1 §9.2, CCJ3 §9.2 and CJ2-m3, CCJ2 CK3 slot:** three currencies (η, D̄, τ²) for one thing, with different asymptotics (η ∝ n, τ² ∝ n²) | **Answered by one object.** η, D̄ and τ² are three functionals of one spectral measure of misfit: the density at zero, the one-step conditional law and the atom at zero. The different asymptotics are the linear and quadratic terms of one variance function (V). That is the same split as a design effect, or as short and long memory | §1, Props M1–M2 |
| **CCJ1 CJ2-m2:** D̄ is certified at Rényi order 2 from a log-loss gap; a KL-type gap does not bound a Rényi-2 divergence without a tail condition | **Repaired.** D̄ is now the closed-form Gaussian Rényi divergence (Gil et al. 2013) of the misfit block's one-step law, read at an upper posterior quantile. Check C1 matches quadrature to 10⁻⁶. The tail condition becomes explicit: finiteness iff η_test < 1/σ² (Prop. M1). The certificate is relative to the misfit family; that narrowing is stated (§12.1) | Prop. M1 |
| **CCJ1 CJ2-m5:** D̄ can be read from the same calibration site that sets CJ1's η | **Done, and the link made exact.** Both are reads of 𝔪. The test's temper is half the posterior's temperature (η_test = η/2 at the one-step variance), which keeps D̄ finite at every dispersion (Prop. M1(c)) | §3.2 |
| **CJ2's own weakest point** (§14.1): D̄ is a previous-window plug-in, so the guarantee fails while misfit rises faster than the ledger tracks; "a change in misfit is itself a structural fact … not shown here" | **Repaired in two parts.** (i) 𝔪 is updated every tick by a conjugate step, not every window. (ii) Misfit is a coordinate group of each cause in CJ2's grammar: a **misfit edit** (i, {𝔪}) resets it, and by clause (i) of CJ2's precedence it precedes every content edit, as CJ2's volatility edit already does. Each cell freezes its temper and its misfit parameters at its start. A later rise in misfit therefore sits in the null of every content edit, through the preceding misfit-edit cells, and a real content change cannot inflate its own test's margin (Props M4–M5). One gap is left to CK2: the misfit-edit cell is itself a learning null | Props M4, M5 |
| **CCJ1 CJ5-S2, CCJ2 CJ5-S3:** under K4 reading (iii), CJ5's shadow-centred instrument is biased | **Adopted (CJ4's repair).** Group 1 uses the act's seed ξ (typed ⊥), Z_c = h(ξ_c) ⊗ f(D_{t_c}). Because τ² is learned only from group 1 against group 2, its source is valid under every reading. No reading is chosen | §2.2 |
| **CCJ1 CJ1-S2** (as it bears on this block): forgetting toward a flat base winds up; Gamma and Inverse-Gamma limits are improper | **Adopted for every factor of 𝔪:** variance-only ageing (CJ6; Kulhavý–Kraus). Concentration relaxes toward the hyperprior's concentration with the mean held. For the Normal–Inverse-Gamma and Inverse-Gamma factors, the shape stays above the hyperprior's (> 1), so the limit is proper. The cap becomes stationary (Prop. M3(b)) | §2.4 |
| **CCJ2 CJ5-S1:** the capped second group is commensurate priors and plausibly exogenous instruments | **Cited and narrowed** (§6). Survives: the bias's metric tied to her own score's Fisher metric; the atom learned only from her own draws; one atom pooled across every interventional block of a class; and the atom and the dispersion as two parts of one spectral measure | §6 |
| **CCJ2 CJ2-S2:** a learning-rate-tempered e-process valid under misspecification is generalized universal inference | **Cited.** Their data-driven learning rate and the tempered test here are two routes. What is specific here is that the temper is a read of a persistent learned block, with the finiteness condition η_test < 1/σ² | §6 |
| **CCJ3 CJ5-S2:** on CJ5's kernel, an innate hyperprior decides what `seek.forecast`'s separable "off" does | **Narrowed, not decided.** The atom τ² is now learned across every interventional block of the class, so the *width* along the kernel is learned by living. Only the zero mean of δ and of the kernel coefficients is innate. The neutral reading CCJ3 gives (score "off" on the identified part and report the kernel part as an interval) has its interval width supplied by this block. The placement stays the operator's | §9 |
| **CCJ1 CJ5-m1** (τ̂² ignores first-stage error) | **Repaired.** τ² is updated from the posterior second moment E[δ_bδ_bᵀ] on identified directions, the variance-components (REML/EM) form, which charges first-stage width | §2.3 |
| **CCJ1 CJ5-m2** (a confounded A biases group 1 too) | **Adopted:** A and C enter (B, G)'s group 1 as conditioning (CJ5's cut, a learning copy at η = 0 in CJ1's term). Their width in the Murphy–Topel term is inflated by the same atom: Σ_A^eff = Σ_A + τ²Ī_A⁻¹ | §3.4 |
| **CCJ1 CJ5-m3** (value of information on the kernel is bounded by the cap, not zero) | **Adopted, with the formula.** On a kernel direction, the remaining reducible variance is 1/P_now − 1/cap | §3.5 |
| **CCJ1 CJ1-S1** (I(J; θ) omitted from the error budget) | Not this slot's (CK1). **One consequence stated:** 𝔪 reads her *run* predictive's innovations, so the consequences of every projection and linearisation error for calibration reach η and D̄ without being counted twice. The logged budget feeds nothing | §3.6 |
| **CCJ1 CJ2-S1** (learning null) | CK2's slot. **Interface:** D̄ here is the misfit part of the per-tick margin only. A regret and stay charge for a learning null (CK2) adds to it and does not replace it | §3.2 |

---

## 1. Objects

### 1.1 What "misfit" means here, exactly

Fix a misfit class k. Let g_t be a **whitened model moment** of that class at tick t: for a channel group c, the whitened prequential innovation e_{c,t} = S_{c,t}^{−½}(o_{c,t} − ŷ_{c,t}) of her run predictive (the predictive she actually runs: beam mixture, projection, parameter uncertainty integrated); for a block b, its per-unit model score in Fisher-whitened coordinates. **Her model claims** that g is a martingale difference with unit covariance. **The world's law** of g departs from that claim. A second-order description of the departure is a spectral measure F_k on [−π, π]:

  F_k(dω) = f_k(ω)dω + τ²_k δ₀(dω).

- The **continuous part** f_k describes departures with finite memory: wrong dispersion (2πf ≠ 1 at all ω) and serial structure her model misses (f not flat).
- The **atom at zero**, of mass τ²_k, describes a departure with infinite memory: a persistent bias. By Wold's decomposition it is the deterministic part of the misfit process, so no amount of the process's own past distinguishes it from a shift of her parameters.

Three functionals of F_k matter, and the operation reads exactly these:

| Functional | Formula | Meaning | Read as |
|---|---|---|---|
| density at zero | φ_k = 2πf_k(0) | long-run variance of a sum of model moments, per unit, relative to the claim | **temperature** η = 1/φ |
| one-step variance | σ²_k = exp((1/2π)∫log 2πf_k(ω)dω) (Kolmogorov–Szegő) | conditional variance of the next moment given its past | **Rényi order and margin** of the test |
| atom | τ²_k | variance of a persistent bias | **cap** on model-only certainty |

The window-sum variance follows (C4 checks the regimes for an AR(1) continuous part):

  Var(Σ_{t=1}^{n} g_t) = n·φ_k(1 + o(1)) + n²τ²_k.   (V)

A misfit whose memory exceeds the window behaves like the atom on that window: in C4, at ρ = 0.999, Var/n ≈ n for n ≪ 1/(1 − ρ). The split between f and the atom is therefore a split by memory relative to her horizon. A misfit that outlives her life is, for her, an atom.

### 1.2 The misfit block 𝔪 (one block of 𝒬)

𝔪 is a product, in CJ1's DAG family, of three conjugate factors per class. All three are learned.
- **Continuous part, per channel group c:** a Normal–Inverse-Gamma posterior on (a_c, σ²_c), the coefficients and innovation variance of an AR(L_m) model of the whitened innovation on its own past: e_{c,t} = Σ_{ℓ≤L_m} a_{c,ℓ} e_{c,t−ℓ} + σ_c ξ_t, with the coefficients shared across the group's coordinates. Then 2πf_c(ω) = σ²_c/|1 − Σ_ℓ a_{c,ℓ}e^{−iωℓ}|², φ_c = σ²_c/(1 − Σ_ℓa_{c,ℓ})², and the one-step variance is σ²_c. AR spectral estimation (Berk 1974) is the standard parametric estimate of f; the order L_m is a hyperparameter of learning.
- **Atom, per pooling class f** (a family of interventional blocks, §1.3): an Inverse-Gamma posterior on τ²_f.
- **Persistent biases:** for each interventional block b, a Gaussian δ_b with prior 𝒩(0, τ²_fΩ̄_b), carried **jointly with θ_b** in b's site (the joint precision over (θ_b, δ_b)), marginalised by Schur complement when θ_b is read. This is a conditional block in CJ1's DAG: δ_b is a child of τ²_f.

**Why a spectral measure and not a scalar** (argued structural choice). A scalar misfit (CJ2's calibration gap) cannot tell dispersion from serial structure. A sandwich ratio from one window (CJ1's η) mixes both and is noisy: λ_max of a sample covariance ratio is biased upward when the block is large and the window short, so η comes out too small and jumps between windows. CJ5's τ² sees only persistent bias. The three reads need three different functionals (§1.1), and a second-order spectral measure is the smallest object that holds all three. An AR(L_m) density plus one atom is the smallest parametric family of such measures with a conjugate update.

**Why per channel group, with the atom per pooling class.** Dispersion and serial structure are properties of her predictive per stream, and a block's score lifts them through its tangent loadings (§3.1). The atom can be seen only where an instrument exists (Prop. M6), and such data are scarce. It must therefore be pooled across every interventional block of a class (exchangeability, §1.3) or it is never learned.

### 1.3 The target type χ_b, and the one assumption

Each block b has a **target type** χ_b ∈ {0, 1}, given by CJ4's provenance typing of how the block is read:
- **χ_b = 0 (predictive target):** the block's target is the pseudo-true value, the best her model family can predict. Her model's score is unbiased *for that target* in the world's measure by definition (E_world[s(θ†)] = 0). Misfit can only make it noisier than claimed (φ), never biased. Her body's laws, the emission, rows and clocks are of this type when they are read as predictors.
- **χ_b = 1 (interventional target):** the block's value is read by the act as what her command causes (a command column; CJ5's (B, G); a coefficient on a path from her command node read under do(u)). Her model's score is biased for this target whenever a cause she does not represent moves both sides. The bias is δ_b.

The typing is CJ1's typing sentence ("a block uses the estimating function unbiased in the weakest measure available to it") read as a prior: χ_b = 1 puts a bias of variance τ² on the model-measure group, and χ_b = 0 puts none. It names no situation; it asks only whether the act reads the block as a cause.

**The one assumption** (CJ5's, extended and stated as one sentence). Within a pooling class, persistent biases are **exchangeable across blocks and across directions in each block's own Fisher metric**: δ_b ~ 𝒩(0, τ²_fΩ̄_b) for every b in f. Without it, nothing learned where her model can be checked would bear on where it cannot, and every kernel direction would keep its prior width forever. The pooling classes are structural (one per block family: command columns, his-to-her coefficients, echo gains, …) and are argued as the coarsest partition within which the act reads blocks the same way.

---

## 2. The write

### 2.1 Every block's site: the two-group loss with the misfit block as bias prior

For block b and window w, stack the world-valid moments and the model score:
- **Group 1:** S¹_{b,w}(θ_b) = Σ_{c∈w} Z_c ⊗ e_{c,·}(θ_b), with instrument Z_c = h(ξ_c) ⊗ f(D_{t_c}) built from the act's seed ξ_c (CJ4; typed ⊥). It is defined only for blocks her draw reaches. CJ5's lag structure, outcome set and regressors are kept exactly (CJ5 §5.1).
- **Group 2:** S²_{b,w}(θ_b), the run filter's score for b over the window (CJ1's world-type estimating function: Σ_t Z_{J,b}ᵀS_J⁻¹(o − ŷ_J), mixed over components).
- **Misfit law** (the block 𝔪 read at the window's start, so the law is predictable):

  E[S²_{b,w}] = n_wχ_bδ_b,  Cov(S²_{b,w} | δ_b) = φ_b n_w Ω̄_b,  Cov(S¹, S²) = Ω̂_{12} (plug-in, CJ5),

  with φ_b := λ_max(Ī_b^{−½}(Σ_cφ_cĪ_{b,c})Ī_b^{−½}) (the block's long-run dispersion lifted from its channel groups by its information split; §3.1).

The window's site is the Gaussian quasi-likelihood (M*) in **(θ_b, δ_b)**, linearised at the window-start means (Gauss–Newton, CJ1's one linearisation). It is added in information form to b's open site:

  Λ_{(θ,δ)_b} += J_wᵀΩ_{b,w}⁻¹J_w,  h_{(θ,δ)_b} += −J_wᵀΩ_{b,w}⁻¹S_w(0),  J_w = ∂[S¹; S² − n_wχδ]/∂(θ_b, δ_b).

At read (window close, or when the act reads b), CJ1's projection takes the θ_b-marginal: the Schur complement over δ_b, then the family projection.

**The three regimes are one formula.**
- **χ_b = 0, no group 1** (most blocks): δ_b is absent. The site is group 2 with covariance φ_bn_wΩ̄_b, which is exactly CJ1's learning copy at η_b = 1/φ_b. Certainty grows as n/φ, with no cap. CJ1 is the special case.
- **χ_b = 1, group 1 present** (CJ5's (B, G), command columns): CJ5's loss with δ persistent. Identified directions grow linearly; kernel directions are capped at Λ⁰ + Ω̄/τ² (Prop. M3).
- **χ_b = 1, no group 1:** every direction is a kernel direction, so the block's certainty is capped at Λ⁰_b + Ω̄_b/τ²_f however long she lives. The block is read causally, but nothing she can do checks it: she may become only as sure of it as her model's score has earned where it could be checked.

### 2.2 The atom's estimating function: over-identification, only from her own acts

On the directions where group 1 identifies θ_b (the complement of CJ5's kernel), the joint posterior identifies δ_b as well: group 1 fixes θ*, group 2 fixes θ* + Ī⁻¹δ. On kernel directions δ_b and θ_b are confounded, and δ_b keeps its prior. The atom's write is the variance-component step on the pooled class:

  τ²_f | · ~ IG( α⁰_τ + ½Σ_{b∈f} r_b ,  β⁰_τ + ½Σ_{b∈f} tr( Ω̄_b⁻¹ P_b E[δ_bδ_bᵀ] P_b ) ),

with P_b the projector onto b's identified subspace (rank r_b) and E[δ_bδ_bᵀ] = mean·meanᵀ + covariance, the posterior second moment. Using the second moment, not the plug-in mean, is the EM/REML form for variance components. It charges the first stage's estimation width (CCJ1 CJ5-m1), which CJ5's Sargan–Hansen form did not. It is a conjugate step of the tick on 𝔪's τ² factor, taken at window close with the command sites.

### 2.3 The continuous part's estimating function: her whitened innovations, live only

Per tick, per channel group c: the Normal–Inverse-Gamma regression of e_{c,t} on (e_{c,t−1}, …, e_{c,t−L_m}). This is exact and conjugate: precision += xxᵀ, score += x e, shape += d_c/2, rate += residual sum of squares/2. The innovation is computed against her run predictive **before** this tick's condition, so it is prequential (Dawid): under her model it is a martingale difference whatever her parameters are.

**Typing (a constraint on the run, stated):** 𝔪's innovation sites are **prequential records**. They are written live and **never recomputed in replay**. A replayed stretch's innovations are in-sample at current means and would understate the misfit (the optimism of refitting). Replay recomputes world-type sites (CJ1 §2.4), not these. This is CH5's record-only rule applied to one more site type. It adds no rule.

**Relation to the noise and drift blocks** (CJ1's learned R and drift rate; Mehra's innovation-based estimation). Those blocks are model parameters with pseudo-true targets, learned by the tick to make the zero-lag innovation moment match. 𝔪 reads the innovations of the model *with* them at their current posterior. Its continuous part therefore holds what they cannot remove: serial structure (a ≠ 0) and dispersion left after the projection and linearisation. Both read the zero lag. That shared use is named as an interaction (§12.4), not a second rule.

### 2.4 Ageing

Every factor of 𝔪 ages by CJ6's variance-only drift, the predict CCJ1 asks the join to adopt: Λ ← (1 − hq)Λ + hqΛ⁰ with the mean held for δ_b and the AR coefficients; for the Inverse-Gamma factors, shape ← (1 − hq)·shape + hq·shape⁰ with rate rescaled so the mean is held. The limit is the hyperprior's concentration (shape⁰ > 1), so it is always proper; there is no windup. The rates q are learned blocks, as for every block (CJ6). Misfit can therefore move when the world or her model moves. Its certainty is stationary, never collapsing and never growing without bound.

### 2.5 The regress stops here (structural, argued)

𝔪's own conjugate likelihoods (AR with Gaussian innovation; chi-square scale) are themselves possibly misspecified (heavy tails). 𝔪 is **not tempered by itself**. Its parameters are few (L_m + 1 per group; one per class), its posterior is held stationary by ageing, and a second-order error in a scale estimate moves only the width of reads that already carry an upper quantile (D̄) or a ceiling at 1 (η). One level is argued as enough. A heavy-tailed innovation family (a Student-t scale mixture, with ν as one more factor) is the stated extension if the misfit family's own fit fails (§12.1).

---

## 3. The reads: how one object sets temperatures, commit thresholds and caps

All reads are of 𝔪's posterior as it stood **before** the step that uses them (predictable: σ(D_{t−1}) for per-tick reads, the window start for window reads, the cell's start for a test cell). None is stored, and none is a rule.

### 3.1 Temperature of every block

  η_b = 1 ∧ 1/φ_b,  φ_b = λ_max( Ī_b^{−½} (Σ_c φ_c Ī_{b,c}) Ī_b^{−½} ),  φ_c = E[σ²_c/(1 − Σ_ℓa_{c,ℓ})²].

- Ī_{b,c} is block b's information split by channel group (the tangent rows Z_{J,b} restricted to group c). So a block learned mostly from a well-calibrated stream is barely tempered, even if another stream it touches is badly fit.
- Under isotropic serial misfit with tangents that vary slowly against the misfit's correlation length, the score's long-run covariance is φ_cĪ_{b,c} per group. This is the sandwich V = Σ_ℓΓ_ℓ (a Newey–West long-run variance) computed from a learned parametric spectrum instead of one window's sample. That replaces CJ1's per-window λ_max(Î^{−½}V̂Î^{−½}).
- **CJ1's temperature classes become derived:** blocks share a temperature when they share channel-group loadings. They are no longer a structural choice.
- The ceiling at 1 is SafeBayes's (never sharpen past Bayes). The living copy that perceives stays untempered (CJ1 §2.1).

### 3.2 The structural test's temper and margin

For an edit cell (e, k) of CJ2, with η^test and the misfit parameters **frozen at k − 1**:

  η^test_{(e,k)} = ½·(1 ∧ 1/σ²⁺),  σ²⁺ = max_c (upper (1 − δ_D) posterior quantile of σ²_c at k − 1),  α_k = 1/(1 − η^test_{(e,k)}),

  D̄_s^{(e,k)} = Σ_c 𝖣_{α_k}(μ_{c,s}, σ²⁺_c),  μ_{c,s} = Σ_ℓ â_{c,ℓ}e_{c,s−ℓ}  (â at k − 1; the e's at s, predictable),

  𝖣_α(μ, σ²) = Σ_{coords} [ α‖μ‖²/(2(α + (1 − α)σ²)) − (1/(2(α − 1)))·log( (α + (1 − α)σ²)/σ^{2(1 − α)} ) ],

the order-α Rényi divergence of 𝒩(μ, σ²) from 𝒩(0, 1) per whitened coordinate (Gil, Alajaji and Linder 2013; C1). CJ2's statistic, threshold and commit are otherwise unchanged:

  S_t(e, k) = η^test_{(e,k)} Σ_{s=k}^{t} [ log ℓ^{(e,k)}_s − log q^{≺e}_s − D̄_s^{(e,k)} ],  commit ⇔ S_t ≥ log(η^test F/ρ) + η^test L^≺ (+ CK2's charge).

**What changes in behaviour, read from the equations:**
- **Delay.** Commits slow by 1/η^test and by the margin: the first-order delay is log A/(η^test(I − D̄)) (CJ2 Prop. 3). A head whose predictive is poorly calibrated commits structure later.
- **Minimum detectable change.** CJ2's erase/overlay line Δ²_min ≈ 2(log A/η^test + R + 𝒟)/(n_i + ½) now moves with her learned misfit through η^test and 𝒟. This is a place, not an answer to the recorded question (CCJ3 CJ2-S1; CK2 holds the lever).
- **Serial misfit is charged as a predictable mean.** When her innovations carry serial structure, the next innovation's predictable part μ_s widens the null exactly on the ticks where her past errors predict the next one. A run of correlated errors is not counted as evidence for a new cause beyond what her own error history predicts.

### 3.3 Caps

For every interventional block b, along any direction v outside its group-1 range:

  vᵀΛ_{θ_b}v ≤ vᵀΛ⁰_bv + vᵀΩ̄_b^{(2)}v/τ²_{f(b)},   (cap)

with Ω̄_b^{(2)} the per-unit information of group 2 (Prop. M3). τ² is read at its posterior mean in the marginalisation. The cap is lifelong under no forgetting, and a stationary ceiling under ageing.

### 3.4 Width of conditioning blocks read causally (CCJ1 CJ5-m2)

Blocks of predictive type (χ = 0) that enter an interventional block's group 1 as conditioning (CJ5's (A, C), a learning copy at η = 0 in CJ1's term) carry their pseudo-true offset into the causal read. Their width in the Murphy–Topel term is inflated by the atom of the reading block's class: Σ_A^eff = Σ_A + τ²_fĪ_A⁻¹. Their own posterior is unchanged.

### 3.5 What the act reads

- **Caution** is the parameter-variance part of the expected need (CJ1 (A)). It now includes the δ-marginal width on interventional blocks, so the act is more cautious exactly on what her acts do along directions only her model speaks to.
- **Value of information** (CJ1's V^𝔊; CK4 holds its weight). On a kernel direction of block b, the variance that more group-2 data can still remove is at most 1/P_now − 1/cap_b (CCJ1 CJ5-m3). It goes to zero as group-2 data approach the cap. Data on identified directions also inform δ_b there and, through τ², the cap elsewhere. That route to curiosity is permitted and bounded, and it is zero under CK4's present gate at satiation, because 𝔊 is zero there.

### 3.6 What the misfit block sees of the run's own approximations

The innovations are those of the **run** predictive: projected, pruned, linearised and tempered. Every approximation's effect on calibration therefore reaches φ and σ², and through them η and D̄, without a separate entry. CJ1's J7 budget (with CK1's I(J; θ) term) remains a logged read that feeds nothing, so nothing is counted twice. Misfit of the model and error of the approximation are not separated by 𝔪. They are separated only by the commit, when a structural edit removes serial structure that a projection had caused (§3.7).

### 3.7 From misfit to structure: the misfit edit

Each cause carries 𝔪's continuous-part coordinates as a coordinate group in CJ2's grammar: tied to the head's 𝔪 by default, free in a child after a **misfit edit** (i, {𝔪}). The edit has small regret (L_m + 1 free coordinates). By CJ2's clause (i) (fewer and lower-order groups first) it precedes content edits, alongside the volatility edit. Two consequences:
- a rise in misfit after a cell's start is inside the null of every content edit, through the preceding misfit-edit cells (Prop. M5);
- serial structure that persists becomes evidence for a **content** edit (a new or partially edited cause whose predictive removes it) as soon as the content edit's likelihood beats the misfit edit's. That happens because a mean structure is predicted better by a mean than by a wider spread (Prop. M4(b)). Misfit therefore never rewrites her model by itself. It discounts until the commit, which carries the error control, says the structure has changed.

---

## 4. Derivations

### Prop. M1 (finiteness, and the temper tied to dispersion)
Let the world's one-step law of a whitened coordinate be 𝒩(μ, σ²) and her model's 𝒩(0, 1). For α > 1:
- **(a)** D_α(𝒩(μ, σ²) ‖ 𝒩(0, 1)) is 𝖣_α(μ, σ²) of §3.2 when σ²_α := α + (1 − α)σ² > 0, and +∞ otherwise.
- **(b)** With α = 1/(1 − η), σ²_α > 0 ⇔ η < 1/σ² (for σ² > 1; always for σ² ≤ 1).
- **(c)** Hence η^test = ½(1 ∧ 1/σ²⁺) always gives a finite margin. At σ² ≤ 1 it is CJ2's structural default (η = ½, Rényi order 2, the Hellinger currency). Above 1 it halves the largest admissible temper.

*Derivation.* ∫𝒩(x; μ, σ²)^α 𝒩(x; 0, 1)^{1−α}dx has x²-coefficient −(α/σ² + 1 − α)/2, negative iff α/σ² + 1 − α > 0, i.e. σ²_α > 0; completing the square gives (a). (b): with α = 1/(1 − η) and σ² > 1, α < σ²/(σ² − 1) ⇔ 1 − η > (σ² − 1)/σ² ⇔ η < 1/σ². ∎ *Checks C1:* closed form against quadrature, six cases, agreement to 10⁻⁶. At σ² = 3: σ²_α = 0.143, 0.0015, −0.030, −0.333 at η = 0.30, 0.333, 0.34, 0.40, so the boundary falls at η = 1/3.

**Reading.** The posterior temperature that information matching gives (1/φ) and the largest temper at which the test's misfit class is certifiable (1/σ²) are the same kind of quantity, the reciprocal of a variance functional of one misfit spectrum. They coincide when the misfit is white (φ = σ²). With serial misfit, φ > σ² when errors persist (Σa > 0) and φ < σ² when they alternate. The test reads the one-step functional because Ville's argument runs tick by tick; the posterior reads the long-run functional because a site sums a window. That is why the line had two currencies, and why they are one object.

### Prop. M2 (one variance function; SafeBayes and coarsening as its two regimes)
Under the misfit law of §2.1, the information n units of group-2 moments carry about θ_b along a direction outside group 1's range is

  ℐ_b(n) = n²·Ω̄/(v(n)) = n·Ω̄/(φ_b + χ_bτ²n),  i.e. η_eff(n) = 1/(φ_b + χ_bτ²n).

- **(a)** For χ = 0, η_eff ≡ 1/φ: CJ1's constant, information-matched temperature (Holmes and Walker 2017; Lyddon, Holmes and Walker 2019; SafeBayes in spirit, Grünwald 2012).
- **(b)** For χ = 1 and φ = 1, η_eff(n) = 1/(1 + n/α) with α := 1/τ². This is **Miller and Dunson's coarsened-posterior power ζ_n, their (3.4)**, and nζ_n → α is the lifelong cap. Their Exp(α) prior on the discrepancy plays the role of the atom: a discrepancy of fixed expected size that more data cannot shrink.
- **(c)** In general, (V) interpolates: tempered by dispersion while n ≪ φ/τ², and capped beyond. The crossover n* = φ/τ² is the number of units after which her model's own score stops adding certainty on interventional directions, in units she can read.

*Derivation.* Generalised least squares of one mean from a sum with variance φn + τ²n²: the information is n²/(φn + τ²n²). (b) by substitution into (3.4) as read. ∎ *Check C3:* n/(1 + n/α) at α = 40 gives 0.976, 8.0, 28.6, 39.8 at n = 1, 10, 10², 10⁴, identical to (V)'s form at φ = 1, τ² = 1/40.

**What this unifies, and what it does not.** Constant-temperature generalised Bayes and coarsening have been presented as alternative robustifications. Here they are the two terms of one design effect (Kish's 1 + (n − 1)ρ is the exchangeable-correlation form of the same quadratic term), selected per block by the target type χ_b. Miller and Dunson choose α by hand or by an elbow heuristic. Here 1/τ² is learned, and only from her own instrumented acts (M6).

### Prop. M3 (the lifelong cap, and its stationary form under ageing)
- **(a) Persistent δ.** With δ_b one block shared by every window and sites additive in (θ_b, δ_b), the θ_b-marginal precision along a direction v outside group 1's range, after windows w = 1..W with Σn_w = N, is vᵀΛ⁰v + vᵀ[τ²Ω̄ + (φ/N)Ω̄]⁻¹v. It tends to the cap Λ⁰ + Ω̄/τ² as N → ∞.
- **(b) Under variance-only ageing** at rate q per tick, with group-2 information i per tick along v, the stationary marginal precision is Λ⁰ + 1/(τ'² + q/i) (τ'² is τ² in v's units). At q → 0 it is the cap, and it is always below it.
- **(c) With a δ per window** (the form CCJ1 found in CJ5), the same marginal is Λ⁰ + W/(τ² + φ/n_w), which grows without bound. That is the failure (a) repairs.

*Derivation.* (a): observing m = θ + δ with total precision N/φ and δ ~ 𝒩(0, τ²) gives θ-precision Λ⁰ + 1/(τ² + φ/N) by Schur. (b): the joint precision recursion Λ ← (1 − hq)Λ + hqΛ⁰ + i·uuᵀ, with u = (1, 1) and Λ⁰ = diag(λ⁰, 1/τ²), has fixed point Λ⁰ + (i/hq)uuᵀ; its Schur complement is λ⁰ + 1/(τ² + hq/i). (c): independent draws add. ∎ *Checks C5, C6:* (a) 25.1, 45.6, 49.6, 50.05 against cap 50.1, with (c) 25.1, 250, 2500, 25000; (b) iteration 33.433, 47.719, 45.555 against the formula 33.433, 47.719, 45.555.

### Prop. M4 (dispersion is second order; persistent structure is first order)
- **(a)** D_α(𝒩(0, 1 + ε) ‖ 𝒩(0, 1)) = (α/4)ε² + O(ε³) per coordinate (C2: 0.0012516 vs 0.00125 at ε = 0.05; 0.0204 vs 0.0200 at ε = 0.2).
- **(b)** A sustained whitened mean shift of size Δ per coordinate gives a content edit per-tick evidence Δ²/2 against a white null. A misfit edit that explains the same data by inflating the variance to 1 + Δ² is left with a per-tick KL of ½[log(1 + Δ²) − Δ²/(1 + Δ²)] > 0 against the shifted truth. So in the long run the content edit beats the misfit edit whenever Δ ≠ 0, at a rate set by that gap.

*Consequence.* Even for a cell that did not freeze its margin, a real content change that inflates the head's measured dispersion by ε ≈ Δ²/d raises D̄ by only d(α/4)(Δ²/d)² = αΔ⁴/(4d) per tick. That is below the edit's own evidence Δ²/2 whenever Δ² < 2d/α. For larger changes the edit commits in about log A/(η^testΔ²/2) ticks, faster than 𝔪's ageing lets φ catch up. Freezing per cell (§3.2) removes the race entirely; this is the margin it has anyway.

### Prop. M5 (CJ2's false-commit bound with a frozen, misfit-read temper)
Fix cell (e, k) with η := η^test_{(e,k)} and the misfit parameters frozen at k − 1. Let the null class be the laws Q such that, for some component c of the preceding mixture (which includes misfit-edit cells (i, {𝔪}, k′) for every k′), D_α(Q_s ‖ q^c_s) ≤ D̄^{(e,k)}_s for every s ≥ k, with D̄ as in §3.2 computed at c's misfit coordinates. Then CJ2's Prop. 2 holds as stated: P_Q(e commits from k) ≤ ρ_{e,k}/(ηF_{e,k}).

*Derivation.* CJ2's three steps go through unchanged, because η is constant along the cell (so Π_s(q^c_s/q^{≺e}_s)^η ≤ w_c^{−η} holds on paths) and D̄_s is predictable (frozen parameters, past innovations). The Hölder lemma gives E_Q[(ℓ/q^c)^η | past] ≤ e^{ηD̄_s}. ∎ **Remark.** A temper that varied tick by tick inside one cell would break step 1, since the path-mixture bound needs a common exponent. Freezing per cell is therefore required, not chosen. Fresh cells at later starts carry later tempers; CJ2's grid of starts already provides them.

**What remains open, and whose it is.** The misfit-edit cell is itself a learning predictive. A Q inside its *model* but still far from its *predictive* during the transient is outside this class: that is CCJ1's CJ2-S1, CK2's slot. This design supplies the misfit part of the margin and the misfit edit as a preceding component. CK2's regret and stay charges add to it.

### Prop. M6 (what each part of the misfit can be learned from)
- **(a)** The continuous part f is identified from her own prequential innovations. Under her model they are a unit-variance martingale difference, so any departure in second moments or serial structure is visible in the innovations' own path. 𝔪's AR estimate is consistent for f under standard conditions for AR spectral estimation with growing order (Berk 1974); with fixed L_m it is the best AR(L_m) approximation.
- **(b)** The atom τ² is **not** identified from her own innovations or from any model score. A persistent bias in a model moment is absorbed by the parameters, because the pseudo-true value moves with it, so the path is unchanged. It is identified only against moments valid in the world's measure that do not move with her parameters. Of these she owns one source: her act's exogenous draw. Hence τ² is learned only where group 1 exists, and reaches other directions and blocks only through the exchangeability of §1.3.
- **(c)** It follows that a newborn's atom is her hyperprior, and that the atom becomes her own as fast as her acts accumulate over-identifying information in the class. It does not depend on how long she merely observes.

*Argument.* (a) as stated. (b): with g_t = g⁰_t + β (β persistent), any estimating function of her model alone is solved at θ† with E[s(θ†)] = 0. That is identical to the case β = 0 with the pseudo-true value relabelled, so the likelihood of her observations is unchanged and nothing distinguishes the two. With an instrument Z independent of β, E[Z(g⁰ + β)] = E[Z]β ≠ 0 where E[Z] ≠ 0, or, in CJ5's form, the instrument fixes θ* and the gap to θ† is δ. ∎

**Reading.** The design's one learning principle, in one line: *how much she may trust her own model where she cannot check it is learned only by acting where she can.*

---

## 5. Unity: how this part keeps the join's count

| | Before (CJ1, CJ2, CJ5) | Here |
|---|---|---|
| Write rules | tick; commit | **tick; commit (unchanged: 2)** |
| Kinds of state | point of 𝒬; store | **point of 𝒬 (now holding 𝔪); store (now holding 𝔪's prequential sites): 2** |
| Misfit objects | CJ1 η (read of one window's sandwich, per structural class); CJ2 D̄ (per-head calibration sum + concentration margin, previous window) and fixed η = ½; CJ5 τ² (block, per window δ) | **one block 𝔪** (continuous spectrum per channel group; atom per pooling class; persistent δ_b); η_b, η^test, D̄, cap are reads |

- **No rule added.** 𝔪's AR factor is updated by the tick's condition on an innovation moment one level up, the same kind of estimating function CJ1 already uses for its learned drift rate. δ_b is a coordinate of b's site in the same (M*) step. τ²'s update is the conjugate step of its factor at window close. The misfit edit is CJ2's commit on one more coordinate group.
- **No kind added.** 𝔪 is a product of conjugate factors in the DAG family. Its innovation sites are records of the store, typed prequential.
- **Removed:** CJ1's per-window sandwich read and its structural temperature classes (now derived from channel-group loadings); CJ2's per-head calibration sum, its "inflation to Rényi order" and its separate concentration margin (now the closed form and a posterior quantile of 𝔪); CJ5's per-window bias and its separate τ̂² estimator.
- **One loss for every write** (CCJ2's strongest operation (b)): (M*) with χ_b is the form of every block's estimating function. CJ1's three types (world, command, habit) become the cases (χ = 0, no group 1), (χ = 1, group 1 present) and habit, whose target is her own record and is known exactly (χ = 0). The typing sentence is the prior on δ.
- **Exceptions added: none.** Exceptions made explicit: the regress stop (§2.5); the shared use of the zero-lag innovation moment by 𝔪 and the noise/drift blocks (§12.4); the per-cell freeze (a constraint on the test, required by Prop. M5); 𝔪's sites never replayed (a typing rule).

---

## 6. Against prior work, in the original where I could, and what survives

| Prior work | What it already has | What is used differently or added here |
|---|---|---|
| **Generalised and tempered Bayes, SafeBayes** (Bissiri, Holmes and Walker 2016; Holmes and Walker 2017; Lyddon, Holmes and Walker 2019; Grünwald 2012; Grünwald and van Ommen 2017; Syring and Martin 2019; Wu and Martin 2023's comparison) | a power on the likelihood under misspecification; η from information matching, from the loss-likelihood bootstrap, from calibrated coverage or from SafeBayes's sequential criterion | η per block as a read of a **persistent learned spectral block**, lifted by each block's channel-group information split, so a block is tempered only by the streams it learns from; η stays predictable and is not re-estimated per batch |
| **Coarsened posteriors** (Miller and Dunson 2019, read: ζ_n = 1/(1 + n/α)) | a power that falls with n; an Exp(α) discrepancy; α chosen by the user (calibration, elbow) | the same curve is (V)'s quadratic term; α = 1/τ² is **learned** and **only from her own instrumented acts** (M6); it applies only to blocks the act reads causally (χ = 1) |
| **Power priors and power posteriors** (Ibrahim and Chen 2000; Friel and Pettitt 2008) | discounting a data source by a power; a path of tempered posteriors for evidence | the discount is not on a data source but on a moment's measure (model versus world); no path over temperatures is run |
| **Commensurate priors** (Hobbs et al. 2011, 2012) | biased evidence borrowed through a learned commensurability variance; their noted sensitivity to its hyperprior when few units inform it | the bias variance is one atom pooled across every interventional block of a class, in each block's own Fisher metric; few-unit sensitivity is CJ5's weakness 8, eased by pooling (M6(c)) |
| **Plausibly exogenous instruments; experimental grounding** (Conley, Hansen and Rossi 2012; Kallus, Puli and Shalit 2018) | a prior on an exclusion violation; randomised data correcting observational estimates | the "experimental" arm is her own act's seed inside the agent; the observational arm is her own model's score; the correction's variance is a block of her state that also sets her test and her temperatures |
| **Model criticism** (Box 1980; posterior predictive checks) | checking a model against its own predictive | 𝔪 is an online, learned, acting check: its reads change how fast she learns and commits |
| **Innovation-based adaptive filtering** (Mehra 1970, 1972; Särkkä and Nummenmaa 2009) | learning R and Q so that innovations are white | 𝔪 holds what remains after R, Q and drift are learned (serial structure, dispersion left by approximation), and does not feed back into the filter's gain; it tempers learning and widens tests |
| **Generalized universal inference** (Dey, Martin and Williams) | e-values from learning-rate-scaled risk, valid under a central condition, with data-driven rates | the temper as a read of a persistent block with the explicit condition η^test < 1/σ² (M1); misfit as an edit inside the null (M5) |
| **Long-run variance, design effect** (Newey–West; Kish 1965; Kolmogorov–Szegő) | the zero-frequency density for sums; 1 + (n − 1)ρ; one-step variance as a geometric mean | used as the three functionals of one measure, each assigned to one read of the operation |

**What I believe is new, narrowed:**
1. **The three currencies are three functionals of one spectral measure** of her model's moment misfit (density at zero, one-step variance, atom at zero). This is the reason the test needs the one-step functional and the posterior the long-run one (M1's reading).
2. **The finiteness condition η^test < 1/σ²** linking the test's Rényi order to the misfit's one-step variance, and the temper η^test = ½(1 ∧ 1/σ²) that keeps it finite at every dispersion.
3. **(V) with a target type:** constant-temperature generalised Bayes and coarsening as the two terms of one variance function, chosen per block by whether the act reads it as a cause.
4. **M6:** the persistent part of an agent's model misfit is learnable only from its own exogenous acts. Its trust in its own model where unchecked is therefore earned by acting where checked.
5. **Misfit as an editable coordinate group** preceding content edits, with a frozen per-cell temper, so a misfit rise lies in the null and a real change cannot inflate its own margin (M5).

**Against the standard operations.**
- **Softmax and linear attention; DeltaNet, MesaNet; Kalman Linear Attention, Kalman Delta Networks.** They weigh writes by a fixed metric (attention), by a learned or tracked noise (KLA, KDN), or by an exact ridge solution (MesaNet). None carries a learned estimate of *its own model's misspecification* that changes how much a write counts, how much any further write *can* count (the cap), or when its structure may change. KDN's precision-weighted delta rule is the χ = 0, φ ≡ 1 case of (M*) for one Gaussian block.
- **S4, Mamba.** Their learning is by gradient on a likelihood, which is group 2 at φ ≡ 1 and τ² ≡ 0: fully trusting the model's score.
- **Memory networks, NTM, Hopfield.** No notion of a measure in which a write is valid; no cap.
- **Predictive coding and active inference.** The precision of prediction errors (Feldman and Friston 2010) is the inverse of R, a model parameter, and it weights perception. 𝔪 is distinct: it is the misfit *left after* R is learned, and it never weights perception (the living copy is untempered), only learning, structure and the act's caution. The HGF's volatility levels (Mathys et al. 2011) are model parameters with pseudo-true targets. In (M*) they are χ = 0 blocks, and they would be tempered by 𝔪 like any other.

---

## 7. Expressivity, inductive bias, learning

- **What it represents.** For every stream of her prediction errors, how wrong and how serially wrong her model has been (a low-order spectrum). For every kind of causal coefficient her act reads, how far her model's own evidence may be trusted where no act of hers checks it (an atom). For every learned block, through which stream its evidence came (the channel-group split of its information). This is a state of trust in her own model, learned by living, with three distinct and separately learned components. A scalar "confidence" cannot hold it.
- **What it changes, from the equations** (Principle 5): how fast each block learns (η_b); how readily each head commits structure and where its erase/overlay line sits (η^test, D̄); how certain she can become about what her acts do along directions only her model speaks to (cap); how cautious the act is there (§3.5).
- **Inductive bias, argued.** Trust in one's own model is earned (M6), local to the streams it was earned on (channel groups), and persistent only as long as evidence keeps it (ageing). The affective-neuroscience neighbour is the separation of expected from unexpected uncertainty (Yu and Dayan 2005). Here the separation is between noise her model claims (R, a model block) and misfit it does not claim (𝔪). No affective variable is named. Whether any readout of 𝔪 correlates with arousal-like coordinates is a question for the learned latent, not a design choice.
- *Illustration only, not a part:* if one of her sensed streams were persistently predicted with errors that come in runs, she would come to learn more slowly from that stream, to need more evidence before committing new causes in it, and to act with more caution on what her acts do through it. A stream she predicts well would keep full learning speed. Nothing in the operation names the stream or the reason.

**Stability.** Every factor of 𝔪 is conjugate, aged toward a proper hyperprior and read at predictable times. The reads are bounded: η ∈ (0, 1]; η^test ∈ (0, ½]; D̄ < ∞ by M1(c); the cap is finite for τ² > 0. A collapse of 𝔪 cannot drive any block's learning rate above Bayes (η ≤ 1). At τ² → 0 (a fully trusted model score on interventional blocks), (M*) is efficient GMM with both groups, CJ5's limit.

---

## 8. Constants

| Constant | Class | Note |
|---|---|---|
| spectral form of misfit: AR(L_m) density + one atom | structural, argued | §1.2: the smallest conjugate family holding the three functionals |
| AR order L_m | hyperparameter of learning | small (1–2) by default; consistency needs growth |
| channel groups for the continuous part | structural | the emission's typed channel groups (CJ1 §1.1); nothing new |
| pooling classes for the atom | structural, argued | one per block family read causally (§1.3) |
| target type χ_b | structural (typing) | CJ4's provenance: is the block read as a cause by the act |
| exchangeability of δ in Ω̄_b, within a class | structural assumption, argued | §1.3; the one assumption |
| factor ½ in η^test | structural, argued | the midpoint of the admissible interval (0, 1/σ²); at σ² ≤ 1 it is CJ2's Rényi-2/Hellinger default |
| upper quantile level δ_D | hyperparameter of learning | replaces CJ2's concentration margin |
| hyperpriors on (a, σ²) (centred at white, unit) and on τ² | innate | τ²'s hyperprior sets the newborn's trust on unchecked causal directions; listed for the operator to see |
| a_c, σ²_c, τ²_f, δ_b, ageing rates q | learned | the tick |
| η_b, η^test, D̄, cap, φ_b, Murphy–Topel inflation | reads | computed, predictable |
| regress stop (𝔪 untempered) | structural, argued | §2.5 |

No constant names a situation.

---

## 9. Room for the operator's switches (neutral reading; none decided)

| Switch | Where this part leaves room |
|---|---|
| `seek.forecast` | On CJ5's kernel the separable "off" form's departure is unidentified. Its *width* is now the cap, learned through τ² across the class, and its *mean* is the innate zero of δ and of the kernel coefficients. CCJ3's neutral reading (score "off" on the identified part, report the kernel part as an interval) takes its interval from 𝔪. Which form, if any, is not decided |
| K4 readings | 𝔪's innovation sites per channel group are typed like any world-type site: under each reading the channels it masks do not write 𝔪 (under (iii) the shadow's innovations, or none, by the reading's cut placement). The atom's source is group 1 with the seed, valid under every reading. No reading is chosen |
| `mourn.drains` | In its neutral domain (every block and coefficient learned from him, at every level; CCJ3), the persistent biases δ_b of his-to-her blocks lie inside it, as do 𝔪's factors for channel groups that carry his signals. Any drain must take θ_b and δ_b together: draining θ_b with δ_b kept would re-book the bias into the other group's estimate (the analogue of CCJ3's CJ5-S1). Not decided |
| `own.time` | Whether 𝔪 ages during her absence is a question about a world-caused group (her model's fit to the world can change while she is away) and belongs to the world-time clock, ζ learned from returns. Whether self-caused groups' misfit ages is the switch's |
| L25, `play.his_response` | Value of information about 𝔪 itself (learning τ² requires acts that over-identify) exists only through the need's curvature and is zero at satiation under CK4's gate; its weight is CK4's object |
| erase-or-overlay (recorded question) | 𝔪 moves the derived line through η^test and 𝒟 (§3.2). The lever that keeps the question open is CK2's |
| `detach`, `hostile.binds`, L27, `protest.valued`, `ache.ages` | No term here touches them. 𝔪 has no signed preference and values nothing of his |

---

## 10. Ablations derived from the equations (Principle 5)

| Remove | Predicted change |
|---|---|
| the atom (τ² ≡ 0) | certainty on unchecked causal directions grows without bound from her model's score (CJ5's τ² ≡ 0 case) |
| persistence of δ (one δ per window) | the cap disappears; kernel precision grows linearly in windows (M3(c)) |
| the continuous part's serial terms (a ≡ 0) | η falls to 1/σ² instead of 1/φ: over-crediting of blocks fed by streams with runs of errors; runs counted as change evidence beyond what her error history predicts (μ_s ≡ 0) |
| tie of η^test to σ² (CJ2's fixed ½) | D̄ = ∞ whenever σ² ≥ 2; no structure can commit on that head (M1) |
| freezing per cell | a real change partly inflates its own margin (bounded by M4); the false-commit bound loses its path-mixture step (M5's remark) |
| misfit edit in the grammar | a misfit rise after a cell's start falls outside the null; false content commits until 𝔪 catches up (CJ2's stated weakest point returns) |
| channel-group lift of φ (one φ per block) | blocks learned from well-fit streams are tempered for misfit elsewhere |
| prequential typing of 𝔪's sites (replay rewrites them) | misfit understated after replay; η drifts toward 1; commits come early |
| target type (χ ≡ 1 everywhere) | every predictive block is capped: her body laws stop sharpening after ~1/τ² units |
| target type (χ ≡ 0 everywhere) | CJ5's (B, G) loses its bias term: τ² ≡ 0 on causal reads |

---

## 11. Cost (estimates, not measurements)

Per tick per channel group: one NIG update of size L_m + 1, O(d_c(L_m + 1)²). Per tick per test cell: D̄_s is a sum of d_o closed forms, with parameters frozen per cell (a few scalars stored per cell, inside the array's existing cell factor). Per window per interventional block: the site in (θ_b, δ_b) doubles that block's site dimension, and one Schur complement removes δ at read. Per class: one IG update. Per block: the channel-group information split Ī_{b,c} is a by-product of the condition (per-group sums of Z_{J,b}ᵀS⁻¹Z_{J,b}) and one generalised eigenvalue gives φ_b. Cheaper than CJ1's per-window sample sandwich for large blocks, because no p × p sample V̂ is formed.

---

## 12. Failure modes and weaknesses (weakest first)

1. **Weakest: the certificate is relative to the misfit family.** D̄ bounds the Rényi divergence for one-step laws that are Gaussian with 𝔪's mean and variance. A world whose errors are heavy-tailed or skewed at fixed variance is outside the class, and Prop. M5 does not cover it. CJ2's "any law within D̄" is narrowed to this family. The extension (a Student-t scale mixture as 𝔪's innovation family, D̄ by numerical Rényi divergence) is stated, not done.
2. **Exchangeability of the atom** across blocks and directions of a class (§1.3). If her model's persistent bias concentrates exactly where no act can check it, τ² learned elsewhere understates it. Nothing internal can detect this (M6(b)), so it is a limit of the operation, not a defect of the design.
3. **The lift of φ to blocks assumes tangents slowly varying** against the misfit's correlation length. When a block's tangent changes fast (switching configurations), the block's true long-run score variance is not Σ_cφ_cĪ_{b,c}, and η_b is off by the cross-spectral term.
4. **Shared zero lag.** 𝔪 and the noise and drift blocks read the same zero-lag innovation moment. While R is still learning, σ² absorbs R's error, which then partly lowers η on blocks fed by that stream. The interaction resolves as R concentrates, and it is named, not removed.
5. **Newborn dependence.** Until her acts over-identify in a class, τ² is its hyperprior (M6(c)), and it sets the cap and the kernel interval for her causal reads: the commensurate-prior sensitivity Hobbs et al. note.
6. **The misfit-edit cell is a learning null** (M5); its validity needs CK2.
7. **Cost of persistent δ** doubles site dimension for interventional blocks; low-rank δ (on the kernel and a few identified directions) is the economy, not shown.

---

## 13. Checks (/tmp/claude-0/ck3/checks.py and c1.py; equations only)

| Id | What | Result |
|---|---|---|
| C1 | Gaussian Rényi closed form vs quadrature; finiteness boundary | six cases agree to 10⁻⁶; at σ² = 3 the boundary is η = 1/3 (σ²_α = 0.143, 0.0015, −0.030, −0.333 at η = 0.30, 0.333, 0.34, 0.40) |
| C2 | D_α(𝒩(0, 1 + ε) ‖ 𝒩(0, 1)) ≈ (α/4)ε² at α = 2 | 0.0012516 / 0.00125; 0.005025 / 0.005; 0.0204 / 0.0200 |
| C3 | (V)'s effective sample size vs Miller–Dunson nζ_n | identical: 0.976, 8.0, 28.57, 39.84 at α = 40 |
| C4 | AR(1) misfit: Var(Σ)/n vs φ = (1 + ρ)/(1 − ρ) | ρ = 0.5: 2.60, 2.96, 3.00 → 3; ρ = 0.999: 9.97, 96.7, 736 (≈ n: the atom regime within the horizon) |
| C5 | persistent vs per-window δ | 25.1, 45.6, 49.6, 50.05 → cap 50.1; per-window 25.1, 250, 2500, 25000 |
| C6 | stationary capped precision under variance-only ageing | iteration = formula Λ⁰ + 1/(τ² + q/i) to 10⁻¹⁰ (33.433, 47.719, 45.555) |
| C7 | M1(b) algebra: α < σ²/(σ² − 1) ⇔ η < 1/σ² | by hand; consistent with C1's boundary |

---

## 14. Sources

Read in the original this round: Miller and Dunson, JASA 114(527), 2019 (arXiv 1506.06101), §3, eq. (3.4).

From the line's designs and critiques: CJ1 (§2.1–2.2, J2–J4, J7, §5, §10); CJ2 (§3.3–3.5, Props 2–4, 7, §14); CJ5 (in full); CJ4's seed as reported by CCJ1 and CCJ2; CJ6's variance-only drift as reported by CCJ1 X3; CCJ1, CCJ2, CCJ3 as cited.

From prior reading or the record, not re-read: Box 1980 (JRSS A 143); Wedderburn 1974; McCullagh and Nelder 1989; Kish 1965; Kolmogorov 1941; Berk 1974 (Ann. Stat. 2); Newey and West 1987; Mehra 1970, 1972; Särkkä and Nummenmaa 2009; Patterson and Thompson 1971; Dempster, Laird and Rubin 1977; Grünwald 2012; Grünwald and van Ommen 2017; Bissiri, Holmes and Walker 2016; Holmes and Walker 2017; Lyddon, Holmes and Walker 2019; Syring and Martin 2019; Wu and Martin 2023; Ibrahim and Chen 2000; Friel and Pettitt 2008; Hobbs, Carlin, Mandrekar and Sargent 2011; Hobbs, Sargent and Carlin 2012; Conley, Hansen and Rossi 2012; Kallus, Puli and Shalit 2018; Dey, Martin and Williams (arXiv 2402.00202); Gil, Alajaji and Linder 2013; van Erven and Harremoës 2014; Kulhavý and Kraus 1996; Yu and Dayan 2005; Feldman and Friston 2010; Mathys et al. 2011; Murphy and Topel 1985; Dawid 1984.

---

## Hand-back

- **The operation in one sentence:** her own model's misfit is one persistent learned block of the carried family, a spectral measure of how her model's whitened moments depart from the world's. Its density at zero tempers every block's learning (η = 1/φ), its one-step law sets the structural test's temper and Rényi margin (η^test = ½(1 ∧ 1/σ²), finite by construction), and its atom at zero, a persistent bias learned only from her own instrumented acts, caps lifelong certainty on every causal direction her acts cannot check. Every block is written by CJ5's two-group loss with this block as the bias prior.
- **What is new:** the three currencies as three functionals of one measure; the finiteness condition η^test < 1/σ²; one variance function φn + χτ²n² whose two regimes are SafeBayes-type tempering and Miller–Dunson coarsening, chosen per block by its target type; the result that the persistent part of model misfit is learnable only from her own exogenous acts; misfit as an editable coordinate group preceding content edits, with a per-cell frozen temper.
- **Objections:** CCJ1 CJ5-S1 repaired (persistent δ; lifelong cap, stationary under ageing; C5, C6); CCJ1 CJ2-m2 and m5 repaired (closed-form Rényi from the shared block); CJ2's own weakest point repaired (per-tick misfit, misfit edits, frozen tempers); the seed adopted for CCJ1 CJ5-S2 and CCJ2 CJ5-S3; CCJ2's prior work cited and narrowed; CCJ3 CJ5-S2 narrowed (the width is learned, the mean stays innate, the placement stays the operator's); the learning null left to CK2 with its interface stated.
- **Unity:** 0 rules and 0 kinds added; 2 write rules and 2 kinds of state kept; three misfit devices and CJ1's structural temperature classes removed.
- **Weakest point:** D̄ certifies only against misfit within the block's Gaussian family, and the atom's reach to unchecked directions rests on one exchangeability assumption that nothing internal can test.
