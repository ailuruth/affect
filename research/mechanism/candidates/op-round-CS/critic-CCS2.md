# Critic CCS2 on round CS: originality against prior work, and expressivity

Critic CCS2, round CS (deepening; full pace), 2026-12-14. Angle (00-brief.md, Critique table): originality against prior work, read in the original (ML, neuroscience, physics, mathematics); what is genuinely new; expressivity against attention, SSMs, memories and each field's own standard operation.

## Summary table

| Design | Serious | Minor | Fatal |
|---|---|---|---|
| CS1 the join written once with round CR | 2 | 3 | no |
| CS2 theirs from pair beliefs | 1 | 2 | no |
| CS3 the accountable kinematic shift | 2 | 2 | no |
| CS4 the design-complete certificate | 1 | 2 | no |
| CS5 the stream developed in three representations | 1 | 3 | no |
| CS6 the typing a brain could keep | 0 | 3 | no |

**Most original: CS3. Boldest: CS5.** (Seconds: CS4 for originality, CS2 for boldness.)

**Read, as the brief binds.** Round CS's 00-brief.md; problem-core-operation.md; brief.md (Goal, Long-term goal, Principles); report.md (the summary after round CR, Report 94, the open-questions list); round CR's critic-CCR2.md in full (my predecessor), with the CS slots of all three CR critiques taken through the CS brief; CR6 through CS1's restatement; CS1–CS6 in full. constraints.md and problem-internal-state-v2.md were taken through the designs' statements of IS-9, K4 and K13, not re-read line by line.

**The repository was searched before anything is called uncredited.** Searches were run for relational event models, game Hamiltonians, the step-size condition for rotating games, signature augmentations, tests of belief-revision rationality, information-flow typing, homeostatic RL, zeon algebras, Rényi divergence and forward-mode differentiation.
- **Found in the record, uncredited by the design that needs it:**
  - CJ4-provenance-typed-tick.md: provenance types that propagate as the join of their arguments' source sets (Volpano–Smith; DCC), with noninterference. This is CS3's routing by draw set (CS3-S1).
  - Keramati and Gutkin 2014 (homeostatic RL), cited in rounds CI, CJ, CM and CN. CS6's §5 cell reading needs it (CS6-m2).
- **Not found anywhere in the record:**
  - relational event models (Butts 2008; Brandes, Lerner and Snijders 2009);
  - Balduzzi et al.'s and Letcher et al.'s game mechanics;
  - Mescheder et al.'s step-size condition;
  - the invisibility-reset augmentation;
  - Augenblick and Rabin;
  - forward-mode automatic differentiation (Wengert; Griewank and Walther);
  - zeon algebras;
  - Rényi divergence as the normaliser of a fractional ratio (Rényi appears in the record, but not in this role).

**Source status.**
- "Checked": read this session in the original. Here that is the text of Brandes–Lerner–Snijders 2009, from the publisher-hosted PDF that a fetch cached.
- "Record": abstract or listing, this session.
- "Prior reading": not re-checked.

**Checks.** /tmp/claude-0/ccs2/check.py, with output in check.out. There are four short identities on fixed numbers, and none of them models her.

| Id | What | Result |
|---|---|---|
| K1 | CS1 Prop. Λ′(a): posterior mean of λ under the spike-and-slab prior (π₀ = ½) on the site Π(1 + λX_t), with X_t = ±x alternating (mean 0, variance x²) | x = 0: 0.250 at every t. x = 0.2: 0.234, 0.134, 0.021 at t = 10, 100, 1000. x = 0.5: 0.162, 0.031, 0.004 |
| K2 | CS4 Prop. K(b) against Mescheder et al.'s condition h < 2Re λ/\|λ\|² at λ = 1 ± 3i | ρ = 0.982 at h = 0.18, 1.000 at 0.20, 1.022 at 0.22; threshold 0.200, identical to CS4's C3 |
| K3 | CS3's split: innovation mean under the arrival law 𝔓 against its mean under another law Q | 𝔓: −1·10⁻¹⁶; Q: −0.26, −0.26, −0.31 |
| K4 | CS6's normaliser Λ(β) = log E_π[r^β] against (β − 1)·D_β(π_hab ‖ π), the Rényi divergence | −0.174754 = −0.174754 |

No dataset or code was downloaded.

**Grades.**
- **Fatal:** no repair keeps the core.
- **Serious (S):** a claimed novelty is pre-empted, a load-bearing statement fails as written, or two designs contradict each other on something the join must settle.
- **Minor (m):** a missing credit or a framing to correct, with no effect on the core.

Every objection carries a repair.

---

## 1. Round-wide findings

1. **No design adds a write rule or a kind of state** (§8). Every repair proposed here is a credit, a choice between siblings, or a corrected statement.

2. **This deepening round produced more new mathematics than round CR.** Four results stand out against the literature:
   - **CS3:** the generalised reflection principle used as a unique multiplicative decomposition of a stream of non-evidential shifts, plus two accountabilities matched to its two parts.
   - **CS4:** the design route read as performativity, certified by a Rosen-type monotonicity in information metrics, with an honest gain margin and an explicit regional radius.
   - **CS2:** belief invariants of the pair as dyad covariates, with an exclusion of steering by construction.
   - **CS5:** a measured size of what one life can teach at each signature level.

3. **Five pre-emptions from outside the record.**
   - **CS2's recorded bank ē_{b→a}** is the exponentially decaying reciprocity statistic of relational event models. Brandes, Lerner and Snijders (2009) define ω_t(i, j) = Σ|w_e|·(ln 2/T½)·e^{−(t−t_e)ln 2/T½} and use reciprocity(a, b) = ω_t(b, a) as a covariate of a's events toward b. That is checked in the original.
   - **CS4's pair energy ½‖ḡ‖²** with its symmetric/skew split is the Hamiltonian of a differentiable game (Balduzzi et al. 2018; Letcher et al. 2019).
   - **CS4's per-tick limit on rotating loops** is Mescheder, Nowozin and Geiger's (2017) step-size condition (K2).
   - **CS5's dual-number tangent with a dropped direction** is vector-mode forward differentiation.
   - **CS5's marker letter in (BASE)** is the invisibility-reset augmentation (Yang et al. 2017; Morrill et al. 2020).

4. **One pre-emption is inside the record.** CS3's "routing by draw set" is CJ4's provenance typing with draw sets as the sources.

5. **Three cross-design contradictions must be settled in the join.**
   - **CS1 against CS3, on the strength site.** CS1 claims that a reinterpretation with mean-zero payoff keeps its prior reach on the predictive site. That holds only when the payoff is identically zero (K1). CS3's Prop. R(c) is right about the charge, and CS3's (EP) is the working repair.
   - **CS1 against CS2, on the state route.** CS1's ξ̃ column on CR1's marginal shapes is the double-counting case of CS2's P2. CS2's residual shapes win.
   - **CS1 against CS4, on the certificate.** CS1's Prop. I′ and T′ carry the dropped storage term as a bound in sup‖ẏ‖ and the gains' total variation. CS4 removes both. CS4 wins.

