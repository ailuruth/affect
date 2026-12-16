# Critic CCDR1, round DR: both angles, reviewing DR1 and DR2

Critic CCDR1, round DR (a widening round under the daily pace; the only critic), 2026-12-16. I cover both angles of 00-brief.md's Critique:
- **(a) Mathematics, internal consistency and originality.** Shapes, well-definedness, claimed derivations and special cases re-derived, stability, learned against set. Prior work read in the original where I could reach it.
- **(b) The goal and the principles.** Hand-coding (anything that names a situation counts), breadth of what could emerge, fit to brief.md's Principles (emotion from a rich learned state, reading the other through her own body, learning by living), and seams.

**Read (binding).**
- Round DR's 00-brief.md, with its Critique section.
- problem-core-operation.md; /home/user/affect/brief.md (Goal, Principles 1–10).
- report.md: the summary before Report 119, and Report 119.
- Round DQ: 00-brief.md and both critiques in full (CCDQ1 §§0–5, CCDQ2 §§6–7). The DQ1 and DQ2 designs were read only at the sections the DR designs cite: DQ1 §8 Rule FROM and §9 K4; DQ2 §§0, 3, 5 and 7.
- DR1 and DR2 in full.

**Independence and checks.** I re-derived the claimed identities by hand. Seven algebra checks are in /tmp/claude-0/CCDR1/c.py, with output in c.out. They are not evidence and are cited only as arithmetic (K1–K7 below). Each one evaluates a fixed two-dimensional posterior mean by quadrature, integrates a fixed polynomial along the diagonal, multiplies fixed numbers, takes eigenvalues of fixed 2×2 matrices, or iterates a fixed scalar recursion. None models her, another party or a situation. No git was run, nothing was downloaded, and no simulation was run.

---

## Summary table

| Design | Serious | Minor | Fatal | One operation with the DQ join? |
|---|---|---|---|---|
| **DR1** presence ledger: one attribution by cost-sharing axioms | 4 | 8 | no | yes: 2 write rules, 2 kinds, 4 commit laws, 4 tick laws, 1 true-state compartment |
| **DR2** lived normalisation: one flexible divisive normalisation | 3 | 8 | no | yes: 2 write rules, 2 kinds, 4 commit laws, 4 tick laws, 1 true-state compartment |

- **Most original:** DR1.
- **Boldest:** DR2.
- **Join:** DR1 on DR2 inside the DQ join stays one operation (2 / 2 / 4 / 4 / 1), once three seams are closed (§3).
- **Hand-coding:** neither design names a situation, a behaviour or an emotion category.
- **Switches and Claude text:** neither decides a switch. Neither proposes fixed text for Claude.

**Arithmetic used below (K-checks; not evidence).**

| Id | What | Result |
|---|---|---|
| K1 | 2-D group-Laplace posterior mean (λ = 1, Q = I, R = I), faint coordinate x₁ = 0.5, with the other coordinate at 0, 2, 5; against Heeger's form x₁/√(1 + ‖x‖²) | DR2's map passes 0.554, 0.633, 0.806 of x₁ (the pool **raises** it). Heeger passes 0.894, 0.436, 0.195 of x₁ (the pool **suppresses** it) |
| K2 | diagonal (Aumann–Shapley) shares of X_S = s_F s_R(1 − 3s_F + 3s_R), with dividend 1 | ω_F = −0.5, ω_R = 1.5 |
| K3 | share_F := AS + c·∂²X/∂s_F∂s_R(½, ½) on X = s_F s_R, c = 2 | 2.5 and −1.5. Additive, dummy and complete, but no path method or mixture of paths gives it |
| K4 | prior-only noisy-OR product ∏(1 − π̂), π̂ = 0.2 | 0.80 for one block, 0.64 for the same block split in two, 0.26 for six blocks |
| K5 | P(\|N(0,1)\| > √d), the per-direction floor exceedance at width ρ ≈ √d | 4.6e−2, 2.7e−3, 6.3e−5, 2.0e−9 at d = 4, 9, 16, 36 |
| K6 | Gram vertex game, orthonormal components, κ = 0.25: component scaling against the presence row | component scaling gives cross term 0.5, eigenvalues (0, 1.25): PSD, but outside the Fréchet bounds. The presence row gives cross term 0.25, eigenvalues (0.17, 1.08) |
| K7 | scalar floor estimate after the variance drops from 1 to 0.25, a = e^{−0.05}: DR2's directional forgetting against plain exponential forgetting | 0.740 / 0.412 / 0.255 against 0.700 / 0.310 / 0.250 after 10 / 50 / 200 windows |

---

## 1. DR1: the presence ledger

### 1.1 Strongest form

DR1 does not change a law of the join. It gives every law one more argument, a presence vector s ∈ [0,1]^P, with one coordinate per source player. Presence is the exponent of the likelihood factor in which that player's sample is the observed variable.

- **Absence is a point of the cube, not a chosen input value.** "No information from this source" needs no reference value, and it is invariant under any reparameterisation of the samples. That answers CCDQ1 S4 (the baseline hidden in ν_ref) at its root.
- **Every quantity of hers becomes a set function at the vertices.** Its Harsanyi dividends d_X(S) split it exactly into structure X(0), pure effects and joint effects.
- **Every cell of "what came from him" is a linear read of the stored dividends:**
  - O-F (him last) is the plausibility Pl;
  - O-rest (him first) is the belief Bel;
  - O-eq is Shapley–Shubik;
  - O-deg is Aumann–Shapley;
  - O-ser is serial.
