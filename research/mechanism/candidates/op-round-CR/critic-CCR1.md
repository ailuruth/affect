# Critic CCR1 on round CR: mathematics and internal consistency (CR1–CR6)

Critic CCR1, round CR (widening; full pace), 2026-12-14. Angle (00-brief.md, Critique table): shapes, well-definedness, claimed derivations and special cases re-derived, stability, what is learned and what is set.

| Design | Serious | Minor | Fatal |
|---|---|---|---|
| CR1 the directed-dyad lift | 0 | 6 | no |
| CR2 the tick as a development | 2 | 6 | no |
| CR3 receptor-typed eligibility | 1 | 4 | no |
| CR4 the proximal port step | 2 | 5 | no |
| CR5 the kinematic tangent | 1 | 3 | no |
| CR6 the join written once with round CQ | 1 | 7 | no |

**Read.** Round CR's 00-brief.md (binding, including its Critique section); problem-core-operation.md; brief.md (Goal, Long-term goal, Principles); problem-internal-state-v2.md (the decision and the constraints carried from IS-9) and constraints.md §1–3 (K4, K4b, K10, K12, K13); report.md (the summary after round CQ, the open-questions list, Report 93); round CQ: critic-CCQ1.md in full (my predecessor, to check what was repaired), CQ1 and CQ2 where a CR design cites a definition (the features φ, the weights (DW) and m̂). All six designs CR1–CR6 in full, and their check scripts' outputs. I read no other round-CR critique.

**No validation was run.** No simulation of her, no partner, no gate, no benchmark. Six short checks (E1–E6, §10) are in /tmp/claude-0/ccr1/checks.py with output in checks.out. Each is an expectation on a three-point law, a total variation of a counting sequence, a least-squares residual on random paths, an eigenvalue of a fixed matrix, or a role-coincidence table. None models her.

**Rules kept.** Each design's strongest form comes first. Every objection carries a repair. A design is fatal only if no repair keeps its core. **S** marks a serious objection (a stated claim, derivation or guarantee fails as written, or two designs that must meet contradict each other); **m** a minor one. No operator switch is decided. No design names a situation or behaviour in its mechanism; illustrations are marked as such by the designers and are not treated as parts.

---

## 1. Summary

| Design | What re-derives | Main serious objection(s) |
|---|---|---|
| **CR1** | (K)'s PSD condition (linear image of person and pair vectors); (SHARE) as the regression of one direction of a dyad on the other (C(V + Ĉ)⁻¹, with C's four terms read off (K)'s coincidences); D1's covariance under a linear gauge (contragredient on natural parameters, still a congruence); D2(a) by similarity to M^{−½}CM^{−½} and Courant–Fischer; D2(d)'s discriminant (g_Θ − g_ϑ)² + 4g_Θg_ϑskd; D6's regression √(τ_A/τ_P)Σ_APΣ_P⁻¹; D3's Fisher Gram matrix; D7 under a cut | none |
| **CR2** | Prop. T's order term (1 − s)[𝒱₀, log M] by BCH, checked by hand for one event; the Itô–Stratonovich correction in 𝒱₀; Prop. Ty(a) (a transport conserves mass); C5's bracket [c∂ₓ, M_h] = M_{ch′}; Prop. R(c) (tree-like equivalence) | **S1** Prop. U's universality fails for (FEAT) as written: Θ is linear in the *log*-signature, and linear functionals of the log-signature are not closed under products (E3: residual 23.2 against 10⁻¹⁴ for the signature). **S2** (FEAT) puts her own need-tilted command letters into her act's features over a window h, which is the route its own Prop. N forbids and which fails (iii) of CR6's Prop. Tri |
| **CR3** | Prop. 1 (Laplace increment (∇ℓ − ∇²ℓ·m, −∇²ℓ)); Prop. 4's conversion sum and K3; Prop. 7's acceptance e^{−EX}; Prop. 6's second-moment bound by Jensen on x^β | **S1** Prop. 6's (LEAK) omits the normaliser: E[r^β] = Z_β < 1 for β ∈ (0, 1), so a leaky profile shrinks a site's weight by Π_kZ_{β_k} even for decisions outside the features' lag support, where (LEAK) says there is no leak (E1: 0.539 after 40 needy decisions; CR3's own K2 shows E[r^{0.4}] = 0.877) |
| **CR4** | Prop. D by the Bregman three-point identity (G need not be symmetric for the identity, only for the sign of the dissipation); P1's conjugate mean as backward Euler; Prop. I in the continuous-time limit for fixed cumulants; Prop. Λ(a)–(c); Prop. C (sym(P(J − I)) = −P when PJ is skew); (AMP) from strong monotonicity; Prop. S's E V_∞ = gs²/(2(2 + g)); Prop. N(b) by convexity | **S1** Prop. D's storage and Prop. I's sum treat each cumulant Ψ̄_b as a function of θ_b alone, but in the join a site's averaged cumulant depends on the law of its features, which other learners set (p⁰'s blocks, her act), so d𝓗/dt has an omitted cross term and the "global, equilibrium-independent" claim does not follow. **S2** Prop. T(b)'s premise TV(log r_b) < ∞ is false for Bayes gains with random visits: the variation grows like 2(1 − π_b)·log t, the same order as ∫c (E2) |
| **CR5** | (ΔF) as the derivative of the mixture path divided by w⁰; (KC) as the derivative of normalised Bayes in log coordinates; (KP)'s covariance term (the dm⁰ terms cancel because Σ_Iμ(m_I − m⁰_J) = 0); J3's log(1 + λE_{w⁺}T) and its martingale; Prop. G(a)'s construction and G(c) under the literal predictive | **S1** IS-9 per need, per path, in behaviour: while any need is open, the act's valuation Q^liv reads the whole κ, including ratio-weighted injections of her own earlier signals, so a closed need reaches her act per path (E6: act probability 0.675 against 0.470 with the same present costs). This is CCQ3's S1 on CQ4, which CR6's act-source clause repairs |
| **CR6** | Lemma Z (mean, range and second moment by the Poisson generating function); Prop. M′(b)–(c); Prop. Tri's logic for a uniform reading; the pencil's ±√eig(S_adoptKD) via 𝒦²; Prop. H″(a)–(b); Prop. C′'s union over epochs; (PROP′)'s log-weight line (Z7) | **S1** CCQ1's Z3 impropriety survives on every other m̂-weighted log-score site: the lift sites, the class sites and the learning copies all carry m̂, which reads the current innovation, so the party law and the noise-class scales learn a tilted law (narrowed tails), the same defect the join removed from the chart |

**Verdict in one line.** None is fatal. Every headline construction re-derives in its stated setting. The seven serious objections are of three kinds: a universality or leak bound that holds for a narrower object than stated (CR2 S1, CR3 S1); a stability argument whose premise the join's own structure breaks (CR4 S1, S2); and a need route into the act or into a learned law that the line forbids and a sibling already repairs (CR2 S2, CR5 S1, CR6 S1). Each repair stays in the design's own grammar and none adds a rule or a kind.

---

## 2. Where the designs meet: consistency findings

**Y1. The pair level: CR6 is CR1 with two coincidences off.** CR6's (HB′) is CR1's kernel (K) at τ_P = 0 (no partner blocks), Σ_AP = 0 (no generalized reciprocity), Σ_RR = ρΣ_R (one reciprocity correlation, shared across directions), and Σ_Θ := I_F(Θ^pop)⁻¹. CR1's (SHARE) at those values is CR6's (SH′): C = τ²Σ^Θ + ρς_ΠΣ^R, V = τ²Σ^Θ + ςΣ^A + ς_ΠΣ^R + Ĉ. Two seams follow.
- (a) **Need's place.** CR6 keeps (N′) on Δ_0. That is safe in CR6 only because Δ_0 has no prior covariance with any other block. Once CR1's Σ_AP is in, Δ_0 (CR1's A_0) is correlated with P_0, which enters his slot, and (N′) on it moves her forecast of him (CR1's D-C4: 0.534). The joined design takes CR1's independent block Δ^N_0.
- (b) **Θ's shape.** CR6 argues that no corpus varies the life-level shared part, so only the Fisher metric is available. CR1 borrows a between-group covariance from material with groups (families, sessions, communities). Both are covariant. Θ is defined as what all parties of one life share, which is a group effect, and group-structured material does vary it. Settlement: CR1's Σ_Θ where such material is declared admissible under the source clause; CR6's inverse Fisher metric as the reference otherwise. Neither changes the count.