6. **Expressivity.**
   - Two designs enlarge what the join can *represent*:
     - CS2: pair beliefs as arguments of every directed law;
     - CS5: fading, basepointed, order-3 features of the joint stream.
   - CS3 enlarges what reinterpretation can *move in behaviour*: others' signals now act exactly, at any size, while need stays out.
   - CS4 and CS6 change what can be *stated and kept*, not what is represented.
   - An honest bound comes from CS5's own Prop. C with Cirone et al. Level-≤2 signature features are inside one diagonal selective SSM layer, so CS1's N = 2 features carry typing, not expressivity. Level 3 is outside one layer but inside two.

---

## 2. CS1: the join written once with round CR's parts

### 2.1 Strongest form
CR6 with CR1–CR5 in place, and every serious CR objection answered in one ledger. Six forced statements:
- one kinematic tangent split by producer, with the act reading p ⊕ κ^{oth};
- the strengths acting at their posterior mean;
- μ^ν on every log-score site, with a normalised μ^ρ;
- one integrator, (PX-lin) at the posterior gain;
- CR1's kernel with Δ^N_0 and a state route ξ̃;
- level-2 signature features on emitted, perceived letters.

The count holds at 2 / 2, with 8 exceptions folded and 14 apart. As a join it is careful: the act-source list is complete, and the F checks reproduce the parents' identities.

### 2.2 Prior work
- CS1 fetched no web source. Every outside credit is carried from the CR designs and critics, and correctly: implicit SGD; the g-prior; Pearl's virtual evidence; PSRs and OOMs; incentive salience and incentive learning; MHT.
- **The state route ξ̃** is the APIM partner effect with a dyad-level, history-derived covariate. That is a relational event model's endogenous statistic (CS2-S1 applies here too). It is uncredited.

### 2.3 What survives as new
The statements no parent wrote whole: the act-source clause applied to both parts of κ (F6); ϑ_N's site moved to Δ^N_0 inside the full kernel (F7); and the emitted-letter garbling applied to keys as well as features.

### 2.4 Expressivity
Relative to CR6, CS1 adds three things:
- a pair-specific input to her act (ξ̃);
- order-2 cross-party features;
- a Jeffrey tangent the act reads for others' signals.

Two limits:
- By CS5's Prop. C with Cirone et al., the N = 2 features are within one selective diagonal SSM layer. Their gain over Mamba is typing (emitted letters only, party symmetry), not representable functions.
- The tangent is first order and clipped, so a large reappraisal of others' words is not exact (CS3 removes this limit).

### 2.5 Objections and repairs

**CS1-S1 (serious). The repair of CCR3's S1 on CR5 fails as stated, and it contradicts CS3.**
- **The claim.** §0.1 and Prop. Λ′(a) say that a reinterpretation that "predicts nothing" keeps the prior reach (1 − π₀)/2. CS1 calls this "repaired without choosing a side".
- **When the claim holds.** On the site Π(1 + λX_t) the claim holds only if X ≡ 0.
- **When it fails.** With mean-zero payoffs of any variance, E log(1 + λX) ≈ −½λ²Var X per tick, so the posterior mean decays to 0. K1: from 0.25 to 0.021 after 1000 ticks at x = 0.2, and to 0.004 at x = 0.5. CS3's Prop. R(c) states this charge.
- **What CS1's F5 used.** F5's "0.250 at π₀ = ½" used X̃ ≡ 0.
- **Why it is serious.** A load-bearing settlement of the line's main open question ("reinterpretation that regulates") is wrong, and two designs disagree on it.
- **Repair (no rule, no kind).**
  - Replace §2.13 with CS3's two accountabilities: (EP) for the drift and the predictive site for the innovation.
  - Keep CS1's posterior-mean site as CS3's reported row (P) at mean action.
  - Restate Λ′(a) as "flat only at Var X = 0".

**CS1-S2 (serious). The state route double-counts on marginal shapes, and contradicts CS2.**
- **What CS1 does.** CS1 adds the ξ̃ column (her predictive of his emissions toward her) to the features. It keeps CR1's shapes Σ_RR, Σ_AP as borrowed marginal shapes.
- **CS2's P2.** CS2's P2 shows, in the linear-Gaussian stationary pair, that adding a state route to marginal shapes counts the reciprocity that dyad-level knowledge explains twice: off by 1.89 against 1.16 for the marginal route alone (CS2's G2).
- **Which case CS1 is.** CS2's own special-case list names CCR3's repair, which CS1 adopted, as exactly this double-counting case.
- **Repair (no rule, no kind).**
  - Take CS2's residual shapes, fitted jointly with Θ^pop's slopes on the state columns (multivariate SRM with dyad covariates, never two-step).
  - Take CS2's Mundlak column, with her draws as instruments for his response block.
  - ξ̃ then becomes one column of CS2's 𝔷: the belief's location, a forward version of ē.

**CS1-m1 (minor).** Credit the state route as the APIM partner effect with a history-derived dyad covariate (Kenny and Cook 1999; Kenny 1996), and as a relational event model's reciprocity statistic (Butts 2008; Brandes, Lerner and Snijders 2009).

**CS1-m2 (minor).** Prop. Sig should say that the N = 2 features add no function class over one selective diagonal SSM layer (Cirone et al. 2024; CS5 Prop. C), so their value is typing and party symmetry. §7's row on S4 and Mamba says so in part. Repair: one sentence there and in §8.

**CS1-m3 (minor).** §4.1's Prop. I′ (a region bounded by sup‖ẏ‖) and Prop. T′ (a margin against the gains' total variation) are superseded by CS4's Lemma DR, Prop. R and Prop. M, which need neither quantity. Repair: adopt CS4's certificate row. CS1's remains valid only as a weaker sufficient condition.

### 2.6 One operation?
Yes: 2 rules, 2 kinds, 8 folded and 14 apart.

---

## 3. CS2: theirs from pair beliefs

### 3.1 Strongest form
CR1's directed-dyad lift with one change: every directed law's features include a pair-belief column 𝔷_{a→b} = (ē, σ̃, ν, χ). Its four parts are:
- ē: what the addressee has shown the actor, as a recorded multi-scale average;
- σ̃: how strongly the addressee answers, as the whitened singular values of the response block;
- ν: how well the pair is known, as the information gained;
- χ: how much the pair shares, as the composition lift's gain.

The shared slopes Θ map belief into manner. "Theirs" is then hers with him: the population's function, evaluated at what she has learned of him. Six results follow:
- **P2:** residual shapes are required, or reciprocity is counted twice;
- **P3:** her tape draws instrument his response to her;
- **P4:** an exact table of what one pair teaches and at what rate;
- **P5:** steering is excluded by structure, because only singular values enter;
- **P6:** a two-route share, covariant, signed and with a complex spectrum in general;
- **P11:** D4's proof corrected.