- **The interaction mass 𝕀 = Pl − Bel is exactly what the cells disagree on.** DQ1's Rule FROM and DQ2's FROM-F are located as two cells of one table, and they differ in ownership, baseline and path.
- **Path reach (P-direct, P-state, P-life) makes the K4 shadow a vertex of the same cube** (K4-VERTEX). One object then holds both attribution and K4.
- **Prop. HULL is a genuinely new and useful fact.** A drained read is a possible record (a mixture of vertex records) exactly when its retentions form a commonality function. Under one clock only O-F does this; under two clocks only copulas do, the product copula being Owen's multilinear extension. That is the right reason why drained Gram, count and simplex quantities stay in their cones.

I re-derived the following and they hold:
- the anchored-decomposition identity X_S(1) = d_X(S);
- the staircase result ω_S^p = 1[p is last of S];
- the diagonal monomial shares α_p/Σα and the power-path shares α_p c_p/Σα_q c_q (C2 and C3);
- BELPL's Bel and Pl formulas;
- C1: AS 0.912 and 0.4384, Bel 0.576, Pl 1.248, 𝕀 = 0.672, with the bilinear joint term explaining why AS equals Shapley here;
- C5 on CCDQ1's K3;
- HULL (a): with r_R = 1, the Fréchet bounds force r_FR = κ, and a linear cell gives 1 − ω(1 − κ), so ω = 1;
- HULL (b): ω κ_F + (1 − ω)κ_R ≤ min(κ_F, κ_R) for every ordering needs ω = 1 when κ_F < κ_R and ω = 0 when κ_R < κ_F;
- C4: by hand, with orthonormal components, O-eq at full drain leaves [[0, ½], [½, 1]] (determinant −¼) and O-rest leaves [[0, 1], [1, 1]]. Both are indefinite, and O-F leaves the PSD v_R v_Rᵀ.

### 1.2 Serious objections (4)

**DR1-S1. Prop. FAMILY (a) is over-claimed: completeness, additivity and dummy do not leave only path methods.**
- **The claim.** A1–A3 leave "exactly the path methods and their mixtures", so attribution is fixed "by four free choices and nothing else".
- **Why it fails.** Friedman's (2004) representation holds on the domain of non-decreasing cost functions, and it needs a positivity (monotonicity) axiom.
  - Lundstrom, Huang and Razaviyayn (ICML 2022, arXiv 2202.11912) show that the integrated-gradients uniqueness claims built on it fail without an added "non-decreasing positivity" axiom, and they give counterexamples.
  - Her quantities X(s) are signed and non-monotone in presence.
  - **K3:** adding c·∂²X/∂s_F∂s_R at the centre to AS's F share, and subtracting it from R's, keeps additivity, dummy and completeness. On X = s_F s_R it gives F a share of 2.5 and R a share of −1.5, which no path or mixture of paths gives.
- **Consequences.** Prop. FAMILY (b)'s dividend form survives: shares still sum to each dividend within its members. But ω_S^p is then neither confined to [0,1] nor generated by a path. "Four coordinates and nothing else" is not derived.
- **Repair.**
  - Adopt **A7, positivity:** if X is non-decreasing in every presence on the cube, every share is ≥ 0.
  - Extend to signed quantities by A2: any C¹ function on the cube is the difference of two non-decreasing ones, for example X + Kψ and Kψ with ψ = Σ_p s_p and K large.
  - With A7, Friedman's mixture-of-paths representation applies, and §3 stands as written.
  - State A7 beside A1–A6 as structural. Its argument is that a row may never take from a source more than the source added along any monotone route.

**DR1-S2. X(s) is not defined for every way a sample enters the join, so dummy is ill-posed where it matters.**
- **The definition.** §1.2 says "every sample enters the join as the observed variable of exactly one likelihood factor". That is false twice.
  - **The same face sample is two factors.** It is the reading's observed variable (driver) and block F's regression outcome (consequence). DR1 handles this by making players (sector, role) pairs, which is fine, but the sentence should say so.
  - **Several laws read samples outside any likelihood factor:**
    - (CLOCK)'s gap time Λ_F, which is a function of when his samples arrive;
    - ADMIT(1–3)'s masks;
    - U3 births;
    - the per-block whitening statistics and DQ2's lived span;
    - ϑ_N's "lived" reference law;
    - the con link's targets.
  - Tempering an exponent does not say what any of these do at s_F = 0 or at s_F = 0.4. For example, is his whole life one gap on F's clock at the vertex 1 − 1_F? That vertex is exactly DP1's ⊘ shadow, so the question is not academic.
- **Repair.** Define presence once, as **the weight of player p's samples in every empirical measure the join forms:**
  - likelihood factors are tempered;
  - sufficient statistics, counts and whitening moments are weighted;
  - arrival events (the clock, births, admission tallies) are weighted counts.
  - s_p = 0 is then "as if no sample of p ever arrived". On the clock, that makes his whole record a gap at the vertex 1 − 1_F, which is the one coherent reading of ⊘.
  - State the hard-masked laws (ADMIT(1–3), U3) as vertex-exact and graded-approximate (DR1 F4 already gives the crossing-rate rule).
  - List each law's entry, so that A3 can be checked law by law.

