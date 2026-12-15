# DI3: Anchored keys on a drifting code. Her model never stops moving, because HM's tempered steps keep a nonzero spread (SA″). So every coordinate the line stores goes stale. The line drifts in three ways: along gauge directions that no prediction can see, along sloppy directions inside her own uncertainty, and along stiff directions where real learning happens. Nothing durable may hold a coordinate. What lasts is the record: short symbol words around each filed site, together with counts, masses and times, none of which drift. Every key, centre, morph and reader input is then a lazy evaluation of the current model on that record, cached with a bounded staleness. The cache is refreshed on the need-free tape, at a rate derived from the drift the commit measures. The meaning of places and memories survives any change of the model, including a change of model class. What is lost is listed and priced, and each loss sits at a switch's place without being decided.

**The core, in one paragraph.** Write ϑ_k for the need-free model after commit k, and Z(η; ϑ, T) for DH2's coordinate on the fixed tests T. The line as written stores coordinates: DH2's entry morphs m̄_i, the centres ẑ_c of 𝒬's leaves, the filed filter states η_s from which per-point morphs are computed, and the sufficient statistics of every block whose input is z. Under HM, ϑ_k keeps moving. Its stationary law is spread by γ̄Σ_θ, with AΣ_θ + Σ_θAᵀ + Σ_noise = 0 (DH1, SA″(b)), and it diffuses along neutral directions (SA″(c)). This design shows four things.
- **(DRIFT)** In the commit's information form, the spread on identified directions is ½ of the tempered posterior covariance, γ̄/(2 − γ̄)·(mF)⁻¹ (check C1). So the code moves exactly as far as her own uncertainty allows. Each commit moves a coordinate by d_z ≈ γ̄·Var_post(z), and directions her record pins often move least.
- **(GAUGE)** z is exactly invariant along the gauge orbit, which is the presentation group of M_ϑ. Any stored filter state is not (check C2: 0.28 error after one gauge move). So DH2's "per-point morphs computed from the model at each filed η" read a solver artefact as soon as the gauge moves. This is a defect of the line as written, and it is repaired here.
- **(ANCHOR)** Each filed site s keeps an **anchor word** 𝔞_s: its last H symbol pairs and its next L. Its coordinate in the current code is κ_s(ϑ) := Z(F_ϑ^{(H)}(η°_ϑ; 𝔞_s⁻); ϑ, T). This is within L_Z·diam·τ^H of what re-filtering her whole past would give (check C3), and it is exactly gauge-invariant.
- **(REFRESH)** Cached evaluations are refreshed by tape draws at the smallest rate that keeps the mean-square staleness at or below ε_A²:
  ρ* = max(0, γ̄(2v_z − ε_A²)/(2v_zγ̄ + ε_A²(1 − γ̄))) ≈ d_z/ε_A² − γ̄ (check C4).
  It is estimated from the refreshes themselves.

Every reader of z is fitted on re-keyed coordinates. Fitting on stale ones would attenuate its slopes by Var(z)/(Var(z) + staleness), the errors-in-variables bias (check C5), and that would flatten her responses over a life. Places become sets of moments, not points of a code. KEEP's tests run on re-keyed morphs, and the anchors' future words make CCDH1's realised causal likelihood ratio computable in the current code.

**Count: 2 write rules, 2 kinds of state.** The tick writes anchor words at filing, which is part of filing. The commit adds the refresh and fits readers on refreshed coordinates. Anchors and their reservoirs are kind 2 for store entries and kind 1 for 𝒬's leaves. Cached evaluations are caches of those fields, not a new kind. **What changes in the line:** no durable field holds a gauge-variant coordinate (Clause GI). DH2's m̄_i and ẑ_c become anchored caches, and stored η_s is removed.

Designer DI3, round DI (a widening round at half pace), 2026-12-15. Slot (00-brief.md, DI3 row): *representational drift (new). Stable places and memory on a drifting code. How her places, keys and slow structure stay meaningful while the coordinates that carry them keep moving; what is invariant, what is re-learned, what is lost. Nothing named.* CCDH1 §7's proposal for this slot is taken as its fuller statement: *what stays fixed while her presentation drifts under HM±'s nonzero steps: a readout-invariant subspace, and the drift that SA″'s stationary spread implies. How DH2's z, as a presentation-invariant coordinate, keeps the store's keys valid under drift. Typed against `mourn.drains` and ϑ_N, none decided.*

**Read (binding).**
- Round DI's 00-brief.md; problem-core-operation.md; brief.md's Principles.
- report.md: the summary after round DH, and Report 110.
- Round DH: DH2 in full; DH1 §§0–1 and 8–9; DH3's head and §§0–1; critic-CCDH1 §§2–3, 5 and 7; critic-CCDH2 §§3, 8 and 9.
- **Ripgrep of the record for prior forms of what I propose:**
  - CK5 §3.5 ("stale keys": the error is bounded by the Fisher–Rao length travelled since the last replay, and is reset by replay);
  - CCK1 m4 (stale keys are store entries written by replay);
  - CR2 §7.4 (keys transported under an affine chart change; otherwise recomputed from stored raw samples);
  - CCDA1 (re-key at commits from a stored argument, with a version stamp).

  §9.1 says exactly what is new against them.

**Independence.** I opened no other round-DI design.

**Primary sources checked this session** (web search, abstracts, open full text where reachable; nothing downloaded except a text extraction of one open-access review into my own /tmp folder):
- **Ziv, Burns, Cocker, Hamel, Ghosh, Kitch, El Gamal and Schnitzer (2013),** "Long-term dynamics of CA1 hippocampal place codes", *Nat. Neurosci.* 16: 264–266. Mice on a familiar track were imaged over 45 days, with 515–1040 cells per mouse.
  - Only about 15–25 % of cells are shared between the place codes of any two sessions.
  - Shared cells keep their place fields.
  - The ensemble code still represents space over weeks.
- **Driscoll, Pettit, Minderer, Chettih and Harvey (2017),** "Dynamic reorganization of neuronal activity patterns in parietal cortex", *Cell* 170: 986–999. In posterior parietal cortex, the neurons informative about task features changed across days. Population activity kept statistically similar properties and stable information for over a week. Newly learned associations used the same neurons without greatly changing the rate of change.
- **Rule, O'Leary and Harvey (2019),** "Causes and consequences of representational drift", *Curr. Opin. Neurobiol.* 58: 141–147. Full text read.
  - Degeneracy: high-dimensional codes of low-dimensional tasks.
  - The null space ("if the dimensionality of population activity is much higher than the dimensionality of the task, even random drift will lie mostly within this 'null space'").
  - Drift as ongoing learning: to protect old associations from new ones, "the brain may need to re-encode them".
  - Corrective action is needed on long timescales, through external feedback, off-line rehearsal, reactivation, or internal error signals between regions.
- **Rule, Loback, Raman, Driscoll, Harvey and O'Leary (2020),** "Stable task information from an unstable neural population", *eLife* 9: e51121.
  - Drift is constrained far above chance.
  - **But a significant component of drift continually degrades a fixed readout,** so drift is not confined to a null coding space.
  - The plasticity needed to compensate is within physiological bounds, and a local rule achieves it.
- **Rule and O'Leary (2022),** "Self-healing codes: how stable neural populations can track continually reconfiguring neural representations", *PNAS* 119(7): e2106692119. Full text read through PMC.
  - The encoding weights drift as a discrete Ornstein–Uhlenbeck process, u_{d+1} = √(1−α)u_d + √α ξ, which keeps population statistics while identities wander.
  - The readout rule is Hebbian with homeostatic gain, Δw ∝ δ̃[⟨xyᵀ⟩ − cw] − ρw. It equals a regularised least-squares re-fit that uses the readout's own output as teacher.
  - A fixed internal predictive model (A_p, or a learned map A_r) corrects drift along the coding manifold.
  - **Stated limits:**
    - Hebbian homeostasis alone eventually "forgets the initial tuning";
    - large readout drift destabilises it;
    - continuous symmetries let the code rotate diffusively;
    - internal models must be reactivated periodically.