### 3.2 Prior work
- **Credited well:** the SRM and the multivariate SRM (Nestler 2018); AME; Kenny 1996's between- and within-dyad variables; Mundlak; instruments; ToMnet; LIAM; LOLA; CHAI; TIES; errors in variables.
- **Uncredited, and close: relational event models.**
  - Butts (2008, *Sociol. Methodol.*, prior reading) models the rate of a directed event a → b as a log-linear function of **endogenous statistics computed from the event history**.
  - Brandes, Lerner and Snijders (2009, ASONAM; checked in the original) define the past-interaction network ω_t(i, j) as an exponentially decaying sum with half-life T½. They use `reciprocity(G_t; a, b) = ω_t(b, a)` (how b has treated a) and inertia as covariates of a's next event toward b. Their stated hypothesis is that "actor a adapts its events towards actor b dependent on how b treated a in the past".
  - That is (REC) at K_ē = 1 together with ē's role in PBL.
  - The line continues with multi-scale and actor-random-effect versions: Perry and Wolfe 2013; DuBois, Butts and Smyth 2013 (hierarchical REM); Stadtfeld and Block 2017 (DyNAM); all prior reading.
  - Snijders's stochastic actor-oriented models are the panel-data counterpart.
- **Simultaneity.** P2's double count is the classical simultaneity bias of a feedback pair (Haavelmo 1943, prior reading) in SRM form.

### 3.3 What survives as new
- **σ̃ as a dyad covariate** with P5's exclusion of steering. To my knowledge no dyadic or agent-modelling paper restricts the other's response block to its singular values in order to keep the habit from valuing the other's predicted response.
- **ν, the information gained, as a covariate of one's own law.** "How well known" enters as a posterior invariant, not as a count of events.
- **Her own direction unobserved by construction,** with her tape draws as the instrument for his response. This was new in CR1. Here it becomes P3's within-pair identification.
- **P2's residual-shape requirement** inside the SRM kernel, and P4's rate table.
- **P6's two-route share** with a complex spectrum, and P8's cut of the Σ_AP channel to a residual.

### 3.4 Expressivity
- **Against attention.** Attention cannot condition on invariants of a *posterior* about a pair. It can condition on summaries of the pair's history, which is ē, so ē is not a difference from attention.
- **Against SSMs.** ē is an S4D/EMA read, as CS2 credits. In CS5's language it is the level-1 fading signature of the addressee's letters, normalised.
- **What PBL adds over CR1.** Up to min(d^T, d + r + 2) image dimensions for the pair part, against d.
- **The limit, stated by CS2.** The map from belief to manner is the population's, refined only as a sum with his parts (P4(b)). "Theirs" is a pair-specific *argument* of a shared function, never a pair-specific function.

### 3.5 Objections and repairs

**CS2-S1 (serious). The pair-specific history covariate in a directed-dyad law is a relational event model, uncredited, and §6.2 claims as new what it already contains.**
- **What CS2 claims.** §6.2 states as new that "the dyad-level predictors are beliefs computed by one member from her own reading of the record".
- **What is already known.** For ē this is a REM's endogenous reciprocity statistic with exponential decay. A bank of half-lives and actor random effects are in the REM literature.
- **What remains new.** σ̃ with P5; ν; χ; the residual shapes; instrumentation by the tape; and the self-direction unobserved by construction.
- **Repair (no mechanism change).**
  - Credit Butts 2008, Brandes–Lerner–Snijders 2009, Perry–Wolfe 2013, DuBois et al. 2013 and Stadtfeld–Block 2017.
  - Restate ē as a REM statistic indexed by her chart and lifted through her body.
  - State the novelty as above. The population fit may borrow REM estimation, which handles event-time data at the window grain CS2 needs.

**CS2-m1 (minor).** Credit P2 as simultaneity bias (Haavelmo 1943). P3's within-pair identification belongs to the panel-data line through Mundlak, which is already credited.

**CS2-m2 (minor).** State in §5.1 that ē is a special case of CS5's fading features: level 1 of the addressee's letters at the bank's rates, divided by the faded weight. The two designs then share one object rather than two banks.

### 3.6 One operation?
Yes: 2 rules, 2 kinds, 8 folded and 14 apart. B4 and A1 gain clauses inside their groups.

---

## 4. CS3: the accountable kinematic shift

### 4.1 Strongest form
- **The factor.** Every recalled signal's literal factor on configurations is Pearl's virtual evidence in Field's form, calibrated so that E_{w⁰}r = 1.
- **The split.** Each factor is split once under the signal's need-free arrival law into a **drift** r̄ = E_𝔓 r and an **innovation** r/r̄. By Huttegger's generalised reflection principle, the innovation is the unique conditioning from the drifted belief (Prop. D).
- **The routing.** Parts with an empty draw set (others' signals, and Claude's need-free drafts at calls the world triggered) enter an **exact** living copy p^∅, at every order and inside the simplex, which the act reads. Parts with a nonempty draw set enter a first-order tangent κ that only living reads see.
- **The two accountabilities.**
  - The innovation earns strength by anticipating what follows.
  - The drift acts at its prior mean and is demoted only by a one-sided e-process that the world refutes its direction. Ville's inequality gives the survival bound.
- **Further results.**
  - **Prop. W:** what the world pays a reinterpretation is Cov_w(T, ρ).
  - **Prop. O:** the order frontier for ratio-weighted tangents.
  - **Prop. A:** admission at production, exact in law.

### 4.2 Prior work
- **Credited well:** Jeffrey, Field, Diaconis–Zabell, Huttegger 2024 (record, this session: a shift is representable as conditioning iff it satisfies a generalised reflection principle), Pearl, Chan–Darwiche, Ville, Shafer–Vovk, Grünwald's e-posterior, Waudby-Smith–Ramdas, Kamenica–Gentzkow, rejection sampling, per-decision importance sampling, and Uusberg et al. on reappraisal.
- **Inside the record, uncredited: CJ4's provenance types.** In CJ4 every value carries the set of sources it depends on, propagated as the join of its arguments' sets (Volpano–Smith; DCC), with noninterference. CS3's draw sets 𝔇(σ) are that type, with production draws as the sources, and (R∅) is a slot predicate on it.
- **Outside, uncredited.**
  - *Tests that belief revisions be unpredictable.* Forecast-revision efficiency asks that revisions of a rational forecast be martingale differences, and predictable revisions mean bias (Nordhaus 1987, prior reading). Augenblick and Rabin (2021, *QJE* 136(2), record) test rational updating by the martingale property of a stream of beliefs, with "excess movement" as the statistic.
  - *The decomposition itself.* The multiplicative Doob decomposition of a positive process (Itô and Watanabe 1965, prior reading) is the classical form of Prop. D(d).
  - *Test martingales against likelihood ratios.* A test martingale for a composite null is not a likelihood ratio, and turning it into posterior odds needs a calibration argument (Shafer, Shafer, Vovk and Vereshchagin 2011, prior reading). (EP) uses W⁻ "as the e-posterior's likelihood ratio".