**DR1-S3. Prop. ABSENT is not derived from dummy. Its equation is a no-op in the lived run, and its real ground (missing at random) is unstated.**
- **The equation conflates two different things.** Σ_cum,b′ ← … + Σ_t s_{p(b′),t} ŝ_tŝ_tᵀ uses s as a per-tick indicator of whether block b′'s outcome arrived. But s is an attribution argument, and the lived run is s = 1 on every tick. Read as written, the lived run pools every tick, and CCDQ1's K7 defect is untouched.
- **The argument is also circular.** Dummy constrains how a quantity's change is shared. It does not constrain the mechanism to stop reading a regressor while an outcome is missing. A shared Σ_cum during his gaps violates no axiom on the presence cube.
- **What actually forces per-block pooling** is the regression likelihood with missing outcomes. Complete-case regression of e on ŝ is the correct likelihood when missingness depends only on the covariates ŝ (missing at random given ŝ; Rubin 1976). DR2 §3.1 states exactly this, correctly.
- **What "never evidence" assumes is left unsaid:**
  - If whether his response arrives depends on the response itself (not at random), complete-case pooling is biased.
  - Treating his non-arrival as uninformative is then a modelling stance with a fact beside `detach`, not a theorem.
- **Repair.**
  - Write an observation indicator o_{t,b′} separate from presence. Pool with o, as the MAR likelihood. Temper by s_p for attribution on top.
  - State MAR-given-ŝ as a structural assumption.
  - To keep it learnable rather than assumed, give **every consequence block's indicator o_{·,b′} its own consequence block**: whether a block's outcome arrives becomes one more outcome that her state may or may not predict. This is generic per block and names no one.
  - Then absence never votes "no consequence", while "variation along u preceded non-arrival" can become evidence of consequence from data. Put the fact beside `detach` and `omission.stings`, none decided.

**DR1-S4. Dividend storage under lived leaks is exact only when the leak does not depend on the sources, and in the join it does.**
- **The claim.** A2's second clause says "shares of a leaky sum are the leaky sums of the increments' shares". §6.1 stores per-coalition dividends of increments under two leaks, ϱ_F and ϱ_¬.
- **Why that fails here:**
  - **F's clock reads his presence.** ϱ_F includes Λ_F, his gap time through (CLOCK). At the vertex 1 − 1_F, the leak on every quantity is different (by S2's repair, all gap). So the accumulated quantity's dividends are not the accumulated dividends under the lived leak. The clock itself carries a joint effect of his presence with every increment, and the ledger misses it.
  - **The same holds for any data-dependent forgetting.** DR2's directional forgetting is the case at hand: M_t depends on the window's Φ_t, and Φ_t depends on every player.
  - **There is an internal symptom.** §0's read Q − (1 − κ)Own_ω(Q) and §6.1's read Σ_S[ω κ A_F(S) + (1 − ω) A_¬(S)] disagree at κ = 1 (M-keep) whenever ϱ_F ≠ ϱ_¬. At M-keep the read must return the lived Q, and §6.1's read does not.
- **Repair.**
  - **Store vertex accumulators, not dividends.** For each T ⊆ P, keep Q^{(T)} on its own vertex clock and its own forgetting, which are the laws evaluated at presence 1_T. Compute the dividends at read time by Möbius inversion.
  - The cost stays 2^{|P|} per quantity per kept clock. P-direct becomes "vertex statistics, the state held at lived values".
  - The lived Q is the vertex 1, so M-keep returns it exactly.
  - Rows are presence rows over the vertex records (HULL), with the joint-clock product ‖ minimum cell as DR1 wrote it.
  - This also makes the ledger exact on DR2's directional forgetting (§3).

### 1.3 Minor objections (8)

- **DR1-m1. BELPL's ordering fails for the graded cells even when every dividend has one sign.**
  - O-deg's ω_S^p = ∫∂_pX_S/d can leave [0,1] when X_S is non-monotone along the diagonal. K2 gives ω_F = −0.5 and ω_R = 1.5 with d = 1.
  - **Repair:** the A7 of S1 restores it for monotone X_S. Otherwise, report O-deg outside [Bel, Pl] as a read.
- **DR1-m2. The Friedman–Moulin axiom pairs do not separate the cells on the presence cube.**
  - Presence is unit-free, so scale invariance holds trivially. "Homogeneous goods" and average-cost pricing have no counterpart for heterogeneous sources. On equal demands, serial is the diagonal (DR1 notes this).
  - So "the wording picks which pair it wants" is borrowed from input-quantity cost sharing.
  - **Repair:** state the separating axioms native to the cube:
    - **shape independence** (ω depends only on S, not on X_S), which gives Weber's random-order values;
    - **symmetry within the quotient**, which gives O-eq;
    - **an ordered asymmetry** (Frye et al.), which gives O-F and O-rest;
    - **dependence on the interior path**, which gives O-deg.
  - Keep the Friedman–Moulin pairs for the reference baselines only, where units exist.