- **Qin, Farashahi, Lipshutz, Sengupta, Chklovskii and Pehlevan (2023),** "Coordinated drift of receptive fields in Hebbian/anti-Hebbian network models during noisy representation learning", *Nat. Neurosci.* 26: 339–349 (record and preprint summary).
  - The representational objective (similarity matching) has a degenerate solution space.
  - Noisy synaptic updates explore it, so receptive fields perform a coordinated random walk. Its effective diffusion constant depends on learning rate, noise amplitude and input statistics.
  - Representational similarity is preserved throughout.
- **Pashakhanloo and Koulakov (2023),** "Stochastic gradient descent-induced drift of representation in a two-layer neural network", ICML (arXiv 2302.02563; abstract).
  - Learning dynamics split into a component normal to the minimum-loss manifold (a finite-variance fluctuation) and a tangent component (diffusion on the manifold).
  - **More frequently presented stimuli drift more slowly.**
- **Masset, Qin and Zavatone-Veth (2022),** "Drifting neuronal representations: bug or feature?", *Biol. Cybern.* 116: 253–266 (record only). The brief names this paper as by Masset, Qin and Pehlevan. Its catalogue entry lists Zavatone-Veth as third author, so I credit it that way.
- **Gallego, Perich, Chowdhury, Solla and Miller (2020),** "Long-term stability of cortical population dynamics underlying consistent behavior", *Nat. Neurosci.* 23: 260–270. Latent dynamics in PMd, M1 and S1 stay stable for up to two years while recorded neurons turn over. Changes in the recordings may be "a different projection of the true stable dynamics onto a new embedding neural space".
- **Rokni, Richardson, Bizzi and Seung (2007),** "Motor learning with unstable neural representations", *Neuron* 54: 653–666. In a redundant network, the random component of synaptic change wanders among configurations with the same behaviour. Tuning drifts in familiar tasks, and drift accompanies systematic shifts during learning.
- **Kossio, Goedeke, Klos and Memmesheimer (2021),** "Drifting assemblies for persistent memory: neuron transitions and unsupervised compensation", *PNAS* 118(46). Assemblies are ever and completely changing. Activity-dependent and homeostatic plasticity keep the structure, so inputs, outputs and assemblies stay consistent.
- **van der Veldt, van de Ven, Moorman and Etter (2025),** "Learning continually with representational drift", arXiv 2512.22045 (abstract).
  - Drift is compatible only with continual-learning methods that do not explicitly block parameter change.
  - It is likely a by-product of incremental learning rather than its solution.

**Prior reading, not re-checked:**
- Ajemian, D'Ausilio, Moorman and Bizzi 2013 (*PNAS*, hyperplastic noisy networks);
- Mongillo, Rumpel and Loewenstein 2017 (synaptic volatility);
- Degenhart et al. 2020 (BCI stabilisation by manifold alignment);
- Kriegeskorte, Mur and Bandettini 2008 (RSA);
- Gutenkunst et al. 2007 (sloppy parameter sensitivities);
- Jaeger 2000 (OOMs are equivalent up to similarity transforms);
- Kirkpatrick et al. 2017 (EWC) and Zenke, Poole and Ganguli 2017 (SI), in the record as research/ewc-si-2017-weight-importance.md;
- Schwarz et al. 2018 (online EWC);
- Rolnick et al. 2019 and van de Ven et al. 2020 (replay), in the record;
- Teyler and Rudy 2007 (hippocampal indexing), in the record;
- Guu et al. 2020 (REALM, asynchronous index refresh);
- Vitter 1985 and Efraimidis–Spirakis 2006 (reservoir sampling, weighted);
- Fuller 1987 (errors in variables);
- Tulving and Pearlstone 1966 (available but inaccessible);
- Kushner–Yin, as used by DH1.

**No validation.** I ran no simulation, scripted partner, gate or benchmark. Five equation checks are in /tmp/claude-0/DI3/checks.py, with output in checks.out (§13). Each evaluates an identity or a bound on fixed or random numbers. None models her, another party or a situation.

**Words.**
- **Code:** the map from her record to coordinates, which is (F_ϑ, Z(·; ϑ, T)).
- **Drift:** any change of the code between commits.
- **Anchor word 𝔞_s:** the symbol pairs (ū, ō) filed around site s, as classes of the commit's fixed dictionaries.
- **Anchored evaluation:** a coordinate computed from an anchor under the current ϑ.
- **Cache:** an anchored evaluation computed at an earlier commit, with its version stamp.
- **Refresh:** recomputing a cache under the current ϑ.

---

## 0. What the field says, and what it maps to in the line

| Field finding | Source | In the line |
|---|---|---|
| Single units turn over while behaviour and population information stay | Ziv 2013; Driscoll 2017; Gallego 2020 | ϑ's raw coordinates and η move; her act reads z, and z's information is kept |
| Drift lives on a degenerate set of equally good solutions, explored by noisy updates | Rokni 2007; Qin 2023 | **gauge** directions of M_ϑ (an exact symmetry) and **sloppy** directions (near-flat), explored by HM's tempered steps (SA″(c)) |
| The normal component fluctuates with finite variance; the tangent component diffuses; frequent stimuli drift less | Pashakhanloo–Koulakov 2023 | Prop. DRIFT: Fisher-shaped spread; directions her record pins often drift least |
| Similarity between representations is preserved | Qin 2023; Gallego 2020 | z is pointwise gauge-invariant, which is stronger than preserving a Gram matrix |
| Part of drift degrades any fixed readout | Rule et al. 2020 | sloppy and stiff drift move z; **no reader is fixed**, and every reader is fitted on re-keyed coordinates |
| Readouts track by self-supervised re-fitting against a stable internal model | Rule–O'Leary 2022 | the stable thing is the **record**, not an internal model; readers re-fit on the record's re-evaluation |
| Old associations may need re-encoding; rehearsal and reactivation correct drift | Rule–O'Leary–Harvey 2019 | **refresh**: re-evaluating anchors at the commit, at a derived rate |
| Drift is a by-product of learning that does not block parameter change | van der Veldt et al. 2025 | HM never locks in (DH1 §1.3), so drift is the visible face of tempering |

The line is in exactly the regime where the field finds drift. A learner with a nonzero step and a degenerate parametrisation drifts. HM gives the nonzero step on purpose, and every latent-state model has a degenerate parametrisation. The question is therefore not whether her code drifts, but what may read it.

---

## 1. Objects

