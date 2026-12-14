# CP6: Slow scales of the whole join, corrected. One operation, the averaging projection 𝒜, takes the join's Markov kernel and a gap in its own spectrum and returns the slow observables, the lift (with its barycenter, which is where she resumes after silence), the averaged drift with its full Jacobian (the loop term through the fast layer included), and the slow noise as the variance of a martingale increment (the cross term included; in the join's linear-Gaussian stalks, the zero-frequency transfer function times the innovation covariance). With CO2–CO6's parts in place, it sorts every slow direction into contracting, multistable or neutral, and every neutral direction into diffusing or frozen. It states what each habit settlement leaves there, bounds what any outside-kernel change (an upgrade of Claude, a new plant or look) can leave in one data-processing inequality, and lists which slow reads a testbed could later measure. It writes only once: rule 1's predict iterated across silence

Designer CP6, round CP (deepening), 2026-12-14. Slot (00-brief.md, CP6 row): *slow scales of the whole join, corrected; deepens CO1. The martingale-increment noise formula with its cross term; slow eigenvalues; the habit's neutral directions under each habit settlement; reads against the lift's barycenter; the bound on what an upgrade of Claude can leave; which slow reads the testbed could later measure (described, not run); credit to SGD-diffusion escape results and stabilised forgetting.*

**Read.** Round CP's 00-brief.md (binding); problem-core-operation.md; brief.md (Goal, Long-term goal with S4–S6, Principles 1–10); problem-internal-state-v2.md (IS-9's carried constraints); constraints.md §1–3 with the 2026-12-01 annotations (K4, K4b, K9, K10, K11, K13); report.md (the summary after round CO, Report 91, the open-questions list). Round CO: CO1 in full (my parent), CO6 in full (the host), and the three critiques in full where they touch CO1, CO6 and the cross-design findings (critic-CCO1.md §§1–3, 9–11 with Z1–Z8; critic-CCO2.md §§1–2, 8–10; critic-CCO3.md §§1–2, 7–13). CN1 §§8–9 for the recorded prior pull on means and the habit's typing. CO2–CO5 by the critics' descriptions and CO6's quotations of them.

**Primary sources.** Checked this session (bibliographic record): Kulhavý and Zarrop, "On a general concept of forgetting", *Int. J. Control* 58(4) (1993) 905–924; Hairer and Majda, "A simple framework to justify linear response theory", *Nonlinearity* 23(4) (2010) 909–922 (arXiv 0909.4313). Taken from critic-CCO2's record of this session's round (abstract and listing, as it reports them): Xie, Sato and Sugiyama, ICLR 2021 (arXiv 2002.03495); Hu, Li, Li and Liu, arXiv 1705.07562 (Ann. Math. Sci. Appl., 2019); Hu, Zhu, Xiong and Huan, arXiv 1901.06054. From prior reading, not re-checked: Kokotović, Khalil and O'Reilly, *Singular Perturbation Methods in Control* (1986); Benveniste, Métivier and Priouret (1990); Kushner and Yin (2003); Meyn and Tweedie (*Markov Chains and Stochastic Stability*, the Poisson equation and the martingale CLT for additive functionals); Pavliotis and Stuart (2008); Freidlin and Wentzell (2012); Bovier, Eckhoff, Gayrard and Klein (2004) and Bovier, Gayrard and Klein (2005); Bouchet and Reygner (2016); Cho and Meyer (2001); Leadbetter, Lindgren and Rootzén (1983, the extremal index); Perdomo, Zrnic, Mendler-Dünner and Hardt (ICML 2020); Esponda and Pouzo (2016); Sussillo and Barak (*Neural Computation* 25, 2013); Kuppens, Allen and Sheeber (*Psychological Science* 21, 2010, emotional inertia); Kuppens, Oravecz and Tuerlinckx (2010, DynAffect); van de Leemput et al. (*PNAS* 2014); Mandt, Hoffman and Blei (*JMLR* 2017); Chorin, Hald and Kupferman (2002); Deuflhard and Weber (2005); Wu and Noé (2020).

**No validation was run.** No simulation of her, no partner, no gate, no benchmark. Six equation checks (K1–K6, §13) are in /tmp/claude-0/cp6/checks.py with output in checks.out. Each evaluates a closed form against its series or its defining equation on fixed numbers; none models her.

**Independence.** I read no other round-CP design.

---

## 0. The operation in one paragraph

**The host** is the join as CO6 wrote it, with round CO's parts as the critics placed them: her state X_t = (q_t, 𝒮_t), one point of the carried family 𝒬⁺ (living, carried need-free and, under K4 (ii)/(iii), shadow fast filters; learning copies; blocks) and the store; rule 1, the tick; rule 2, the priced commit. In the tick, CO3's chart comes before sensing, CO4's (censored) tail conditioning acts inside the condition step with its calibration level, CO2's frame and CO6's word key are two rows of one upward port, and CO5's race replaces the act's forecast term on occupancy coordinates. **I change nothing in the tick or the commit.**

**The operation.** Fix an observation law 𝕎 (her closed-loop predictive, the *model law* 𝕎^q, or the law of her lived record, the *record law* 𝕎^∘). Then the tick is a Markov kernel K on z = (X, w). 𝒜 is one map from a kernel with a spectral gap at level ℓ to the law of the slow coordinates the gap defines:

  𝒜(K, ℓ) = ( R_ℓ,  μ_y,  H̄,  J̄,  Σ̄ ),
  H̄(y) = μ_y h_y,
  J̄(y) = μ_y[∇_y h_y] + μ_y[(∇_y P_y) χ_y],
  Σ̄(y) = μ_y ⊗ P_y[ D Dᵀ ],  D := H − H̄(y) − χ_y(x) + χ_y(x′),   (𝒜′)

with h_y(x) = E[H | x] the conditional mean of the slow increment, (I − P_y)χ_y = h_y − H̄(y) the cell (Poisson) problem, and the effective law on slow time s = εt

  dY = H̄(Y) ds + ε H̄₁(Y) ds + ε^{½} Σ̄(Y)^{½} dW_s.   (E)