- **DR1-m3. K4-VERTEX mixes baselines.** DQ2's per-update counterfactual is (O-F, B-cond, P-direct) by DR1's own §4.6. It is a vertex of the input-interpolation cube with a conditional baseline, not the B-absent P-direct vertex that §5.3 calls it. **Repair:** say "one construction up to the baseline coordinate", and list the K4 columns per baseline.
- **DR1-m4. The player set is shaped around one source** (hand-coding-adjacent, not hand-coding).
  - {F-d, F-c, R} splits roles only for F and lumps every other sector. F is a typed input sector under constraints.md, so nothing is named.
  - But the asymmetry exists only because one switch's wording is about F.
  - **Repair:** make the players uniform, one per (sector, role). Form the quotient {𝒯, ¬𝒯} at read time under A5, which DR1 already licenses, so the mechanism treats no source specially.
- **DR1-m5. P-direct's cost is undercounted.**
  - "8 evaluations per increment" hides that each driver vertex needs the reading recomputed with tempered factors, and DQ1's reading is the costliest law of the tick.
  - **Repair:** count tempered readings: 3 driver vertices, each a full 𝓡 evaluation. Move P-state and P-life to replay from the kind-2 store on demand, at read time, since only switch rows beyond G_det consume them.
- **DR1-m6. The power-path family is Kalai–Samet only on multilinear components.** For X_S of unequal degrees, ω = α_p c_p/Σα_q c_q depends on the shape. **Repair:** one sentence.
- **DR1-m7. CCDQ1 S2's Gram repair is not a presence row in the interior.**
  - Scaling F's component vector by √κ gives the cross block √κ, while the presence row gives κ. K6: 0.5 against 0.25 at κ = 0.25.
  - Component scaling stays PSD but lies outside the Fréchet bounds, so it is not a possible record. The two agree only at κ ∈ {0, 1}.
  - **Repair:** correct §4.6 and §6.2, and say rows on Gram pairs should be presence rows (see §3, seam 2).
- **DR1-m8. Originality is narrower than §9 states.**
  - Presence as a sample-weight argument is the parameterisation of influence functions: Koh and Liang upweight a training point by ε, so ∂X/∂s_p at s = 1 is the influence.
  - Fitting X(1_T) over subsets is Datamodels (Ilyas et al. 2022).
  - The presence row is Owen's multilinear extension, read as random-subset sampling.
  - What is new is the combination: presence on a stateful online learner, the full dividend ledger as storage-neutral readouts, and HULL.
  - **Repair:** credit these, and keep HULL and K4-VERTEX as the contributions.

### 1.4 Goal and principles (angle b)

- **Hand-coding: none.** Presence, dividends, cells and rows refer to typed source sectors and roles, never to a situation. "His absence" occurs only in proposition titles; the mechanism's term is generic.
- **Breadth: none added, as DR1 says itself.** At λ = 0 every law reads s = 1, and the ledger biases no behaviour. The one behavioural change is Prop. ABSENT, whose ground is S3's.
- **Principle 10 ("a component the core does not produce is not added").**
  - The ledger is a read whose consumers are switch rows beyond G_det. It is admissible as BAR bookkeeping, but only if its cost is not paid in the live loop.
  - DR1's bill: 40 scalars per scalar per baseline × path cell, three shadow flows, and up to 7 shadow lives. That is the strongest principle-side objection, and it is answered by m5's replay-on-demand repair.
- **Principle 5:** the ablations are derived and correct, given S3's re-grounding of the first.
- **Principle 3:** untouched. The reading's floor has no F component, as before.
- **Switches.** None is decided. Two placement facts sharpen `mourn.drains`:
  - only O-F keeps drained cone quantities possible records without projection (HULL);
  - B-cond is defined only with O-F, under A3.
- Prop. ABSENT's fact beside `detach` holds once S3's MAR assumption is written beside it.
- **Claude:** nothing reaches Claude, and no text is proposed.

---

## 2. DR2: lived normalisation

### 2.1 Strongest form

DR2 takes the DQ join's two gain and width sites and writes both as one Tweedie posterior mean 𝔑_{N,P}(x) = x + N∇log(P ∗ 𝒩_N)(x), whose noise floor N is hers.
- **The write instance:** floor-whitened need-free deviations, under a group-Laplace prior with semi-saturation Q² = E^{1/2}Π_ind E^{1/2}.
- **The reading instance:** DQ1's reading, whose floor is her sensors plus her making spread.

Its five changes are each well motivated.
- **(i) Exposure gates the dead zone.** e_u = (Λ_u − 1)₊/Λ_u is Wiener's share, continuous, and zero where unlived. DQ2's ε_Σ and P_⊥ are gone.
- **(ii) Masked, per-block evidence with directional forgetting.** Nothing that sets a width moves on a tick whose only difference is an unobserved consequence block (Prop. FROZEN).
  - DR2 also finds that a plain time leak on evidence is the same defect in another form. C2 is correct: log BF = ½[a²gC²/(1 + agΣ) − log(1 + agΣ)] gives +2.32, +0.17, −0.58, −1.05.
  - This is the Lindley region. Decayed evidence is fewer effective samples of the same z-statistic, z² = 10a.
- **(iii) Release in the rate, (1 − h̃)λ, so widths only shrink at a change.** C3 is right: DQ2's √((1 − h)e + hc) rises from 0.01 to 0.707.
- **(iv) No population constant decides membership.**
  - ω is gone; ĝ and π̂ come by empirical Bayes over her own directions.
  - The ceiling on λ is her settled radius.
  - Soft reader-weight normalisation replaces the hard ADMIT(4).

