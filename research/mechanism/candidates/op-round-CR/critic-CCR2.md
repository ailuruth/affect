# Critic CCR2 on round CR: originality against prior work, and expressivity

Critic CCR2, round CR (widening; full pace), 2026-12-14. Angle (00-brief.md, Critique table): originality against prior work, read in the original (ML, neuroscience, physics, mathematics); what is genuinely new; expressivity against attention, SSMs, memories and each field's own standard operation.

## Summary table

| Design | Serious | Minor | Fatal |
|---|---|---|---|
| CR1 the directed-dyad lift | 1 | 2 | no |
| CR2 the tick as a development | 2 | 3 | no |
| CR3 receptor-typed eligibility | 2 | 3 | no |
| CR4 the proximal port step | 1 | 3 | no |
| CR5 the kinematic tangent | 2 | 2 | no |
| CR6 the join written once with round CQ | 1 | 3 | no |

**Most original: CR5. Boldest: CR2.** (Seconds: CR2 for originality; CR1 for boldness.)

**Read, as the brief binds.** Round CR's 00-brief.md; problem-core-operation.md; brief.md (Goal, Long-term goal, Principles); report.md (the summary after round CQ, Report 93, the open-questions list); round CQ's three critiques (critic-CCQ2.md in full as my predecessor, CCQ1's and CCQ3's summaries and CR slots); CR1–CR6 in full. constraints.md and problem-internal-state-v2.md were taken through the designs' statements of IS-9, K4, K10 and K13, not re-read line by line.

**Repository searched before calling anything uncredited.** Relevant records that a CR design needs but does not cite:
- **critic-CCQ2.md §5 (CQ4-S1) and critic-CCQ3.md check X4:** the log-weight tangent δℓ, propagated by the derivative of the normalised Bayes step, an isometry of Hilbert's metric, never read by the base. This is the core of CR5's Jeffrey part (CR5-S1).
- **Round CC (CC4-spectral-conditioning.md):** predictive state representations, on the fields-used list, with Boots, Siddiqi and Gordon and Hefny et al. This is the field CR2's Hankel-rank sufficiency belongs to (CR2-S1).
- **Round AJ (AJ1) and the is-v2 rounds:** Berridge's incentive salience, already in the record. CR3's brain audit does not use it (CR3-S1).
- **notes/nestler-2020-ml-social-relations-sem.md and notes/pillinger-2023-dynamic-social-relations-model.md:** used by CR1 and CR6 correctly.

Not found anywhere in the record: implicit SGD (Toulis and Airoldi); Zellner's g-prior or the unit-information prior; observable operator models; Dickinson and Balleine's incentive learning; Zhang, Berridge et al.'s incentive-salience model; Reid's multiple-hypothesis tracking as deferred data association; Nestler's multivariate SRM.

**Source status.** "Record": abstract, listing or search summary, this session. "Prior reading": not re-checked this session.

**Checks.** /tmp/claude-0/ccr2/check.py, output in check.out. There are four short identities on fixed numbers. None models her.
- **R1:** CR4's (PX) on a logistic site at G = gI against Toulis–Airoldi's implicit SGD. Difference 2.8·10⁻¹⁷.
- **R2:** CR6's Σ^Θ = τ²I_F⁻¹ on a Gaussian linear site against Zellner's g-prior. The shrinkage is τ²/(1 + τ²) uniformly in every direction (0.41176 in all three), which is the g-prior's signature.
- **R3:** CR5's Field-form injection against Pearl's virtual evidence. The two are the same update; order gap 1·10⁻¹⁶. Jeffrey's posterior form on two partitions has an order gap of 0.111.
- **R4:** CR2's development in discrete time is an observable-operator model. The Hankel matrix of a 3-state HMM over words of length ≤ 4 (31 × 31) has rank 3: the PSR linear dimension.

No dataset or code was downloaded.

**Grades.** Fatal: no repair keeps the core. **Serious (S):** a claimed novelty is pre-empted; a load-bearing statement fails as written; two designs contradict each other; or a reading changes what the design delivers. **Minor (m):** a missing credit or a framing to correct, with no effect on the core.

---

## 1. Round-wide findings

1. **Every CR design enters the join at 2 write rules and 2 kinds of state** (§8). None of the repairs proposed here adds a rule or a kind.
2. **Five designs from new fields are, at their reference rows, rewritings of the join in their field's language plus one or two added parts.** That is what a widening round should produce here: each field's standard operation is placed against the join. What each one *adds* is narrow and precise:
   - **CR1:** a pair index with the SRM kernel;
   - **CR2:** event order, Lévy-area evidence and signature features;
   - **CR3:** a hold row and a leaky design weight;
   - **CR4:** an implicit integrator and a global certificate;
   - **CR5:** a direct injection on configuration weights, with the superconditioning test.
3. **Four outside pre-emptions are sharp.**
   - CR4's write (PX), with its unconditional stability and its gain shrunk by the observed Fisher information, is **implicit SGD** (Toulis and Airoldi 2017), identical on GLM sites (R1).
   - CR2's "sufficiency measured by Hankel rank" is the **PSR linear dimension** (Singh, James and Rudary 2004), and its discrete-time development is an **observable-operator model** (Jaeger 2000) (R4).
   - CR6's coordinate-free shape for Θ is **Zellner's g-prior**, with g learned by empirical Bayes (R2).
   - CR5's Field-form factor is **Pearl's virtual evidence** (R3). CR5 cites Chan and Darwiche but does not draw the consequence.
4. **One pre-emption is internal.** CR5's Jeffrey tangent in log-weight coordinates, with its Hilbert-metric stability, is the repair CCQ2 and CCQ3 wrote in round CQ, and CR6 carries it. What CR5 adds beyond that repair is new, and it is the most original material of the round (§6.3).
5. **Two cross-design contradictions must be settled in the join.**
   - **CR5 against CR6, on what her act may read.** CR5 lets the act read her own signals' tangent while a cost is open, with the long route bounded. CR6's Prop. Tri forbids it. CR6's clause wins.
   - **CR1 against CR6, on the hierarchy.** CR6's pair level is CR1 with no partner effects and no generalized reciprocity, and CR6 keeps ϑ_N's site on Δ_0. CR1's D7 shows that placement leaks need into forecasts once generalized reciprocity is present. CR1's kernel and D7 win.