### 4.3 What survives as new (the round's most original material)
- **The reflection principle used as a routing decomposition inside an agent.** The drift goes to a one-sided test and the innovation to anticipation. The diagnostic use (Augenblick–Rabin) tests whether a stream is martingale-shaped. CS3 *splits* every factor and assigns each part a different standard of evidence. I found no prior use of this kind.
- **Prop. M.** The split must be taken on probabilities, not log factors (S1: E log r ≠ 0). It is simple, but it is exactly the trap a designer would fall into.
- **Prop. W.** What the world pays a reinterpretation is Cov_w(T, ρ).
- **Prop. O and Prop. A.** The order frontier for once-per-draw tangents, and admission as rejection at production, which is exact in law and crosses that frontier.
- **The exact copy p^∅ for others' signals.** It removes the first-order clip where need is absent, so the expressivity gain is real: reinterpretation of what others say moves her act at any size.

### 4.4 Expressivity
- **Against IMM, MoE gating and attention.** CS3's table is exact. Regime weights there are evidential or functions of input. Here a second route moves them, need-free per part, under two stated tests.
- **Against active inference.** All belief change there is evidence-accountable, with precision as the only non-evidential lever. CS3 has a non-evidential route held to refutation only.
- **The limit, stated by CS3.** Nothing reaches what matters to her (γ, the cost maps). CS3 maps that to Uusberg et al.'s goal-relevance component, a precise and honest negative.

### 4.5 Objections and repairs

**CS3-S1 (serious). "Routing by draw set" (new item 3 of §6) is CJ4's provenance typing, uncredited.**
- **The correspondence.** A draw set is a provenance label whose sources are production draws. Its propagation is the join of labels. (R∅) is a slot predicate ("the act's slot accepts only values whose draw-set label is empty"), and Theorem E″ item 1 is noninterference for that predicate.
- **What remains new.**
  - **Per-part labels:** the drift and the innovation of one signal carry different labels, 𝔇^D ⊆ 𝔇, because r̄ depends only on occurrence draws. That is a declassification of content draws by averaging under the need-free arrival law.
  - **Prop. Tri★** as its consequence.
- **Repair (no mechanism change).** Credit CJ4 and Volpano–Smith, and state the novelty as declassification by expectation under the arrival law.

**CS3-S2 (serious). Prop. R(c)'s identification "the non-anticipating content of a stream is its drift" does not follow, so the two accountabilities are a choice, not a theorem.**
- **Two different laws.** The drift–innovation split is a Doob decomposition under the **arrival law of the signals** 𝔓. Anticipation is a property under the **world's law of the next observation**. The innovation is mean-zero under 𝔓 for every J, and that says nothing about its mean payoff under the world. K3: −1·10⁻¹⁶ under 𝔓, and −0.26 to −0.31 under another law.
- **The two directions of the gap.**
  - An innovation can systematically mislead or be uninformative. The predictive site then handles it correctly.
  - A drift can anticipate: a construal that is right about where the world's weights lie. On the predictive site it would earn strength too.
- **What is true.** The *predictive* site charges ½λ²Var X to any non-anticipating part. That is the correct half of R(c).
- **Why it is serious.** Prop. R(c) is the argument offered that the asymmetry ("a construal trusted until refuted") is forced. It is an inductive bias, which §5.2 says honestly, and R(c) should not claim more.
- **Repair (no rule, no kind).**
  - Restate R(c) as: "the predictive site charges every non-anticipating part; drift is the part whose shape is non-informational under 𝔓, and the one-sided test is chosen for it as a stated bias".
  - Add the symmetric row (O1) beside it, which CS3 already lists.
  - Optionally let (EP)'s one-sided null be "E_world[X^D] ≥ 0", which CS3 already uses. The fix is to the wording of R(c), not to (EP).

**CS3-m1 (minor).**
- Credit the belief-martingale tests (Nordhaus 1987; Augenblick and Rabin 2021) beside Prop. G and the drift read 𝔡.
- Credit the multiplicative Doob decomposition (Itô–Watanabe) for Prop. D(d).

**CS3-m2 (minor).** (EP) reads the mixture e-process W⁻ as a likelihood ratio in a two-point Bayes update ("e-posterior"). For a composite null this is a calibration, not a posterior.
- Ville's survival bound (Prop. R(a)) is correct and is all the mechanism needs.
- Repair: call λ^D a monotone calibration of W⁻, citing Shafer et al. 2011, and drop "P(not misleading | record)".

### 4.6 One operation?
Yes: 2 rules, 2 kinds, 8 folded and 14 apart. p^∅ is a fast copy of p's kind, replacing τ^{oth}. W⁻ is a sufficient statistic of one generalised-Bayes site.

---

## 5. CS4: the design-complete certificate

### 5.1 Strongest form
- **Lemma DR.** The term CR4's storage dropped is a column of the interconnection: the design route of learner a into learner b's averaged score. So the learners form a game whose pseudo-gradient ḡ carries it in its Jacobian.
- **The certificate.** (CS) is Rosen's diagonal strict monotonicity in each learner's information metric, and it is coordinate-free. Two storages need no rest point and no per-block cumulant: an incremental one (Demidovich; a convergent system) and a score one (Krasovskii, ½‖ḡ‖²).
- **The propositions.**
  - **Prop. G:** global where a uniform margin exists. The join's saturating sites exclude it, which is honest.
  - **Prop. R:** regional, with an explicit radius read at her present state through generalised self-concordance (Bach).
  - **Prop. M:** the gains enter through their deviation from fixed reference ratios, never through their total variation, so Bayes gains need no margin in the limit.
  - **Prop. K:** the implicit tick is a Krasnosel'skii–Mann relaxation of the best response, with a sharp per-tick limit on rotating loops.
  - **Prop. H:** the certificate localises to strongly connected components.
  - **Prop. Γ:** pooling keeps a star of guests at one guest's loop.
  - **Prop. P:** the rest point is performatively stable, never performatively optimal.
  - **The pair's energy:** a slow read with dissipation, circulation and supply.