I re-derived the following:
- **The GSM identity.** ∫𝒩(y; 0, vI) Gamma(v; α, β)dv ∝ ‖y‖^{α−d/2} K_{α−d/2}(√(2β)‖y‖). This equals e^{−λ‖y‖} iff α = (d + 1)/2 and β = λ²/2, because K_{1/2}(z) ∝ z^{−1/2}e^{−z}. Given v, s_k has variance v/q_k² under unit noise, so the posterior factor is v/(v + q_k²).
- **The other bounds:**
  - GAIN′ (Brascamp–Lieb on a log-concave prior);
  - WIDTH, with λ‖Qu‖ ≤ λ√(e_u π_u) by Cauchy–Schwarz, where π_u := uᵀΠ_ind u;
  - Prop. FROZEN;
  - the directional-forgetting rates (half of a at average excitation, in log; the full a when strongly excited);
  - C1, C4 and C5.

**DR2 inside the DQ join is a sharper DQ2, with the DQ1 soft-split repair typed by body statistics.**

### 2.2 Serious objections (3)

**DR2-S1. Prop. DN is mislabelled. The map is Bayesian scale-mixture denoising, not divisive normalisation, and its pool effect has the opposite sign.**
- **Heeger's form suppresses.** Heeger's and Schwartz–Simoncelli's normalisation divides a drive by the pooled energy of other responses plus a constant: r_k = x_k^n/(σ^n + Σ_j w_kj x_j^n). A strong pool **suppresses** a unit. That is surround suppression, and Coen-Cagli's flexible gate decides how much the surround suppresses.
  - In the GSM reading, Schwartz–Simoncelli's normalised response estimates the Gaussian factor x/√v by dividing out the inferred scale.
- **DR2's map facilitates.** It estimates the signal s, and the factor v/(v + q²) = 1/(1 + q²/v) grows with the inferred pool scale. A strong pool **facilitates**: K1 gives 0.55 → 0.81 of a faint coordinate as the pool grows, against Heeger's 0.89 → 0.20. DR2 states the facilitation itself ("a faint deviation that arrives together with large ones in its block is passed more fully") and calls it "the canonical computation's own signature". It is the reverse.
- **Its other limits also differ:**
  - At large drive Heeger saturates (gain → 0 when the unit is in its own pool). DR2 passes at slope 1.
  - DR2's "semi-saturation" q² is a per-direction noise-to-signal ratio, not Heeger's half-saturation contrast.
- **The exact precedent is BLS-GSM denoising.** Portilla, Strela, Wainwright and Simoncelli (IEEE TIP 2003) compute E[s | x] = ∫ x·(Wiener gain at v) p(v | x)dv, which is DR2's §2.1 with a Laplace mixing law.
- **What this costs the design:**
  - The slot's thesis (gain and buffering *as* divisive normalisation) is not delivered.
  - §6.2's "one form at both ends" holds as one Tweedie form, not as one normalisation.
  - §9.2's "normalisation is contextual" defends cross-talk with the wrong field's authority. The facilitation means his large drive along one direction lifts her faint variation along another direction of the same block. That is a joint effect, which DR1's ledger will register as interaction.
- **Repair (keeps the core).**
  - Rename the law "lived scale-mixture shrinkage", credit BLS-GSM, and keep the efficient-coding grounding where it truly applies: Laughlin's allotment of range by the lived distribution, the floor as an adapting noise level (Brenner et al.), and Młynarski–Hermundstad's inference objective.
  - State the pool facilitation as a property with its read (F6), not as normalisation.
  - If genuine divisive normalisation is wanted, it has a natural place: the inferred scale v̂_b is a block's lived contrast. A reader may take x/√v̂_b (Schwartz–Simoncelli's normalised response). That is suppressive, but it amplifies faint inputs in a quiet block, so it would need the reader normalisation of §6.1. This is a design alternative for round DS, not a part.

**DR2-S2. The noisy-OR across consequence blocks is not invariant to how the world is cut into blocks, and the empirical-Bayes rate can collapse.**
- **The noisy-OR treats blocks as independent causes.** Π_ind = exp Σ_b′ log(I − σ(L_b′)) does this, but every block shares the same regressor ŝ, so their evidence is dependent.
- **The prior alone multiplies with the number of blocks.** With no evidence, Π_ind = ∏(1 − π̂_b′). K4 gives 0.80, 0.64 and 0.26 for one, two and six blocks with the same per-block rate. Splitting a block in two, a design convenience, makes every direction look more consequential and narrows every width.
  - That is a structural choice deciding a split, which the slot forbids in spirit. DR1's A5 (splitting-proofness) is exactly the axiom it fails.
- **Empirical Bayes can collapse.** (ĝ, π̂) by marginal likelihood can reach the boundary. Scott and Berger (Ann. Statist. 2010) report collapse to p̂ = 0 or 1 in about 15% of cases at n = 60, and nearly half the time in mixture settings.
  - At π̂_b′ = 0, L_b′ = −∞ for every direction, so σ(L) = 0 whatever the evidence. **Every lived direction gets its full width:** the maximal dulling, including along directions with strong evidence.