6. **Three sources of oscillatory slow motion must be reconciled:**
   - CR1's damped alternation from negative reciprocity;
   - CR2's rotation from expected Lévy area;
   - CR4's finding that oscillatory *neutral* directions are non-generic, existing only at resonant gains.
   They are consistent once CR2's and CR1's terms are read as sources of the skew part 𝒥, with neutrality decided by CR4's observability test (CR2-m3, CR4-m3).
7. **Expressivity.**
   - Only two designs enlarge what the join can *represent*:
     - CR1: a field over ordered pairs;
     - CR2: order-sensitive features and Lévy-area evidence.
   - CR5 enlarges what the conceptual layer can *move*: the mixture proportions of every forecast.
   - CR3 and CR4 change how the join learns and what can be *stated* about it, as their designers say.

---

## 2. CR1: the directed-dyad lift

### 2.1 Strongest form
Every party-indexed law of the join is indexed by the ordered pair (actor → addressee). Its natural parameter is W_{a→b} = Θ + A_a + P_b + R_{a→b}. The Gaussian prior on these parameters is the SRM kernel (K), with seven role coincidences, borrowed population shapes and learned scale multipliers. Sites stay CQ2's: other parties' emissions lifted through her own production maps, with her own draws on the tape. Her act toward him is the posterior at her own unobserved pair W_{0→c}. Four results follow:
- **(D1)** the share S = C(V + Ĉ)⁻¹ is gauge-covariant;
- **(D2)** its spectrum lies in (−1, 1), so complementarity is representable;
- **(D4)** the covariances that carry his manner into hers are never identified from any pair she is in;
- **(D6)** her own actor effect learns by living, from how others act toward her, through generalized reciprocity.

### 2.2 Prior work
- The SRM (Warner, Kenny and Stoto; Kenny and La Voie; Kenny 1994), the APIM, the one-with-many designs, and Hoff's additive and multiplicative effects (AME) are all credited.
- In AME, the within-dyad correlation ρ is the reciprocity parameter, and conditional prediction of an unobserved direction from the observed one is the model's ordinary use (Hoff 2021, record). CR1's "her act is the SRM's prediction for the missing direction" is therefore that use, with the missing direction made structural by the tape clause.
- **The multivariate SRM** (Nestler 2018, *JEBS* 43(4); Bayesian MCMC estimation, Bhangale and Jorgensen 2024–25; record) carries vector-valued actor, partner and relationship effects with cross-variable covariances. That is CR1's matrix-valued shapes Σ_A, Σ_AP, Σ_RR. It is not cited.
- Negative dyadic reciprocity is an ordinary SRM finding (Kenny 1994, prior reading), so D2(b)'s "complementarity is representable" is the SRM's own range, newly carried into an act law.
- CHAI (Hawkins et al.) is the right comparison, and the stated difference (CHAI scores its own utterances; here nothing is scored) is correct.

### 2.3 What survives as new
- **The SRM placed on the natural parameters of a law of action that is learned through one's own body,** with one member's directions unobservable by construction. To my knowledge no dyadic model has a structurally missing self-direction.
- **D4** as a theorem about what a self-excluding learner can never identify, and its design table D5.
- **D7:** need must write an a-priori-independent block once generalized reciprocity exists. A sharp, non-obvious consequence.
- **D10:** drains as exact downdates, against "return a block to its prior" as a KL projection.

### 2.4 Expressivity
- **Against attention.** Attention addresses by content. DDL addresses by role coincidence over ordered pairs, and so it can predict for a pair never observed. Neither does the other's job, and CR1's table states this correctly.
- **Against graph networks.** A relational network could learn edge parameters. It has no exchangeability-derived prior and no statement of what is unidentifiable.
- **The cost.** The relationship term is a static offset with one-sided relaxation, per configuration. A relationship that changes *how* the pair's manner depends on state is reachable only through R on the ψ columns, i.e. partner slopes.

### 2.5 Objections and repairs