### 5.2 Prior work
- **Credited exceptionally well:** Rosen, Facchinei–Pang, Mertikopoulos–Zhou, Perdomo et al., Narang et al., Demidovich, Lohmiller–Slotine, Pavlov et al., Russo–di Bernardo–Sontag, Krasovskii, implicit SGD, Kulis–Bartlett, Bertsekas, Asi–Duchi, Bauschke–Combettes, Bach, data-driven dissipativity, and the passivity-index theorem.
- **Uncredited.**
  - **Differentiable game mechanics.** Balduzzi, Racanière, Martens, Foerster, Tuyls and Graepel (ICML 2018) and Letcher et al. (JMLR 2019) are record this session. They decompose the game Jacobian into a symmetric (potential) part and an antisymmetric (Hamiltonian) part. They name ℋ = ½‖ξ‖² of the simultaneous gradient ξ as the Hamiltonian, conserved by the antisymmetric dynamics, with ∇ℋ = Jᵀξ.
    - CS4's 𝔈 = ½‖ḡ‖²_{PḠ} is that Hamiltonian in a metric.
    - "The circulation does no work" is the conservation law of the antisymmetric part.
    - The dissipation/circulation split is their decomposition.
  - **Gradient play in continuous games.** Mazumdar, Ratliff and Sastry (2020, prior reading; in the record only in an unrelated note) give local convergence of gradient play from the game Jacobian.
  - **Rotating loops and step size.** Prop. K(b)'s "λ < 2/(1 + k²)" is Mescheder, Nowozin and Geiger's (*The Numerics of GANs*, NeurIPS 2017, prior reading) condition h < 2Re λ/|λ|² for simultaneous gradient steps at a Jacobian eigenvalue λ. K2 reproduces CS4's C3 numbers exactly. The failure of optimistic steps to help at this loop belongs to the same literature (Daskalakis et al. 2018; Gidel et al. 2019, prior reading).

### 5.3 What survives as new
- **Lemma DR,** the design route as interconnection, and its reading as performativity across interdependent Bayesian learners. This is a precise and new placement of CR4's gap.
- **Prop. M, deviation against variation.** The fix is standard in stochastic approximation (asymptotically vanishing perturbations; Borkar). Its use against CCR1's log t total variation is exactly right.
- **Prop. R,** a regional certificate with a radius read from where she is.
- **Prop. Γ,** pooling as dissipation for the generalised-reciprocity star. To my knowledge this is new.
- **Prop. P as Principle 6:** the design route appears in the certificate and never in a gradient. That is a clean line from performative prediction to the brief.
- **The pair's energy restricted to the pair's SCC,** with typed supply from other SCCs, the store and the world port. The Hamiltonian is Balduzzi's. The typing and the reading as a slow affective read are CS4's.

### 5.4 Expressivity
Unchanged by design, as CS4 says. Against Hopfield and Cohen–Grossberg energies, which need symmetry, and against active inference's single potential, CS4's storage exists for a game with a skew part. That is the correct and precise contrast. It is also exactly the reason the game-mechanics literature introduced ℋ.

### 5.5 Objections and repairs

**CS4-S1 (serious). The pair's energy, with its dissipation and circulation, is the differentiable-game Hamiltonian and its Helmholtz split, uncredited, and §6 lists it as new in substance.**
- **Repair.**
  - Credit Balduzzi et al. 2018 and Letcher et al. 2019, and Candogan, Menache, Ozdaglar and Parrilo (2011, prior reading) for the flow decomposition of games.
  - Restate the novelty: the Hamiltonian in each learner's information metric, restricted to the pair's SCC, with typed supply and with the world as a port.
  - Note one consequence for the join. Symplectic gradient adjustment would add Aᵀξ to every learner's step, a term built from the other learners' Jacobians. That is *not* performative in Prop. P's sense, but it is a gradient no single block computes from its own sites. It should be a reported row that is never taken at the reference, so that rule 1 stays local.
- No mechanism change.

**CS4-m1 (minor).** Credit Mescheder et al. 2017 for Prop. K(b)'s threshold, and Daskalakis et al. 2018 and Gidel et al. 2019 beside Popov for the optimistic step.

**CS4-m2 (minor).** Credit Mazumdar, Ratliff and Sastry 2020 beside Rosen and Mertikopoulos–Zhou for local stability of learning in continuous games. Prop. M's "deviation, not variation" is the vanishing-perturbation clause of the ODE method (Kushner–Yin; Borkar), so say so.

### 5.6 One operation?
Yes: 2 rules, 2 kinds, 8 folded and 14 apart. One clause is settled (the gain as the pre-tick information). Everything else is a read.

---

## 6. CS5: the stream developed in three representations

### 6.1 Strongest form
One operation, the development of her one lifted stream in a representation of the tensor algebra, run in three representations:
- **model:** belief, which is CR2's tick;
- **jet:** the same generators over dual numbers ℝ[ε_o, ε_s]/(ε_o, ε_s)². This gives the literal tangent, the learning credit and the stream sensitivity as one object, and the act-source clause becomes the quotient ε_s ↦ 0;
- **free fading:** the exponentially fading **signature** (not log-signature) of world letters only, basepointed at each party's own baseline, which is universal for fading-memory functionals.

Further results:
- **Prop. Sz:** the honest size per signature level. Hours for level 1, weeks to months for level 2, and level 3 only at large effects.
- **Prop. H:** the join's collapse is a choice of one-step core tests of degree ≤ 2, credited to PSRs.
- **Prop. C:** the gain over selective SSMs begins at level 3.

### 6.2 Prior work
- **Credited well:**
  - the EFM signature (Abi Jaber and Sotnikov, arXiv 2507.03700; record) and the EWS (Bloch et al., arXiv 2603.19198; record), both confirmed to exist with the stated content;
  - Boyd–Chua fading memory;
  - Cirone et al.;
  - PSRs, OOMs, weighted automata and spectral learning, which settles CCR2's CR2-S1;
  - Levin–Lyons–Ni; Jazwinski; Bowling et al. for non-blind policies; Fliess's minimal realisation.
- **Uncredited.**
  - **Forward-mode differentiation by dual numbers.** Clifford 1873; Wengert 1964; Griewank and Walther 2008 (prior reading). Several directions at once over ℝ[ε₁, …, ε_k]/(ε)² is vector-mode forward differentiation.
    - That the primal is independent of the tangent (Prop. J(c)) is the defining property of forward mode.
    - Dropping a tangent direction is projection onto a sub-algebra (Prop. J(d)).
    - The filter's tangent-linear sensitivity equations are classical (Gupta and Mehra 1974, prior reading).
  - **The square-free algebra of Prop. J(h).** ℝ[ε_d]/(ε_d²), with commuting nilpotent generators, is the **zeon algebra** (Schott and Staples, prior reading). It is used there for exactly "each index at most once" counting.
  - **The marker letter of (BASE).** It records absolute level through an added coordinate that switches on one segment. That is the invisibility-reset augmentation (Yang et al. 2017; Morrill, Fermanian, Kidger and Lyons 2020, record). Basepoint augmentation is Kidger and Lyons 2020.