**Y2. Complementarity: CR1, CR4 and CR6 must say the same thing.** CR1 D2(b)–(d) lets the share's spectrum be negative and finds damped alternation. CR4 Prop. C certifies such a loop at any loop gain. CR6 allows ρ < 0 in §2.8 but states spec(S_adopt) ⊂ [0, 1) in Prop. L″(c) (E4: eigenvalues −0.75 … −0.31 at ρ = −0.8). The three agree once CR6's statement reads spec(S_adopt) ⊂ (−1, 1) (CR1 D2(a)), contraction holds for every |eig| < 1, and negative eigenvalues give the damped pair modes −g ± i·g√|x| of the slow law (E4's pencil: ±0.742i in 𝒦, so −1 ± 0.742i in Ĝ(𝒦 − I) at unit gains). Unit loop gain, the only neutral case, stays where CR6 puts it.

**Y3. The log-weight tangent: CR6 is CR5 at λ^J = 0, and CR5 needs CR6's act-source clause.** CR6's δlw is propagated by the same two maps as CR5's δℓ (backward mixing at the predict; recentred Bayes derivative with the Adams→Jeffrey coupling δλ at the condition step; CR6 Z7, CR5 J1–J2). CR6 has no direct injection into δlw; CR5's Field-form injection (ΔF) is exactly what it lacks, and CR6 says so ("a Jeffrey shift is CR5's slot"). In the other direction, CR5 lets the act read the whole κ while a need is open and bounds the long route (ΛW) as CCQ1's option (b), so CR5 does not have per-need, per-path IS-9 in behaviour (CR5 S1). CR6's Prop. Tri explains why no act-read of her own ratio-weighted content can have it. Settlement: the joined tangent is CR5's κ = (δℓ; τ) with CR6's producer split κ = κ^{oth} + κ^{self}, the act reading κ^{oth} only. CR5's (H°) is the satiated case of that clause already.

**Y4. The weight m̂: CR3 repairs CR6.** CR3 replaces the innovation-reading weight m̂ on every log-score site by a predictable gain μ^ν read from the predictive's spread, and keeps m̂ only on score-matching sites, which stay proper under any positive weight. CR6 makes the chart site proper (CQ5's (CH♯)) but keeps m̂ on the lift sites, the class sites and the learning copies (its (O^R), and Door 5's "w_b = m̂ for class blocks, laws, copies"). The argument that made the chart's tempered site improper applies to each of them (CR6 S1). Settlement: CR3's μ^ν on every log-score site; bounded influence from the cap on capped ticks and from the sensor box on open ones (CR3 m3).

**Y5. The tick and its derivative: CR2, CR5 and CR6 share one object.** CR2 writes the tick as the development Φ_θ(S(X)) projected onto 𝒬⁺. CR6's linearised copy and CR5's kinematic tangent are the derivative of that development with respect to injection weights, carried along the same path (D𝔇·κ). CR2's Prop. L(a) is Theorem S′ read as a statement about the driver; CR5's Prop. S is the same theorem at infinitesimal distance. CR2's Prop. Ty (evidence letters are multiplications, controls are transports) is CR3's receptor table and CR6's grammar written as a condition on generator order. Nothing contradicts across the three except CR2's port letters: CR2 writes Claude's words as row-R transports on the living copy, while CR6 removed row R from every base (CR2 m4).

**Y6. Stability statements: four forms, one ordering.** CR6 Prop. L″ (small gain in the V_c-weighted norm, for scalar gain paths); CR1 D2(c) (the same, with the canonical correlations); CR4 Props I, Λ, C, T (diagonal passivity certificate). For constant or common-clock gains CR4's (C_α) is weaker than the small-gain conditions (it certifies complementary loops at any gain; CR4 Prop. C). For independent gain paths the max-norm L1′(a) remains the only certificate (CR4 Prop. T(c), and S2 below narrows T(b)). The joined design should cite CR4's (C_α) where gain ratios settle with a margin, L1′(a) otherwise, and CR6's R∘ class where neither holds.

**Y7. Identification from one partner: one fact stated twice.** CR1 D3(a) and CR6 Prop. H″(b) both identify variance components from one partner iff the borrowed shapes are linearly independent, by the Fisher Gram matrix. Both should add that this is local identification from one draw of a d_g-dimensional random effect: the information is ½tr(·) summed over d_g directions and does not grow with the length of her life once Ĉ is small (CR1 m3, CR6 m4).

**Y8. Agreements checked.** CR3's reference typing table is CR6's grammar (conditioning source, act source, tape clause, K4 typing as connectivity). CR3's Prop. 7 is the join's (PT′) identity. CR4's Prop. D on exact copies is generalised Bayes as a KL-proximal step, which CR6's tick already is. CR4's (AMP) and CR6's Prop. V′ answer the same question (how far a change of Claude moves her) by different means and do not conflict. CR2's c_θ block is spike-at-zero and does not move any of CR6's propositions at its spike.

---

## 3. CR1: the directed-dyad lift

### 3.1 Strongest form
Every party-indexed law of the join is indexed by an ordered pair, and its natural parameter is the Social Relations Model's sum: shared, actor, partner and directed-pair parts. The prior is a kernel on ordered pairs built from seven role coincidences, with borrowed shapes and learned scales. The adopted share becomes the population's intra-dyad regression, S = C(V + Ĉ)⁻¹. That share is covariant, its spectrum lies in (−1, 1) and can be negative, and the dyad contracts wherever the two directions of a pair are not perfectly correlated. Two structural facts come out cleanly: the covariances that carry his manner into hers are never identified from any pair she is in (D4); and her own actor effect has a living source that is neither her draws nor need, namely how others act toward her (D6). It is the most careful statistical object of the round.

### 3.2 Audit (re-derived)
- **(K) is PSD.** (K) is the covariance of Θ + √τ_A A_a + √τ_P P_b + √τ_R R_{a→b} with independent person vectors (A_i, P_i) of block [[Σ_A, Σ_AP], [Σ_APᵀ, Σ_P]] and pair vectors (R_{i→j}, R_{j→i}) of block [[Σ_R, Σ_RR], [Σ_RR, Σ_R]]. Σ_RR symmetric follows from exchangeability of the swap. Correct.
- **(SHARE).** Cov(W_{0→c}, W_{c→0}) collects Θ (τ_ΘΣ_Θ), A_0 with P_0 (actor of one is partner of the other: Σ_AP), P_c with A_c (Σ_APᵀ) and the reversed pair (Σ_RR): C as written. Var of either direction is V. The regression is μ + C(V + Ĉ)⁻¹(m̄ − μ). Correct (D-C5 agrees).
- **D1.** Under T ↦ DT the natural parameter transforms contragrediently, W ↦ D⁻ᵀW, so the covariances transform by a congruence with D⁻ᵀ rather than D. The similarity S ↦ ASA⁻¹ holds for any invertible A, so the conclusion stands. Correct.
- **D2(a).** S = CM⁻¹ with M = V + Ĉ is similar to M^{−½}CM^{−½}, which is symmetric. For each sign, the k-th eigenvalue of the pencil (C, M) is bounded in modulus by the k-th of (C, V), since M ⪰ V (Courant–Fischer on the positive and negative parts). Correct.
- **D2(d).** For [[−g_Θ, g_Θsk], [g_ϑd, −g_ϑ]], tr² − 4det = (g_Θ − g_ϑ)² + 4g_Θg_ϑskd, so the eigenvalues are complex iff g_Θg_ϑskd < −(g_Θ − g_ϑ)²/4, and damped because the trace is negative and det = g_Θg_ϑ(1 − skd) > 0. Correct.
- **D6.** E[√τ_A A_0 | √τ_P P_0] = √(τ_Aτ_P)Σ_AP(τ_PΣ_P)⁻¹·(·) = √(τ_A/τ_P)Σ_APΣ_P⁻¹. Correct.
- **D3(a).** The Fisher matrix of the multipliers is ½tr(Ṽ⁻¹Σ_kṼ⁻¹Σ_l), a Gram matrix. Correct; see m3 for what it identifies.

### 3.3 Objections and repairs

**m1. D2(c)'s contraction rests on norms it does not argue.** "κ ≤ max_i|ς_i| < 1" needs ‖K‖_V, ‖D‖_V ≤ 1 in the (V + Ĉ)-weighted norm, which is a statement about his accommodation and her perceiver in a metric fixed by the population's manner covariance. Also, with guests, D6's loop (her manner → others' treatment → P_0 → A_0 → her manner toward everyone) is not inside the one-partner κ, since several parties feed P_0. *Repair:* state the condition as κ < 1 with each factor in the V-norm and report the factors (CR1 already reads κ̂); for the guests' loop, use CR4's (C_α) on the many-party interconnection (Y6), where the generalized-reciprocity row enters as one more block.