**CR1-S1 (serious). With one partner, "theirs" in her act is a population regression of his directed manner, not something the pair has learned.**
- **The problem.** D3(c) and D4 together say this. Her act toward him is μ + S(m̄ − μ), where S comes from borrowed (V^pop, C^pop) and one learned scale. Nothing about how this pair has gone together enters her act beyond his manner toward her, multiplied by the population's reciprocity.
- **What remains new in the act.** Relative to CQ2, the new part is that the adopted share is **scoped to him** (toward a newcomer she starts from Θ + A_0 + P_new) and is matrix-valued with a signed spectrum. That is real.
- **Why it is serious.** The headline "hers, his and theirs, forming by living" reads as more than the one-partner act delivers. The split among hers, his and theirs changes only reads and drains, never the act, which CR1 states itself in its failure mode 4.
- **Repair (no rule, no kind).**
  - State the one-partner act as "CQ2 with a gauge-covariant, signed share of his directed manner, scoped to him".
  - Put pair-specific *learning* where one partner identifies it: on his side. R_{c→0} restricted to the ψ columns is his dyad-specific partner slope, i.e. how he answers *her* displays. Her own emissions may enter there as regressors (never as targets, per CM5's grammar). So the pair's dynamics are identified from her life. Only their transfer into her act stays borrowed.
  - Make Route T, the dynamic-SRM separation by relaxation scale, the reported row for "his against theirs", with its B4 condition.

**CR1-m1 (minor).** Credit the multivariate SRM (Nestler 2018) and its Bayesian estimation (Bhangale and Jorgensen) for matrix-valued shapes, and AME's dyadic correlation for prediction of the missing direction.

**CR1-m2 (minor).** D2(d)'s damped alternation is an oscillatory slow direction with a *source*, a negative canonical correlation. Whether it is neutral is decided by CR4's observability test (Prop. Λ). Generically it is damped, as CR1 says. State it as a source of CR4's 𝒥, not as a new class.

### 2.6 One operation?
Yes: 2 rules, 2 kinds, 8 folded and 14 apart. P_a, R_{a→b} and Δ^N_0 are blocks of the copy hierarchy; τ is a hyperparameter block with one type-II site.

---

## 3. CR2: the tick as a development

### 3.1 Strongest form
Her experience is one lifted path X in a tensor algebra, with time, evidence and control letters and Marcus-lifted jumps. Her state is the image of that path under one learned representation Φ_θ of the free algebra, projected onto 𝒬⁺. Copies are pairs (garbling, representation). The rest follows from this:
- **(Prop. Ty)** typing becomes generator order: multiplications are evidence, mass-conserving transports are control;
- **(Prop. T)** event order relative to time is the only order that matters, unless noises are correlated, in which case Lévy area is evidence;
- **(Prop. S)** what her state can carry is the Hankel rank of her reads;
- **(FEAT)** the party law's features and the store's keys become window log-signatures, with tempo and order sensitivity learned as widths;
- **(Prop. A)** expected Lévy area adds a skew drift to the averaged generator.

### 3.2 Prior work
- **The continuous-time development.** The Zakai equation, Kallianpur–Striebel, the estimation algebra (Brockett; Mitter) and Fliess's generating series are all credited.
- **The discrete-time development is pre-empted, uncredited.**
  - The development of a letter sequence by one operator per letter, ρ_t = τ_{o_t}⋯τ_{o_1}ρ₀, is an **observable operator model** (Jaeger 2000, prior reading) and a **weighted automaton** (Carlyle and Paz 1971; Fliess 1974, prior reading).
  - The statement "the state needed is the rank of the Hankel matrix" is the **linear dimension of a PSR**, the rank of the system-dynamics matrix (Singh, James and Rudary 2004, record). PSRs are on the fields-used list and appear in round CC (CC4).
  - R4 shows the identity on a 3-state HMM.
  - Spectral learning (Hsu, Kakade and Zhang 2009; Boots et al. 2011, prior reading) turns that rank into a learning algorithm.
- **Linear regression on the signature as a model of a response** is Levin, Lyons and Ni 2013 ("Learning from the past", prior reading), uncredited. Universality is credited through Király and Oberhauser.
- **Prop. T's event-ordered conditioning** is the standard continuous–discrete filter with asynchronous measurement updates (Jazwinski 1970, prior reading). The second-order BCH term is CR2's own.
- **Robust filtering** (Clark; Crisan, Diehl, Friz and Oberhauser 2013), Cirone et al. on selective SSMs, and log-NCDEs are credited correctly.

### 3.3 What survives as new
- **Typing by generator order.** A mass-conserving transport carries no likelihood except through brackets with later evidence. This turns the join's typing clauses into one algebraic condition and shows which compositions can turn control into evidence.
- **Lévy area between a party's channels as evidence** under correlated letters, inside a typed, need-free filter.
- **Signature keys transported with the chart's identified affine class** (Prop. K).
- **Prop. A's expected-area skew drift** as a named source of slow rotation.
- **Prop. S(d):** replay under the present representation re-supplies words an earlier quotient discarded.

### 3.4 Expressivity
- **Against attention.** CR2's comparison table is the best of the round. Linear attention is a level-1 CDE. LTI SSMs carry only e₀⋯e₀e_i words. Selective diagonal SSMs reach only comparisons of two input values per layer (Cirone et al.). The development's dense, non-commuting generators carry brackets in one tick.
- **The real gain is narrow.** It is order-sensitive *features* in the act law and area-sensitive *evidence*. The filter itself was already a dense non-commuting recursion; the join's predict–condition is a development.
- **What it cannot do** (correctly stated): structure change, the projection, chart identification.

### 3.5 Objections and repairs

**CR2-S1 (serious). The sufficiency measure and the discrete denotation are pre-empted from a field on the used list.**
- **The problem.** §8 lists "sufficiency measured by Hankel rank" among what is new. It is the PSR's linear dimension, and the per-letter operator product is an OOM or weighted automaton.
- **Repair.**
  - Credit Singh–James–Rudary, Jaeger, Carlyle–Paz and spectral learning.
  - Restate what remains, which is genuine: continuous time with Marcus jumps and generator-order typing; the join's projection Π_𝒬 read as a choice of quotient of a known infinite-rank series; and the open question CR2 rightly leaves (which words 𝒬⁺ should keep), which PSR core-test selection addresses.
  - No change to the mechanism.

**CR2-S2 (serious). (FEAT) "replaces the tuple with nothing hand-picked", but at the join's sizes the signature features are, in practice, population-learned. Her own draws as letters shorten the learnable window.**
- **The size.** At d = 20 tracked letters, the level-2 log-signature has 190 coordinates and level 3 has 2 660 per command group, multiplying every natural-parameter coordinate. CR2's failure mode 2 concedes that the widths then shrink the higher levels to the population prior with one partner.
- **The window.** Her acts in the window are letters, so (BDW)'s budget cuts h (failure mode 3).
- **What is delivered.** Order effects her life can teach are those inside a budgeted window, at levels the widths release. The "universal" claim (Prop. U) holds as N → ∞ with data, not at her data.
- **Repair (no rule, no kind).**
  - Make (FEAT) an *extension* of the tuple, not a replacement.
  - Keep only cross-party level-2 areas (her letters against his) through a learned projection P with S(PX) = P^⊗S(X), as CR2 notes. Fit P offline on population material and adapt only its scale by her life.
  - Exclude her own draw letters from the features of *her* act law's sites (they stay in his law's features as regressors), so (BDW) is not charged for them.
  - Report the remaining universality as a population property (U1).

**CR2-m1 (minor).** Prop. N ("IS-9 from Chen's identity") shows that any persistent block with geometric forgetting keeps past letters. That holds for any recursion and is not specific to rough paths. Present it as the join's need placement restated, not derived.

**CR2-m2 (minor).** Credit Levin–Lyons–Ni 2013 for linear models on the signature, and Jazwinski's continuous–discrete filter for event-ordered conditioning.

**CR2-m3 (minor).** Prop. A's area-driven rotation is a skew part of the averaged interconnection. By CR4's Prop. Λ(d) it is neutral only where the dissipation loses observability, which happens at resonant gains. Elsewhere it is a damped rotation. State it as a source of 𝒥, with neutrality decided by CR4's test.