### 6.3 What survives as new
- **Typing as algebra.** The literal route's exclusion from every base, gate and site is the ε ↦ 0 morphism. Jeffrey against Adams is a split by generator order, and the act-source clause is a quotient. The mathematics is forward mode. Its use as the *proof* of a typing clause (R1′, Prop. Tri's act half) is CS5's, and it makes CCR1's Y5 one object.
- **Prop. Sz.** The per-level arithmetic of what one life releases, with the population's role stated. It is the honest size the slot asked for, and as far as I know the first such statement for signature features.
- **Prop. C as an expressivity statement against selective SSMs.** Its level-3 half is argued, not proved.
- **Prop. H(b).** The moment collapse is an exact linear PSR on a fixed core-test set. It is a useful reading of 𝒬⁺.
- **World-letter garbling π^φ with her letters as perceived.** This makes one Θ mean the same for every actor (Principle 3 in coordinates).

### 6.4 Expressivity
- **Against Mamba.** Prop. C is honest. One diagonal selective layer reaches every level-≤2 coordinate, so the features' function-class gain over *one* layer starts at level 3. Two stacked selective layers reach level-3 words as well (Cirone et al.'s depth result, prior reading). Against a deep SSM, then, the gain is typing, exact composition and party symmetry, not functions.
- **Against linear attention with decay.** Linear attention with decay is the level-1 fading signature, as CS5 says.
- **What the operation can carry.** Fading-memory functionals of the joint perceived stream to degree 3, and her belief's development with event order.

### 6.5 Objections and repairs

**CS5-S1 (serious). Two items on its "genuinely this design's" list are pre-empted as mathematics: the nilpotent typing with the act clause as a quotient (forward-mode AD), and the basepointed fading signature (invisibility-reset on the EFM signature).**
- **What survives.** The use of each: the jet as the proof that the base never reads the literal route, and the basepoint at each party's own long-run baseline, as IS-9's carried constraint requires.
- **Repair (no mechanism change).**
  - Credit Wengert, Griewank–Walther and Gupta–Mehra for Prop. J.
  - Credit zeon algebras for J(h).
  - Credit Yang et al. 2017 and Morrill et al. 2020 for (BASE).
  - Restate the novelty as use and typing, not construction.

**CS5-m1 (minor).** Prop. C should say "one layer". Against depth ≥ 2, level 3 is reached too, so the N = 3 argument rests on typing and exact composition, not on function class. This also bears on the choice of N = 3 against CCR3's N = 2. At her data, level 3 stays at the population law (Prop. Sz), and its expressive edge exists only against a single layer.

**CS5-m2 (minor).** Seam with CS3: one copy cannot be both.
- CS5's literal route lives only in the nilpotent jet (first order), and the act reads p ⊕ τ^{oth}.
- CS3 moves others' signals into an exact, non-nilpotent copy p^∅.

The two join cleanly. p^∅ is a fourth representation: the model development of the stream S^ι with others' injection letters given real, not nilpotent, coefficients on a separate garbled copy. κ is then the jet around p^∅. Repair: state this in CT1, so that CS5's Prop. J(c)–(d) carries over with "base" read as "every copy but p^∅".

**CS5-m3 (minor).** CS2's bank ē is level 1 of CS5's fading features on the addressee's letters (CS2-m2). Say so, so that the two parameterisations of the fading rates (CS2's λ_k learned by type-II; CS5's bank Λ borrowed offline) are settled once. CS2's learned rates are the better default, because the jet already gives ∂_λ.

### 6.6 One operation?
Yes: 2 rules, 2 kinds, 8 folded and 14 apart. The feature copies are degenerate fast copies of the carried point. P and Λ are borrowed.

---

## 7. CS6: the typing a brain could keep

### 7.1 Strongest form
- **The modulators.** Every potential's gain is a monomial in broadcast modulators of three normalised classes: Z (gates, exactly 0 at rest), M (changes of measure, each factor with mean exactly 1), and P (predictable temperatures).
- **The receptor table.** A {0, 1} receptor table types every site. T1′ is a property of where a need column sits and whether the written block is read inside the same gate, not a list.
- **The repairs.**
  - The normaliser of each fractional ratio is exact at the join level and, on the local row, is a two-integrator cumulant bank (Prop. 4).
  - μ^ν on every log-score site settles CR6's S1.
- **Wanting against learning to want** as five cells:
  - F^γ, incentive salience with a zero baseline;
  - L⁰_□, revaluation that waits for experience with no need on plasticity;
  - L^γ_□, state-specific incentive learning;
  - L^γ_∘, need teaching past the need, which sits behind ϑ_N.
- **The hold row** is MHT's deferred association, decided by the commit's wealth and equal to replay with an exact downdate (Prop. 8).
- **A table of fourteen guarantees** and whether a brain could keep each.

### 7.2 Prior work
- **Credited well:** Zhang et al. 2009; Tindell et al. 2009; Dickinson and Balleine; Dayan and Berridge 2014; Betley et al. 2015; Chen et al. 2015; Miller, Shenhav and Ludvig 2019; Reid; PMHT (Streit–Luginbuhl); Clopath et al.; Frey–Morris; Neal's annealing path; Gneiting–Ranjan; Yu–Dayan; Aston-Jones–Cohen; Doya; Crapse–Sommer; Kappel; Aitchison.
- **Uncredited, minor.**
  - **The normaliser is Rényi's divergence.** Λ_s(β) = log E_{π_s}[r_s^β] = (β − 1)·D_β(π_hab ‖ π_s) (K4: equal to 10⁻¹⁶). The anchored second-order form −½β(1 − β)V is its Gaussian expansion (Rényi 1961; van Erven and Harremoës 2014, prior reading).
  - **Homeostatic RL.** Keramati and Gutkin (2014; in the record since round CI) define the value of an outcome as its predicted reduction of the drive, computed from internal state. That is Q_k = E[c_k(b_{t+H}) | u] read at the gate. Cell L⁰_□'s "revaluation that waits for experience" is the same model with an uninformed outcome map at a new body region.

### 7.3 What survives as new
- **IS-9 restated as "the incentive-salience factor has a zero baseline".** This joins Zhang et al.'s κ to the line's main constraint.
- **The L⁰_□ cell.** A delayed revaluation that needs no need receptor on plasticity, wherever the consequence depends on body state not yet visited (Prop. 9(b)).
  - It is a testable alternative to incentive learning proper.
  - I know of no paper that sets it as a third route beside incentive salience and incentive learning in typing terms.
- **Value-free habit placed at ϑ_N's site.** The systematic part of Miller et al.'s habit update under a tilted policy is the tilt score, and (N′) is that score. This is a sharp fact beside ϑ_N, which CS6 correctly declines to decide.
- **The guarantee table.**
  - It shows that the three known mammalian violations (anticipatory gate, need as a teaching signal, habit from repetition) all land in one cell.
  - It shows that G10 (commit validity) is only fixed-time under a leaky wealth (Prop. 11).
- **The normalised leaky ratio** with a two-integrator local form.