| Symbol | Shape | What | Kind / class |
|---|---|---|---|
| ϑ_k | parameter space Θ | the need-free model M_ϑ after commit k | kind 1 (existing) |
| G | group acting on Θ × H (H the filter-state space) | **gauge**: (ϑ, η) ↦ (g·ϑ, g·η) with P_{g·ϑ}(τ ‖ g·η) = P_ϑ(τ ‖ η) for every test τ. For a linear OOM/PSR of rank d it is GL(d) by similarity (Jaeger); for a nonlinear filter, reparametrisations of the hidden coordinates; for mixture units, permutations | structural (a property of the model class) |
| η°_ϑ | H | **reference start**: the fixed point of M_ϑ's belief recursion averaged under ν_∅ (the open-loop stationary belief) | derived; gauge-covariant, need-free |
| 𝔞_s = (𝔞_s⁻, 𝔞_s⁺) | (ū, ō)^H × (ū, ō)^L | anchor word of filed site s: H pairs before s, L pairs after it (L as DH2's test length) | written at filing (rule 1), completed L steps later |
| t_s, W_s | ℝ, ℝ_{≥0} | filing time and DF4's one filing weight | existing |
| κ_s(ϑ) | ℝ^K | anchored evaluation: κ_s(ϑ) := Z(F_ϑ^{(H)}(η°_ϑ; 𝔞_s⁻); ϑ, T) | derived (never stored except as a cache) |
| 𝒜_i | multiset of ≤ R anchors with weights | **reservoir** of entry i (or leaf c): a W-weighted sample of its credited sites' anchors, drawn by the need-free tape | kind 2 for store entries; kind 1 for 𝒬's leaves |
| (m̃_i, k_i) | ℝ^K × ℕ | cache of entry i's centre m̄_i(ϑ) := Σ_{a∈𝒜_i} ω_a κ_a(ϑ)/Σ ω_a, with its version stamp k_i | cache of a kind-2 field |
| d̂_z | ℝ_{≥0} per block of tests | the measured per-commit drift of anchored evaluations | read, and the input to ρ |
| ε_A | ℝ_{>0} | refresh tolerance, in units of the key kernel's learned width | hyperparameter of learning (§6) |

**Normalised coordinates.** Following CCDH1 m2 on DH2, z is used in log form, normalised per test: ζ_k := log z_k − E_{ν_∅}[log z_k]. Every norm below is in ζ. The ν_∅-mean is itself a gauge-invariant function of ϑ. It moves with ϑ, and that movement is part of the drift d_z.

---

## 2. The drift the line already has

### 2.1 Prop. DRIFT (how far the code moves, and where)

Take one block in the commit's information form, the form HM writes (DH1 §1.1). Near a stable zero θ* of the mean field, each commit is

  θ_{k+1} = θ_k + γ̄ F⁻¹ ŝ_k,  Cov(ŝ_k) = F/m,

where ŝ is the score of the commit's m filed data and F is the per-datum Fisher information on the admitted law. Linearised, θ_{k+1} − θ* = (1 − γ̄)(θ_k − θ*) + γ̄ξ_k with Cov ξ = (mF)⁻¹. Then:
- **(a) Stationary spread.** Σ_θ = γ̄/(2 − γ̄)·(mF)⁻¹. The tempered posterior's covariance at the stationary count n_eff ≈ m/γ̄ is (n_eff F)⁻¹ = (γ̄/m)F⁻¹. So **Σ_θ = Σ_post/(2 − γ̄) ≈ ½Σ_post.** This is SA″(b)'s Lyapunov equation solved with A = −I and Σ_noise = (mF)⁻¹ (check C1: matrix case exact to 6·10⁻¹⁷). The code wanders inside her own uncertainty, and no further on identified directions.
- **(b) Per-commit drift.** At stationarity, E‖θ_{k+1} − θ_k‖²_M = 2γ̄·tr(MΣ_θ) for any metric M (check C1). For the coordinate of a fixed anchor, with Jacobian J_a = ∂κ_a/∂θ,

  d_z(a) := E‖κ_a(θ_{k+1}) − κ_a(θ_k)‖² ≈ 2γ̄·tr(J_aΣ_θJ_aᵀ) ≈ γ̄·Var_post(κ_a).   (D)

  Each commit moves a moment's coordinate by about γ̄ times the posterior predictive variance of that coordinate. The decorrelation time is 1/γ̄ ≈ T_b/Δτ commits. Over longer spans the displacement saturates at 2v_z(a) ≈ Var_post(κ_a).
- **(c) Where it is small.** F grows with the filed mass along a direction. So directions her record visits often have small Σ_θ and drift least. This is Pashakhanloo–Koulakov's "more frequently presented stimuli drift more slowly", derived from the line's own schedule.
- **(d) Gauge directions.** There F is singular: the likelihood is constant along G-orbits. A natural-gradient step (with a pseudo-inverse) has no first-order component along the orbit, because the per-datum score is orthogonal to the orbit's tangent. Finite steps, the orbit's curvature, EM restarts and warm starts still move ϑ along the orbit. **The size of that motion is a property of the solver, not of the data.** No restoring force acts on it, so it is unbounded over a life. This is Qin et al.'s rotational diffusion on the degenerate set, and Rule–O'Leary's "continuous symmetries let the code rotate diffusively".
- **(e) Sloppy directions.** These have small but nonzero F. Their spread is large, and their correlation time 1/(γ̄λ) is long relative to the commit, so on any horizon shorter than 1/(γ̄λ) they look diffusive. This is the component Rule et al. (2020) find degrading a fixed readout: it does change predictions, slightly.
- **(f) Stiff and real change.** If the world changes, θ* moves, and the code follows at rate γ̄. That is learning, not drift. Nothing below tries to separate it from drift, because no reader should care which it is: both are reasons for the current model to read the past differently.

**Hypotheses.** These are SA″'s, with a well-specified family, so that Cov(ŝ) = F/m. Under misspecification the noise covariance is the sandwich, J⁻¹KJ⁻¹ in place of F⁻¹ (White). Then (a) holds with the sandwich in place of Σ_post, and the "½ posterior" reading becomes a read: the ratio of the measured d̂_z to γ̄·Var_post(κ).

### 2.2 Prop. GAUGE (what z survives, and what a stored filter state does not)

- **(a)** For every g ∈ G, Z(g·η; g·ϑ, T) = Z(η; ϑ, T), and κ_s(g·ϑ) = κ_s(ϑ). The first is the definition of G. The second holds because the filter is gauge-covariant, F_{g·ϑ}(g·η, ·) = g·F_ϑ(η, ·), and the reference start is too, η°_{g·ϑ} = g·η°_ϑ.
- **(b)** A filter state stored at site s under ϑ_old and evaluated under g·ϑ_old gives Z(η_s; g·ϑ_old, T) = Z(g⁻¹·η_s; ϑ_old, T). That differs from z_s by the gauge move alone. Check C2: a linear OOM, one random similarity S, exact invariance of Oη, and an error of 0.28 for the stale η.
- **(c) Consequence for DH2 as written.** DH2 computes "per-point model morphs z_s" for split and merge tests "from the model at each filed η". If filed η's are stored, these morphs read the solver's gauge. Since the morphs decide KEEP's splits and merges, a solver artefact can then decide which distinctions a memory keeps. If DH2 meant re-filtering from the stored history instead, it needed the history, and that is this design's anchor. Either way the line must say what is stored. **Clause GI (adopted):** no durable field (kind 1 or kind 2) holds a gauge-variant coordinate, meaning η, a raw hidden-unit value, or a raw parameter coordinate used as an input. The live tick may use η_t inside the filter, as it does now, but nothing it files may be a value of η.

DH2's statement that z is "presentation-invariant" was true of z_t. It was not true of anything stored under an old presentation. That gap is the slot's question, and Clause GI with §3 closes it.

### 2.3 What drift does to the line as written (three effects, each measurable)

1. **Stale keys.** A key stored as a value at filing time is in that commit's code. Retrieval compares it with the live z_t, which is in the current code. The mismatch grows like k·d_z for k ≪ 1/γ̄, then saturates at 2v_z.
2. **Mixed-code statistics.** A tempered sufficient statistic Σ_s λ^{age_s} W_s T(z_s, ·), for any block whose input is z, sums coordinates from many codes. A reader fitted on it fits stale inputs. Its slopes are attenuated by the errors-in-variables factor
   Var(z)/(Var(z) + σ²_stale)
   (check C5: 2 → 1.60 at stale s.d. 0.5, and 2 → 1.00 at 1.0). Over a life, drift alone flattens her readers toward their means. This is a slow loss of responsiveness that no evidence chose.
3. **Gauge-read decisions:** §2.2(c).

---

## 3. The operation: anchored evaluation

### 3.1 The one rule

The line's state stores **no coordinate as a value**. It stores:
- the record: anchor words, filing times, filing weights, counts, masses, occurrence traces and tape draws;
- the current parameters ϑ_k.

Every coordinate used by any reader is an evaluation E(a; ϑ_k) of an anchor a under the current parameters. It is cached with a version stamp. A cache of age k − k_a is admissible only while its expected staleness is at most ε_A². The two existing write rules carry this as follows.

**Rule 1, the tick (filing).** At each filed site s:
- write 𝔞_s⁻, the last H symbol pairs, which the tick already holds in its rolling input;
- open 𝔞_s⁺, which is completed by the next L ticks;
- write t_s and W_s, as already done;
- cache κ_s(ϑ_k) := z_s, which is exact at filing, since the live filter at ϑ_k gives z_s up to τ^H (Prop. ANCHOR);
- offer the anchor to the reservoir of the entry that takes the site's credit, and of the leaf its pointer names (§3.4).

The tick's forward map is otherwise unchanged. Retrieval kernels compare z_t with cached keys.

**Rule 2, the commit.** After HM has moved every block (DH1 §1.1, DH3's HM±), the commit does four things.
1. **Refresh.** Recompute the caches of
   - every anchor touched by this commit (credited, merged, split, or in a training set refitted now), and
   - an independent tape-drawn fraction ρ_k of all other anchors.

   Stamp them k + 1.
2. **Measure.** d̂_z ← the tempered mean, over refreshed anchors, of ‖κ_a(ϑ_{k+1}) − cache_a‖²/age_a. This estimates (D) in the diffusive regime. The saturation level v̂_z is estimated in the same way from anchors with age > 1/γ̄.
3. **Set the rate** for the next commit from d̂_z and v̂_z by (RHO) in §3.3.
4. **Fit on refreshed coordinates.** Every learned block whose input is z, and every KEEP test, reads only refreshed evaluations (§3.5, §3.6).

**Composition over time.** The tick runs at the tape's rate, the commit at its own, and the refresh inside the commit. ϑ moves only by HM. The refresh never moves ϑ: it recomputes, and it learns nothing.

### 3.2 Prop. ANCHOR (a short word carries the current code)

Assume the line's contraction certificate: the belief recursion contracts in the Hilbert projective metric with coefficient τ < 1 per step (DH2 §5's τ, a property of the fitted model). Let z_s^full(ϑ) be the coordinate that re-filtering her entire past up to s under ϑ would give. Then

  ‖κ_s(ϑ) − z_s^full(ϑ)‖ ≤ L_Z(ϑ)·diam_H·τ(ϑ)^H,   (A)

where L_Z is Z's Lipschitz constant in η (finite, DH2 §3.2) and diam_H is the Hilbert diameter of the belief set.

*Argument.* Both recursions read the same last H symbols. They start from η°_ϑ and from the full past's belief at s − H, and Birkhoff contraction shrinks that distance by τ^H. ∎

Check C3, on a random four-state HMM filter: the error is 1.2·10⁻² at H = 2, 4.4·10⁻⁵ at H = 5, 3·10⁻¹⁰ at H = 10, and machine zero by H = 20. Two different starts give the same pattern.

**H is derived:** H(ϑ) := ⌈log(ε_A/(2 L_Z diam_H))/log τ(ϑ)⌉ + h_m, where h_m is a margin (§6). The anchor is stored at the H in force at filing. If τ later rises, so that the model's memory lengthens, an old anchor of length H_s carries error τ_new^{H_s}. That is a loss, priced in §4.3 (L2).

**The reference start η°_ϑ.** It is the open-loop stationary belief under ν_∅. That is need-free at every ϑ_N row (DH2 §1.3), gauge-covariant, and defined for any model in the class. A fixed vector in H would break gauge covariance. The live η_t would make κ depend on when the refresh runs.

### 3.3 Prop. REFRESH (the rate the drift requires)

Take one anchor whose coordinate follows the stationary drift of §2.1, approximately an Ornstein–Uhlenbeck process with stationary variance v and per-commit coefficient γ̄. Refresh it independently with probability ρ per commit. Its cache age a is geometric, P(a) = ρ(1 − ρ)^a, and E‖κ_now − cache‖² = 2v(1 − E(1 − γ̄)^a). Hence

  S(ρ) := E‖stale‖² = 2vγ̄(1 − ρ)/(ρ + γ̄ − ργ̄)   (check C4: exact to 6 digits at ρ = 0.01, 0.05, 0.2).

The smallest rate with S(ρ) ≤ ε_A² is

  ρ* = max(0, γ̄(2v − ε_A²)/(2vγ̄ + ε_A²(1 − γ̄))) ≈ max(0, d_z/ε_A² − γ̄),   (RHO)

with d_z = 2γ̄v (check C4: ρ* = 0.0566, against the approximation 0.06, and S(ρ*) = 0.5 = ε_A²).

What follows:
- **If 2v_z ≤ ε_A²,** no refresh is ever needed. The code can drift, but never further than the tolerance. This is the "null-space" regime of the field: high redundancy, small predictive uncertainty.
- **If d_z ≫ γ̄ε_A²,** the refresh must run at about d_z/ε_A² per commit. By (D) that is γ̄·Var_post(κ)/ε_A². **The refresh rate is set by the same learned T_b that sets the drift and, in DH1 §4.2, curiosity's long-run intake.** Blocks whose world changes fast are refreshed often. Stationary blocks rarely need it.
- **Gauge drift costs no refresh,** because κ is invariant to it. Only the predictive (sloppy and stiff) part of the drift enters d_z. This is the precise sense in which the gauge orbit is the code's null space: not a subspace of a fixed readout's input, but the whole orbit, at any distance.
- The rate is computed per block of tests, or per store partition, with d̂_z and v̂_z from §3.1's measurement. A small floor ρ_min keeps the estimator fed (§6).

**Why a tape draw and not a priority.** A refresh order that read a gate would let need decide which memories stay findable. That writes need into the store's addressing, against the site rule ("need may choose what a memory sees, never how it counts"). The tape draw reads nothing. Use-prioritised and need-prioritised orders are written as rows in §11, and neither is chosen.

### 3.4 Entries and leaves hold reservoirs, not centres

DH2's entry statistic m̄_i (the mean of z_s over credited sites) and 𝒬's leaf centre ẑ_c are coordinates, so under Clause GI they cannot be stored as values. Each becomes a reservoir of anchors and a cache.
- **Reservoir.** 𝒜_i holds at most R anchors. They are drawn by weighted reservoir sampling with keys from the need-free tape, with weights W_s (Efraimidis–Spirakis's A-ES, prior reading). So each credited site is in 𝒜_i with probability proportional to its filing weight, up to the cap.
- **Centre.** m̄_i(ϑ) := Σ_{a∈𝒜_i} ω_a κ_a(ϑ)/Σ_{a∈𝒜_i} ω_a is a ratio estimate of the W-weighted mean over all credited sites, *in the current code*. Its variance, tr Cov_i(κ)/R_eff, is a read.
- **Counts do not drift.** n_i, DE5's traces h, masses G, branching counts c and the occurrence state are sums of record quantities. They never enter a coordinate and are never refreshed.
- **Merge** (KEEP): the reservoir of the merged entry is a W-weighted tape resample of 𝒜_i ∪ 𝒜_j down to R. Measures add, as in DH2.
- **Split** (KEEP, or 𝒬's sufficiency or determinisation move): the groups are defined on anchors, so each child takes the anchors of its own group, and its centre is exact for that group in the current code. A group with no anchor in the reservoir cannot be split off. That is loss L1 (§4.3).

**Places are sets of moments, not points of a code.** A leaf c of 𝒬 is identified by its filed visits, of which the reservoir is a sample. It is not identified by its centre. A commit that moves the code moves every centre and changes no leaf's identity. Leaves change only through 𝒬's own moves, and those read refreshed morphs. So **a place persists across any drift, and across a change of model class, as long as the record's moments that form it stay predictively alike under the current model.** That is what makes a place the same object to anything above the state that may one day name it (DH2 §3.4), with nothing returning (Clause BAR unchanged).

### 3.5 KEEP and 𝒬 in the current code, and CCDH1 S1's repair made computable

- KEEP's price and 𝒬's tests read κ_a(ϑ_{k+1}) for a ∈ 𝒜_i ∪ 𝒜_j, refreshed at this commit (all touched anchors are refreshed). No stored η is read (Clause GI).
- **The realised causal LLR.** CCDH1 S1 asked that splits and merges be priced by the realised causally conditioned log-likelihood ratio over the filed sites' own outcomes,

    Λ(a, b) = Σ_{s} log [ P_ϑ(𝔞_s⁺ outputs ‖ 𝔞_s⁺ inputs; group morph) / P_ϑ(𝔞_s⁺ outputs ‖ 𝔞_s⁺ inputs; pooled morph) ].

  It needs each site's next L outputs and inputs, which is exactly 𝔞_s⁺. Anchors make Λ computable at every commit, under the current ϑ, on the reservoir, with the reservoir's inclusion weights as a Horvitz–Thompson correction. The G-statistic identity then applies to realised outcomes, as CCDH1 asked. DH2's PRICE under ν_∅ stays as Λ's forecast, a read.
- **New tests for old moments.** DH2 appends test coordinates when the dictionary grows, and never moves existing ones. Under anchors, old entries get the new coordinates too, by evaluation. Under stored values they could not.

### 3.6 Readers fitted in the current code

Every learned block whose input includes z is a **reader**: the habit's features, the store's key footprints, any valence or arousal readout (Principle 2, under CCDH2 S1's repair: z only), and Ω's and the gates' z-inputs where the line has them. Its sufficient statistic is a sum over filed sites, χ = Σ_s λ^{age_s} W_s T(z_s, y_s), where y_s is the reader's target, which is a record quantity.
- **(R-anch, reference).** χ is kept in two parts:
  - the part that does not depend on z (counts, and target-only moments) is kept as a running value;
  - the z-dependent part is re-evaluated at each commit from the reservoirs' anchors, as Σ_{a} (mass-share weights)·λ^{age_a}W_a T(κ_a(ϑ_{k+1}), y_a).

  The tempering weights λ^{age} are record quantities, so HM's clocks carry over unchanged. Its cost is §8's. Its sampling variance is a read.
- **(R-stat, row).** χ is kept in mixed code, as now. Its attenuation is bounded: tempering forgets beyond about T_b, and over T_b the code moves by at most about 2v_z. So σ²_stale ≤ 2v_z ≈ Var_post(z), and slopes shrink by at most Var(z)/(Var(z) + Var_post(z)). **The blur of a mixed-code reader is at most her own predictive uncertainty about the coordinate.** That is harmless where the record pins the code and large where it does not. Read: the gap between the R-stat and R-anch fits on the reservoir.

Readers whose statistics are sums of record-only quantities, such as DE5's occurrence posteriors and HM's share counts, are untouched.

---

## 4. What is invariant, what is re-learned, what is lost

### 4.1 The table

| Object | Under gauge drift | Under sloppy and stiff drift | Under a change of model class | How it is kept |
|---|---|---|---|---|
| The record: anchor words, t_s, W_s, counts, masses, traces, tape | invariant | invariant | invariant | it is the record |
| z_t, κ_s(ϑ), test probabilities, JS between morphs | **invariant** (GAUGE) | moves by (D), saturating at Var_post | re-evaluated in the new class | anchored evaluation |
| Relational geometry: the matrix JS(κ_i, κ_j) over entries; Π; Λ | invariant | moves within uncertainty | re-evaluated | the same |
| Places (𝒬's leaves) and entries, as sets of moments | invariant | invariant in identity; centres re-evaluated; membership changes only by KEEP or 𝒬 moves on refreshed morphs | invariant in identity | reservoirs |
| η, raw hidden units, raw ϑ coordinates | move without bound | move | meaningless | never stored (Clause GI) |
| Cached keys and centres | invariant | stale, ≤ ε_A² in mean square | stale until refreshed (a full refresh, §8) | refresh at ρ* |
| Readers' z-dependent statistics | invariant | re-learned on refreshed coordinates (R-anch) or blurred ≤ Var_post (R-stat) | refitted | §3.6 |
| The act as a function of her record, 𝒜(w) := g_φ(Z(F_ϑ(w))) | invariant | Prop. COMPOSITE | Prop. COMPOSITE | readers re-fitted |

### 4.2 Prop. COMPOSITE (what behaviour keeps while the code moves)

Fix a reader family {g_φ}, fitted at each commit by its objective on targets y_s that are record quantities. Suppose the code moves from Z_k to Z_{k+1}, and on the filed support S the change is a bijection ψ = Z_{k+1}∘Z_k⁻¹ that the family can absorb, that is, {g_φ∘ψ⁻¹} = {g_φ} locally. Then the fitted composite on S is unchanged: g_{φ_{k+1}}∘Z_{k+1} = g_{φ_k}∘Z_k on S, up to the reader's own HM step.

*Argument.* The objective is a function of (g∘Z)(w_s) and y_s on S. Its minimiser over composites is the same set of functions of w on S whenever the reachable composites are the same set. ∎

**What this means.** Behaviour on the support stays as it was under any absorbable recoding, without any fixed readout and without the drift being confined to a null space. Rule et al. (2020) found it is not so confined, and this design does not need it to be. Three things break COMPOSITE, and each is a read:
- **Non-absorbable recoding.** The family cannot represent g∘ψ⁻¹; for example, a linear reader faced with a nonlinear ψ. *Read:* the refit's residual against the previous composite on the reservoir.
- **Off-support moments.** COMPOSITE says nothing off S. Where her record is thin, the composite after a recoding is a new extrapolation. *Read:* the composite's change on tape-drawn ν_∅ words outside S.
- **Real change.** If ψ is not a bijection (the model now separates or merges what it did not), the composite changes. That is learning, and it is what the commit is for.

**The readout-null fraction, as a read only.** For a fixed reader, the share of a commit's z-drift in ker ∂g/∂z is ‖P_ker δz‖²/‖δz‖². This is Rule et al.'s analysis carried into the line. It is reported per commit and steers nothing, because no reader is fixed.

### 4.3 What is lost (each loss named, with its price or read)

- **L1. Reservoir loss.** A group of credited sites with weight share w_g has no anchor in an R-reservoir with probability about (1 − w_g)^R. A later split cannot recover it: the distinction is gone, though the group's counts survive in the merged totals. **Low-mass groups are lost first.** That is the same direction as KEEP's low-mass merges (CCDH2 S2). Its rows are in §11.
- **L2. Anchor deficit.** If the model's memory lengthens (τ rises), an old anchor of length H_s carries error L_Z·diam·τ_new^{H_s}. Old moments can then be read only with the context they were filed with. **The past is understood at most as deeply as it was recorded.** *Read:* the share of anchors with τ_now^{H_s} > ε_A/(2L_Z diam). *Row:* file a margin h_m beyond the current H. It costs storage and guards against later lengthening.
- **L3. Re-description.** κ_s(ϑ_now) is what the present model reads in that word. What the model of that time read in it is not kept. A moment's meaning is always the present's reading of what was recorded. That is not a loss of the record. It is a loss of the old reading, and it belongs beside erasing-or-overlaying and the singular-evening question (§11). *Row V-keep:* also keep κ_s(ϑ_{k_s}) at filing as a read under Clause BAR, which no reader or price uses.
- **L4. Staleness between refreshes.** Up to ε_A² in mean square, by (RHO). This is retrieval error, not content loss. It is Tulving's "available but not accessible", bounded.
- **L5. Gauge-variant information,** that is, anything the solver's gauge carried. It never carried information (§2.1(d)), so nothing is lost.

**What is not lost:** any distinction the reservoir keeps an anchor for, under any change of model. Counts and histories. And, against DH2 as written, any new test coordinate for an old moment.

---

## 5. Drift, forgetting and the need-free claims

### 5.1 Four things that look like forgetting, kept apart

| | What happens | Information lost? | Price | Set by |
|---|---|---|---|---|
| **Drift** | the code moves | none (anchored) | 0 | γ̄, F: learned |
| **Staleness** | a cache lags | none; retrieval error ≤ ε_A | refresh cost | ρ*, derived |
| **Merge** (KEEP) | a distinction pooled | yes | n·JS (DH2), or Λ (CCDH1 S1) | evidence |
| **Reservoir loss** (L1) and **anchor deficit** (L2) | anchors absent or short | yes | read only | R, h_m: rows |

The field often asks whether drift *is* forgetting (Rule–O'Leary 2022: Hebbian homeostasis alone "forgets the initial tuning"). In this design it is not. Drift is tempering made visible. By (D) its size is the tempered posterior's width, so it removes exactly what tempering already removes, which DH1 §4.2 shows equals curiosity's long-run intake. What drift cannot do here is make a moment unreadable, because the moment is the record and the reading is current.

### 5.2 Need-free claims, per ϑ_N row

| Object | twin only | tape-drawn | all lived | Route |
|---|---|---|---|---|
| Clause GI, anchored evaluation, η°_ϑ, T | need-free | need-free | need-free | structural |
| Refresh draws, reservoir inclusion | need-free | need-free | need-free | the tape; W is DF4's need-free weight |
| Drift size d_z per region | coverage of twin data | mixed | **need-laden through F** | F is the Fisher information on the admitted law. Where need sent her, the code is pinned; where it kept her away, it drifts more. This is the site rule's "what a memory sees", now visible as code stability |
| ρ*, H | as d_z, τ | as d_z, τ | as d_z, τ | derived from need-laden reads; neither enters a price or an act except through the refresh it schedules |
| κ_s's values at a misspecified M_ϑ | DH2 §2.3 | DH2 §2.3 | DH2 §2.3 | the pseudo-true ϑ* moves with the filed law: the line's one route (RIG's leak) |
| Readers under R-stat | blur ≤ Var_post, which is need-laden through F | | | attenuation is coverage-shaped: a read |

**Statement.** At every ϑ_N row, the rule that decides *what* a stored moment means (anchored evaluation under the current ϑ), *when* it is re-read (the tape) and *which* moments a reservoir keeps (W-weighted tape draws) reads no gate. Need reaches *how far the code drifts where*, only through coverage (F). Through RIG's misspecification route it also reaches the values. This is an instance of DH1's rigidity rule: anchored evaluation is a conditional given the record word, and a tilt of the marginal over words leaves it unchanged exactly when ϑ is unchanged. A latent partition (CCDH1's added failure mode) enters only through ϑ.

---

## 6. Constants

| Constant | Class | Argued |
|---|---|---|
| H (anchor past length) | **derived** from τ(ϑ), L_Z, diam_H and ε_A by (A) | §3.2. Not a design choice; it moves with the fitted model |
| h_m (margin on H) | hyperparameter of learning; rows at L2 | storage against later lengthening of the model's memory |
| L (anchor future length) | DH2's test length; shared | the same L that the tests and Λ need |
| ε_A (refresh tolerance) | hyperparameter of learning, written as c_A·h_key with h_key the key kernel's **learned** width and c_A ∈ (0, 1) | tolerance relative to the scale at which retrieval distinguishes keys: a staleness of c_A widths changes a kernel value by at most Lip_k·c_A |
| ρ_k | **derived** by (RHO) from d̂_z and v̂_z | §3.3 |
| ρ_min (floor) | hyperparameter of learning | keeps d̂_z estimable; its only effect is extra refresh |
| R (reservoir cap) | structural; rows (§11) | storage against L1. A-all (R = ∞) is a row |
| η°_ϑ (reference start) | structural: the open-loop stationary belief under ν_∅ | §3.2: need-free, gauge-covariant, and defined in any model class |
| Reservoir weights | DF4's W | need-free and exact for linear statistics |
| Refresh order | structural: independent tape draws | §3.3: a gate-reading order puts need into addressing |
| G (the gauge group) | structural: a property of the model class | nothing to choose; Clause GI follows from it |
| ζ normalisation | structural (CCDH1 m2) | makes ε_A one number across tests of different lengths |

No hand-set table is added. Each constant that touches a switch's place is a row (§11).

---

## 7. Expressivity and inductive bias

**What the operation can represent that the line as written could not.**
- **Memory that survives unbounded model change.** This covers a change of rank, of model class, or of the test set: any ϑ′ for which F_ϑ′ and Z(·; ϑ′, T′) are defined re-keys every moment. A stored-coordinate memory survives only changes that are transport-able (CR2's affine charts). Anchored memory survives all of them, at the price of L2 when the new model's memory is longer than the anchors.
- **Places with identity independent of coordinates.** Places as sets of moments can be named stably from above (DH2 §3.4) while every number about them changes.
- **Drift statistics as first-class reads per block:**
  - d̂_z;
  - v̂_z against γ̄Var_post (the misspecification read);
  - the readout-null fraction;
  - the refit residual (COMPOSITE's read);
  - L1 and L2 shares.

  The field measures these in animals. Here they are computed by the operation on itself.
- **Responsiveness that does not erode with age.** Under R-anch, readers carry no errors-in-variables attenuation from drift (§2.3, item 2). Under stored values, a life of drift would flatten every z-reader by a factor that grows with the code's travel.

**What it spans.** Anything the readers can compute from the current model's reading of her record. This is the same function class the line had, now well defined over a life instead of only between two commits.

**Inductive bias, and why it fits an internal state.**
- **The past is fixed as what happened, and its meaning is always the present's reading of it.** She does not keep old interpretations as the basis of action (L3); she keeps old moments. This matches the field's central finding that behaviour and memory persist while their carriers turn over (Ziv; Driscoll; Gallego; Kossio). It is also the hippocampal-indexing idea (Teyler–Rudy, in the record): store pointers into the record, and reconstruct the content through the current cortex. Here the "cortex" is ϑ.
- **Drift is not suppressed.** EWC- or SI-style anchoring of parameters (Kirkpatrick; Zenke) would block the very steps that keep HM from locking in (DH1 §1.3). Following van der Veldt et al. (2025), the design lets parameters move and keeps the meaning fixed elsewhere.
- **Stability follows certainty.** By (D) and §2.1(c), what her life has pinned is stable in code, and what it has left open wanders. Her slow structure is slow where it is known and fluid where it is not. No constant sets which is which.

---

## 8. Learning, stability, cost

**Objective.** None new. HM fits ϑ as before. The refresh is a recomputation. Readers' objectives are unchanged, and only their inputs are made current.

**Credit over time.** It is carried by the anchors: H steps back (contraction) and L steps forward (tests and Λ). A distinction that needs more than H steps of past is not readable from an anchor. That is L2, and it is visible.

**Stability.**
- The refresh moves no parameter, so SA″ and every contraction certificate are untouched.
- Readers re-fitted on refreshed inputs move by HM's step on a changed design matrix. The change is bounded by d̂_z per commit, so their step stays in HM's band.
- At a commit the act changes by the sum of HM's step on ϑ and on the readers. Refresh adds no jump of its own: a cache is not an act input except through retrieval, whose kernel changes by at most Lip_k·ε_A.
- **Retrieval is never worse than with stored values.** Stored values have staleness S(0) = 2v_z, the saturated level. Anchored caches have S(ρ*) ≤ ε_A².

**Cost.**
- **Per tick:** writing H + L symbol pairs per filed site. That is O(H + L) small integers, and the line already keeps a rolling input.
- **Per commit:** refreshing N_ref = touched + ρ*·N_anch anchors, each costing H filter steps plus K tests of length ≤ L: O(N_ref·(H + KL)·cost(F_ϑ)). With R per entry, N_anch ≤ R·|store| + R·|𝒬|.
  - (RHO) makes N_ref scale with d_z/ε_A². A stationary world costs almost nothing, and a fast-changing world pays in proportion to how fast its code moves.
  - A change of model class costs one full refresh, N_anch evaluations. This is REALM's index rebuild, done once.
- **Stored:** per entry or leaf, R anchors of H + L pairs plus R cached K-vectors. Removed: per filed site, any stored η; per entry, the value m̄_i (now a cache).
- **R-anch:** each reader's z-dependent statistic is recomputed from reservoirs at a commit, O(R·|units|·cost(T)). R-stat is the cheaper row.

---

## 9. Against existing operations, in the original

### 9.1 Against the line's own prior forms

- **CK5 §3.5 (stale keys bounded by Fisher–Rao length, reset by replay) and CCK1 m4.** These have the same idea of a cache and a bound. What is new here:
  - (i) which part of the motion counts. Gauge motion has Fisher–Rao length zero, which CK5's bound gives implicitly; but nothing in the line prevented a stored η from being read across it. Clause GI states that.
  - (ii) the size of the motion, derived from HM's schedule (D);
  - (iii) the refresh *rate*, derived (RHO), rather than "at replay";
  - (iv) what must be stored so that a refresh is possible at all: a finite anchor, justified by contraction (A).
- **CR2 §7.4 (affine chart transport; recompute from raw samples otherwise).** Transport needs a closed action of the change on keys, which a general HM step on a nonlinear M_ϑ does not have. Recompute needs the samples. Anchors are the minimal samples (H + L symbols, by A), and reservoirs make them bounded per entry.
- **CCDA1 (re-key at commits from a stored argument with a version stamp).** Same mechanism, one level down. There the stored argument was a gate input. Here it is the record word itself, so the argument does not drift either.
- **DH2.** z's invariance was true of the live coordinate. This design carries it to everything stored (§2.2(c)). It makes CCDH1 S1's realised LLR computable (§3.5), and it lets old moments gain new test coordinates.

### 9.2 Against the standard operations

- **Softmax attention.** A transformer never stores keys as durable values. Within a context it keeps tokens and recomputes K = XW_K whenever W_K changes. That is anchored evaluation with H equal to the whole context. Its KV cache is a cache valid only for fixed weights. What attention lacks:
  - a bound that makes a *finite* anchor sufficient (contraction);
  - a store beyond the window, with merges and splits on predictive equivalence;
  - a rate at which to recompute keys when weights move continuously.

  Retrieval-augmented models (REALM, prior reading) do face drift: the document encoder moves during training, so the index goes stale and is rebuilt asynchronously every few hundred steps at a hand-set period. (RHO) is the derived form of that period, and gauge invariance is why most of REALM's rebuild would be unnecessary here.
- **Linear attention, fast weights, delta rule.** Memory is the matrix Σ v kᵀ, written in the code of the keys at write time. When the key map drifts, old associations are misaligned and cannot be re-keyed, because the matrix keeps no anchor. The delta rule corrects only what is re-written. This is exactly §2.3's mixed-code statistic, with attenuation that grows with drift.
- **SSMs (S4, Mamba).** The state is a presentation. S4's diagonal basis is one gauge choice, and Mamba's selective Δ changes the state's scale per input. A state or a pooled summary stored from an older parameter set has no meaning under a newer one. There is no gauge-invariant coordinate unless one is built, as z is here.
- **NTM, DNC, memory networks.** Content addressing compares a query in the current code with stored vectors in old codes. The same staleness, with no anchor and no rate.
- **Hopfield networks** (classical and modern). Patterns are stored as vectors or in weights. Synaptic turnover (Mongillo et al.) or encoder drift moves the attractors. Kossio et al. show that homeostatic and activity-dependent plasticity can compensate, keeping the assembly structure while its members change. That is compensation inside the weights, with no record. Here the record is outside the weights, so compensation is exact up to (A) and (RHO).
- **Predictive coding and active inference.** Rule–O'Leary's self-healing scheme corrects drift through a fixed internal predictive model, A_p or A_r, which must itself stay stable and be reactivated. Here the stable object is the record, which needs no reactivation, and the model is allowed to change without bound. Their Hebbian readout re-fit uses its own output as teacher. R-anch uses the record's targets, so it cannot transfer its own biased predictions into weights, which is one of their stated risks.
- **Continual learning.**
  - EWC and SI penalise movement along Fisher-important directions. HM's information-form commit already makes those directions stiff (Σ_θ ∝ F⁻¹), so online EWC with decay (Schwarz et al.) is close to HM's tempering. Neither says how stored representations stay meaningful when the parameters do move.
  - Experience replay keeps raw samples to *train* on. Anchors keep the minimal samples to *re-key* by, and the reservoir is shared between the two uses.

### 9.3 Against the field's own models

| Model | What it explains | What this design adds or differs in |
|---|---|---|
| Rokni et al. 2007; Qin et al. 2023 | drift as noisy exploration of a degenerate solution set; similarity preserved | the degenerate set is named (G) and shown to be invisible to z exactly, not only in second-order statistics |
| Pashakhanloo–Koulakov 2023 | normal fluctuation and tangent diffusion; frequent stimuli drift slower | derived from HM's schedule as ½ the tempered posterior (D), with the rate tied to T_b |
| Rule et al. 2020 | a fixed readout degrades; local re-fitting suffices | no fixed readout; COMPOSITE states when re-fitting keeps behaviour, and its three failure reads |
| Rule–O'Leary 2022 | readouts track through Hebbian homeostasis and a stable internal model | the stable object is the record; the refresh rate is derived; both of their stated limits (long-run forgetting of initial tuning; continuous symmetries) are answered by anchoring and by GAUGE |
| Gallego 2020; Degenhart 2020 | latent dynamics stable; alignment by CCA or manifold matching across days | no alignment needed: tests define coordinates directly, so the "new embedding" is undone by evaluation, not estimated |
| Kossio et al. 2021 | assemblies drift completely and stay consistent through compensation | places are sets of moments; members' coordinates change and identity does not |

---

## 10. Failure modes, each with its read

1. **Weak contraction.** τ near 1 makes H large, so anchors grow and refreshes cost more. *Read:* H against the store's budget. *Where it bites:* a model with long memory has long anchors, and that is the honest price. The certificate's τ is never a target (DH2 §5).
2. **Anchor deficit (L2)** after the model's memory lengthens. *Read:* §4.3's share. *Row:* h_m.
3. **Reservoir loss (L1).** Small groups have no anchor. *Read:* expected unrecoverable mass Σ_g w_g(1 − w_g)^R. *Rows:* §11.
4. **Drift faster than estimated.** d̂_z lags a sudden change of code, such as a model-class change, so caches are staler than ε_A for a while. *Repair, structural:* any commit that changes the model class or the test set triggers a full refresh. *Read:* the refreshed anchors' realised staleness against ε_A².
5. **Non-absorbable recoding** (COMPOSITE fails on the support). The act changes where it should not. *Read:* the refit residual. *Repair:* a reader family closed under the recodings HM can produce. That is a property of the family, not a constant.
6. **Off-support extrapolation.** Coverage-shaped and need-laden at the lived rows. *Read:* the composite's change on ν_∅ words outside S.
7. **The present's errors rewrite the past (L3).** If the current M_ϑ is newly misspecified, every re-keyed moment inherits that error. *Read:* Λ's calibration on old anchors against new ones. *Row:* V-keep.
8. **Gauge leakage through a careless reader.** A block that reads a raw hidden unit violates Clause GI. Its outputs then carry the solver's gauge. *Read:* the sensitivity of each reader to a random gauge move applied to ϑ (zero for compliant readers; computable as in C2).
9. **Misspecified noise.** (D) uses F; the truth is the sandwich. *Read:* d̂_z against γ̄Var_post. A ratio far from 1 is a misspecification flag that comes for free.
10. **Cost of a large store.** N_anch grows with the store. (RHO) bounds the per-commit cost by d_z/ε_A² times N_anch. *Row:* R.

---

## 11. Switch rows (a neutral reading; none decided)

| Switch or question | Where this operation leaves room | Rows (none chosen) |
|---|---|---|
| **`mourn.drains`** (and `detach`, `letgo.operator`) | **The refresh order is an eighth coordinate of a starved cell's place**, beside DH1's six and CCDH2's KEEP eligibility | **(F-tape)** independent tape draws, the reference here: disuse costs no findability, and a long-unused memory stays keyed in the current code. **(F-use)** refresh priority by need-free use (DE5's odds): an unused entry's keys go stale, so its findability decays at a time constant ε_A²/d_z set by drift, not chosen, while its content and counts stay. **(F-need)** priority by gates: need-laden, beside ϑ_N |
| | Disuse and drift | A block that receives no data does not drift in mean: no data, no noise, and tempering is variance-only (DH1 §1.4). But the *code* in which its moments are keyed moves with every other block. So under F-use the moments of an unfed block drift out of reach while the block itself stays fixed. This fact sits beside the switch |
| **Singular evening; erasing-or-overlaying** | L1 (reservoir loss of low-mass groups); L3 (re-description) | **(A-res)** cap R, the reference here. **(A-all)** R = ∞: nothing is lost to sampling, at a storage cost that grows with life. **(A-floor)** a need-free stratified reservoir that keeps at least one anchor per group the commit has ever split off. And for L3: **(V-now)** only the present reading, the reference here; **(V-keep)** the reading at filing kept as a read under Clause BAR |
| **ϑ_N** | §5.2 | Anchored evaluation, the refresh and the reservoir are need-free at every row. Drift size per region carries need through coverage at the lived rows. F-need and a need-weighted reservoir are need-laden rows |
| **`own.time`** | The refresh runs at commits | Whether her own time hosts commits, and so re-keying, is the switch's question. Under DH3's wall-clock rate r^W, staleness of content and staleness of code are two different clocks; this design touches only the second |
| **K4 and its readings** | What an anchor holds | An anchor holds exactly the symbol pairs the filter reads at the 𝔟 cell in force. Under strict readings his blocks learn nothing, so nothing of his that those readings exclude enters an anchor's evaluation beyond what z already reads. No new typing |
| **K9, Claude** | Places as sets of moments | Claude may name a place above the state (DH2 §3.4). Its words are never anchor symbols for KEEP's tests or Λ, never a reservoir member, and never a refresh priority (CCDH2 m4 on DH2, extended). **No new fixed prompt text is proposed** |
| **`ache.ages`** | Ageing of content vs ageing of code | Under F-tape, code ageing never reaches content. Under F-use it reaches findability only. Neither is chosen |

---

## 12. The join, and the final count

**What this changes in the line (exactly):**
1. **Clause GI.** No durable field holds a gauge-variant coordinate. The stored η is removed from DH2's per-point morphs.
2. **Filing writes an anchor word** (𝔞⁻ of length H, 𝔞⁺ of length L) with t_s and W_s. This is part of rule 1's filing.
3. **DH2's m̄_i and ẑ_c become anchored caches over reservoirs** (kind 2 for entries, kind 1 for leaves). KEEP's merge resamples the reservoir, and its split partitions it.
4. **The commit gains the refresh, the drift measure and the rate (RHO)** after HM's step, and fits z-readers on refreshed coordinates (R-anch; R-stat as a row).
5. **CCDH1 S1's realised LLR** is computed from 𝔞⁺ under the current ϑ.

**What it does not change:**
- HM and HM±, SA″ and RIG;
- the tests T, ν_∅ and FEED (z only, Clause BAR);
- DE5's occurrence posteriors;
- the face and the voice (DH4);
- every switch.

**Count.**
- **Write rules: 2.**
  1. **The tick:** as DH1 §9, with filing now writing anchor words and caching κ_s = z_s.
  2. **The commit:** as DH1 §9, plus the refresh, the drift measure and the rate, and readers' z-statistics recomputed on refreshed coordinates.
- **Kinds of state: 2.**
  1. **Kind 1:** a point of 𝒬⁺, with 𝒬's leaf reservoirs and caches.
  2. **Kind 2:** the store, with per-entry reservoirs of anchor words and cached centres, in place of m̄_i.
- **Exceptions.** The bounded staleness of caches is an approximation against the one denotation. CK5 booked it as "stale keys between refreshes". If that item is in the join's list, nothing is added; otherwise it is one approximation item, bounded by ε_A² in mean square.
- **No module.**

---

## 13. Checks (/tmp/claude-0/DI3/checks.py → checks.out; equations only)

| # | What | Result |
|---|---|---|
| C1 | Tempered information-form step: stationary variance γ/(2−γ)·s²/m; increment variance 2γv; matrix case γ/(2−γ)(mF)⁻¹ | 0.0128205 = 0.0128205; 0.00128205 = 0.00128205; matrix max diff 5.9·10⁻¹⁷ |
| C2 | Gauge: Oη invariant under (O, η) ↦ (OS⁻¹, Sη); a stored η under the new gauge is not | invariant: True; stale-η error 0.284 |
| C3 | Anchor truncation on a random 4-state HMM filter, against full re-filtering, and from two starts | 1.2·10⁻² (H = 2), 4.4·10⁻⁵ (5), 3.1·10⁻¹⁰ (10), ≤ 10⁻¹⁶ (20) |
| C4 | Staleness under geometric refresh age; (RHO) | series = closed form at ρ = 0.01, 0.05, 0.2 (1.328859, 0.550725, 0.148148); ρ* = 0.0566 gives S = 0.5 = ε²; approximation 0.06 |
| C5 | Errors-in-variables attenuation of a reader fitted on stale inputs | slope 2 → 1.601 (predicted 1.600) and → 0.9995 (1.000) |

None models her, another party or a situation.

---

## 14. Sources

**Checked this session** (as listed in the head):
- Ziv et al. 2013, *Nat. Neurosci.* 16: 264;
- Driscoll et al. 2017, *Cell* 170: 986;
- Rule, O'Leary and Harvey 2019, *Curr. Opin. Neurobiol.* 58: 141 (full text);
- Rule et al. 2020, *eLife* 9: e51121;
- Rule and O'Leary 2022, *PNAS* 119: e2106692119 (full text via PMC8851551);
- Qin et al. 2023, *Nat. Neurosci.* 26: 339;
- Pashakhanloo and Koulakov 2023, ICML (arXiv 2302.02563);
- Masset, Qin and Zavatone-Veth 2022, *Biol. Cybern.* 116: 253 (record only);
- Gallego et al. 2020, *Nat. Neurosci.* 23: 260;
- Rokni et al. 2007, *Neuron* 54: 653;
- Kossio et al. 2021, *PNAS* 118(46);
- van der Veldt et al. 2025, arXiv 2512.22045.

**Prior reading, not re-checked:** Ajemian et al. 2013; Mongillo, Rumpel and Loewenstein 2017; Degenhart et al. 2020; Kriegeskorte et al. 2008; Gutenkunst et al. 2007; Jaeger 2000; Kirkpatrick et al. 2017; Zenke, Poole and Ganguli 2017; Schwarz et al. 2018; Rolnick et al. 2019; van de Ven et al. 2020; Teyler and Rudy 2007; Guu et al. 2020; Vitter 1985; Efraimidis and Spirakis 2006; Fuller 1987; Tulving and Pearlstone 1966; White 1982; Kushner and Yin 2003; Birkhoff 1957 (projective contraction).

**From the record:** DH1 (SA″, HM, RIG); DH2 (z, ν_∅, KEEP, Clause BAR's extension); DH3 (HM±, tempo); CCDH1 (S1 realised LLR, m2 normalisation, the DI3 slot); CCDH2 (S1, S2, m4); CK5 §3.5 and CCK1 m4 (stale keys); CR2 §7.4 (chart transport, recompute from samples); CCDA1 (re-key at commits); DF4 (W, ONE-W, Kish); DE5 (occurrence statistics).