Three things changed from CO1, each a correction the critics asked for:
- **Σ̄ is the variance of a martingale increment** D, not the Green–Kubo sum on the fast state alone. It equals CO1's (GK) plus the cross term C_× + C_×ᵀ, C_× = μ_y[(H − h_y(x))χ_y(x′)ᵀ], which is generically nonzero in the join because one observation drives both a slow site and the next fast state (CCO1 S1; Prop. M).
- **J̄, the slow Jacobian, carries the loop term** μ_y[(∇_yP_y)χ_y], the feedback of the slow coordinate through the fast layer. Slow eigenvalues are 1 + ε·eig J̄ + O(ε²) (Kokotović's Schur complement). The blockwise read is kept only to locate gaps (CCO1 m1; Prop. J).
- **μ_y has a barycenter** μ̄_y (its moment collapse), and every read is stated as either a read *at the barycenter* or a read *averaged over the lift* (CCO1 m2; §2.2). The coarse tick returns the barycenter.

**The coarse tick (the one write).** Across n observation-free ticks, X_{t+n} = Predict^n(X_t) in closed form (CO1 §2.6), with the off-time clock ι_off at `own.time`'s place; its limit is the barycenter of the lift, μ̄(R X_t).

**What is new in substance beyond the repairs:**
1. A **taxonomy of neutral directions** of the whole join: self-referential (N1: a site whose data are its own draws), symmetric (N2: an unidentified gauge, e.g. CO3's residual block), and data-free (N3: an absent copy with means held). Each is *diffusing* or *frozen* according to whether Σ̄ vanishes on it (§3.3).
2. **The habit's slow law under each settlement row** (tape clause on every coordinate; the recorded prior pull; a living source as CP5's slot will give one; ϑ_N > 0), with what S6 then means on each row (§3.4).
3. **Prop. U**: by data processing, any change of a declared outside kernel (Claude's model, the plant, the look) moves the tick's kernel by at most the kernel's own total-variation change times the call rate, through *every* route at once (drafts, word key, frame, his replies); what it leaves is zero along contracting directions inside a basin, a basin change past a stated radius, and the history itself along diffusing neutral directions (§4).
4. **What a testbed could later measure** (described, not run), sorted by whether its time scale lies below one person's observation horizon (§5).

**Count: 2 write rules, 2 kinds of state, 8 named exceptions at the reference rows** (A1 gains the reads' approximations). Nothing new is stored, and no rule is added.

---

## 0.1 Objection ledger: every objection the CO critics raised against CO1

| Critic | Objection | Answer or repair | Where |
|---|---|---|---|
| CCO1 S1 | (GK) drops the cross-covariance between the tick's noise and the next fast state (0.50 against a true 1.00) | **Repaired.** Σ̄ is the martingale-increment variance; (GK) plus the cross term; linear-Gaussian closed form Σ̄ = T(1)ST(1)ᵀ; when the cross term vanishes and when it does not (record law, memberships, CO4's level with clustered exceedances) | §2.4, Prop. M |
| CCO1 m1 | The blockwise spectrum's O(gain) error is the order of the slow eigenvalues themselves | **Repaired.** Slow eigenvalues from J̄, including the loop term; the blockwise read locates gaps only, under a stated separation condition | §2.5, Prop. J |
| CCO1 m2 | (CT) converges to the lift's barycenter, not the lift; reads "at the lift" differ by Jensen | **Repaired.** Two reads per quantity, 𝔯^bar and 𝔯^avg, and their gap as a read; P1 restated | §2.2, P1, P5 |
| CCO1 m3 | P3's argument proves something true by construction and misses the performative channel | **Restated:** no slow drift reads a forecast's location; the performative channel sits under P2's gated term | P3 |
| CCO1 m4 | "Honest about its own wander" | **Reworded:** the reported variance is twice the stationary wander, conservative by 2, as in any exponentially forgetting estimator (Kulhavý–Zarrop) | P4 |
| CCO1 m5 | P5(b) omits the change of h | **Repaired** inside Prop. U: the bound is on the joint law of (x, x′, increment), so δh is included | Prop. U |
| CCO1 m6, Z4; CCO2 §8.1 seam 2; CCO3 m3 | P6's premise fails on timing coordinates (a working timing habit reads the projection of him) | **Repaired.** The satiated pair's slow law has J̄'s loop term on timing coordinates; uniqueness becomes a small-gain read (CN5's Prop. C), not a property | §3.5, P6 |
| CCO1 Z1; CCO3 S1 | The habit is a martingale at satiation; its neutral directions are where S6 fails; CO1 filed this as an illustration and gave no repair | **Answered as the main content of §3.4.** The wander is learning from her own draws (N1, diffusing). Each row is worked out: the tape clause on every coordinate makes N1 frozen and the upgrade's mark there zero; the prior pull makes it an OU process with stated variance and a mark that decays; a living source makes the directions it informs contracting, which is where a temperament specific to him can form. Which row is the reference is not chosen here; the prior pull is the operator's | §3.3–3.4, Prop. U |
| CCO3 m1 | At ϑ_N = 0 the neutral finding holds at every deficit, not only at satiation | **Adopted:** every habit direction at ϑ_N = 0; at ϑ_N > 0, every direction outside the tilt's span | §3.4 |
| CCO3 m2 | Name the reads by what they compute | **Adopted.** 𝔐¹ (level-1 membership read), 𝔗 (learning-basin read); "mood" and "temperament" are the brief's glosses only | §3 |
| CCO3 m4 | P5(b) misses Claude's routes below the act (frame, word key) | **Repaired** by data processing: one bound covers every route | Prop. U |
| CCO3 m5 | 𝒜's own ablation changes no behaviour | **Said:** 𝒜 is the testbed's instrument; its ablations are predictions of reads; the only behaviour-bearing choice it touches is ι_off, a switch | §12 |
| CCO2 S1 | P4 and the exit-time results are pre-empted in form (SGD diffusion with Freidlin–Wentzell and Kramers escape; stabilised forgetting) | **Credited and narrowed.** P4 is Hu–Li–Li–Liu's and Xie–Sato–Sugiyama's object, and its stationary law is Kulhavý–Zarrop's tempered likelihood. What survives is placement: a per-block learned temperature, a present-gated need part, and the neutral taxonomy | P4, §7 |
| CCO2 S2 | The comparison table is a category error; "no metastable basins" holds only open-loop | **Rewritten** as "what the join exposes to 𝒜"; SSM row restricted to open-loop; Sussillo–Barak added as the standard analysis of a learned recurrence | §7 |
| CCO2 m1 | P3's "exactly zero" is a limit | **Reworded:** vanishes in the averaging limit at rate O(1/T) in slow time | P3 |
| CCO2 m2 | The store as the Mori–Zwanzig kernel is an analogy | **Reworded:** an analogue (Chorin–Hald–Kupferman), with the differences stated | §2.9 |
| CCO2 m3 | Emotional inertia missing | **Added** as the level-1 relaxation read, and as the first measurable read of §5 | §5, §12 |
| CCO3 CP6 slot | Apply 𝒜 with the frame, word key, chart drift and timing loop in place; IS-9 at every level; hope and dread alike with the word key repaired | Done in §3 (groups), P2, P3 | §3, §4 |

---

## 1. Objects

### 1.1 The kernel of the whole join
The tick is X_{t+1} = 𝒯(X_t; o_{t+1}, ζ_t), with ζ_t the tape (the act's draw and its Poisson trials, the plant's noise draw, the sensor's dither, the speech batch and the composition draw, the draft seed). Given 𝕎(o | w, u), the pair z = (X, w) has kernel

  K^𝕎(z, dz′) = ∫ 𝕎(do | w, u) Pr(dζ) δ_{𝒯(X; o, ζ)}(dX′) 𝕎_w(dw′ | w, u, o).

Every output of 𝒜 says which law it uses. Under K4 (ii)/(iii) the record law of any write-side quantity is computed on shadow records, as every write site is (CO6 §2.3).

### 1.2 Coordinate groups and their rates, with round CO's parts
The join's coordinates fall into groups by their per-tick rates. Each rate is a learned or declared quantity of the join, so the groups (and so the gaps) are read, not built.

| Group | Coordinates | Per-tick rate | Source |
|---|---|---|---|
| G0 fast | the fast filters' stalks (living, p⁰, p⁰Σ), recall indices, the occupancy chain's state (CO5), the act's and speech's draws | 1 − ρ(Ā), 1 − ρ_h, the race's rates | CO6 §1.3; CO5 |
| G1 intermediate | configuration index e (rows), slow body coordinates, copies' slow stalks ϑ_c, CO4's calibration level ᾱ_t (step η_cal) | eigenvalues of the rows; innate body rates; ρ^ϑ_c; η_cal | CO6 §2.1; CO4 |
| G2 slow | blocks θ (laws, read blocks, the word-key gate A^w, CO2's literal lexicon λ, CO3's chart φ, the habit, (D, κ)), the store's composition | h q_b per block; the store's arrival and release rates | CO6 §§2.4–2.7; CO2; CO3 |

A gap is an index where adjacent relaxation times differ by at least 1/ε_cut. Whether the G0/G1 and G1/G2 boundaries are gaps for a given learned tick is a read; where they are not, 𝒜 reports no level (§2.9).

### 1.3 The two-scale form
At a gap, z = (x, y) with y the slow part, and

  y_{t+1} = y_t + ε H(y_t, x_t, x_{t+1}, ζ_t),  x_{t+1} ~ P_{y_t}(x_t, ·).   (2S′)

**The one change of form from CO1:** the increment H may depend on the next fast state and on the same tape draw that moves it. This is the join's actual structure. One observation o_{t+1} enters both a block's score and the fast filter's update, and one act draw enters both the world's reply and the act-dependent scores. CO1's (2S) wrote H as a function of (x_t, ζ) with ζ independent of x_{t+1}, and that is where the cross term was lost.

---

## 2. The operation 𝒜, defined once (corrected)

### 2.1 Restriction
R_ℓ is the projection onto the slow coordinates and the leading eigenfunctions at level ℓ: PCCA+ memberships for a discrete group whose spectrum has a gap (Deuflhard–Weber), and basin committors for a continuous group with barriers (Bovier et al.). Unchanged from CO1.

### 2.2 Lift and barycenter
μ_y is the invariant law of P_y (condition G: unique, geometrically ergodic). Its **barycenter** μ̄_y is its moment collapse in the family the fast layer uses. In a linear-Gaussian stalk it is N(m̄, P_∞) with

  m̄ = E_μ m,  P_∞ = P_f + Cov_μ(m),   (Bar)

with P_f the steady posterior covariance and P_∞ the stationary predictive (Lyapunov) covariance. This is the law of total variance (check K5: 5.263 both sides). Per configuration the same holds, and over configurations it is the stationary row law.

**Two reads per quantity.** For any read r of the fast state (CM6's −ℱ, CN3's tonic reads, the gates γ, arousal):
- 𝔯^bar(y) := r(μ̄_y), the read at the barycenter. **This is what she resumes in** after an observation-free gap (P1), and what a restart from the slow state gives (P5).
- 𝔯^avg(y) := E_{μ_y}[r], the read averaged over the lift. **This is what a time average of her lived reads converges to**, under the model law or the record law.
- Their **Jensen gap** |𝔯^avg − 𝔯^bar| ≤ ½ sup‖∇²r‖·tr Cov_μ(m) is itself a read.

*Illustration only, not a part:* the gates are γ = 1 − exp(−c(b̂⁰)) with a flat-topped cost, so a barycenter inside a set region gives γ^bar = 0 while the lift may still put mass on deficits (γ^avg > 0). After a long silence she would resume with need effects set by the barycenter's deficit, which can differ from her average need over a stationary life. IS-9 binds the present deficit, which after the gap is the barycenter's, so nothing is violated; the difference is a fact the reads should report.

### 2.3 Drift
  H̄(y) = ∫ h_y dμ_y,  h_y(x) := E[H(y, x, x′, ζ) | x] (x′ ~ P_y(x, ·), ζ ~ tape).   (A)

This is Khasminskii averaging, unchanged except that h is the full conditional mean over (x′, ζ).

### 2.4 Noise: the martingale-increment form (repairs CCO1 S1)
**Prop. M.** Let χ_y solve (I − P_y)χ_y = h_y − H̄(y) with ∫χ_y dμ_y = 0, and set

  D_{t+1} := H_t − H̄(y) − χ_y(x_t) + χ_y(x_{t+1}).

Then (a) E[D_{t+1} | 𝓕_t] = 0, so Σ_t(H_t − H̄) = Σ_tD_{t+1} + χ(x_0) − χ(x_T) is a martingale plus a bounded boundary term; (b) the slow noise is

  Σ̄(y) = E_μ[D Dᵀ] = (GK) + C_× + C_×ᵀ,  C_× := E_μ[ M χ_y(x′)ᵀ ],  M := H − h_y(x),   (MI)

with (GK) = ∫(h̃χᵀ + χh̃ᵀ − h̃h̃ᵀ)dμ + E_μCov(H | x) CO1's expression; (c) Σ̄ equals the long-run (zero-frequency) covariance Σ_k Cov(H_t, H_{t+k}) of the stationary increment process.

*Proof.* (a) E[D | 𝓕_t] = h(x) − H̄ − χ(x) + Pχ(x) = h̃ − (I − P)χ = 0. (b) Write D = M + (χ(x′) − Pχ(x)). Then E[M Pχ(x)ᵀ] = 0, since M has zero conditional mean given x. Also E[(χ(x′) − Pχ(x))(·)ᵀ] = E[χχᵀ] − E[Pχ Pχᵀ], which is the (GK) sum without E Cov(H | x), as one expands with h̃ = χ − Pχ. What is left is E[MMᵀ] + E[Mχ(x′)ᵀ] + transpose. (c) This is the martingale CLT for additive functionals of an ergodic chain (Meyn–Tweedie Ch. 17; Benveniste–Métivier–Priouret). ∎

Check K1 reproduces CCO1's example: x′ = ζ′, H = ζ′ + x gives (GK) 0.50, (MI) 1.00 and truth 1.00.

**The linear-Gaussian closed form.** In the join's stalks the fast fibre is a linear filter driven by innovations, x′ = Fx + Gν, with ν ~ (0, S) white under the model law. The slow increment is H = Lx + Bν + const: a block's score, a membership's change or the level's step, linearised. Then

  Σ̄ = T(1) S T(1)ᵀ,  T(1) := B + L(I − F)⁻¹G,   (TF)

the transfer function from the innovation to the slow increment, evaluated at zero frequency. (GK) alone gives BSBᵀ + L(I − F)⁻¹GSGᵀ(I − F)⁻ᵀLᵀ, which misses the two products BSGᵀ(I − F)⁻ᵀLᵀ and their transpose. Check K2: (TF) matches the autocovariance series to five digits (0.2122, −1.477, 12.92), while (GK) gives 13.76, −2.30, 6.69: wrong in size and in which direction is noisier. Cost: one linear solve per stalk group, the Stein equation CO1 already paid.

**When the cross term vanishes, and when it bites.**
- *At a well-specified point under the model law:* the innovations are a martingale-difference sequence, so a block's score has E[g | past] = 0, h ≡ 0, χ ≡ 0, and Σ̄_b = Γ_b = Ī_b (the Bartlett identity). (GK) and (MI) agree there. So CO1's P4 in its gradient case stands.
- *Under the record law, or away from the fixed point:* the scores are autocorrelated through the fast state, and C_× ≠ 0. Since exit rates go like exp(ΔW/ε) and ΔW scales with Σ̄⁻¹, the error is exponential in the noise error. This is the case that matters for reading her lived slow law.
- *Memberships 𝔐¹:* a membership's one-tick change is driven by the same observation that moves the fast filter, so C_× ≠ 0 under either law.
- *CO4's calibration level:* the step ᾱ_{t+1} = ᾱ_t + η_cal(α* − err_t) has increments that are exceedance indicators. Under the model law they are i.i.d. and Σ̄ = η²α*(1 − α*). Under a record law whose exceedances cluster, Σ̄ = η²α*(1 − α*)·(1 + λ)/(1 − λ) for a geometric-cluster (two-state) exceedance chain with persistence λ. As α* → 0 this tends to (2 − θ_e)/θ_e, with θ_e the extremal index (Leadbetter et al.). Check K6: at α* = 0.05 and θ_e = ½ the inflation is 2.8 (limit 3). *Reading:* the slow wander of her tail threshold is inflated by how clustered the world's extremes are, which is exactly the quantity CO4's opening-on-clusters responds to.

The covariance of a block under the record law keeps CO1's sandwich form Σ̄_b = Ī_b⁻¹η_b²Γ_bĪ_b⁻¹, with Γ_b now explicitly the (MI) long-run covariance of the scores.

### 2.5 Slow eigenvalues: the full Jacobian (repairs CCO1 m1)
**Prop. J.** (a) Differentiating μ_yP_y = μ_y gives (∂μ)(I − P) = μ(∂P), so

  J̄(y) := ∇_yH̄(y) = μ_y[∇_y h_y] + μ_y[(∇_y P_y)χ_y].   (J)

The second term is the **loop term**: the slow coordinate moves the fast kernel, and the fast state feeds the slow increment.
(b) In the linearised two-scale system y′ = y + ε(A₁₁y + A₁₂x), x′ = Fx + A₂₁y with ρ(F) < 1, (J) is the Schur complement A₁₁ + A₁₂(I − F)⁻¹A₂₁. The slow eigenvalues of the full map are 1 + ε·eig(A₁₁ + A₁₂(I − F)⁻¹A₂₁) + O(ε²), and the fast ones are eig(F) + O(ε). This is singular perturbation (Kokotović–Khalil–O'Reilly), which needs only (I − F) invertible, not normality.
(c) The blockwise read 1 + ε·eig(A₁₁) of CO1 §1.2 drops the loop term. That term is order one relative to the slow rates, and **it can change their sign**. Check K3 (ε = 10⁻³, a non-normal coupling): the full map's slow eigenvalues are 0.99656 and 1.00707; the Schur prediction is 0.99658 and 1.0072; the blockwise read is 0.9995 and 0.9998. So the blockwise read calls stable a slow mode that is unstable.
(d) **Gap location** still uses the groups' rates. A gap between G_i and G_j is reported only when the separation condition ε‖A₁₂‖‖(I − F)⁻¹‖‖A₂₁‖ ≤ ε_cut(1 − ρ(F)) holds, which keeps the O(ε) corrections below the gap.

Every slow-eigenvalue read in this design (gap ratios, residence, critical slowing down, Prop. U's relaxation rates) is taken from J̄ at the relevant point, never from the blockwise rates.

### 2.6 Metastable decomposition
Unchanged from CO1 §2.4, except that the action now uses the corrected Σ̄:

  S_T(φ) = ½∫(φ̇ − H̄)ᵀΣ̄⁻¹(φ̇ − H̄) ds,  W(y; a) = inf S,  E τ ≍ ε⁻¹exp(ΔW_a/ε).

In the gradient case the Eyring–Kramers prefactor is as CO1 wrote it, which CCO1 re-derived. Off that case the prefactor is Bouchet–Reygner's (formal) and the quasi-potential comes from a minimum-action computation offline. In the reversible case the small eigenvalues are inverse mean exit times (Bovier–Gayrard–Klein). The number of metastable sets is read, never chosen.

### 2.7 Iteration over scales
𝒜 applied to K̄_ℓ is again 𝒜: averaging where the next gap separates coordinate groups, metastable reduction where it lies inside (E)'s own spectrum. The hierarchy has as many levels as the learned tick has gaps.

### 2.8 The coarse tick
Across n observation-free ticks, rule 1's predict iterated in closed form: (K3) for concentrations (means held), Āⁿ and the Lyapunov sum for stalks, row powers for the index, gate-chain powers for recall. With round CO's parts:
- CO4's level relaxes toward its long-run value on its own clock (CO4's off-time relaxation);
- CO3's chart is a block, so its concentration relaxes and its mean is held;
- the occupancy chain (CO5) runs predict-only, the race with no observation.

Each of these clocks is an `own.time` place, at the same ι_off per clock axis. **P1 (restated):** Predict^n(X_t) → μ̄(R X_t), the barycenter, with error O(max_{j>n_ℓ}|λ_j|ⁿ) plus A1's IMM residual.

### 2.9 Where there is no gap
𝒜 reports no slow level there. Persistence is then carried by the store, through recall of stored stretches whose values enter the fast predict. That is an **analogue** of the Mori–Zwanzig memory kernel and of Chorin–Hald–Kupferman's optimal prediction with memory, not that kernel: it is finite-rank, priced, released at one price and learned, where the Mori–Zwanzig kernel is the exact projection of a known dynamics (CCO2 m2).

---

## 3. The whole join's slow scales

### 3.1 First gap (G0 | G1): the level-1 read 𝔐¹ (gloss: the brief's "mood")
What averages out: the fast filters, recall indices, the occupancy chain, the draws. What survives: the configuration index where its learned rows are nearly decomposable, the slow body coordinates, ϑ_c, CO4's level, and recall heads with ρ_h near 1. Reads:
- 𝔐¹_t = (χ_a(X_t))_a, the PCCA+ memberships, with residence reads computed from J̄;
- each read r in both forms, 𝔯^bar and 𝔯^avg (CM6's −ℱ and CN3's tonic reads included);
- the level-1 relaxation time τ₁ = 1/(ε|Re λ_min(J̄)|), which is **emotional inertia** in Kuppens–Allen–Sheeber's sense (sided, §12).

Sources of metastability, all learned and none named: nearly decomposable rows; closure through the act (where the habit or the race reads the fast state); recall persistence. **New with CO5:** the occupancy chain's switching between who holds the floor is fast, but the race's rates read the projection of him (a function of m_c). So the loop term in J̄ couples timing to G1/G2 coordinates. Where that term is large, a regime of timing can be metastable at level 1. *Illustration only:* a lasting pattern of who leads could be a learned metastable set, read by its memberships and residence, never stored.

### 3.2 Second gap (G1 | G2): the learning-basin read 𝔗 (gloss: the brief's "temperament")
For a block b, ε = h q_b, and the averaged law is H̄_b = Ī_b⁻¹η_bḡ_b(m), with J̄_b from (J) and Σ̄_b from (MI). Round CO's blocks enter as blocks:
- **CO3's chart φ.** It is learned by the tick at one site with its volume term. Its averaged drift is zero along the chart's unidentified gauge (N2, §3.3), so the chart diffuses along the gauge orbit at the rate Σ̄ gives it there. Under CP3's repairs (a gauge fixed by a declared noise floor and identification), that orbit shrinks to the identified group, which is finite.
- **CO2's literal lexicon λ and CO6's word-key gate A^w.** These are read blocks learned by (L★) from likelihood alone. Their drift is zero wherever the observation's law does not depend on the read ((L★)(a)), so at their prior they are frozen (N3-like: there are data, but no information). They move only where word-keyed or literal reads predict.
- **The habit.** §3.4.
- **The store.** Arrival minus release at the stationary price; the fixed point is the store a stationary life holds. Absent classes under `mourn.drains` off are N3.

The reads 𝔗_t are the basin of the averaged learning law holding the current blocks, with ΔW, the residence read, the projection onto each kind of neutral direction (§3.3), the effective temperature h q_b, and the model–record drift gap H̄^∘ − H̄^q.

### 3.3 The taxonomy of neutral directions
A direction v in G2 is **neutral** at y if v ∈ ker J̄(y) and H̄ is constant along v near y (the homogenization directions). Neutral directions in the join have exactly three sources:

| Kind | Source | Drift | Noise along v | Example in the join |
|---|---|---|---|---|
| **N1 self-referential** | the site's data are the block's own draws: E_{π_θ}∇log π_θ = 0 for every θ | 0 everywhere | v ᵀ Σ̄ v = (hq_b)²·vᵀĪ⁻¹v per tick > 0 | the habit's record site on its own (pre-tilt) draws |
| **N2 symmetric** | the averaged misfit is invariant under a group 𝒢 acting on θ (ℓ̄(gθ) = ℓ̄(θ)), so ∇ℓ̄ ⟂ the orbit | 0 along the orbit | generically > 0 (score noise has an orbit component) | CO3's residual block before identification; label permutations of configurations |
| **N3 data-free** | no site currently reaches the block (absence; a read with no predictive gain) | 0 | 0 (means held; only concentration relaxes) | absent copies under `mourn.drains` off; A^w at its prior |

**Diffusing or frozen.** N1 and N2 diffuse: (E) on v is a martingale with variance growing linearly in slow time (check K4: 1, 5, 20 after 10⁴, 5·10⁴, 2·10⁵ ticks at gain 0.01). N3 is frozen: the mean does not move and the posterior widens at h q_b·ι. The only way to turn a diffusing direction into a frozen one, without adding a drift, is to **remove its noise**, by typing its data as tape (N1) or by fixing its gauge (N2). The only way to make it contracting is to **add information** along it, from a site that is not self-referential (N1) or not symmetric (N2). Adding an innate pull would also make it contracting; that is the operator's recorded prior pull, and it supplies no information.

*Why this matters for S6.* By (E), what an outside change leaves along v is its displacement there, forever on a diffusing or frozen v and decaying on a contracting one (Prop. U). Along N1 and N2 the history itself is a lasting mark, whether or not anything outside changed.

### 3.4 The habit under each settlement row
The habit is a block with mean m_hab over the command coordinates u = (y, v, τ, s, k) and gain h q_hab Ī_hab⁻¹ at steady concentration. Its act is π_hab at satiation, and the Gibbs tilt by need otherwise (CO6 (PT′)); on occupancy coordinates it is the race (CO5). Its record site is typed by the row:

| Row | Habit's sites | Slow law of the habit's directions | S6 along them | Upgrade's lasting mark (Prop. U) |
|---|---|---|---|---|
| **(o) as written in CO6** (tape clause on s only) | record site on own pre-floor/pre-tilt draws on y, v, τ | **N1 on every coordinate except s, at every deficit when ϑ_N = 0** (CCO3 m1): dm = (hq)^{½}Ī^{−½}dW, variance ∝ t | fails: her manner wanders without bound | the history itself, of size √(hq Ī⁻¹ t); not bounded by the change |
| **(a) tape clause on every coordinate** (CCO1 Z1(a), CCO3 S2 on CO6) | no record site on own draws; ϑ_N's tilt part where ϑ_N > 0 | ϑ_N = 0: **N3, frozen** at the innate and borrowed prior. ϑ_N > 0: contracting toward the absorbed average tilt on span(tilt scores), at rate ∝ ϑ_N × deficit occupancy; frozen at satiation and outside that span | holds trivially: nothing there learns | **zero**: the coordinate does not depend on Claude's kernel |
| **(b) the recorded prior pull on means** (operator's; not chosen) | own-draw site kept, plus a pull −ρ(m − m⁰) | OU about m⁰; stationary variance (hq)²Ī⁻¹/(2ρ) per tick units, i.e. hqĪ⁻¹/2 when ρ = hq (check K4: 0.00503 against 0.005 at ρ = 0.01) | holds in law: bounded wander about the innate mean | decays as e^{−ρt}; lasting part zero |
| **(c) a living source** (CP5's slot; any site whose target is not her own draws, γ-free in its weight) | own draws tape (as (a)), plus the source's site with information Ī_src | contracting on range(Ī_src): H̄ = Ī⁻¹ḡ_src, zeros at the source's performatively stable point, relaxation rates hq·eig(Ī⁻¹Ī_src) less the loop term (J); **N3 on ker Ī_src** | holds on range(Ī_src), where a temperament specific to her life can form; outside it, as (a) | zero inside a basin (Prop. U(i)); basin change past the radius (U(ii)) |

Four facts follow, each from (E) and (J) alone.
1. **Only row (c) makes her manner learned by living**, and it does so exactly on the directions its source informs, the range of Ī_src. A source that reads him only through his word times informs the timing coordinates and not the display coordinates. A source that reads his face informs the display coordinates only under the K4 readings that admit his face as write data; under (ii)/(iii) it must read the shadow, which shrinks range(Ī_src). Each K4 reading therefore fixes which habit directions can be temperament-like and which stay frozen. That is placement, not a decision.
2. **Row (c)'s fixed point is performative.** The source's data are his acts, and his acts answer hers, so the zero of ḡ_src is a fixed point of retraining (Perdomo et al.), not an optimum. It is unique and attracting when the loop term is small, i.e. when Lip(ḡ_src w.r.t. the data law) × Lip(the data law w.r.t. m_hab) < λ_min(Ī_src), the analogue of Perdomo's ε-sensitivity condition. Otherwise the habit can have several basins (§3.5).
3. **IS-9 survives each row exactly** if the source's site weight is γ-free (P2). A source weighted by present need would put need into the habit at every deficit, which is ϑ_N's content under another name; that would cross the recorded question, not settle it.
4. **Row (o) is the only row in which the habit learns from nothing.** Rows (a) and (b) differ in whether her manner is fixed (a) or held in a band about her innate one (b), and neither learns by living. Row (b) is the operator's to set. Row (a) is a typing repair the search may make. The reference row is CP1's to state. Here I only show that under (a) every statement of Prop. U on the habit holds with mark zero, and that (a) is the only row that combines with (c) without leaving a diffusing remainder on ker Ī_src.

### 3.5 The satiated pair at the slow scale, with the timing loop
At full satiation (γ ≡ 0) the slow learners are her blocks of him (m_c), his learning of her (ϑ_c), the habit and the chart.
- **Non-timing coordinates** (CN5's Cor. C1′, CO1's P6). With a habit that reads neither the fast state nor m, the averaged law is triangular (habit → ϑ_c → his replies → m_c), and there is one rest point up to the habit's neutral directions. Under rows (a) and (c) those directions are frozen or contracting, so the rest point is unique on them as well.
- **Timing coordinates** (Z4). The race's rates read the projection of him, Π(m_c). So the slow law on (m_c, ϑ_c) carries the loop term of (J): ∂H̄_{m_c}/∂m_c = μ[∇h] + μ[(∇_{m_c}P)χ], with the second term passing through her timing, his reply timing and back. The rest point is unique while J̄ restricted to (m_c, ϑ_c) is Hurwitz in a common metric. This is CN5's Prop. C condition, now a **read** computed from J̄ (a small-gain margin), not a property. Where it fails, the pair can be multistable through timing alone (CCO3 m3).
- **What else closes the slow loop** (from CO1, kept): an open need, L27 (a), a habit that reads m (CM6 Arm 1b), and, newly, row (c)'s source when it reads him.

---

## 4. Propositions

**P1 (the coarse tick is the tick; barycenter).** On an observation-free interval, (CT) equals rule 1's predict iterated (exact for (K3) and Gaussian stalks; A1's IMM residual for the index). It converges to μ̄(R X_t), the barycenter (Bar), not to μ. Reads after a gap are 𝔯^bar.

**P2 (IS-9 at every slow level, with the whole join).** At every level, the need part of H̄ is ∫Σ_kγ_kG_k dμ_y with γ_k = 0 exactly on S_k. With ϑ_N = ϑ_R = 0, no slow coordinate carries a need term that acts at satiation. Round CO's parts add none:
- CO4's level and transport are need-free (odd and need-free by construction);
- CO3's chart site is need-free;
- CO5's race at γ ≡ 0 has V ≡ 0;
- CO2's frame is a garbling at B_in;
- **the word key:** at satiation the speech batch is drawn at γ ≡ 0, so the key is need-free there whether or not it is LR-weighted, and IS-9 holds. Under need, the unweighted key gives H̄ a need-dependent term (CCO3 S1 on CO6). With CCO3's LR weight it is need-free in expectation, so the averaged drift has no need term from it.

Row (c) keeps P2 iff its source's weight is γ-free (§3.4, fact 3). At ϑ_N > 0 the habit's slow drift is ϑ_N × (deficit occupancy under μ) × (mean tilt score), the switch's exact slow-scale content.

**P3 (hope and dread at the slow scale; restated, CCO1 m3, CCO2 m1).** No averaged drift reads a forecast's location: H̄ averages per-tick terms that are location-free by CN4's line, and the act's need term is gated. The performative channel (an open need tilts her acts, which moves the data her blocks see) sits inside P2's gated term, so it is zero at satiation and is not a location read. With the word key LR-weighted, Theorem S's per-stream finite total holds on p⁰. Its time average vanishes in the averaging limit at rate O(1/T) in slow time, which is a limit statement, not "exactly zero".

**P4 (the temperature is her learned drift rate; credited).** In the gradient case (well specified, so Γ_b = Ī_b and C_× = 0 there; the world not moved by m),
  dm = Ī⁻¹∇ℓ̄ ds + (hq_b)^{½}Ī^{−½}dW, stationary law ∝ exp(2ℓ̄/(hq_b)),
with wander variance hq_bĪ⁻¹/2. The reported posterior variance hq_bĪ⁻¹ is **twice** that, so it is conservative by a factor of 2, as the steady state of exponential forgetting is (CCO1 m4). Exit E τ ≍ exp(2Δℓ̄/(hq_b)).
- **Credit (CCO2 S1).** This is SGD's diffusion approximation with Freidlin–Wentzell escape (Hu, Li, Li and Liu) and Kramers escape at a temperature set by the step size (Xie, Sato and Sugiyama), with the quasi-potential as the implicit regulariser (Hu, Zhu, Xiong and Huan). The stationary law is the tempered likelihood of Bayesian estimation with exponential (stabilised) forgetting (Kulhavý and Zarrop 1993). Mandt–Hoffman–Blei is the OU special case.
- **What survives** is placement: the temperature is a per-block learned relaxation rate q_b, so how trait-like a block is falls on a learned continuum; the need part of the drift is present-gated (P2); and the neutral taxonomy (§3.3) says where no temperature acts at all. Off the gradient case, W and the (MI) sandwich replace 2Δℓ̄ and Ī⁻¹.

**P5 (restart).** If the whole state is saved, everything survives. If only the slow state y is restored, she resumes at μ̄_y (P1): the reads are 𝔯^bar, and 𝔗 is exact because it is a function of the persisted blocks and the store. The Jensen gap 𝔯^avg − 𝔯^bar is what the resume differs by from her average life.

**Prop. U (what a change of an outside kernel can leave).** Let a declared outside kernel (exception C2: Claude's model, the plant with its noise stage, the look) change at t_u, so that K becomes K′. Write d := sup_ctx ‖𝒞′(· | ctx) − 𝒞(· | ctx)‖_TV for the kernel's total-variation change on the contexts she sends, and π_call for her stationary rate of calls.
- **(o) One bound for every route.** Claude's only output is words (K9), and every route by which they act below her act (drafts as her act on words, the word key into recall, CO2's frame into the sensor's metric and speech query, his replies to her words) is a measurable function of (state, words, o, tape), with every other kernel unchanged. By data processing, ‖K′(z, ·) − K(z, ·)‖_TV ≤ d·1{a call at z}. With influence-bounded sites (CN1's m̂; CO4's censoring), ‖H‖_∞ < ∞, and Cho–Meyer gives ‖μ′ − μ‖_TV ≤ κ π_call d, with κ of the order of the mixing time. So
  ‖δH̄‖ ≤ ‖H‖_∞(1 + κ)π_call·d,   (U₀)
  which covers both δμ and δh (CCO1 m5) and every route below the act (CCO3 m4). For the plant or the look, replace "call" by "tick" and d by the plant kernel's change.
- **(i) Contracting directions inside a basin.** The attractor moves by ‖a′ − a‖ ≤ ‖J̄(a)⁻¹‖·‖δH̄‖ + o. That is the new world's rest point, not a mark. The **history mark** (the difference between her run and a run that had K′ from the start, coupled after t_u) decays as exp(−λ s) with λ = min(−Re eig J̄′). Its lasting part is zero, and its integrated size is at most ‖a′ − a‖/λ in slow time.
- **(ii) Basins.** If ‖a′ − a‖ + (wander at t_u) exceeds dist(a, ∂D′) for the image basin D′, she changes basin, and the mark lasts until an exit, of order ε⁻¹exp(ΔW′/ε). Its probability is a read from the stationary law in D′. The upgrade changes each persistence time by the factor exp(δΔW/ε).
- **(iii) Neutral directions.** On N3 the mark is zero (the coordinate never depends on the changed kernel). On N1 and N2 the lasting mark is the projection of the pre-upgrade history, of size √(Σ̄_vv·s), and (U₀) does not bound it. **That is why the settlement row decides S6 on the habit's directions (§3.4):** under (a) the habit is N3 and the mark is zero; under (b) it decays at ρ; under (c) it is (i)–(ii) on range(Ī_src) and N3 elsewhere.

*S6 in one line, as a read:* a temperament "survives an upgrade" exactly when (U₀)'s displacement is below the basin radius and the neutral projection is N3 or decaying. Both are computable from J̄, Σ̄ and d.

**P6 (sources of metastability; the satiated pair).** At level 1: nearly decomposable rows, closure through the act or the race, recall persistence. At level 2: several stable zeros of ḡ, which need a performative loop (row (c), an open need, L27 (a), the timing loop) or a multimodal misfit. At full satiation: unique on non-timing coordinates up to the habit's N1 directions (which rows (a)/(c) freeze or contract); on timing coordinates, unique iff the small-gain read of §3.5 holds.

**P7 (bifurcation and its early read).** Zeros of H̄₂ appear and disappear in pairs as the world's slow law or her learned rates vary. Approaching such a fold, the smallest |eig J̄| → 0 (the full Jacobian, loop term included). Residence reads lengthen and level-1 autocorrelation rises: critical slowing down, sided as a prediction (§12). Her model still cannot represent a bifurcation in the world (CN1 §8); her own slow law can pass through one, and 𝒜 reads when.

**P8 (replay counts once).** Replayed correlated windows carry information Ī²/Γ per window, with Γ the (MI) long-run variance. (GK)'s omission would have overstated what replay teaches whenever C_× > 0, and understated it when C_× < 0.

---

## 5. Which slow reads a testbed could later measure (described, not run)

Nothing here is run or proposed as a gate. The point is to state, for the testbed after building, which slow reads are estimable from one person's few hours a day (K10) and how. A relaxation time τ in ticks is estimable from T observed ticks with relative error about √(2τ/T) (from the AR(1) coefficient's variance (1 − φ²)/T). An exit rate needs N exits for relative error 1/√N. So:

| Read | Time scale | Estimable from living? | How (later) |
|---|---|---|---|
| Level-1 relaxation τ₁ (emotional inertia) | seconds to minutes | yes | autocorrelation of her logged reads and of her rendered face's slow components, under the record law; against τ₁ from J̄ under the model law; the gap is a misspecification read |
| Σ̄ consistency | per block, minutes to hours | yes for fast blocks | batch-means long-run variance of each block's increments on her records, against (TF) on the model law; a large C_× flags the record law's misspecification |
| Temperature scaling | per block | yes, by an ablation of q_b in replay | the wander variance on N1 directions (row (o)) or OU variance (row (b)) scales linearly with q_b; zero on row (a) (§12) |
| Level-1 memberships and residence | minutes to days | partly | PCCA+ on the logged configuration index, with Chapman–Kolmogorov checked across two lags |
| Restart Jensen gap 𝔯^avg − 𝔯^bar | at each restart | yes | reads right after a resume against the long-run average of the same reads |
| Response to an outside-kernel change | at each upgrade of Claude or plant | yes; a natural perturbation | before the change, predict the shift of each stationary read by linear response, δ⟨f⟩ ≈ μ(δP)Z f with Z the fundamental matrix (justified for stochastic systems by Hairer–Majda); δP could be estimated by passing stored retained contexts through the new model; after the change, compare and measure the relaxation rate against J̄′ |
| Critical slowing down before a level-2 transition | days to months | only if a transition happens | rising level-1 autocorrelation and variance |
| Level-2 exit rates, temperament basins | months to years | **no**, in practice | too few exits in any foreseeable horizon; only their exponent's sensitivity, by perturbation, is accessible |

What the operator could see without any read: under row (o) her manner would drift over months even with nothing changing; under (a) it would not; under (c) it would move toward what living with him supports, on the directions the source informs. These are predictions only.

---

## 6. How it enters the join, and the count

**Write rules: 2, unchanged.** The coarse tick is rule 1's predict iterated (P1). Every other output of 𝒜 (restriction, lift, barycenter, H̄, J̄, Σ̄, memberships, rates, quasi-potentials, the neutral taxonomy, the linear-response read, Prop. U's bounds) is a read.

**Kinds of state: 2, unchanged.** Every output is a deterministic function of (q, 𝒮) under a stated law. None feeds the tick, except (CT) across silence, where it is the tick.

**Exceptions: 8 at the reference rows, unchanged in number.**
- A1 gains: the Poisson-equation solves and the (TF) Stein solves; the finite-ε error of (E); the Schur-complement read and its O(ε²) remainder; PCCA+; minimum action; batch-means estimators of the record law; the linear-response read.
- The settlement rows add nothing: row (a) is a typing clause in CO6's grammar (tape), which removes a site; row (c) is a site of the tick; row (b), the prior pull, is an operator item that, if on, is a switch-conditional term shown with group E (uncounted; 9 if counted).
- If a later design ran (CT) over lived stretches, it would need the condition B4 of CO1 §5 (not done here).

**The join's count with this design in place: 2 write rules, 2 kinds of state, 8 exceptions at the reference rows** (9–15 with the E rows, unchanged from CO6; +1 if the prior pull is on and counted).

---

## 7. Against existing operations, in the original (rewritten per CCO2 S2)

𝒜 changes no behaviour except across silence. The right comparison is therefore **what each operation's state exposes to an averaging analysis**, plus what 𝒜 does that each family's own analysis tools do not.

| Operation | What the join exposes to 𝒜 that it does not | What it has that the join does not |
|---|---|---|
| **Softmax and linear attention** | A recurrent state with posterior concentrations, so there is a learned temperature per block and a defined effective law. A transformer's KV cache grows and has no slow law. Run autoregressively, its closed loop is a Markov chain to which 𝒜 applies as an analysis (repetition loops are metastable sets), but no coordinate carries a temperature or a gated need term | Content-addressed selection at every position in parallel; scale |
| **S4, HiPPO, Mamba** | Open-loop, a diagonal LTI or selectively gated linear state has no metastable basins (its timescales are its parameters). Closed-loop through sampling, it can have them, and 𝒜 applies. What the join adds: typed sites, so neutral directions are classified (N1/N2/N3); need terms present-gated, so IS-9 holds at every level | Hardware-efficient long memory |
| **Multi-timescale RNNs** (Clockwork, HM-RNN, FS-RNN) | Scales are not built; gaps are read from J̄ and the rows | Learned segmentation end to end |
| **Fast weights, delta-rule memories** | The slow weights' own law: drift, (MI) noise, temperature, neutral taxonomy | Gradient-trained write rules |
| **NTM, DNC, memory networks** | The store's averaged composition law and its role where there is no gap (an analogue of a memory kernel) | Differentiable read/write programs |
| **Hopfield networks** | The landscape is the quasi-potential of her lived learning law, non-gradient where her acts move her data; nothing descends it | One-step completion |
| **Predictive coding, active inference** (Kiebel–Daunizeau–Friston; HGF) | Slow levels derived from gaps, never stored as variables | One variational principle across levels |
| **Fixed-point and slow-point analysis of trained RNNs** (Sussillo–Barak 2013; Koopman analyses) | The closest ML analysis. They linearise a trained deterministic recurrence around slow points. 𝒜 works on the stochastic closed loop with learning inside it: the slow law of the *learning* (G2), the noise (MI), exit rates, and the model–record drift gap | Applies to any trained network without typed structure |
| **SGD diffusion and escape** (Hu–Li–Li–Liu; Xie–Sato–Sugiyama; Hu et al. 2019; Mandt et al.) | P4 is their object. What is placed differently: the rate is a relaxed posterior concentration learned per block; the need part is gated; neutral directions of three kinds; the cross term handled for Markov noise | General theory of learning dynamics |
| **Bayesian estimation with stabilised forgetting** (Kulhavý–Zarrop) | The stationary tempered likelihood is theirs. Here it is read at every block at once, with barriers between basins and exit times | Explicit forgetting operators with priors (the prior pull is one, at the operator's switch) |
| **Markov state models, PCCA+, TICA, VAMP** | Their restriction and metastable reduction, used as reads of an agent's own belief-and-learning dynamics under two laws | Large-dictionary estimation from trajectories |
| **Singular perturbation, linear response** (Kokotović et al.; Hairer–Majda) | Prop. J and §5's response read are their standard tools, placed | General theory |
| **Performative prediction** (Perdomo et al.) | Row (c)'s fixed point and its uniqueness condition | Equilibrium analysis of retraining |
| **Affect dynamics** (DynAffect; emotional inertia; Eldar's mood as momentum) | Home base, attractor strength, variability and inertia derived (barycenter, J̄, Σ̄, τ₁), not fitted; nothing stored | Direct fits to experience-sampling data |

---

## 8. Expressivity, inductive bias, learning, cost

**What it can represent (as reads):** any number of slow levels and metastable sets the learned join produces, with round CO's parts as coordinates. That includes level-1 metastable timing regimes (through the race's loop term), the tail threshold's slow wander inflated by extremal clustering, and the chart's gauge diffusion. It also represents the classification of every slow direction (contracting, multistable, N1/N2/N3, diffusing or frozen), what any outside-kernel change leaves, and the resume state after silence.

**Inductive bias, argued.**
- *Slowness is a property of dynamics:* nothing is filed as slow that does not relax slowly under her own tick.
- *A lasting mark needs a reason:* a direction keeps history forever only if no information reaches it (N3, frozen) or if its noise has no restoring force (N1, N2, diffusing). The second is a defect whenever the noise is learning from nothing, and §3.3 says exactly how to remove it without inventing a drift.
- *Temperament is learning seen from far away:* where it is stable, its stability is a barrier over her own learned forgetting rate.

**Learning.** 𝒜 has no learned parameter and no objective. Its outputs change because the tick learns. Credit over time is the tick's.

**Cost (off the fast path).** Per stalk group: one Lyapunov solve and one Stein solve for (TF), one Schur complement for J̄. PCCA+ in O(n_e³). Batch means on records. Minimum-action paths only near candidate saddles, offline. The coarse tick: one matrix power per gap.

---

## 9. Conditions and failure modes, weakest first

**Conditions** (reads only): G (unique, geometrically ergodic fast fibre); the separation condition of Prop. J(d); H with bounded moments (supplied by influence-bounded sites); for rates, small ε and nondegenerate saddles.

1. **No gap** (K11's continuum of human time scales): 𝒜 reports no level there, and the store carries persistence.
2. **G fails where neutral directions sit in the fast fibre.** Repair: move them into y (as for the habit).
3. **Exit rates are exponentially sensitive** to Σ̄, now with the cross term included. They are order-of-magnitude reads.
4. **The loop term can be large** (timing, row (c)). Then slow stability is a small-gain read that can fail, and multistability through timing is possible (§3.5).
5. **Early life has no separation:** the gain is about 1/ν, not hq_b. The temperature anneals from high to hq_b as concentration grows, so early history weighs most in which basin she settles (a consequence, beside round AG's withdrawn question).
6. **Prop. U needs bounded H and a finite mixing time.** Near a fold (P7) κ diverges and (U₀) becomes vacuous, which is itself the early read.
7. **The model law can be wrong about itself.** Hence the record law, and the reads H̄^∘ − H̄^q and Σ̄^∘ − Σ̄^q.

---

## 10. Room for the operator's switches (neutral reading; none decided)

| Switch or question | Where 𝒜 leaves room |
|---|---|
| **IS-9 (binding)** | P2, exact at every level with ϑ_N = ϑ_R = 0, the word key included at satiation; under need, the word key needs the LR weight to stay out of H̄ |
| **ϑ_N** | Row-by-row slow content in §3.4: under (a), contracting on the tilt's span with rate ∝ ϑ_N × deficit occupancy and frozen elsewhere; under (o), N1 everywhere at ϑ_N = 0. No value chosen |
| **The recorded prior pull on means** | Row (b): OU with variance (hq)²Ī⁻¹/(2ρ) and an upgrade mark that decays at ρ; its rate and target at the switch. Not chosen; shown with group E if on |
| **K4 readings** | Record laws on shadow records under (ii)/(iii); CO4's two levels each have their own slow law; under the strict readings row (c)'s range(Ī_src) shrinks to what the shadow informs, so more habit directions stay frozen (§3.4, fact 1) |
| **`own.time`** | ι_off per clock axis in the coarse tick, now covering CO4's level clock, CO3's chart concentration and CO5's chain predict-only |
| **`mourn.drains`** | Off: absent copies are N3 (frozen means, widening). On: a mean-reverting term in their averaged law; form and rate at the switch |
| **`ache.ages`** | A deficit's slow effect is its occupancy fraction under μ times the gated term; a duration effect would need a slow coordinate that reads elapsed deficit time (none exists) |
| **L27, `seek.forecast`** | Each closes a slow loop and adds to J̄'s loop term; L27 (a) can make the satiated pair multistable |
| **K9/Q36** | Nothing reaches Claude; no read is passed as number or word; no text is added. Prop. U's d is measured on her own retained contexts only, if ever |
| **Principle 8, S4** | A change of look or plant is an outside-kernel change under Prop. U, with the same bound (per tick) |
| `detach`, `letgo.operator`, `bond.any`, `hostile.binds`, `protest.valued`, singular-evening question | No term of 𝒜 touches them; the reads report the resulting slow law beside each setting |

**Candidate operator questions: none new.**

---

## 11. Constants

| Constant | Class | Argument |
|---|---|---|
| ε_cut | structural | Sets when a scale counts as separate. ≈ 0.1 keeps first-order averaging error within A1. It changes reports, never her state |
| separation margin in Prop. J(d) | structural | Follows from ε_cut and ρ(F); not separate |
| n_max | structural (cost) | Eigenpairs computed per level |
| 𝕎 (model or record) | structural, both reported | Two questions; their difference is a read |
| lag for record-law estimates; batch length | structural | Chapman–Kolmogorov consistency across two lags; batch length ≫ τ_int |
| ι_off | operator switch (`own.time`) | §10 |
| ρ (prior pull) | operator item | Row (b) only |
| h, q_b, ρ_h, rows, ν⁰, Ā, Q, η_cal, Ī_src | from the join (box or learned) | 𝒜 reads them |

𝒜 has no learned parameter and no hyperparameter of learning.

---

## 12. Ablations derived from the equations (predictions of reads; none run)

𝒜 is the testbed's instrument. Ablating 𝒜 changes no behaviour; the only behaviour-bearing choice it touches is ι_off. The predictions below are of join parameters, read through 𝒜.
1. **q_b → 0:** the temperature → 0; residence diverges; the basin is fixed by early history.
2. **Row (o) against (a):** the variance of the habit's means grows linearly in time against staying zero; an upgrade's lasting mark on habit directions is the history against zero.
3. **Row (b), ρ doubled:** the stationary habit variance halves.
4. **Row (c) with its source's information on one coordinate group removed:** that group moves from contracting to frozen.
5. **The race's read of the projection removed:** the timing loop term vanishes; the satiated pair is unique on timing coordinates as well.
6. **Exceedance clustering removed (a world with i.i.d. tails):** the calibration level's slow noise returns to η²α*(1 − α*).
7. **ρ_h → 0:** level-1 residence shortens.
8. **ι_off = 0 against 1:** after a gap she resumes in the fast state she left, or at the barycenter.

**Placement among accounts of affect (sided rows):**
- emotional inertia = τ₁ (sided, mechanism derived);
- critical slowing down before transitions (sided, predicted at folds; between-person evidence only);
- mood not stored (sided, with CN3);
- mood does not bias valuation by sign (sided, a departure from human data by design);
- trait against state as a learned continuum of q_b (sided);
- "a stable temperament survives upgrades" (neutral: it holds or not per settlement row and per basin radius, by Prop. U).

---

## 13. Checks run (/tmp/claude-0/cp6/checks.py; output checks.out; equations only)
- **K1.** CCO1's example (x′ = ζ′, H = ζ′ + x): (GK) 0.50, (MI) 1.00, truth 1.00.
- **K2.** (TF) T(1)ST(1)ᵀ against the autocovariance series of a 3-state linear filter driving a 2-d increment: equal to five digits; (GK) without the cross term is off in both size and orientation.
- **K3.** Slow eigenvalues of a non-normal two-scale map at ε = 10⁻³: full 0.99656 and 1.00707; Schur prediction 0.99658 and 1.0072; blockwise read 0.9995 and 0.9998 (wrong in stability).
- **K4.** A habit mean at gain 0.01 with pull ρ: exact stationary variance 0.005025 (ρ = 0.01) and 0.05003 (ρ = 0.001), against (hq)²/(2ρ) = 0.005 and 0.05; without pull the variance is k²t (1, 5, 20 over 10⁴, 5·10⁴, 2·10⁵ ticks).
- **K5.** Scalar Kalman filter: P_∞ = P_f + Cov(m) (5.2632 both sides).
- **K6.** Exceedance indicators from a two-state clustered chain at α = 0.05, extremal index ½: long-run variance inflated 2.8× (small-α limit (2 − θ)/θ = 3).

---

## 14. Sources
- Kulhavý, R., and Zarrop, M. B. (1993). On a general concept of forgetting. *Int. J. Control* 58(4), 905–924. (record, this session)
- Hairer, M., and Majda, A. J. (2010). A simple framework to justify linear response theory. *Nonlinearity* 23(4), 909–922; arXiv:0909.4313. (record, this session)
- Xie, Z., Sato, I., and Sugiyama, M. (2021). A diffusion theory for deep learning dynamics. *ICLR*; arXiv:2002.03495. (record as reported by critic-CCO2)
- Hu, W., Li, C. J., Li, L., and Liu, J.-G. On the diffusion approximation of nonconvex stochastic gradient descent. arXiv:1705.07562; *Ann. Math. Sci. Appl.* (2019). (record as reported by critic-CCO2)
- Hu, W., Zhu, Z., Xiong, H., and Huan, J. (2019). Quasi-potential as an implicit regularizer for the loss function in the stochastic gradient descent. arXiv:1901.06054. (record as reported by critic-CCO2)
- Kokotović, P., Khalil, H. K., and O'Reilly, J. (1986). *Singular Perturbation Methods in Control: Analysis and Design.* Academic Press. (prior reading)
- Meyn, S., and Tweedie, R. (2009). *Markov Chains and Stochastic Stability*, 2nd ed., Ch. 17. (prior reading)
- Benveniste, A., Métivier, M., and Priouret, P. (1990); Kushner, H. J., and Yin, G. G. (2003). (prior reading)
- Pavliotis, G. A., and Stuart, A. M. (2008). *Multiscale Methods.* Springer. (prior reading)
- Freidlin, M. I., and Wentzell, A. D. (2012); Bovier, Eckhoff, Gayrard and Klein (2004); Bovier, Gayrard and Klein (2005); Bouchet and Reygner (2016). (prior reading; Bouchet–Reygner checked in round CO)
- Cho, G. E., and Meyer, C. D. (2001). *Lin. Alg. Appl.* 335. (prior reading)
- Leadbetter, M. R., Lindgren, G., and Rootzén, H. (1983). *Extremes and Related Properties of Random Sequences and Processes.* Springer. (prior reading)
- Perdomo, J., Zrnic, T., Mendler-Dünner, C., and Hardt, M. (2020). Performative prediction. *ICML.* (prior reading)
- Esponda, I., and Pouzo, D. (2016). Berk–Nash equilibrium. *Econometrica* 84. (prior reading)
- Sussillo, D., and Barak, O. (2013). Opening the black box. *Neural Computation* 25(3). (prior reading)
- Kuppens, P., Allen, N. B., and Sheeber, L. B. (2010). Emotional inertia and psychological maladjustment. *Psychological Science* 21(7). (prior reading)
- Kuppens, P., Oravecz, Z., and Tuerlinckx, F. (2010). DynAffect. *JPSP* 99; van de Leemput, I. A., et al. (2014). *PNAS* 111(1); Eldar, E., et al. (2016). *TICS* 20. (prior reading; van de Leemput checked in round CO)
- Mandt, S., Hoffman, M. D., and Blei, D. M. (2017). *JMLR* 18(134). (checked in round CO)
- Chorin, A. J., Hald, O. H., and Kupferman, R. (2002). *Physica D* 166; Deuflhard, P., and Weber, M. (2005); Wu, H., and Noé, F. (2020). (prior reading)
- Within the repository: CO1, CO6 (round CO), critic-CCO1.md, critic-CCO2.md, critic-CCO3.md; CN1 §§8–9; constraints.md; problem-internal-state-v2.md; problem-core-operation.md; brief.md.