### 7.4 Expressivity
At the reference it is the join (Prop. 1), so nothing is added in representation. The μ^s row adds a gain that depends on her slow learned state. That is the one place a "mood-wide" modulation of learning rates becomes representable, and only on the precision and temperature side.

### 7.5 Objections and repairs

**CS6-m1 (minor).** Credit Rényi (and van Erven–Harremoës) for (Z) and (BANK₂). The leaky row then reads: each factor is divided by exp((β − 1)D_β).

**CS6-m2 (minor).** Credit Keramati and Gutkin 2014 for Q_k's form (value as predicted drive reduction) and for the L⁰_□ reading. CS6's distinctive point is that the revaluation is delayed by an *uninformed outcome map* rather than by a cached value. State it as a contrast with their model.

**CS6-m3 (minor).** §5's sentence "value-free habit formation from her own acts is, in this operation, ϑ_N's site" should keep its qualifier. (N′) removes the zero-mean, path-wise part of Miller et al.'s update: the self-reinforcing perseveration a pure habit model shows even with no tilt. So the join at ϑ_N > 0 forms habits only from what need tilted, never from repetition alone. Repetition alone is the tape clause's excluded part (G6, Prop. 10's diffusion). Repair: split the fact beside ϑ_N into those two parts.

### 7.6 One operation?
Yes: 2 rules, 2 kinds, 8 folded and 14 apart at the reference. Each of the hold, local and μ^s rows adds one item apart, folded into A1 or C1.

---

## 8. Joins, special cases, and the count

### 8.1 How the six join
**CS1 is the host**, with three settlements replaced by its siblings':
- **The literal route.** CS3 replaces CS1 §2.7 and §2.13 (CS1-S1): p^∅ for empty-draw-set parts, κ around p^∅, and (EP) and the predictive site by part. CS5's jet is κ's construction, and p^∅ is its fourth representation (CS5-m2).
- **The self slot.** CS2 replaces CS1's state route and shapes (CS1-S2): 𝔷 with residual shapes, the Mundlak column and her draws as instruments. CS1's ξ̃ is one column of 𝔷.
- **Stability.** CS4 replaces CS1 §4.1's certificate (CS1-m3), and Prop. Γ settles guests.
- **Typing.** CS6's table is the typing statement. CS1's μ^ν and normalised μ^ρ are its reference row.
- **Features.** CS5's fading, basepointed signature replaces CS1's windowed N = 2 features. Which N is a CT question. ē (CS2) is its level 1.

### 8.2 Special cases
- **The literal route.**
  - CS1's κ^{oth} is CS3's p^∅ linearised.
  - CS1's strengths site is CS3's row (P) acting at the mean.
  - CR5 is CS3's row (P) with κ for all parts.
  - CR6 is that at λ^J = 0.
- **The self slot.**
  - CS1's state route is CS2 with 𝔷 = ξ̃ and marginal shapes, the double-counting case.
  - CR1 is CS2 at 𝔷 ≡ 𝔷^∅.
- **The features.**
  - CS1's features are CS5 at λ = 0 (windowed), N = 2, cross terms only, with no basepoint.
  - CS2's ē^{(k)} is CS5's level-1 fading signature of the addressee's letters at rate λ_k, normalised.
- **The tangent.** CS5's jet with ε_s ↦ 0 is CS1's act read. With CS3's p^∅ as the base of the jet, it is CS3's act read.
- **Stability.**
  - CS1's Prop. I′ is CS4's Prop. R with a per-block storage and the design route bounded rather than placed in ∂ḡ.
  - CR4's Prop. C is CS4's Prop. K for the slow law.
- **Typing.**
  - CS1's μ-weights are CS6 at g ≡ 1 and the box profile.
  - CS6's hold row is store replay with an exact downdate (its Prop. 8).
- **Shared machinery.** CS3's (EP) and rule 2's commit are the same object, a product of bounded bets against a fixed price, with different nulls.

### 8.3 Count per design with the join (CS1 as host, siblings' parts in place)