**m2. D4's proof and D5's table understate what guests identify.** The proof says Σ_AP and Σ_RR "enter the likelihood only through dyads of other parties in which both directions are observed". That is right for Σ_RR. It is not right for Σ_AP: two observed directions c → 0 and j → c share person c as actor in one and partner in the other, so their covariance contains Σ_AP (E5: the coincidence table has AP = 1, all reciprocal-pair terms 0). So the shape of generalized reciprocity is identified from guests who address him, without any dyad observed both ways. D4's statement (no covariance *between the two directions of a dyad containing her* is identified) remains true. *Repair:* correct the proof's sentence and add a D5 row: "guests → him together with him → her: the generalized-reciprocity correlation, refined by commit".

**m3. "Identified from one partner" is local identification from one draw.** With one partner, the data are one pooled draw of W_{c→0} with lift covariance Ĉ. The Fisher information on the multipliers is a sum over d_g directions and saturates as Ĉ shrinks. It never grows with life length, so the posterior on τ never concentrates from one partner, however long she lives. *Repair:* say "locally identified, with information O(d_g), not O(t)", and report the posterior spread of S as a read beside S. This is honest and it matters for S6's reading (shared with CR6, m4).

**m4. D3(c)'s collapsed row is exact only when the life rescales every component equally.** With four learned multipliers, S = C(τ)(V(τ) + Ĉ)⁻¹ needs the split shapes, since C(τ) weights Σ_Θ, Σ_AP + Σ_APᵀ and Σ_RR by different scales. The collapsed row has one multiplier, so its S equals the full row's only at τ_Θ = τ_A = τ_P = τ_R. *Repair:* call the collapsed row "the one-scale row"; it is exact for the one-partner act under that restriction, and it is the reference only where the split shapes are not admissible.

**m5. D10's exact downdate needs three conditions stated.** Information-form downdate is exact for linear-Gaussian messages at fixed weights. In the design, (i) one-sided relaxation has discounted each site's information since it was written, (ii) Laplace or EP messages are relinearised at the current mean, and (iii) the multipliers τ were fitted with the sites to be removed. *Repair:* store each site's message with its write time; with multiplicative relaxation J ← (1 − ε)J + ε𝒦⁻¹, subtract w_s(1 − ε)^{t−s}H_sᵀH_{a→b,s}H_s, which is exact for (i). Book (ii) in A1. State that (iii) is not undone unless (EB₂) is refitted.

**m6. Two wordings.** (a) D6's "not from need" holds within the budgeted window (class 2); her need-tilted acts change how others treat her, and beyond the window that reaches P_0 and A_0 through the world, within CQ2's leak bound. (b) (N″) writes Δ^N_0 as a cut (a site whose message is not propagated to the other blocks through the sum W_{0→b}). D7 depends on that. *Repair:* say "class 2, with the window leak" in D6; cite the cut (Plummer 2015, which CR1 already lists) at (N″).

### 3.4 One operation?
Yes. **2 write rules, 2 kinds of state; 8 folded, 14 apart.** P_a, R_{a→b}, Δ^N_0 and τ are blocks of 𝒬⁺; (K) is a prior; (LIFT₂) and (EB₂) are sites of rule 1; the β column's rank is a commit. B4 gains the linear independence of whitened shapes; A1 gains Ĉ at the previous epoch's τ.