- **Repair (keeps the core).**
  - **One multivariate selection model per direction:** stack all consequence blocks as one outcome. Give each direction's coefficient *row* across blocks one inclusion indicator (multivariate spike-and-slab in the manner of Brown, Vannucci and Fearn 1998). Each block's likelihood factor is masked by its own o.
  - The row's Bayes factor multiplies the blocks' likelihoods, so one strong block is still not outvoted, but the prior is counted once. Splitting a block changes nothing.
  - Put the inclusion rate under a **fully Bayesian** Beta law integrated out (Scott and Berger's recommendation). Its parameters are hyperparameters of learning that cannot collapse a width field.
  - The log-Euclidean form and its commutator read disappear, because the row model is basis-equivariant in the regressor.

**DR2-S3. The ceiling λ_b ≤ ρ_b compares a per-direction width with a whole-block radius. It is too loose by √d_b, so the bound "by construction" does not mean what §3.3 argues.**
- **The units do not match.** ρ_b is the median of ‖S^{−1/2}δ_b‖, about √d_b (DR2 says so). The width along a single direction u is λ‖Qu‖ ≤ ρ_b. So a dead zone along *one* direction can be √d_b floor standard deviations wide.
- **The argument fails.** "A dead zone wider than ρ would buffer variation her floor produces less than half the time" holds for the block norm, not per direction. Along one direction her floor exceeds √d_b with probability 4.6e−2, 2.7e−3, 6.3e−5 at d_b = 4, 9, 16 (K5). At d_b = 16 a deviation of four floor standard deviations along one inconsequential direction can be buffered whole, although the floor almost never makes it. By §3.3's own definition, that is signal.
- **Repair.**
  - Cap per direction: λ_b·max_u ‖Qu‖ ≤ ρ̄_b, where ρ̄_b is the median of |uᵀS^{−1/2}δ_b| over settled ticks (about 0.67 in floor units under the model), taken over the worst direction, or the per-coordinate rms ρ_b/√d_b.
  - State the WIDTH bound in those units. The efficient-coding sentence then holds as written.

### 2.3 Minor objections (8)

- **DR2-m1. The GSM shape is (rank Q + 1)/2, not (d + 1)/2, when Q is rank-deficient,** which is generic early in life (e_u = 0 on unlived directions). The map is continuous in Q: the q_k → 0 factors contribute v^{−1/2} each and cancel the excess shape. But the formula as written is right only for full-rank Q. **Repair:** state the shape by rank, or keep every factor in the limit.
- **DR2-m2. The cross-tick bound is right, but not "by WIDTH".**
  - WIDTH bounds 𝔑(x) − x, not 𝔑_λ(x) − 𝔑_λ′(x).
  - The bound follows from ∂_λ𝔑 = −Cov_post(s, ‖Qs‖). Brascamp–Lieb gives Var(uᵀs) ≤ 1 and Var(‖Qs‖) ≤ ‖Q‖², so ‖∂_λ𝔑‖ ≤ ‖Q‖.
  - **Repair:** replace the one-line derivation.
- **DR2-m3. The floor is not "what her body makes when nothing drives it."** Settled ticks are ticks without a change belief, not undriven ticks. Ongoing input from every sector, his included, sits in S_b, R and ρ_b.
  - This is harmless for persistent signals: their exposure is about 0, so they pass.
  - But under the driver role, a `mourn.drains` row reaches the floor and ρ_b as well as E, which §4.3 and §10 omit.
  - **Repair:** add S_b, R and ρ_b to the row-reachable list beside the switch, none decided.
- **DR2-m4. Directional forgetting on her own statistics slows contrast adaptation, and its count is undefined.**
  - K7: after a drop to a quarter of the variance, the floor estimate is 0.41 against exponential forgetting's 0.31 after 50 windows. The direction matches DeWeese–Zador, but no rate is learned for it.
  - N_b′ is a scalar, while effective counts under directional forgetting differ by direction, so Σ̄ = Σ/N is not the per-direction average that M uses.
  - **Repair:**
    - keep directional forgetting for the masked evidence pairs, whose gaps are the point;
    - track her own floor statistics (always observed) with a learned two-rate variance tracker, the DeWeese–Zador form;
    - carry a matrix count updated by the same congruence.
- **DR2-m5. MAR is assumed silently.** As in DR1-S3: complete-case pooling is the right likelihood only when missingness depends on ŝ alone. **Repair:** as DR1-S3, give each block's mask its own consequence block.
- **DR2-m6. D-time should be a cell beside `ache.ages`, not a design alternative.** Withdrawing the time leak in the evidence compartment collapses A-cont onto A-meet there (DR2 §10 says so). Choosing the form therefore fixes what one cell of the switch reaches. **Repair:** write directional ‖ D-time as a sub-cell of `ache.ages` for this compartment, with C2's price beside D-time, none chosen.
- **DR2-m7. Reader normalisation has close precedents and bounds only each reader.**
  - w·γ/(γ + κ‖w‖₁) is a soft norm clip. Its precedents are weight normalisation (Salimans and Kingma 2016) and spectral normalisation for Lipschitz bounds (Miyato et al. 2018).
  - A loop with several readers needs the sum of their gains within budget.
  - **Repair:** credit the precedents, and allot γ_j so that Σ_{j∈loop} γ_j fits the loop budget.
- **DR2-m8. Rows "as scalings of component vectors" are PSD but not possible records** (K6). **Repair:** rows on Gram pairs act as presence rows over vertex Gram records (DR1's HULL), which are PSD *and* possible records. See §3, seam 2.

### 2.4 Goal and principles (angle b)

- **Hand-coding: none.** Masks are per consequence block, floors are per block, and nothing names a party, a display or a situation. The illustrations in §15 are marked as illustrations.
- **Breadth.**
  - No state reach is added per tick (DR2 says so).
  - Over a life, the width field's dependence on what she lived is richer and better constrained: unlived passes, consequential passes, frozen when unobserved, opened at changes.
  - That is the right bias for an internal state learned by living (Principles 2 and 6: nothing is maximised, and only her own statistics set her gains).
- **Principle 3.** The reading's floor is her making spread, so she reads others no finer than she can make. "One Tweedie form at both ends" is a real unification of the write and the read, even though it is not a normalisation (S1).
- **Principle 10.** The changes replace existing parts (the size level, ADMIT(4), the time leak), so nothing is added outside the core.
- **Switches.** None is decided. The `ache.ages` sub-cell (m6) and the floor's F components (m3) are placement facts to add.
- **Claude:** nothing reaches Claude, and no text is proposed.

---

## 3. Joins and special cases

**Neither design is a special case of the other.** DR1 is an attribution layer over increments and adds no forward law. DR2 rewrites the forward gain and width law and the evidence statistics. They meet at one place: DR2 §4's "additive statistics beneath ratios", which are exactly the quantities DR1's ledger attributes.

**Special cases, checked.**
- DQ1's Rule FROM is DR1's (O-deg, B-lived, P-direct) with the first-order carried components.
- DQ2's FROM-F is (O-F, B-cond, P-direct).
- DP1's ⊘ is the vertex 1 − 1_F under (B-absent, P-life), once S2 defines the clock at that vertex.
- DQ2's CAN′ is DR2's write instance at E = I, h̃ = 0 and fixed (ℓ₀, ω, g).
- At E = 0, DR2's write instance is the identity. In one dimension it is Pericchi–Smith.
- Both designs land on per-block masked pooling. DR2's derivation (the MAR likelihood) is the valid one; DR1's (from dummy) is not (DR1-S3).

**Seams for the join DR1 on DR2 inside the DQ join.**
1. **Forgetting and the ledger.** DR2's directional forgetting is data-dependent, so DR1's dividend accumulators under lived leaks are not exact (DR1-S4). The vertex-accumulator repair closes this: each vertex's Gram pair is forgotten by its own vertex Φ.
2. **Rows on Gram pairs.** These are presence rows over vertex records (HULL), not component scalings (DR1-m7, DR2-m8). The result is PSD and a possible record.
3. **Missingness.** One indicator o per consequence block, separate from presence. MAR is stated, and the mask is its own consequence block (DR1-S3, DR2-m5).

**Count for the join.**

| Join | Write rules | Kinds | Commit laws | Tick laws | True-state compartments | One operation? |
|---|---|---|---|---|---|---|
| DQ1 + DQ2 (Report 119) | 2 | 2 | 4 | 4 | 1 | yes |
| DR1 on the DQ join | 2 | 2 | 4 | 4 | 1 | yes: presence is an argument; shadows and vertex accumulators are BAR |
| DR2 inside the DQ join | 2 | 2 | 4 | 4 | 1 | yes: 𝔑 replaces the size level and ADMIT(4) |
| **DR1 + DR2 inside the DQ join** | **2** | **2** | **4** | **4** | **1** | **yes, with seams 1–3 closed** |

**On counting.** P-life's shadow lives are full copies of kind 1 and kind 2 under other presences. They count as BAR only because no law reads them. Under DR1-m5's replay-on-demand they are not live state at all, which is the cleaner count.

---

## 4. Hand-coding audit, switches, Claude

| Check | DR1 | DR2 |
|---|---|---|
| Names a situation or behaviour in the mechanism | no (the player set is asymmetric around one typed sector, m4; not a situation) | no |
| Names an emotion category | no | no |
| Hand-set table | no (the cells are readouts; the constants are typed) | no (the constants are typed; the noisy-OR block partition acts like one, S2) |
| Decides an operator switch | no. Facts beside `mourn.drains` (HULL; B-cond only with O-F) and `detach` (ABSENT, with the MAR stance to add) | no. The facts beside `ache.ages` should become a sub-cell (m6); the floor's F components belong beside `mourn.drains` (m3) |
| New fixed Claude text | none | none |

---

## 5. Picks

- **Most original: DR1.**
  - Presence as the likelihood-exponent argument of a stateful online learner.
  - The dividend ledger kept whole, so every ownership cell is a storage-neutral readout.
  - [Bel, Pl] as the hull of the ownership cells.
  - Above all HULL: possible records as commonality functions, and why only O-F, or a copula, keeps drained cone quantities in their cones. None of this is in DQ1, DQ2 or the attribution literature as assembled here (credit list in m8).
- **Boldest: DR2.** It rewrites every gain and width site of the join at once:
  - exposure-gated widths;
  - release that only opens;
  - the time leak on evidence withdrawn;
  - empirical Bayes in place of population constants;
  - ADMIT(4) withdrawn.
  
  It also claims one form for the write and the read. Its central identification is wrong (S1), but the operation stands under a correct name.

**Strongest operation:** DR2's lived scale-mixture shrinkage inside the DQ join, with S1–S3 repaired, plus DR1's presence ledger kept as vertex accumulators on DR2's masked Gram statistics, with A7 added, presence defined at every entry and MAR stated. The forward operation is DR2's. The ledger is its read beside the switches.

---

## 6. Slots for round DS (a deepening round: 2 designers, 1 critic, daily pace at 14:00 KST)

| Slot | Deepens | Task |
|---|---|---|
| **DS1** | DR2 inside the DQ join | **Lived scale-mixture shrinkage, made exact.**<br>- Rename and re-ground Prop. DN (BLS-GSM). State the pool facilitation as a property with its read. Optionally give a genuinely suppressive normalised read x/√v̂_b as an alternative, with its amplification bounded by reader normalisation.<br>- One multivariate selection model per direction across all masked consequence blocks, with a fully Bayesian inclusion rate (split-invariant; no collapse).<br>- Per-direction width ceiling in floor units.<br>- A learned two-rate tracker for her own floor statistics; directional forgetting kept on evidence only, with matrix counts.<br>- MAR stated; each block's observation mask as its own consequence block.<br>- D-time as a sub-cell of `ache.ages`.<br>- The whole small-gain product restated in the block-mixed norm, with soft ADMIT(1–3) and summed reader allotments.<br>- Nothing named, no switch decided. Final count. |
| **DS2** | DR1 on DS1's statistics | **The presence ledger, exact and off the live loop.**<br>- A7 (positivity) added and Prop. FAMILY restated with it.<br>- Presence defined as sample weight in every empirical measure, clock and count, law by law, with the vertex 1 − 1_F written out as DP1's ⊘.<br>- Vertex accumulators in place of dividend accumulators, exact under source-dependent clocks and directional forgetting.<br>- Rows on Gram pairs as presence rows (product ‖ minimum copula), with HULL kept.<br>- Uniform players per (sector, role), with the quotient at read.<br>- Ownership cells separated by axioms native to the cube.<br>- P-state and P-life by replay from the store on demand, with the cost stated.<br>- One K4 table per baseline.<br>- The `mourn.drains` coordinate table finalised, none chosen. Say whether 𝕀 should stay BAR (expected: yes). Final count with DS1. |
| **Critic (one)** | both angles | Mathematics and originality; goal and principles; review both. Above all:<br>- whether the DS1 and DS2 join stays 2 / 2 / 4 / 4 / 1;<br>- whether the selection model or the mask-as-outcome block names anything;<br>- whether any cell of `mourn.drains`, `ache.ages` or `detach` is decided by a structural choice. |

Both slots deepen. The widening fields of this round (cost sharing; efficient coding) are carried, not restated.

---

## 7. Sources

**Read in the record:** round DR's 00-brief.md; DR1 and DR2 in full; problem-core-operation.md; /home/user/affect/brief.md; report.md (summary and Report 119); round DQ's 00-brief.md, critic-CCDQ1.md and critic-CCDQ2.md; DQ1 and DQ2 at the sections the DR designs cite.

**Web (checked this session; abstracts and search records only, nothing downloaded):**
- Lundstrom, Huang and Razaviyayn, *A rigorous study of integrated gradients method and extensions to internal neuron attributions*, ICML 2022 ([arXiv 2202.11912](https://arxiv.org/abs/2202.11912)): the uniqueness claims built on Friedman (2004) need an added non-decreasing positivity axiom (DR1-S1).
- Lerma and Lucas, *Symmetry-preserving paths in integrated gradients* ([arXiv 2103.13533](https://arxiv.org/pdf/2103.13533)), on the rigour of the path-method uniqueness theorem.
- Lundstrom and Razaviyayn (2023), *Four axiomatic characterizations of the integrated gradients attribution method* ([arXiv 2306.13753](https://arxiv.org/html/2306.13753v1)).
- Scott and Berger, *Bayes and empirical-Bayes multiplicity adjustment in the variable-selection problem*, Ann. Statist. 38(5) (2010) ([arXiv 1011.2333](https://arxiv.org/pdf/1011.2333); [DOI 10.1214/10-AOS792](https://doi.org/10.1214/10-Aos792)): empirical-Bayes collapse to p̂ ∈ {0, 1} (DR2-S2).

**Prior reading, not re-checked:**
- Friedman (2004); Friedman and Moulin (1999); Weber (1988); Kalai and Samet (1987); Owen (1972); Harsanyi (1963); Shafer (1976); Rubin (1976) on missing at random.
- Koh and Liang (2017); Ilyas et al. (2022), Datamodels.
- Heeger (1992); Schwartz and Simoncelli (2001); Carandini and Heeger (2012); Coen-Cagli, Dayan and Schwartz (2012).
- Portilla, Strela, Wainwright and Simoncelli (2003), BLS-GSM denoising; Wainwright and Simoncelli (2000); Brown, Vannucci and Fearn (1998), multivariate Bayesian variable selection.
- Kulhavý and Kárný (1984); DeWeese and Zador (1998); Salimans and Kingma (2016); Miyato et al. (2018).

No experiment was run. Nothing was downloaded.