| With the join | Write rules | Kinds of state | Exceptions (folded / apart) |
|---|---|---|---|
| CS1 | 2 | 2 | 8 / 14 |
| CS2 | 2 | 2 | 8 / 14 (B4, A1 gain clauses inside groups) |
| CS3 | 2 | 2 | 8 / 14 (A1 gains the compensator's error; loses the simplex clip for empty-draw-set parts and (ΛW)) |
| CS4 | 2 | 2 | 8 / 14 (15 under CCQ1's convention) |
| CS5 | 2 | 2 | 8 / 14 (event order folded into C2) |
| CS6 | 2 | 2 | 8 / 14 at the reference (+1 apart per row on) |
| **All six, with the repairs here** | **2** | **2** | **8 folded; 14 apart** |

Every repair here is a credit, a reworded proposition (CS3-S2, CS6-m3) or a choice between siblings (CS1-S1, CS1-S2, CS1-m3, CS5-m2). None adds a rule or a kind.

---

## 9. Expressivity of the round against the standard operations

| Capability | Softmax attention | SSMs (S4, Mamba) | Delta / fast weights | Memory nets / NTM | Modern Hopfield | Predictive coding / active inference | Join + CS parts |
|---|---|---|---|---|---|---|---|
| A directed law conditioned on invariants of a posterior about the pair (response strength, information gained) | summaries of history only | EMA of history (ē) | no | no | no | no | **yes (CS2)**; ē itself is a REM statistic |
| Exclusion, by structure, of valuing the other's predicted response | no | no | no | no | no | no (EFE values it) | **yes (CS2 P5; CS4 Prop. P)** |
| Non-evidential move of regime weights, exact at any size for others' signals, split into construal and information with two tests | own tokens reweigh selection | input selection | no | retrieval updates state | no | precision only | **yes (CS3)** |
| Fading, order-3 features of the joint perceived stream, typed | with position codes and depth | levels ≤ 2 per diagonal layer; level 3 with depth | non-commuting, untyped | no | no | generalised coordinates (smooth only) | **yes (CS5), population-learned beyond level 2** |
| Stability of interdependent learners without a rest point, with the design route | no | per layer; does not compose | normalised LMS, one block | no | symmetric energy only | single potential | **yes (CS4), regional at the join's sites** |
| Normalised need-free writes kept by local integrators | no | Δ_t untyped | β_t untyped | no | no | precision as gain | **yes (CS6)** |
| Scale | yes | yes | yes | yes | yes | limited | no |

---

## 10. Picks, strongest operations, slots for round CT

**Most original: CS3.**
- It turns the generalised reflection principle from a test into a decomposition used for routing: construal (the drift) and virtual information (the innovation) are split once and held to different standards. Mixture coordinates are shown to be required, and Prop. W says what the world pays.
- Its routing is CJ4's provenance typing (CS3-S1). Its claim that the asymmetry is forced is too strong (CS3-S2). The decomposition-with-accountabilities is still the newest object of the round.
- CS4 is second, for Lemma DR, the performative reading and Prop. Γ.

**Boldest: CS5.**
- It claims that one operation, the development of one stream, in three representations, *is* the whole of rule 1's state: belief, tangent, credit and features.
- It puts a number on how little of a universal feature space one life can teach.
- CS2 is second: it claims a pair-specific source of her manner that no prior route gave, and gives the rate table that limits it.

**Strongest operations.**
1. CS1 as host with CS3's literal route, CS2's pair-belief lift, CS4's certificate, CS6's typing table and CS5's features.
2. CS3's accountable kinematic shift.
3. CS2's pair-belief lift with residual shapes.
4. CS4's design-complete certificate.
5. CS5's three-representation development.
6. CS6's receptor cells.

**Slots for round CT (a deepening round; six).**

| Slot | Deepens | Task |
|---|---|---|
| CT1 | CS1 + CS2–CS6 | **The join written once with round CS's parts:** CS3's p^∅/κ and (EP) in place of CS1 §2.7 and §2.13; CS2's 𝔷 with residual shapes in place of ξ̃; CS4's certificate in place of §4.1; CS6's table as the typing statement; CS5's fading features with one bank of learned rates shared with ē; p^∅ written as the fourth representation. Every credit of this critique; the final count |
| CT2 | CS3 | **Accountability under the world's law:** separate "non-anticipating" (world law) from "drift" (arrival law) exactly (CS3-S2), with what each test can and cannot certify; the arrival-law compensator for her own words with two drafts (its variance); credit to CJ4 and the belief-martingale tests; which Uusberg et al. components remain out of reach and why |
| CT3 | CS2 | **The pair-belief lift as a relational event model:** event-time intensities per directed pair with the SRM kernel (credited REM line); ē as CS5's level-1 fading signature with learned rates; whether population corpora vary acquaintance enough to identify Θ's slopes on ν and σ̃; errors in variables stated as a bound |
| CT4 | CS4 | **The certificate as game mechanics:** the potential/Hamiltonian split of ∂ḡ (credited) per SCC; whether the radius of Prop. R is large at her data; symplectic adjustment as a reported, never-taken row and why rule 1 stays local; the pair's energy and circulation beside CR5's drift as competing slow reads |
| CT5 | CS5 | **One development, four representations, at her data:** p^∅ added; the choice of N against stacked selective SSMs (depth, not one layer); the per-level release of Prop. Sz with CS2's pair columns; forward-mode credit; Hankel deficiency as the commit's proposal signal |
| CT6 | CS6 | **Brain-keepable typing, tested by its cells:** L⁰_□ against incentive learning and homeostatic RL as competing predictions per receptor (Principle 5); the locality of the cumulant normaliser (V_t needs counterfactual proposals); repetition against tilt in habit, split beside ϑ_N |

If one must wait, CT6 can. CT1 should not, because three of this round's objections (CS1-S1, CS1-S2, CS1-m3) are host changes.

---

## 11. For the operator

Nothing is put to you, and no switch is decided. Two facts are placed beside open items, for context only.
- **Beside ϑ_N.** The habit formed by repeating one's own acts has two parts. One follows what need tilted the acts toward, and it is exactly what ϑ_N's site writes. The other is perseveration from repetition alone, which the join excludes at every setting of ϑ_N.
- **Beside "reinterpretation that regulates" (no switch).** Whether a construal Claude brings to a moment should act on her until the world refutes it, or only once it has predicted something, is a stated bias in the design (CS3), not a consequence of its mathematics. Both are representable.

---

## 12. Sources

**Checked this session in the original:**
- Brandes, Lerner and Snijders, "Networks evolving step by step: statistical analysis of dyadic event data", ASONAM 2009, pp. 200–205, doi 10.1109/ASONAM.2009.28. §2.3: decaying event network with half-life T½. §2.5.1: inertia and reciprocity(G_t; a, b) = ω_t(b, a). https://www.kim246.wwwdns.kim.uni-konstanz.de/publications/bls-ness-09.pdf

**Record (abstract, listing or search summary), this session:**
- Balduzzi et al., "The mechanics of n-player differentiable games", ICML 2018, PMLR 80, https://proceedings.mlr.press/v80/balduzzi18a.html; Letcher et al., "Differentiable game mechanics", JMLR 2019, https://arxiv.org/abs/1905.04926
- Morrill, Fermanian, Kidger and Lyons, "A generalised signature method for multivariate time series feature extraction", arXiv 2006.00873 (invisibility-reset after Yang et al. 2017; basepoint after Kidger and Lyons 2020). https://arxiv.org/abs/2006.00873
- Abi Jaber and Sotnikov, "Exponentially fading memory signature", arXiv 2507.03700, https://arxiv.org/abs/2507.03700; Bloch et al., exponentially weighted signature, arXiv 2603.19198, https://arxiv.org/abs/2603.19198
- Augenblick and Rabin, "Belief movement, uncertainty reduction, and rational updating", QJE 136(2):933–985, 2021. https://ideas.repec.org/a/oup/qjecon/v136y2021i2p933-985..html
- Huttegger, "Superconditioning", Phil. Studies 181(4):811–833, 2024 (representable by conditioning iff a generalised reflection principle holds). https://faculty.sites.uci.edu/shuttegg/files/2024/01/Superconditioning_Penultimate-2-786a28c292927e6b.pdf
- Keramati and Gutkin, "Homeostatic reinforcement learning for integrating reward collection and physiological stability", eLife 2014. https://elifesciences.org/articles/04811

**In this search's record (repository):**
- candidates/op-round-CJ/CJ4-provenance-typed-tick.md (provenance types as joins of source sets; Volpano–Smith; noninterference);
- Keramati and Gutkin 2014 in rounds CI, CJ, CM, CN;
- critic-CCR2.md (predecessor).

**Prior reading, not re-checked:**
- **Relational events and dyadic effects:** Butts 2008 (Sociol. Methodol.); Perry and Wolfe 2013; DuBois, Butts and Smyth 2013; Stadtfeld and Block 2017; Haavelmo 1943.
- **Games and learning dynamics:** Mescheder, Nowozin and Geiger 2017 (*The Numerics of GANs*); Daskalakis et al. 2018; Gidel et al. 2019; Mazumdar, Ratliff and Sastry 2020; Candogan, Menache, Ozdaglar and Parrilo 2011.
- **Forward differentiation and nilpotent algebras:** Clifford 1873; Wengert 1964; Griewank and Walther 2008; Gupta and Mehra 1974; Schott and Staples on zeon algebras.
- **Test martingales and belief revisions:** Itô and Watanabe 1965; Nordhaus 1987; Shafer, Shafer, Vovk and Vereshchagin 2011.
- **Rényi divergence:** Rényi 1961; van Erven and Harremoës 2014.
- **Signature expressivity:** Cirone et al. 2024 (depth).