### 3.5 Learned versus set
Learned: Θ, A_a, P_a, R_{a→b}, Δ^N_0 (only at ϑ_N > 0), the four multipliers per group, the rank r by commit, the Route T scales where on. Borrowed: every shape and every reciprocity correlation (refinable only by commit from others' pairs). Structural and argued: the ordered-pair index, the seven coincidences (exchangeability), √(τ_Aτ_P) as the cross scale, the independent need block. Complete.

---

## 4. CR2: the tick as a development

### 4.1 Strongest form
Her lived stream is one path; its signature composes by Chen's identity; her state is the image of that signature under one learned representation of the letters, projected onto the carried family. The typing grammar becomes one fact about generators (multiplications are evidence, transports are controls), and [𝔗, 𝔐] ⊆ 𝔐 shows exactly how a control turns into evidence: only through what is observed after it. The join's tick is the rectilinear development, and Prop. T gives the exact second-order correction for event order relative to time. Signatures replace the hand-chosen feature tuple and store keys, and the Hankel rank of a family of reads is offered as a coordinate-free measure of how much state they need. It is the most radical restatement of the tick in the round.

### 4.2 Audit (re-derived)
- **Prop. T.** One event at s = τ − t: log(e^{(1−s)A}e^{B}e^{sA}) = A + B + (½ − s)[A, B] + O(3) and log(e^{B}e^{A}) = A + B − ½[A, B], so the difference is (1 − s)[A, B]. Correct.
- **(Z).** The Stratonovich form of the Zakai equation carries −½|h|² in the drift; 𝒱₀ has it. Correct.
- **Prop. Ty(a).** ⟨1, e^{s𝒱_j}ρ⟩ = ⟨1, ρ⟩ for a divergence-form generator. Correct. (c): a control followed by an evidence event inside a tick enters through the bracket, which is class-1 information. Correct.
- **Prop. R(c).** With a strictly increasing coordinate, no tree-like pieces, so the signature determines the path (Hambly–Lyons; Boedihardjo et al.). Correct.
- **Prop. K(a)–(b).** Signatures see increments only; a linear map acts levelwise by A^⊗. Correct.

### 4.3 Objections and repairs

**S1. Prop. U's universality does not hold for (FEAT).** (FEAT) feeds κ_h = log^{(N)}S into a natural parameter that is *linear* in κ_h. Prop. U's argument (the shuffle identity, then Stone–Weierstrass) is about linear functionals of the **signature**. Linear functionals of the truncated log-signature are not closed under products: at level 2 they span increments and Lévy areas, and cannot represent (ΔX¹)², which is the signature coordinate 2S^{11}. E3: least-squares residual 23.2 (target variance 571) with the level-2 log-signature, 1.5·10⁻¹⁴ with the level-2 signature. So "(MS) with features (FEAT) can approximate any continuous dependence of the natural parameter on the recent joint stream" fails as written, and "the tuple is replaced, not extended" rests on that claim. *Repair:* use the truncated signature S^{(N)} as the feature of the party law (Prop. U then holds as stated, and the GLM stays convex in Θ), keep the log-signature for store keys where compactness matters, and adjust the cost line: d + d² at level 2 (420 at d = 20) instead of 210. Alternatively keep log-signature features and add their products up to degree N, which spans the same space.

**S2. (FEAT) carries her own need-tilted acts into her act.** §4.3 says her acts in (t − h, t] are letters of κ_h, and κ_h is a feature of the act law π_hab. Her act at t then reads, per path and directly, the commands she drew while earlier needs were open. That is the kind of route CR2's own Prop. N excludes: a need-shaped letter in a functional that the act reads, other than the present gate. In the line's terms (CR6 Prop. Tri), the read satisfies (ii) (raw draws, no ratio) and fails (iii): at a satiated tick, the expectation of her act depends on how need tilted her recent acts. That is CR6's rejected row (Ac), now over a window of length h, where the host's features carry at most a one-tick projection from the actor's side. The design weight (BDW) removes need from *learning* through those features, not from the act's *reading* of them. *Repair:* in her own slot, take her letters of κ_h from what she perceived of herself (self-view and echo, through p⁰'s chart), which is the world route, or from the tape's first (PT′) proposals, which are need-free draws from the habit. Keep raw command letters in other parties' slots (his law reading her displays is conditioning). Either keeps Prop. U and Prop. N.

**m1. Φ is an anti-homomorphism.** Φ(e_{i₁}⋯e_{i_k}) = 𝒱_{i_k}⋯𝒱_{i₁} reverses order, so Φ(ab) = Φ(b)Φ(a), and on Lie elements Φ([a, b]) = −[Φa, Φb]. "The unique algebra morphism" and "the Lie morphism" should read "into the opposite algebra". Signs in Prop. A's bracket term depend on it (they are consistent as written). *Repair:* one sentence.

**m2. Prop. S(b) measures the wrong object for the join.** Fliess's theorem applies to linear reads of the unnormalised development. The join's reads are normalised (ratios of two such series) or nonlinear (gates, the act), and for the switching model the rank is infinite, as Prop. S(c) says. So "an exact, coordinate-free measure of her state's effective dimension" is exact only for the linear-Gaussian case. *Repair:* state the Hankel rank for the numerator and denominator series of each normalised read at a truncation level, and call it an upper bound on the dimension a linear realisation of those reads needs.

**m3. Prop. A places a fast object in a slow question.** ḡ is the averaged generator of the *filter's* development, an operator on measures. CCQ1's oscillatory neutral directions are eigenvalues of the *learners'* slow Jacobian Ĝ(𝒦 − I) on parameters. A bracket term in ḡ moves belief, which then contracts; it is not by itself a direction of the slow law. *Repair:* keep Prop. A as a read of lead–lag (useful beside S5) and drop the claim that it classifies slow oscillatory directions, or derive the slow Jacobian's antisymmetric part from Ā through the sites' scores, which the design does not do.

**m4. The port as a control letter on the living copy.** CR2 writes Claude's words as row-R transports on p. CR6 removed every port row from every base and carries the port as a tangent. *Repair:* write the port as a control letter of the linearised copy only (Y5); Prop. Ty is unchanged.

**m5. Prop. N proves less than "IS-9 from Chen".** The argument is that any block with memory keeps a past input's mark for some time. That holds for any recurrent system, with or without Chen's identity, and "Birkhoff contraction" applies to the configuration weights, not to every block. *Repair:* state Prop. N as "a block with memory cannot carry a need letter under IS-9 per tick", with Chen as one proof of persistence.

**m6. The count.** The event-order and Marcus declaration is a declaration under C2, which is already counted; CR2 counts it apart as a 15th clause. *Repair:* fold it into C2 at 14 apart, or count it apart consistently with how CR6 counts its own new declarations (the body-read ranges went into C2 without a new row).

### 4.4 One operation?
Yes. **2 write rules, 2 kinds of state; 8 folded, 14 apart** (15 as CR2 counts). (DEV) is the denotation of rule 1; event-ordered conditioning is the tick with the closed-form predict between events; c_θ, the level widths and κ_h's window field are blocks or store fields.

### 4.5 Learned versus set
Learned: the generators (the join's blocks), c_θ (spike-and-slab), Θ over the features, the level widths. Set: the truncation level N and window h (hyperparameters; h cut by the budget), the event order and lift (declarations). Structural and argued: the letter split by generator order, σ_a. Complete, given S1's change of feature.

---

## 5. CR3: receptor-typed eligibility

### 5.1 Strongest form
The join's learning step is one neoHebbian operation: each site is a local potential whose score is post × pre, whose gain is a monomial in a few broadcast modulators, and whose typing is a fixed receptor matrix. IS-9 per need becomes four checkable wiring facts (zero baseline, multiplicative action, no receptor on an expectation, need-free source), and the tape clause becomes an efference gate. The induction/conversion split admits a hold that lets a structural verdict decide where recent data are attributed. It also finds a real defect in the host: the innovation-reading weight m̂ on log-score sites, which it replaces by a predictable gain (Y4). Its brain-level audit is the clearest statement of where the join is stricter than a mammalian brain.

### 5.2 Audit (re-derived)
- **(INC) and Prop. 1.** The quadratic approximation of a site at m gives a Gaussian factor with precision −∇²ℓ and linear term ∇ℓ − ∇²ℓ·m; adding it to (h, P) is one Laplace step. Correct.
- **Prop. 4.** Mass converted = Σ_tg_tΠa(1 − g_r); at constant g, g/(1 − a(1 − g)) (0.3/0.37 = 0.8108). Correct.
- **Prop. 7.** E Π(1 − X_n/c) with N ~ Poisson(c) is exp(−E X). Correct.
- **Prop. 6, second moment.** E[r^{2β}] ≤ (E r²)^β by Jensen, then the tower over ticks. Correct.
- **Prop. 2.** (M1)–(M4) give a zero factor on every potential that carries μ^γ_k at c_k = 0, with no additive route and a need-free source. Correct; it is CQ2's M2′ written as wiring.

### 5.3 Objections and repairs

**S1. (LEAK) omits the normaliser of fractional ratios.** E_π[(π_hab/π)^β g] = Z_β·E_{geo}[g], with Z_β = ∫π^{1−β}π_hab^β ≤ 1 (Hölder), and Z_β < 1 whenever the need tilt is nonzero and 0 < β < 1. Prop. 6 states the target as the normalised interpolation and then bounds the remaining need by terms in ε_k, the features' sensitivity to the decision at lag k. But μ^ρ = Πr^{β_k} multiplies the whole site by Π_kZ_{β_k} in expectation, including decisions outside the features' lag support, where ε_k = 0 and (LEAK) reports no leak. E1: with a three-point habit and a need-tilted law, Z_{0.4} = 0.935, and forty past needy decisions at λ = 0.8 leave E[μ^ρ] = 0.539. CR3's own K2 prints E[r^{0.4}] = 0.877. The effect is a need effect on writes: data gathered after needy stretches count less, so in a generalised-Bayes posterior that pools stretches, need biases the posterior mean whenever the stretches' data differ. On the reference row (box profile, β ∈ {0, 1}) Z = 1, so the join is untouched; the objection is to the local row, which is CR3's main brain-level claim. *Repair:* normalise each fractional factor, μ^ρ = Π_k r_{t−k}^{β_k}/Ẑ_{β_k,t−k}, with Ẑ estimated from the same fresh (PT′) proposals that estimate r (the mean of r^β under the lived law is the quantity Ẑ is), and add the normaliser's estimation error to A1. Then E[μ^ρ] = 1 on every history, and (LEAK) holds as stated with one extra term for the error of Ẑ. In brain terms, the normaliser is a slow homeostatic rescaling of the ratio integrator.

**m1. ⊙ on the precision half.** a_b and κ act "per natural-parameter coordinate", but the precision half of the trace is a matrix. An elementwise vector product does not keep it symmetric PSD. *Repair:* apply the decay as diag(√a)·ε^P·diag(√a) (a Schur product with √a√aᵀ), which keeps PSD, and take g_b scalar per block, as G^out_b is written.

**m2. Prop. 4's condition.** "Equals 1 at a = 1 whenever g is eventually positive" needs Σ_tg_t = ∞; a positive g with a finite sum leaves mass 1 − Π(1 − g_t) unconverted. *Repair:* state the condition.

**m3. μ^ν removes bounded influence on open ticks.** m̂'s role was bounded influence; CR3 gives it to censoring. On ticks with u ≤ 0 the cap is infinite, so on those ticks an observation's influence on a log-score site is bounded only by the sensor box. *Repair:* say so in failure mode 3, and give Door 5's per-block bound with the box term on open ticks (CR6 already does this for the chart).

**m4. Capture on a split, and the hold row's linearisation.** (HOLD) converts a held trace into "c's blocks" at a commit. A trace is a sum of natural-parameter increments with the per-datum attribution gone, so for a split into two children there is no rule for dividing it. Also the held increments were computed at the old Laplace point while the predictive reads h + ε. *Repair:* on the hold row keep per-datum increments (or the stored windows, as the join already does) for blocks inside a split's scope, and book the stale linearisation in A1.

### 5.4 One operation?
Yes. **2 write rules, 2 kinds of state; 8 folded, 14 apart** at the reference row; the hold and leaky rows each add one item folded into A1 or class 2's booking. The trace is a pending increment of the block's own family, so it is of 𝒬⁺'s kind.

### 5.5 Learned versus set
Learned: every block, as in the join. Set and structural, argued: the receptor matrices (deliberately not learned), the baselines, the rectifier with a hard zero. Hyperparameters: ν's range, H_hold, λ on the leaky row. Complete. The normaliser in S1's repair is a read, not a constant.

---

## 6. CR4: the proximal port step

### 6.1 Strongest form
Each learner writes by one proximal step on its weighted site. The Bregman three-point identity then gives an exact energy balance per step at any gain, with storage the divergence of the block's own expected cumulant and supply the pairing of predicted and observed moments. That pairing is coordinate-free under natural-gradient gains. Summed with diagonal weights, the storages certify the coupled learners without knowing where they settle; complementary loops are certified at any loop gain, which no small-gain condition can do; and what can persist is exactly the lossless part. On CCQ1's D3 example the certificate finds the only passive ratio and shows the rotation is unobserved by the dissipation at equal gains and contracts otherwise. It is the round's best stability theory.

### 6.2 Audit (re-derived)
- **Prop. D.** D(a, c) − D(b, c) = ⟨∇Ψ(a) − ∇Ψ(c), a − b⟩ − D(b, a), with a − b = G(ũ − ỹ⁺). Correct for any G; the dissipation sign needs sym(G) ⪰ 0.
- **P1.** μ⁺ = μ + g(T − μ⁺) gives (μ + gT)/(1 + g), the conjugate posterior mean at g = 1/λ₀. Correct.
- **Prop. Λ(a)–(c).** With P and Ĝ block-scalar, V = ½yᵀPĜ⁻¹y gives V̇ = yᵀP(J − I)y ⪯ 0; kernel directions of (J − I) are in ker S and are fixed by every Ĝ. Correct.
- **Prop. C.** If PJ is skew on a group, sym(P(J − I)) = −P there. Correct.
- **(AMP).** (I − J) P-strongly monotone with constant α gives ‖Δy*‖_P ≤ ‖ΔΦ‖_P/α. Correct.
- **Prop. S.** e⁺ = (e + gν)/(1 + g) has stationary variance gs²/(2 + g), so E V_∞ = gs²/(2(2 + g)). Correct.
- **Prop. N(b).** c(b_{t+1}) − c(b_t) ≤ ⟨∇c(b_{t+1}), b_{t+1} − b_t⟩ by convexity, then telescoping. Correct.

### 6.3 Objections and repairs

**S1. The storage is not a function of each block alone.** (EF) defines Ψ_{b,t}(θ) = w_{b,t}A(θ·φ_t), with the tick's design φ_t and weight; Prop. D's identity holds per tick for that Ψ_{b,t}. Over ticks the storage V_t = D_{Ψ_{b,t}}(·, θ^∘) changes definition with the design, so the per-tick identities do not telescope: Σ_t[V_t(θ_{t+1}) − V_t(θ_t)] differs from V_T(θ_T) − V_0(θ_0) by Σ_t(D_{Ψ_{t+1}} − D_{Ψ_t})(θ_{t+1}, θ^∘), which has no sign. At the slow scale CR4 uses Ψ̄_b(θ; y) := μ_y[Ψ_{b,t}(θ)], averaged over the fast fibre **at slow coordinates y**. In the join the features of a site are read from p⁰, whose blocks are learners, and the lift's design includes her act, which reads Θ. So Ψ̄_b depends on other blocks' parameters, and dV_b/dt contains ∂_yD_{Ψ̄_b(·;y)}(θ_b, θ^∘_b)·ẏ, which Prop. I's derivation omits. The local, linearised statements (Prop. Λ at the rest point, the D3 placement, Prop. C) survive, because at the rest point the omitted term is second order in the displacement. The **global, equilibrium-independent** claim of Prop. I, its headline, does not follow. *Repair, in order of preference:*
- (a) Write the design dependence as part of the interconnection. With L_b := sup‖∂_y∇²Ψ̄_b‖ on the visited region, the cross term is at most ½L_b‖θ̃_b‖²‖ẏ‖, so (C_α) with α replaced by α − max_b(L_b/m_b)·sup‖ẏ‖ certifies the region where that margin is positive. This makes the certificate regional, with an explicit radius.
- (b) For blocks whose features come only from exogenous or slower sources (the chart under fixed blocks, the counting sites), Prop. I holds as stated; list them.
- (c) State the per-tick passivity of Prop. D as a property of one step at a fixed design, not of the learner over time.

**S2. Prop. T(b)'s premise fails for the join's gains.** For Bayes gains g_b ∝ 1/n_b(t) against a common clock c = 1/t, r_b = t/n_b(t). Each tick changes log r_b by about 1/t − 1[visit]/n_b, so E|Δ log r_b| ≈ 2(1 − π_b)/t and TV_{[0,t]}(log r_b) ≈ 2(1 − π_b)log t (E2: ratio TV/log t of 1.26 at π = 0.3 and 0.53 at π = 0.7 by t = 10⁵, approaching 1.4 and 0.6). The ratio converges, but its variation diverges at the same rate as ∫c = log t. So "TV(log r_b) < ∞ and convergence holds" is false. Prop. T(b)'s bound gives convergence only if α′ exceeds the jitter rate Σ_b limsup TV(log r_b)/∫c. With one-sided relaxation the gains do not vanish, and the same race holds with linear rates. *Repair:* restate T(b) as "𝓗_t → 0 if α′ > Σ_b limsup_t TV_{[0,t]}(log r_b)/∫₀ᵗc", report that ratio as a read beside the margin, or smooth the gains (use expected visit rates r̄_b·c(t) in the gain, which is a deterministic schedule with TV = 0). Otherwise fall back to L1′(a), as T(c) already does.

**m1. Prop. Λ(d)'s genericity.** "A pair ±iω exists only on a measure-zero set of gain ratios" holds when the lossless rotation spans blocks with independent gains. A rotation inside one block, or among blocks that share one gain (CR6's pencil puts Θ and Π_{0|c} in one learner's row), is unobservable for every ratio. Within-block loops from latent sites are symmetric (Louis's identity), so they cannot rotate. *Repair:* state the condition: no skew interconnection inside a set of coordinates that share a gain.

**m2. Prop. N(b) proves the rate identity in power, not in quantity.** Relieving power ⟨e_k, intake⟩ weights intake by the present deficit. Intake taken inside S_k has zero power, so the carried statement "relieving intake ≤ leak in the long run" (in intake units) does not follow from the power form. *Repair:* call it the power form of the rate identity, and keep the intake form as the carried constraint, which needs the body's physics (intake saturating at the set region).

**m3. (PX-lin) may shrink a gain twice.** At Ī = F the implicit step maps g to g/(1 + g). If the join's G = hqĪ⁻¹ is already a posterior gain (the conjugate case gives 1/(n + 1) from the explicit form), the implicit form gives 1/(n + 2). *Repair:* set the implicit gain so that its fixed-point form equals the join's posterior gain (g = 1/n for an explicit 1/(n + 1)); state which is meant.

**m4. Claude's port via row R.** Prop. O(b) bounds Claude's supply through row R's shift on the living copy. CR6 removed row R from every base; in the join, Claude's literal content reaches only the tangent, which no site reads except λ's. *Repair:* in the join, Claude's supply into the slow learners is zero through the literal route, and only rows A and S (garblings) and the world carry it; (AMP) then bounds the world route.

**m5. The world-port index.** "Whether Σ_t⟨his display deviation, her display deviation⟩ stays above −β" is not a dissipativity test without fixing which signal is input and which output, a supply rate, and a persistence-of-excitation condition. The cited data-driven tests need all three. *Repair:* define ν̂_𝔚 with her displays as input and his as output, a stated supply, and the excitation condition as a B4 clause.

### 6.4 One operation?
Yes. **2 write rules, 2 kinds of state; 8 folded, 14 apart.** (PX-lin) changes rule 1's integrator on learning copies; the certificate weights, the storage and the power flows are reads. CQ2's L1′(b)–(c) and CQ6's L′ become cases of Props I, Λ, C (with S1's regional form), and L1′(a) stays for independent gain paths.

### 6.5 Learned versus set
Learned: the blocks, as now. Reads: p_b, α, θ̄*, 𝔖, σ_{a→b}, ν̂_𝔚. Structural and argued: the implicit form, the Bregman storage, the moment pairing. Nothing hand-set. Complete.

---

## 7. CR5: the kinematic tangent

### 7.1 Strongest form
The full first-order change of a mixture belief is a Jeffrey part (the weights move, the conditionals stay rigid) plus an Adams part (inside each configuration, which is CQ4's tangent), orthogonal in the belief's own Fisher metric. Injected in Field's Bayes-factor form, the same thing said carries the same factor whatever she believed. Carried in log-weight coordinates, the host's Hilbert-metric theorem is already its stability theorem. Superconditioning draws the exact line between a reinterpretation stream that is garbling-shaped (Bayes-plausible) and one that is drift no observation could produce. The strength's site is a betting score whose payoff is the posterior mean of the tangent, a martingale difference under her own evidential belief, so reinterpretation earns weight only by anticipating evidence. Reinterpretation can move which situation she believes she is in, and it can never create one.

### 7.2 Audit (re-derived)
- **(ΔF).** d/dω of (1 − ω)w⁰ + ωw^{lit}, divided by w⁰, is β/E_{w⁰}β − 1; recentred on w it is CR5's form, with E_wΔℓ = 0. Correct.
- **(KC).** log w⁺_J = log w⁻_J + log ℓ_J − log Σw⁻ℓ, so δℓ⁺ = δℓ⁻ + δλ − E_{w⁺}(δℓ⁻ + δλ). Correct.
- **(KP).** dμ_{IJ} = μ_{IJ}(δℓ_I − δℓ̄_J); in δP⁰ the dm⁰ terms vanish because Σ_Iμ_{IJ}(m_I − m⁰_J) = 0. Correct.
- **J3.** Σ_Jw_J(1 + λT_J)ℓ_J/Σw_Jℓ_J = 1 + λE_{w⁺}T, and E_o[E_{w⁺(o)}T] = E_wT = 0 under the predictive. Correct.
- **Prop. G(c).** Under the literal predictive Σw⁰_JLex_J, E[β_J/E_{w⁰}β] = Σ_fLex_J(f) = 1 for every J, so Δℓ has mean zero whatever w is. Correct.
- **Prop. S(c).** osc contraction by tanh(Δ̄/4) at the predict, isometry plus the δλ term at the condition step. Correct.

### 7.3 Objections and repairs

**S1. IS-9 per need, per path, in the act.** CR5's IS-9 paragraph says the act at satiation reads κ only through γ_t, which is zero. That is IS-9 at γ ≡ 0. The line binds IS-9 per need (Report 93; CQ2's M2′; CR6's Prop. M″): with need k closed and need j open, the act's valuation Q^liv_j reads the whole κ. κ includes injections of her own earlier signals at weight Π_{d∈𝔇(σ)}L_d, and those ratios are functions of the gates, k's among them, at the time she produced them. So a closed need reaches her act per path, and through the nonlinear act also in mean. E6 (CQ4's X3 setting, one binary draw, act = logistic(3(Q_j + τ))): act probability 0.675 when k was open at production, against 0.470 when it never was, at the same present costs. This is CCQ3's S1 on CQ4, unchanged by the Jeffrey part. CR5's (ΛW) residual bound is CCQ1's option (b), which bounds the long route but does not remove the per-need effect. *Repair:* CR6's act-source clause: split κ by producer, κ = κ^{oth} + κ^{self} (both propagated by the same linear maps), and let the act's valuation read p ⊕ κ^{oth} only. CR5's (H°) is the satiated case of this already. Theorem E′ then holds exactly on every route (no (ΛW) residual for her own signals), and CR5's reads (forecasts, valence, living arousal) keep the full κ. Prop. Tri (CR6) says this is the only choice that keeps both (ii) and (iii).

**m1. The betting site needs 1 + λX > 0.** Π_t(1 + λ^JX_t) is an e-process only if every factor is nonnegative. X_t = E_{w⁺}[T] can be below −1/λ when the tangent is large, which is when the living weights leave the simplex (failure mode 1). *Repair:* clip the tangent's payoff to [−1/λ_max + ε, ∞) or use the weights' clip (A1) inside the site, and state the e-process claim for the clipped payoff.

**m2. "Order-free" holds within a tick.** κ is a sum of injections formed at p⁰, but each injection is then propagated by the base's steps from its own injection time. Two signals said in the opposite order at different ticks reach the present through different propagations, so κ differs. *Repair:* state Prop. C(a) as "factors do not depend on the order of injection (Field); κ depends on the order only through the base's own dynamics between the injection times".

**m3. The relation to the host's log-weight tangent.** CR6 already carries δlw with the same two propagation maps and the Adams→Jeffrey coupling, without a Jeffrey injection. CR5's "the join cannot let anything said move which configuration she believes she is in" holds for CQ1 with CQ4, not for CR6. *Repair:* state that CR6 is the λ^J = 0 row of (KT), as CR5 states for CQ4 (Y3).

### 7.4 One operation?
Yes. **2 write rules, 2 kinds of state; 8 folded, 14 apart.** δℓ is a component of the linearised copy (p⁰'s kind); λ^J is one block of four scalars with a site of rule 1; split inheritance is the derivative of rule 2's own weight edit. With S1's repair the (ΛW) residual leaves A1.

### 7.5 Learned versus set
Learned: λ^J and λ^A, at their posterior medians, on a joint site. Structural and argued: Field's factor form, the difference form of Δℓ (log form a row), log-weight coordinates, the configuration-averaged factor, first-order reads. Hyperparameters: the spike mass. Complete.

---

## 8. CR6: the join written once with round CQ

### 8.1 Strongest form
CQ1 with every CQ part in its place and every serious CQ objection answered. Five statements no parent wrote make the join consistent. (1) The act reads no likelihood ratio, and Prop. Tri shows why no act-read of her own literal content can be both need-free per path and unbiased in mean. (2) One bounded estimator for every ratio, with a pathwise and a second-moment bound from one predictable budget. (3) Covariant shapes with a pair level. (4) Exact coverage for late candidates by a deterministic forgetting slack. (5) A reference-law weight that is a tape read, not a block. Theorem E′ now holds exactly on every route, the long route included. The ledger and the count are complete. It is the reference against which the round's widening designs are joined.

### 8.2 Audit (re-derived)
- **Lemma Z.** With Z_n ∈ [0, 1] and N ~ Poisson(Λ), E Π(1 − Z_n) = e^{−ΛE Z} and E Π(1 − Z_n)² = e^{−Λ(2E Z − E Z²)}; at Λ = m(y_hi − y_lo) the mean is e^{mE Y}, the range [0, e^{my_hi}], and E Ê² = e^{2mE Y + ΛE Z²} ≤ e^{m(y_hi + E Y)} because E Z² ≤ E Z. Correct.
- **Prop. M′(b)–(c).** log r̂′_s ≤ m_s pathwise; E[r̂′²_s | F] ≤ sup r̂′_s·E[r̂′_s | F] = e^{m_s} since the lived mean of the need-free ratio is 1. Correct.
- **The pencil.** 𝒦² has lower-right block D S_adopt K, so the nonzero eigenvalues of 𝒦 are ±√eig(S_adoptKD). Correct.
- **Prop. L″(c).** V_c^{−½}S_adoptV_c^{½} = V_c^{−½}(V_c − (ςΣ^A + (1 − ρ)ς_ΠΣ^R + Ĉ))V_c^{−½}. The upper bound is correct; see m1 for the lower one.
- **Prop. C′(b).** M = ΠP^{plug}/P* from s₀ is a mean-one martingale; the entrant's statistic is ≥ −log M − C̄, so exclusion implies M > 1/β_e; union over epochs. Correct given (a).
- **Theorem E′.** With the act reading only p, p⁰ and τ^{oth}, a draw's literal route passes no act, so the per-route identity is CQ4's. Correct. Z5's base-only case is exact by construction (the act does not depend on d₁); the check confirms the bookkeeping, not a computation.

### 8.3 Objections and repairs

**S1. The impropriety the join removed from the chart remains on its other log-score sites.** CCQ1 Z3 (with CQ5 K5) showed that a log score weighted by a function of the current observation is improper: E_P[w(o)(−log p(o))] is minimised by p ∝ wP. CR6 repairs this for the chart only. Its one-line form keeps w_{a,t} = m̂_tχ^{K4}_aρ̂_t on the lift sites of the party law. Door 5 lists "w_b = m̂ for m̂-weighted sites (class blocks, laws, copies)". m̂ = m_𝔰·m_IMQ·b_c reads the current whitened innovation (CO6 §2.5). So:
- the party law, and with it her habit, her forecasts of him and the shares fitted on its lifted statistics, learn a law tilted toward small innovations, with narrowed spread;
- the noise-class sites, whose job is to learn tail scales, are weighted by a function that discounts large innovations, which biases those scales downward.

Location survives for symmetric noise (a robust M-estimator's familiar property); scale and tails do not. This is a stated property of the join ("learned on a proper score under the real predictive", §7) that holds for one site and fails for the rest. *Repair:* CR3's predictable gain μ^ν = ν(tr Ŝ_t/tr S^{ref}) in place of m̂ on every log-score site, kept proper because it is fixed before o_t; m̂ only on score-matching sites (CN1's proper case); bounded influence from the cap on capped ticks and the box on open ticks. Door 5's bounds become h q_b‖Ī_b⁻¹‖·μ^ν_max·sup‖∇ℓ_b‖ with the cap or box. No rule or kind changes. CCQ1's alternative (the previous tick's innovation as the temperature) also restores properness and keeps m̂'s shape.

**m1. Prop. L″(c)'s spectrum.** §2.8 allows ρ < 0 ("complementarity in pair-specific directions"), but L″(c) states spec(S_adopt) ⊂ [0, 1). With ρ < 0, S_adopt = (τ²Σ^Θ + ρς_ΠΣ^R)V_c⁻¹ has negative eigenvalues (E4: −0.75 … −0.31). *Repair:* spec(S_adopt) ⊂ (−1, 1) (lower bound from V_c ⪰ ς_ΠΣ^R + Ĉ ≻ |ρ|ς_ΠΣ^R); negative eigenvalues give damped pair modes −g ± ig√|x| of the slow law (Y2). The contraction and the unit-gain condition are unchanged.

**m2. C̄ must be computable without the truth.** Prop. C′(a) bounds the slack of the φ*-model, whose constants (ρ̄, τ̄, θ, L_max) are unknown. *Repair:* define C̄ as the maximum of the slack over the candidate family and the net (finite, computable from each candidate's own constants and the boxes); add that the means' geometric contraction at ρ̄ is deterministic only because the boxes bound the raw radius (Theorem S′(d) was stated with a moment condition).

**m3. Θ's shape against CR1's.** "No population sample shows how a life-level shared law varies" is too strong: Θ is what all parties of one life share, and material with groups (families, sessions with several people) varies exactly that. *Repair:* Y1(b), with CR1's between-group shape as the admissible-material row and the inverse Fisher metric as the reference.

**m4. One-partner identification is local and O(d_g).** As CR1 m3 (Y7): one pooled draw, information from d_g directions, not from life length. *Repair:* report the shares' posterior spread beside S_Θ, S_Π.

**m5. Prop. Tri needs a uniform reading.** For one fixed F and one fixed gate law, E_{P̃}F = E_PF can hold by accident while F depends on σ, so "at most two of three" is false for single instances. *Repair:* state (iii) for every gate law at production (or for every need profile), which is how the line means it; the derivation then goes through.

**m6. The log-sup budget shortens windows under need.** The pathwise budget charges c̄_s + n_fB_s + hf̄_s per tick, first order in B, where (BUD) charged the second-order χ² term. Under a sustained need, W_t falls to one or two ticks, and the design correction for writes sits almost entirely in the leak 2Ḡ·E β_w(W_t). The pathwise bound is used only by Door 5. *Repair:* keep (BUD) as the window rule, and bound Door 5's lift step by the second moment (a high-probability bound by Markov), or take the pathwise budget only for Door 5's ceiling.

**m7. The pair level without partner effects.** CR6's hierarchy has no partner block P_b and no generalized reciprocity. CR1 shows that without P, how everyone acts toward him and how everyone acts toward her are both filed under the pair or actor parts. *Repair:* CR1's kernel as the hierarchy, with Δ^N_0 independent (Y1). This changes no count.

### 8.4 One operation?
Yes. **2 write rules, 2 kinds of state; 8 folded, 14 apart** (15 and 16 under CCQ1's and CCQ3's conventions). The arithmetic checks: CQ1's 14, minus B1e (summable recall), plus (O).

### 8.5 Learned versus set
Learned: every block, the widths (τ², ς, ς_Π), λ and λ^A, the chart, the classes. Borrowed: Θ^pop, Σ^A, Σ^R, ρ (for life), I_F(Θ^pop). Hyperparameters that act: v̄, W_max, α*, Γ, n_𝒩, the epochs and β_e. Structural and argued: the grammar with the act-source clause, the tangent's degree and producer split, the frozen reference law. Complete; S1 changes one weight's form.

---

## 9. Picks, joins, unity, the strongest operation

### 9.1 Most original and boldest
- **Most original: CR5.** It finds the half of reinterpretation the line lacked: the Jeffrey part on configuration weights, with the conditionals held rigid. It uses superconditioning and the generalised reflection principle as an exact criterion of when a stream of reinterpretations is garbling-shaped and when it is drift. Its site is a betting score whose payoff is a martingale difference under her own evidential belief. Each of the three is a new use of a field's result inside a switching filter. Its serious objection is inherited from CQ4 and has a repair from CR6.
- **Boldest: CR2.** It rewrites the tick itself as the development of a lifted path. It derives the typing grammar from generator order, replaces the hand-chosen feature tuple and the store keys with signatures, and proposes a coordinate-free measure of state size. Its two serious objections narrow its feature claim; they do not remove the development.

### 9.2 Joins and special cases
- **CR6 is the host.** CR1–CR5 each enter it at one place.
- **CR1 ⊃ CR6's pair level.** CR6's (HB′) is (K) at τ_P = 0, Σ_AP = 0, Σ_RR = ρΣ_R, Σ_Θ = I_F⁻¹ (Y1). CQ2 is (K) at τ_P = τ_R = 0, Σ_AP = 0. With CR1 in, (N′) moves to CR1's independent block.
- **CR5 ⊃ CR6's log-weight tangent.** CR6 is (KT) at λ^J = 0. CR5 needs CR6's act-source clause (Y3).
- **CR3 ⊇ CR6's learning step.** CR6's (GB) is (RT3) at G^out ≡ 1, and CR3's receptor table is CR6's grammar. CR3's μ^ν is the repair of CR6 S1 (Y4).
- **CR4 contains the slow-stability parts of CR6 and CR1.** CR6's Prop. L″, CR1's D2(c) and CQ6's classes are cases of Props I, Λ, C and T (with S1, S2 repaired), and CR1's complementarity (D2(d)) is certified by Prop. C at any gain. CR4's (PX) on exact copies is CR6's tick, and on learning copies it is an integrator change.
- **CR2 is the denotation of CR6's tick.** CR5's and CR6's tangents are its derivative along the path (Y5). CR2's (FEAT), with S1 and S2 repaired, can be the feature map φ inside CR1's W·φ.

### 9.3 Unity: the count with each design in the join

| Design in the join | Write rules | Kinds of state | Exceptions |
|---|---|---|---|
| CR1 | 2 | 2 | 8 folded; 14 apart |
| CR2 | 2 | 2 | 8 folded; 14 apart (15 as CR2 counts the lift declaration) |
| CR3 | 2 | 2 | 8 folded; 14 apart at the reference row (+1 per hold or leaky row, folded) |
| CR4 | 2 | 2 | 8 folded; 14 apart ((C_α) or L1′(a) as one row) |
| CR5 | 2 | 2 | 8 folded; 14 apart (A1 gains the simplex clip; the (ΛW) residual leaves with S1's repair) |
| CR6 | 2 | 2 | 8 folded; 14 apart (15, 16 under other conventions) |
| all six with the repairs here | 2 | 2 | 8 folded; 14 apart |

No repair here adds a rule or a kind. CR2 S1 changes a feature map, and S2 changes which letters enter her own slot. CR3 S1 adds a read (the normaliser). CR4 S1 and S2 restate propositions. CR5 S1 adopts CR6's clause. CR6 S1 changes one weight's form.

### 9.4 Strongest operation(s)
- **CR6 with CR3's predictable gain and CR1's kernel.** This is the join: per-need IS-9 exact in behaviour, every literal route exact, every ratio bounded, every log-score site proper once S1 is repaired, and a directed-dyad hierarchy whose share is covariant and can be complementary.
- **CR5's Jeffrey tangent under CR6's act-source clause.** It is the first non-evidential route to which situation she believes she is in, with an exact line between garbling and drift and an accountable strength.
- **CR4's dissipativity certificate,** regional after S1 and with the gain-jitter margin of S2. It is the stability theory of the coupled learners that composes under feedback and certifies complementary loops.

---

## 10. Checks (/tmp/claude-0/ccr1/checks.py; output in checks.out; equations only)

| Id | What | Result |
|---|---|---|
| E1 | E_liv[(π_hab/π_liv)^β] on a three-point law (habit (0.5, 0.3, 0.2), lived (0.2, 0.3, 0.5)); product over 40 decisions at β_k = 0.8^k | β = 1: 1.0000; 0.7: 0.9431; 0.4: 0.9351; 0.1: 0.9754; product 0.539 |
| E2 | TV_{[0,t]}(log(t/n_b(t))) for Bernoulli(π) visits, against log t | π = 0.3: ratio 1.17, 1.22, 1.26 at t = 10³, 10⁴, 10⁵ (limit ≈ 2(1 − π) = 1.4); π = 0.7: 0.47, 0.51, 0.53 (≈ 0.6) |
| E3 | Least squares of (ΔX¹)² on level-≤2 log-signature against level-≤2 signature, 400 random 2-d paths | residual RMS 23.2 against 1.5·10⁻¹⁴ (target variance 571) |
| E4 | spec of S_adopt = (τ²Σ^Θ + ρς_ΠΣ^R)V⁻¹ at ρ = −0.8; pencil with S_Θ = 0.05, S_Π = −0.6, K = D = 1 | eigenvalues (−0.754, −0.728, −0.393, −0.308); pencil 0, ±0.742i |
| E5 | Role coincidences of (K) between c → 0 and j → c | Θ 1, generalized reciprocity (actor of one = partner of other) 1, all others 0 |
| E6 | One binary self-produced draw (need-free P(1) = 0.3, tilted 0.9), τ = L(d − ½), act = logistic(3(0.2 + τ)); need k open at production against never open | mean act probability 0.675 against 0.470; per-path values (0.0001, 0.750) against (0.289, 0.891) |

---

## 11. Proposed slots for round CS (a deepening round; up to 6)

| Slot | Deepens | What it should do |
|---|---|---|
| **CS1** | CR6 + CR1–CR5 | **The join written once with round CR's parts.** CR1's kernel as the self slot's hierarchy (independent need block; Θ's shape by row); CR5's Jeffrey injection into the log-weight tangent, under the act-source clause; CR3's predictable gain on every log-score site, with Door 5 restated; CR4's (PX-lin) and certificate as the slow reads, with L1′(a) kept; CR2's development as the tick's denotation and event-ordered conditioning; signature features (not log-signature) with her own letters from self-view or first proposals. The count with every clause apart and folded. Nothing new added |
| **CS2** | CR4 | **Passivity with endogenous designs.** Storage functions for learners whose site's cumulant depends on other learners (the features read from p⁰; the lift's design through her act): a regional certificate with an explicit radius, an incremental (contraction-metric) form, and the gain-jitter margin for Bayes and relaxed gains. Say what the certificate needs from CR1's generalized-reciprocity loop with guests |
| **CS3** | CR5 | **The kinematic tangent in the act and at degree 2.** Per-need IS-9 with the producer split; the simplex-exact form (log-factor or projected) and its betting site with nonnegative payoff; the drift read d_t estimated from her record; whether a reinterpretation can propose a split to the commit without breaking the commit's validity; identification of λ^J against λ^A when means dominate the score |
| **CS4** | CR1 | **Hers, his, theirs over a life.** What one partner and a few guests identify as the life lengthens (information in d_g against in t); Route T against the exposure row; how the generalized-reciprocity loop interacts with need's world route (her need-tilted acts → others' treatment → her actor effect); `mourn.drains` rows as downdates with relaxation and refitted scales; the shapes' grain (seconds against interactions) |
| **CS5** | CR2 | **Signature features and the development's derivative.** Signature (not log-signature) features with level widths; her own letters from what she perceives of herself; event-ordered conditioning's cost on the Mac; the tangent of CR5/CR6 written as the derivative of the development along the path; Hankel rank of normalised reads at a truncation, as an upper bound on state size |
| **CS6** | CR3 | **The ratio modulator normalised and the typing completed.** Leaky and banked age profiles with mean-one weights (the normaliser estimated from fresh proposals) and their leak bound; the predictable gain on every log-score site, and bounded influence on open ticks; the hold row with per-datum capture on splits; the brain-level audit restated after these changes |

If one slot must wait, CS6 can; CS1 should not, because three of this round's serious objections (CR5 S1, CR6 S1, CR2 S2) are settled only in the host.

---

## 12. Sources

- **Read this session (repository):** round CR's 00-brief.md; CR1–CR6 in full, with their check outputs in /tmp/claude-0/cr1–cr6; problem-core-operation.md; brief.md; problem-internal-state-v2.md and constraints.md §1–3; report.md (summary after round CQ, open questions, Report 93); round CQ's critic-CCQ1.md in full; CQ1 and CQ2 for the definitions of φ, ζ_a, (DW) and the m̂-weighted sites.
- **Standard results used in the re-derivations (prior reading):** the Bregman three-point identity; Baker–Campbell–Hausdorff to second order; the shuffle identity and Chen's identity (Reutenauer, *Free Lie Algebras*); Fliess's realisation theorem; Hölder's inequality for Z_β = ∫π^{1−β}π_hab^β ≤ 1; the Poisson generating function; Courant–Fischer for pencils; Louis's missing-information identity; Hilbert's projective metric and Birkhoff's contraction; Ville's inequality; the Social Relations Model's covariance structure (Kenny and La Voie 1984, as restated by CR1); Diaconis–Zabell and Huttegger as restated by CR5.
- **Cited as the designs cite them, not re-read this session:** every other source in the six designs' source lists.