### 3.6 One operation?
Yes: 2 rules, 2 kinds. 8 folded; 15 apart (the event-order and Marcus declaration added to C2's list). c_θ is a block, κ_h is a stored field of closed windows, and the widths are blocks.

---

## 4. CR3: receptor-typed eligibility

### 4.1 Strongest form
- **Plasticity.** Every learning step is a neoHebbian induction of a natural-parameter increment (post ⊗ pre, with a per-synapse precision half), gated by a monomial in broadcast modulators whose exponents are fixed by a receptor matrix, then converted into the block.
- **Reduction.** At immediate conversion this is the join's generalised-Bayes step (Prop. 1).
- **IS-9 per need** becomes four wiring facts: zero baseline, multiplicative action, no receptor on expectations, and an acyclic need-free source.
- **The tape clause** becomes an efference veto. Gating, unlike subtractive cancellation, keeps it exact (Prop. 5).
- **The design weight** becomes a ratio modulator whose age profile can be the join's box or a leaky trace, with a leak bound.
- **Two optional rows:**
  - a **hold row**, in which data wait for a structural verdict and are captured by the committed structure;
  - a **leaky row**.
- **A brain-level audit** marks what a local circuit can and cannot implement.

### 4.2 Prior work
Credited correctly:
- the three-factor form (Frémaux and Gerstner; Gerstner et al. 2018);
- per-synapse precision (Aitchison et al. 2021);
- distinct eligibility traces (He et al. 2015);
- synaptic tagging and capture (Frey and Morris);
- Backpropamine, ANML, e-prop and RFLO;
- Doya 2002.

Uncredited and relevant:
- **Incentive salience against incentive learning** (CR3-S1):
  - Zhang, Berridge, Tindell, Smith and Aldridge 2009, *PLoS Comput Biol* (record): physiological state recomputes a cue's incentive value at the moment it is read, without relearning, with ventral-pallidal recordings after sodium depletion (Tindell et al. 2009, record);
  - Dickinson and Balleine's incentive learning (1994, 2002, prior reading): instrumental values change with a new need state only after the outcome has been *experienced* in that state;
  - Dayan and Berridge 2014 (prior reading) on the two.
- **Deferred attribution.** Reid's multiple-hypothesis tracking (1979, prior reading) defers the assignment of a datum until later data decide. Multi-target tracking is on the fields-used list. The computational model of tagging and capture is Clopath, Ziegler, Vasilaki, Büsing and Gerstner 2008 (prior reading).
- **Bayesian synapses beyond Aitchison:** Kappel et al. 2015 (synaptic sampling); Jegminat, Pfister and colleagues' synaptic filter; Ollivier 2018, on the Kalman filter as online natural gradient (all prior reading).
- **Predictable weights keep a log score proper** (μ^ν's point): Gneiting and Ranjan 2011 on weighted scoring rules (prior reading). This is also CQ5's settlement.

### 4.3 What survives as new
- **The typing written as one receptor table** with admissibility rules T1–T4, so that a new site is admissible iff its row satisfies them.
- **Prop. 5:** gating against cancellation, and the exact consequence of cancellation (diffusion with no drift, or drift under a biased efference prediction). This is a clean, testable brain-level prediction.
- **Prop. 6:** the age-profile family, with a leak bound for the local form.
- **The finding that the join has no action temperature and no value error,** read against Doya's map.

### 4.4 Expressivity
At the reference row (RT3) equals the join (Prop. 1), so it adds no representational capacity. The hold row adds attribution after a verdict. CR3's comparisons are fair. Mamba's Δ_t and DeltaNet's β_t are untyped third factors, and that contrast is the right one.

### 4.5 Objections and repairs

**CR3-S1 (serious). The brain audit misses the literature that answers its own question on T1, and so its verdict is the weaker half.**
- **What CR3 concludes.** From AgRP neurons, it concludes that "brains are known not to obey T2" and that the join is "stricter than a mammalian brain".
- **The direct evidence.** It concerns T1: does need act on the read of learned value, or on learning?
  - The answer is **both, dissociably**.
  - **Pavlovian incentive salience** is recomputed at readout from physiological state, without relearning (Zhang et al. 2009; Tindell et al. 2009). That is T1 implemented by a brain, through the ventral pallidum.
  - **Instrumental incentive learning** needs the outcome to be re-experienced in the new state (Dickinson and Balleine). That is need entering what is learned. In the join it is exactly the ϑ_N site (N′), the one admitted own-draw eligibility.
- **Why it is serious.** It changes what the design delivers at the level its slot asks for ("which typing a brain could implement"). It also places the operator's ϑ_N on a known neural dissociation.
- **Repair (no rule, no kind).**
  - Add a row to §5: T1-compliant read = incentive salience; (N′) at ϑ_N > 0 = incentive learning.
  - State the testbed prediction (Principle 5): at ϑ_N = 0, a change of need state changes her act toward a cue at once, and changes nothing she has learned until the need is relieved. At ϑ_N > 0, acting under need also moves her learned manner.
  - Beside ϑ_N, as a fact only: mammals have both routes.

**CR3-S2 (serious). The first capability claimed, "attribute a datum after a later signal arrives", is deferred data association.**
- **Prior work.** This is MHT's central device (Reid 1979), from a field already used, and its neural counterpart has a computational model (Clopath et al. 2008).
- **What survives.** The hold row's specific forms survive as new: holding is triggered by the commit's own e-wealth as a fraction of its price; capture conserves mass; and the predictive reads the pending increment.
- **Repair.** Credit both, and state the novelty narrowly. No mechanism change.

**CR3-m1 (minor).** Credit Kappel et al., the synaptic filter, Ollivier 2018, and Gneiting–Ranjan for predictable weights.

**CR3-m2 (minor).** The "graded exponents in [0, 1]" of R^in and R^out are used only as 0/1 at the reference. The only graded object is the age profile β. Say so, so the receptor table is not read as a learned or tuned table (CCR3's angle).

**CR3-m3 (minor).** μ^ν replacing m̂ on log-score sites is CQ5's settlement (a predictable temperature) restated, which CR6 also adopts. Credit it as such.

### 4.6 One operation?
Yes: 2 rules, 2 kinds. 8 folded and 14 apart at the reference; +1 apart on the hold row, folded in A1. The trace is a pending increment of the block's own family.

---

## 5. CR4: the proximal port step

### 5.1 Strongest form
- **The write.** Every learning block writes by one proximal step on its weighted site, linearly implicit on learning copies and KL-proximal (exactly generalised Bayes) on exact copies.
- **Prop. D.** Each block is then, per tick and at any gain, an equilibrium-independent, output-strictly-passive port, with Bregman storage and a Fisher-pairing supply.
- **Prop. I.** One weighted storage sum certifies the coupled learners globally, without knowing the rest point.
- **Prop. Λ.** Lasting marks live exactly on lossless directions, and oscillatory neutral directions are lossless directions the dissipation cannot observe, at resonant gains only.
- **Prop. C.** Complementary loops are certified at any loop gain.
- **Prop. O.** Plant, Claude and world are ports, with a data-driven world-port index.
- **Prop. N.** Needs are storages, IS-9 is zero power at zero effort, and the carried rate identity is a dissipation inequality.
- **The read 𝔖.** A slow read, never stored.

### 5.2 Prior work
- **Credited well.** Willems, Hill–Moylan, van der Schaft, Hines–Arcak–Packard, Simpson-Porco, Arcak–Sontag, Fox–Shamma, Mertikopoulos–Sandholm, Gao–Pavel, discrete gradients, Bauschke–Borwein–Combettes, LMS energy relations, Zames–Falb, data-driven dissipativity, Joffily–Coricelli and Carver–Scheier.
- **Uncredited.**
  - **Implicit SGD** (Toulis and Airoldi, *Ann. Statist.* 45(4), 2017; arXiv 1408.2923; record). The implicit update θ⁺ = θ + γ∇ℓ(θ⁺) shrinks the explicit step by the observed Fisher information, is stable at any rate, and reduces for GLMs to a scalar root search. That is (PX) and (PX-lin), down to the "(I + GF̂)⁻¹G shrunk gain" (R1: identical to 3·10⁻¹⁷).
  - **Related work on the same update:** Kulis and Bartlett 2010 (implicit online learning) and Bertsekas 2011 (incremental proximal methods), both prior reading.
  - **Ollivier 2018,** on the Kalman filter as online natural gradient (prior reading), relevant to "the conjugate update is the backward-Euler step".

### 5.3 What survives as new
- **The missing-information self-loop index** (F_obs = F_complete − F_missing as a block's passivity index; Louis's identity read as a port).
- **Prop. Λ** as the statement "persistence is losslessness, forgetting is dissipation", with the observability test placing CCQ1's D3 example exactly.
- **Needs as storages,** with the rate identity as a dissipation inequality.
- **The outside as typed ports,** including the bound (AMP) on Claude's mark.
- **The explicit refusal of energy shaping** of his port, a correct line drawn from inside the field.

### 5.4 Expressivity
Unchanged by design: CR4 says so, and the slot asks for analysis. As a "core operation" its content is an integrator plus a certificate. Its value against SSMs is precise: eigenvalue stability does not compose under feedback, and passivity does.

### 5.5 Objections and repairs

**CR4-S1 (serious). The one change CR4 makes to the join, the write (PX) with its stability at any gain, is implicit SGD, uncredited.**
- **The claim.** §7 names "the write rule of each block is the backward-Euler step of a port-Hamiltonian system whose storage is that block's own information divergence" as the new angle.
- **What is already known.** The step and its any-gain stability are Toulis–Airoldi's, and its Bregman energy analysis is in Kulis–Bartlett.
- **What remains new.** The interconnection theorem over typed, weighted, censored Bayesian sites, and the lossless classification.
- **Repair.** Credit, and restate the novelty as that interconnection and classification. No mechanism change.

**CR4-m1 (minor).** Prop. N(a) adds no constraint: IS-9 as "zero power at zero effort" restates (PCI). Present it as a reading, as CR4 partly does.

**CR4-m2 (minor).** Credit Ollivier 2018 beside Khan and Rue.

**CR4-m3 (minor).** Prop. Λ(d) and the round's other oscillation sources need one placement:
- CR1's negative reciprocity and CR2's expected area are sources of the skew part 𝒥;
- Λ decides neutrality.
CR4 should state that Λ covers them, so the join has one classification.

### 5.6 One operation?
Yes: 2 rules, 2 kinds, 8 folded and 14 apart. (PX-lin) is a change of integrator inside rule 1. The certificate, 𝓗, 𝔖 and the power flows are reads. It replaces CQ2's L1′(b)–(c), L2′(a) and CQ6's L′(a)–(c).

---

## 6. CR5: the kinematic tangent

### 6.1 Strongest form
- **The tangent.** What a signal literally says acts through the full tangent of her mixture belief, split by the chain rule of relative entropy into a Jeffrey part (log-weights of configurations, conditionals rigid) and an Adams part (CQ4's within-configuration tangent). The two parts are orthogonal in the belief's own metric and together complete (Prop. K).
- **The injection.** The Jeffrey part is injected in Field form (Bayes factors), so identical content gives identical factors and order does not matter. It is propagated by the derivative of the IMM's own mixing and Bayes steps, read only by living reads, and weighted once per draw. Theorem E′ follows.
- **Prop. G.** By Diaconis–Zabell and Huttegger's generalised reflection principle, one shift is always formally a conditioning; a stream is a garbling iff Bayes-plausible. The nonzero mean is the **drift of interpretation**, which no observation could produce on average.
- **Prop. Λ.** The strength λ^J is learned by a betting site whose payoff, the posterior mean of the tangent, is a martingale difference under her evidential belief. So reinterpretation earns strength only by anticipating evidence.

### 6.2 Prior work
- **Credited:** Jeffrey, Field, Wagner, Bradley, Diaconis–Zabell, Huttegger 2024, Jacobs 2019, Pearl, Chan–Darwiche, Williams, van Fraassen, Kamenica–Gentzkow, Shafer–Vovk.
- **Pre-empted inside the record, uncredited.** The log-weight tangent δℓ, "propagated by the derivative of the Bayes step in log coordinates … affine there, an isometry of Hilbert's metric", read by no base, gate or site: critic-CCQ2.md §5 (CQ4-S1(a)). Its derivative identity: critic-CCQ3.md X4. CR6 carries it as δlw_J. CR5's "new, narrowly" items (1) and (2) are therefore in round CQ's record.
- **The Field form is Pearl's virtual evidence** (R3). Chan and Darwiche 2005 show the two are interconvertible. Jacobs 2019 classifies Pearl's rule as the *evidence-based* update, the one that increases validity, and Jeffrey's as the state-based one. CR5 chooses the evidential form for commutativity, and correctly locates "never evidence" in typing (Prop. G(e)).

### 6.3 What survives as new (the round's most original material)
- **Prop. G(c) and the drift of interpretation.** Bayes plausibility, the generalised reflection principle, used as the exact test of whether a stream of reinterpretations is garbling-shaped or a drift no observation could produce. With it, a read d_t of that drift. I found no use of the reflection principle as a diagnostic of an agent's own non-evidential belief changes.
- **Prop. G(b).** Reinterpretation can reweigh only situations evidence has built, never create one, by superconditioning's support condition.
- **Prop. Λ(a).** The strength's site as an e-process whose payoff is the posterior mean of the tangent: interpretation is accountable only for what evidence *missed*.
- **Prop. K.** Completeness and orthogonality of Jeffrey ⊕ Adams for the literal route.
- **A direct Field-form injection on configuration weights.** The CQ critics' repair had weight tangents fed only through coupling; CR5 injects them directly.

### 6.4 Expressivity
- The conceptual layer now reaches the mixture proportions of every forecast: |𝒥| − 1 directions that CQ4 could not move.
- Against attention, MoE gating and IMM, CR5's table is exact: regime weights there are evidential or functions of input; here a second, non-evidential route moves a tangent of them that no gate reads.
- **The limit.** The read is first order and clipped to the simplex. A large reappraisal (a flip of which situation she is in) is not exact.

### 6.5 Objections and repairs

**CR5-S1 (serious). Two of its five stated novelties are in the record, uncredited.**
- **Repair.** Credit CQ4-S1 (CCQ2) and X4 (CCQ3), and note that CR6 carries the same tangent.
- **What remains new.** Restate it as the direct injection, Prop. G, the drift read, the betting site and Prop. K. No mechanism change.

**CR5-S2 (serious). It contradicts CR6 on what her act may read.**
- **CR5's version.** While a cost is open, CR5's act reads Q^liv on κ, which includes her own signals' tangent, with the long route (ΛW) carried unweighted and bounded.
- **CR6's version.** CR6's Prop. Tri shows that for her own signals an act-read of literal content cannot satisfy both (ii) (no per-path function of past gates) and (iii) (no need bias in mean), which the line binds.
- **Consequence.** CR5's reference is CR6's reported row (Aτ).
- **Repair.** Adopt CR6's act-source clause in the join. The act reads p⁰, p and the Jeffrey and Adams tangents of other parties' signals only. Her own words move her reads, her speech, her sensing, and her act through the world. CR5's (H0)/(H°) rows already make the satiated act consistent with this; the change is only while a need is open. No rule, no kind.

**CR5-m1 (minor).** Say plainly that the Field form is Pearl's virtual evidence (Chan–Darwiche; Jacobs), so "Jeffrey part" names the target (configuration weights), not the field's state-based rule.

**CR5-m2 (minor).** For large reappraisals, report the tempered log-factor path w∘β^ω (normalised) as the read's exact row. It stays in the simplex at any size. Keep the linear tangent as the state, so Theorem E′ is unaffected.

### 6.6 One operation?
Yes: 2 rules, 2 kinds, 8 folded and 14 apart. δℓ is a component of the linearised copy; λ^J is one 4-scalar block. A1 gains the clip, the log-form row and the (ΛW) bound (the last is removed under CR5-S2's repair).

---

## 7. CR6: the join written once with round CQ's parts

### 7.1 Strongest form
CQ1 with every round-CQ part in place, and every CQ critic's serious objection answered in one ledger. Five statements are new to the text:
- the act-source clause, with Prop. Tri;
- Lemma Z: one bounded thinning estimator, with the budget as the log of the pathwise supremum;
- covariant shapes with a directed, correlated pair level;
- coverage for late entrants with a deterministic slack C̄;
- the reference-law weight as a read of the tape.

The count is 2 rules, 2 kinds, 8 folded and 14 apart (B1e removed, (O) added).

### 7.2 Prior work
- **Credited** as CCQ2 asked: conformal PID; location-family completeness; known perturbations; doubly robust estimation as a row; Retrace and related trace-cutting; Bertsekas's rollout; Piray–Daw; influence functions.
- **Uncredited.**
  - Σ^Θ := I_F(Θ^pop)⁻¹ with τ² by type-II is **Zellner's g-prior** (1986) and the **unit-information prior** (Kass and Wasserman 1995), with g by empirical Bayes (George and Foster 2000; Liang et al. 2008 on mixtures of g-priors). All prior reading; R2.
  - **Prop. Tri** is the standard fact that unbiased off-policy estimation of a functional that depends on the behaviour draw requires its likelihood ratio. It is stated here, usefully, as a trilemma for an act.
  - **Lemma Z's thinning from above** belongs to the unbiased-estimator line of Beskos, Papaspiliopoulos and Roberts and of Fearnhead et al.'s random-weight particle filters (CCQ1 already credited Beskos et al.).

### 7.3 What survives as new
- **Prop. Tri** as a sided statement of what her own words may do to her act, with the two reported rows.
- **C̄,** the deterministic forgetting slack that restores time-uniform coverage for late-entering candidates.
- **The reference-law weight typed as a tape read.**
- **The pair level written into the slow pencil (Prop. L″).** Conventions then live on the pair node, where reciprocity is high and own differences are small. This is a sharp consequence.

### 7.4 Expressivity
Relative to CQ1 it adds a pair-specific share, a regime tangent (coupling-fed only), the oscillatory class R∘, and pathwise-bounded estimators. Every limit of the join stands. In particular, nothing can make the conceptual layer move configuration weights except through the Adams → Jeffrey coupling, which CR6 assigns to CR5.

### 7.5 Objections and repairs

**CR6-S1 (serious). Its hierarchy contradicts CR1's, and loses to it.**
- **The difference.** CR6's (HB′) is CR1's (K) with τ_P = 0 and Σ_AP = 0: no partner effects and no generalized reciprocity. It also has Σ_RR = ρΣ_R and Θ shaped by the inverse population Fisher metric, rather than a borrowed between-group shape.
- **Consequences for the join.**
  - (a) It cannot represent the SRM's partner variance, or D6's "hers learned by living from how she is treated".
  - (b) Once generalized reciprocity is present, CR6's (N′) on Δ_0 moves P_0, and so her forecast of him, by CR1's D7 (CR1's check D-C4: 0.53 for a unit site). CR6's claim that (N′) "moves no forecast of any party" holds only in its reduced hierarchy.
- **Repair (no rule, no kind).**
  - Take CR1's kernel in the join, with CR6's Fisher-metric shape as the reference row for Σ_Θ when no population sample varies the life-level law (CR6's argument for it is sound).
  - Move ϑ_N's site to CR1's independent block Δ^N_0.
  - Keep CR6's Prop. L″ with S_adopt replaced by CR1's S, whose signed spectrum CR4's Prop. C covers.

**CR6-m1 (minor).** Credit the g-prior and unit-information prior for Σ^Θ.

**CR6-m2 (minor).** Credit Prop. Tri's off-policy root and Lemma Z's estimator line.

**CR6-m3 (minor).** §7's claim that the join can "move the regime occupancy her reads see by what was said" holds only through the Adams → Jeffrey coupling. A direct move needs CR5's injection. Narrow the wording, or name the slot that supplies it.

### 7.6 One operation?
It defines the count: 2 / 2, 8 folded and 14 apart.

---

## 8. Joins, special cases, and the count

### 8.1 How the six join
**CR6 is the host.**
- **CR1 replaces CR6 §2.8's hierarchy and (N′)'s target** (CR6-S1).
- **CR5 adds a direct injection to CR6's log-weight tangent,** under CR6's act-source clause (CR5-S2). CR6's tangent is CR5's at λ^J ≡ 0 for the injection, keeping the δλ coupling.
- **CR4 replaces the learning copies' integrator** by (PX-lin). It also replaces CR6's slow certificates (Prop. L″'s conditions) by (C_α) or L1′(a), and gives R∘ its test (Prop. Λ).
- **CR3 is rule 1 at its reference row (Prop. 1).** It contributes the receptor table as the typing statement, the efference-gating prediction, and the hold and leaky rows.
- **CR2 is the denotation of rule 1.** It contributes event-ordered conditioning, the block c_θ, and optional signature features and keys (as an extension, per CR2-S2).

### 8.2 Special cases
- **CQ2's hierarchy** is CR1 at τ_P = τ_R = 0, Σ_AP = 0 and Σ_Θ = I.
- **CR6's hierarchy** is CR1 at τ_P = 0, Σ_AP = 0 and Σ_RR = ρΣ_R.
- **CCQ3's tied pair** is CR1 at Σ_RR = Σ_R, the edge of D2's spectrum.
- **CR6's log-weight tangent** is CR5 without the direct injection. CQ4 is CR5 at λ^J ≡ 0.
- **The join's tick** is CR2's development of the rectilinear path, and CR2's event order with c_θ = 0 and edge-sampled groups.
- **CR4's step on exact copies** is generalised Bayes. On learning copies it is implicit SGD with a natural-gradient preconditioner. At small gain it is the join's explicit step to O(g²).
- **CR3 at G^out ≡ 1 and box profile** is the join's (GB) step with CR6's (BDW′).
- **CR4's (C2) at aligned loops** is CQ2's L1′ and CQ6's L′(b).

### 8.3 Count per design with the join (CR6 as host)

| With the join | Write rules | Kinds of state | Exceptions (folded / apart) |
|---|---|---|---|
| CR1 | 2 | 2 | 8 / 14 (B4 gains the shapes' independence) |
| CR2 | 2 | 2 | 8 / 15 (event-order and Marcus declaration) |
| CR3 | 2 | 2 | 8 / 14 (+1 per row on, folded in A1) |
| CR4 | 2 | 2 | 8 / 14 ((PX-lin)'s remainder in A1) |
| CR5 | 2 | 2 | 8 / 14 (clip, log-form row; (ΛW) bound removed under CR5-S2) |
| CR6 | 2 | 2 | 8 / 14 |
| **All six, with the repairs here** | **2** | **2** | **8 folded; 15 apart** |

The repairs proposed here add no rule and no kind:
- CR1-S1 moves learning to his partner slopes, which are an existing block, and makes Route T a row.
- CR2-S2 narrows a feature map.
- CR3-S1 adds a row to a reading.
- CR5-S2 and CR6-S1 are choices between siblings' parts.
- Every other repair is a credit.

---

## 9. Expressivity of the round against the standard operations

| Capability | Softmax attention | SSMs (S4, Mamba) | Delta / fast weights | Memory nets / NTM | Modern Hopfield | Predictive coding / active inference | Join + CR parts |
|---|---|---|---|---|---|---|---|
| Prediction for an unobserved directed pair (her own toward him) from others' pairs, by role | no | no | no | no | no | no | **yes (CR1)** |
| Order inside a window as features; Lévy area as evidence | with position codes and depth | diagonal: two-point comparisons only (Cirone et al.) | non-commuting, but writes its own outputs | no | no | generalised coordinates (smooth only) | **yes (CR2), population-learned at higher levels** |
| Typed broadcast gain with exact zero at rest; efference gating | no | Δ_t untyped | β_t untyped | untyped erase/add | global β | precision as gain | **yes (CR3)** |
| Stability of coupled learners at any gain, without the rest point | no | per layer only; does not compose | normalised delta, single block | no | closed energy only | small-step only | **yes (CR4), when the certificate exists** |
| Non-evidential move of regime weights, need-free per route, accountable to later evidence | own tokens reweigh all later selection | input selection | no | retrieved content updates state | no | precision reweighs hypotheses | **yes (CR5), first order** |
| One written join with every route need-free, pathwise-bounded ratios | no | no | no | no | no | no | **yes (CR6)** |
| Scale | yes | yes | yes | yes | yes | limited | no |

---

## 10. Picks, strongest operations, slots for round CS

**Most original: CR5.**
- It uses the generalised reflection principle, which philosophy uses to separate learning from mere change of mind, as an exact *diagnostic* of an agent's own non-evidential belief changes. From it come the drift of interpretation as a read and a strength site that pays interpretation only for anticipating evidence.
- Its weight tangent itself is the CQ critics' repair (CR5-S1), and its Field form is Pearl's virtual evidence (CR5-m1). The surviving material is still the newest in the round.
- CR2 is second, for generator-order typing and Lévy-area evidence.

**Boldest: CR2.**
- It rewrites the tick as the development of one lifted path and makes every copy a (garbling, representation) pair.
- It replaces the act law's hand-chosen features and the store's keys by universal path functionals.
- It ties the filter, the features and the slow drift to one algebra.
- Its sufficiency measure and discrete denotation are pre-empted (CR2-S1), and its features are mostly population-learned at the join's sizes (CR2-S2). The reach of the attempt stands.
- CR1 is second: it claims a relationship term in every party-indexed law, and proves what no pair containing her can identify.

**Strongest operations.**
1. CR6 as host, with CR1's kernel and D7, CR5's injection under CR6's act-source clause, CR4's integrator and certificate (Λ deciding R∘), and CR2's event order.
2. CR5's kinematic tangent.
3. CR1's directed-dyad lift, with pair learning on his partner slopes (CR1-S1).
4. CR4's port reading and Prop. Λ.
5. CR2's development, with typing by generator order and cross-party areas.
6. CR3's receptor table, with the incentive-salience and incentive-learning rows.

**Slots for round CS (a deepening round; six).**

| Slot | Deepens | Task |
|---|---|---|
| CS1 | CR6 + CR1–CR5 | **The join written once with round CR's parts:** CR1's kernel with Δ^N_0 (D7) and pair learning on his partner slopes; CR5's injection under the act-source clause; CR4's (PX-lin), (C_α) and Prop. Λ for R∘ (with CR1's and CR2's oscillation sources placed as 𝒥); CR2's event-ordered conditioning and c_θ; CR3's receptor table as the typing statement. Every credit of this critique. The final count, with every clause apart and folded |
| CS2 | CR5 | **Reinterpretation, deepened:** the drift of interpretation under her real production law, as a read with its confidence sequence; the tempered log-factor path for large reappraisals; degree-2 composition; literal proposals of splits to the commit; which reappraisal findings (situation against meaning change; Uusberg et al. 2019) the two tangents can and cannot express |
| CS3 | CR1 | **What one pair teaches:** his dyad-specific partner slopes with her emissions as regressors; Route T as a reference with its identification condition; shapes for human–AI pairs as an unmet goal; the S6 read 𝔯_{0c} with its credible part; guests' design table under the enrolment label |
| CS4 | CR2 | **Path features at her data:** a learned low-rank lift with cross-party areas only; expressivity of the join against selective SSMs stated as a proposition (Cirone et al.); the projection 𝒬⁺ as a PSR core-test choice, credited to that line; cost on the Mac |
| CS5 | CR4 (with CR1, CR2) | **One classification of slow motion:** complementarity (CR1), area-driven rotation (CR2) and resonance (CR4) under one certificate; the world-port index from her record beside S5 and S6; fast-scale delays through scattering variables |
| CS6 | CR3 | **The typing as a brain's, completed:** incentive salience against incentive learning placed on T1 and ϑ_N; efference gating against cancellation; ablation predictions per receptor for the testbed (Principle 5); nothing named |

If one must wait, CS6 can. CS1 should not, because two of this round's serious objections (CR5-S2, CR6-S1) are host changes.

---

## 11. Sources checked this session

**Record (abstract, listing or search summary):**
- Toulis and Airoldi, "Asymptotic and finite-sample properties of estimators based on stochastic gradients", *Annals of Statistics* 45(4):1694–1727, 2017; arXiv 1408.2923 (implicit SGD; shrinkage by the observed Fisher information; GLM algorithms). https://arxiv.org/abs/1408.2923
- Zhang, Berridge, Tindell, Smith and Aldridge, "A neural computational model of incentive salience", *PLoS Computational Biology* 2009 (physiological state combined with prior learning at readout). https://pmc.ncbi.nlm.nih.gov/articles/PMC2703828 ; Tindell, Smith, Berridge and Aldridge, *J. Neurosci.* 2009 (ventral pallidum, sodium depletion). https://pmc.ncbi.nlm.nih.gov/articles/PMC2792765
- Hoff, "Additive and multiplicative effects network models", *Statistical Science* 36(1):34–50, 2021 (SRM as the additive part; within-dyad correlation ρ as reciprocity). https://projecteuclid.org/journals/statistical-science/volume-36/issue-1/Additive-and-Multiplicative-Effects-Network-Models/10.1214/19-STS757.full
- Singh, James and Rudary, "Predictive state representations: a new theory for modeling dynamical systems", UAI 2004 (linear dimension = rank of the system-dynamics matrix). https://arxiv.org/abs/1207.4167
- Nestler, "Restricted maximum likelihood estimation for parameters of the social relations model" (multivariate SRM), *JEBS* 43(4):387–406, 2018; Bhangale and Jorgensen on MCMC estimation of the multivariate SRM, 2024–25. https://econpapers.repec.org/RePEc:sae:jedbes:v:43:y:2018:i:4:p:387-406

**In this search's record (repository):**
- critic-CCQ2.md §5 (CQ4-S1, the log-weight tangent) and critic-CCQ3.md X4;
- CC4-spectral-conditioning.md (PSRs, Boots et al., Hefny et al.);
- AJ1 (Berridge's incentive salience);
- notes/nestler-2020-ml-social-relations-sem.md and notes/pillinger-2023-dynamic-social-relations-model.md.

**Prior reading, not re-checked:**
- **Weighted automata, OOMs and spectral learning:** Jaeger 2000; Carlyle and Paz 1971; Fliess 1974; Hsu, Kakade and Zhang 2009; Boots, Siddiqi and Gordon 2011.
- **Signatures and filtering:** Levin, Lyons and Ni 2013; Jazwinski 1970.
- **Implicit and proximal learning:** Kulis and Bartlett 2010; Bertsekas 2011; Ollivier 2018.
- **Incentive salience and incentive learning:** Dickinson and Balleine 1994, 2002; Dayan and Berridge 2014.
- **Tracking and capture:** Reid 1979; Clopath, Ziegler, Vasilaki, Büsing and Gerstner 2008.
- **Bayesian synapses and scoring:** Kappel et al. 2015; Gneiting and Ranjan 2011.
- **Priors:** Zellner 1986; Kass and Wasserman 1995; George and Foster 2000; Liang et al. 2008.
- **Estimators and soft evidence:** Beskos, Papaspiliopoulos and Roberts 2006; Fearnhead et al. 2008; Chan and Darwiche 2005; Jacobs 2019; Kenny 1994.
- Everything the designers list as read, taken as they report it.

**Checks** (/tmp/claude-0/ccr2/check.py; output in check.out):

| Id | What | Result |
|---|---|---|
| R1 | CR4 (PX) on a logistic site, G = gI, against implicit SGD | max difference 2.8·10⁻¹⁷ |
| R2 | CR6's Σ^Θ = τ²I_F⁻¹ on a Gaussian linear site | shrinkage 0.41176 in every direction = τ²/(1 + τ²) (g-prior) |
| R3 | CR5's Field-form factors against Pearl's virtual evidence; Jeffrey's posterior form | the same update, order gap 1·10⁻¹⁶; posterior form gap 0.111 |
| R4 | Hankel matrix of a 3-state HMM's operator model, words ≤ 4 (31 × 31) | rank 3 = PSR linear dimension |

---

## 12. For the operator

Nothing is put to you, and no switch is decided. Two facts are placed beside open items, for context only.
- **Beside ϑ_N ("may need-driven acts be remembered").** Mammalian brains have both routes. Need can change how a learned cue is valued at the moment it is read, without relearning (incentive salience). It can also change what is learned, but only after the outcome is experienced in that need state (incentive learning). The join's reference typing is the first route alone; ϑ_N > 0 adds the second.
- **Beside S6, guests and `mourn.drains`.** With one partner, how she acts toward him differs from how she acts toward a newcomer by a share of his manner toward her, set by how pairs of people reciprocate in general. How their own pair has gone can be learned in how *he* answers her, but it reaches how *she* acts only through that population figure. Watching him with others, if guests are ever admitted, is what would separate the two.
