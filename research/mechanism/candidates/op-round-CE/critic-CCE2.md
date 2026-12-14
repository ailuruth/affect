# Critic CCE2 on round CE: originality against prior work, and expressivity

Critic CCE2, round CE, 2026-12-14. Angle (00-brief.md, CCE2 row): originality against prior work read in the original; what is genuinely new; expressivity against attention (softmax and linear), state-space models (S4, Mamba), fast-weight and delta-rule memories, memory networks, Hopfield networks, predictive coding and active inference, and each field's own standard operations.

Bound by problem-core-operation.md, this round's 00-brief.md, brief.md (Goal, Long-term goal, Principles), and the form of critic-CCD2.md. I worked independently of CCE1 and CCE3. Internal consistency (CCE1) and hand-coding (CCE3) come in only where they change a verdict on novelty or expressivity.

**No validation was run.** No simulation, scripted partner, gate or benchmark. I ran no code and downloaded nothing. I created /tmp/claude-0/cce2/ and left it empty. Every source I read this round is listed in §10 as confirmed (abstract, record or summary page). Everything else is marked as prior reading.

---

## 1. Summary

| | CE1 factorial ordered filter | CE2 renewing random clock | CE3 ordered law filter | CE4 transport item bank | CE5 Poisson multi-Bernoulli causes | CE6 intervene, not condition |
|---|---|---|---|---|---|---|
| Fatal | 0 | 0 | 0 | 0 | 0 | 0 |
| Serious | 1 | 1 | 1 | 1 | 1 | 2 |
| Minor | 3 | 3 | 3 | 3 | 3 | 3 |
| Closest prior found this round | **online Bayesian transition matrices inside IMM** (Jilkov and Li 2004; Orguner and Demirekler 2006); the Gamma-exit × Dirichlet-jump conjugate prior for Markov jump processes (Fearnhead and Sherlock 2006; Rao and Teh 2013; CTBNs); Mixture-of-Memories (2025) | **Bayesian online learning of the change-point hazard** (Wilson, Nassar and Gold 2010); Markov-switching multifractal and BN–S (cited by CE2); pacemaker–accumulator timing with a variable clock rate (Treisman 1963; Killeen and Fetterman 1988) | **Jilkov and Li 2004** (IMM with an online posterior over the switch matrix); **particle learning** (Carvalho, Johannes, Lopes and Polson 2010), online conjugate parameter posteriors generalising the mixture Kalman filter; directional forgetting in RLS | **group-representation path integration** (Gao, Xie, Wei, Zhu and Wu, NeurIPS 2021); the Tolman–Eichenbaum Machine and its link to transformers (Whittington et al. 2020, 2022); Mixture-of-Memories | relative entropy to the invariant law as the Lyapunov function of **any** Markov semigroup; hybrid Poisson/multi-Bernoulli recycling (Williams 2012); PMBM | **the reafference principle and sensory attenuation in active inference** (von Holst and Mittelstaedt 1950; Brown, Adams, Parees, Edwards and Friston 2013); **the vanishing of action effects as δt → 0** (Tallec, Blier and Ollivier 2019); options with constant termination (Sutton, Precup and Singh 1999) |
| Novelty that survives | the conjunction (an online, deterministic, content-addressed **additive** factorial chain with recruited states and ages), and the **Beta loading** on addressability with its exact non-identification statement (Prop. 5b) | the **atom** of a renewal-rate posterior as the carrier of long-gap persistence, with tick and lazy rates kept apart (Prop. P(d)); the cut of the clock by the evidence settings (Prop. 7); full-range off-time (Prop. 8) | the integer **negative-binomial clock algebra**, PSD for every θ (Prop. 1); the **frozen-operator gate** as an exact semigroup (Props. 2–3); the dynamic self-read through her own laws and order (Prop. 9); re-entry with forgotten doubt (Prop. 11) | a **bank of posteriors over lived 1-forms** with forks from the present and no state mixing (Prop. M (ii)); the three-class drive split with P1–P2′; earned Kronecker-sum precision (Prop. E) | the **undetected part of a multi-object filter read as her own resting landscape**, with births from it, ending back into it with provenance, and b(r) as the exact price of exclusivity on a run-state Lyapunov function | the **family-wide placement** of every act in a two-parameter (κ, η) score; the evidential defect as a **self-model confounded by other people's data**, with the cut as its exact repair (Prop. 3(c)–(d), Prop. 4(c)) |

**Picks.** Most original: **CE5**. Boldest: **CE4**.

**Strongest operation(s).**
- **(a) The joined item bank:** CE1's additive factorial chain as host; CE3's law (or CE4's transport) as the item payload; CE2 as its time law; CE6's act and cut throughout. CE5 is the same bank with an untracked population added, and it contains CD1 (§9.4).
- **(b) CE5's Poisson multi-Bernoulli state**, as the most general container of that bank: amount, exclusivity, births and dormancy in one state with a Lyapunov function on what is run.

**Cross-design finding (§9.6).** CE6's Prop. 2(b) classifies two of this round's own acts as optimistic. CE1's need term, −log Σ_J ω_J Π_k 𝒩(b*_k; ·)^{g_k}, and CE4's mixture π(a) ∝ q Σ_j r_j e^{−cost_j} are the η = 1 member of CE6's family. They are causal (κ = 0) but still tilt belief toward the configurations where the act would work. CE3 and CE5 use the expectation (η = 0) and are consistent with CE6. This is an internal-consistency point, but it decides what can be claimed as "the causal act of the family", so I state it.

**The round's pattern.** CE was a deepening round, and each design is better cited than its parent. Three things recur:
1. Online estimation of switch rates inside a multiple-model filter is a tracking classic. CE1 and CE3 do not cite it.
2. The causal act's main move, that self-generated signals are not evidence about the world, has a long neuroscience lineage. CE6 cites its ML and decision-theory forms, but not this lineage.
3. Several propositions are standard facts restated, and are claimed as new. Each is listed under its design.

None of these touches a design's core, and every repair is a citation plus a narrowed claim.

---

## 2. CE1: the factorial ordered filter

### 2.1 Strongest form

Her state is CD1's additive bank of items in H heads. Within each head, which item explains the moment follows a **continuous-time jump chain** whose rows are posteriors:
- a Gamma total (how fast she leaves);
- Dirichlet shares (where she goes);
- Beta loadings (how much a move needs its destination to be addressed now).

Ages carry the evidence of a sojourn not yet certified, so uninformative stretches give Lomax dwell exactly.

One tick:
- **predict:** items run Markov kernels whose invariant law is their own frozen birth prior;
- **forward:** the beam over joint tuples;
- **update:** VB coordinate updates, with her own output **excluded** from assignment evidence and used only as a habit target;
- **row test:** an inclusive-KL projection onto Gamma × Dirichlet × Beta, exact on uninformative ticks for the world part;
- **volatility:** joint (total, loading) Fisher accrual.

Her act enters only the transition: it changes which destinations are addressable, and it shifts each item's latent target by a matrix-normal response D learned from lived ticks.

At its strongest, CE1 is the first design in the line that holds several causes at once **and** what follows what for each of them, as evidence-weighted state.

### 2.2 Prior work, read this round

**Online Bayesian switch matrices inside multiple-model filters (missed).**
- Jilkov and Li (IEEE TSP 52(6):1620–1630, 2004, confirmed abstract) estimate the unknown transition matrix of a Markovian jump system **online, as a posterior**, alongside the state. Their estimators are designed to plug into GPB or IMM.
- Orguner and Demirekler (Automatica 42(10), 2006, confirmed abstract) give an online stochastic-approximation alternative. They state that the prior literature treats the transition probabilities as random variables with priors.
- Together with Omar and Poupart (already cited), this is the direct tracking ancestor of "rows as online posteriors, tested on the two-slice posterior of the move".

**The row form is the standard conjugate prior of a Markov jump process.**
- Fearnhead and Sherlock (2006) and Rao and Teh (arXiv 1208.4818, §3.4, confirmed) place independent Gamma priors on the exit rates and Dirichlet priors on the jump-chain probabilities. The posterior is Gamma on dwell time and Dirichlet on transition counts.
- Continuous-time Bayesian networks (Nodelman, Shelton and Koller; arXiv 1212.2498, confirmed) use the same pair.
- So CE1's "total × shares" row, claimed as new in §6.1 item 2, is the field's default conjugate parametrisation. CCD1 asked for it as a repair. It is not an invention.

**Prop. 4 (order lives only in the shares).**
- A cycle affinity of a jump process is unchanged when each row is divided by its exit rate. The exit rates telescope around the cycle, so the affinity equals that of the embedded jump chain.
- This is one line, and it is used routinely in stochastic thermodynamics (prior reading).
- The posterior moments by digamma and trigamma are textbook Dirichlet algebra.
- What is CE1's own is the **consequence for a learner**: with this row form, no dwell evidence can move the order belief. That is worth stating. It is not a new fact about Markov chains.

**Banks of routed linear memories in ML.**
- Mixture-of-Memories (Du, Sun, Lan, Hu and Cheng, arXiv 2502.13685, ICLR 2026, confirmed abstract) keeps several independent linear-attention memory states, routes each token to some of them and mixes their outputs. The motivation is CD1's: separate memories reduce interference.
- MoM's routing is a learned gate. It has no posterior, no order, no existence and no additive explanation. It is nevertheless the 2025 ML neighbour of "several state filters, content-selected, as one layer", alongside Slot SSMs (cited).

**Designer-named sources, checked.**
- iFHMM (Van Gael, Teh and Ghahramani 2008) and IFDM (Valera et al. 2015) are correctly placed: an open number of additive Markov sources, sampled offline.
- Kolter and Jaakkola's additive FHMM is correctly credited with the generative skeleton.
- The table credits active inference with "the act as a selector of the transition (B^u)". That is correct, and honest.

### 2.3 What survives

1. **The conjunction, as one sequence-layer state.**
   - It is an online, deterministic, content-addressed **additive** factorial HMM with recruited states, per-head rows held as posteriors, ages and existence as chain marginals.
   - Jilkov–Li and Orguner–Demirekler estimate one switch matrix over a **designed, fixed** model set, for one non-additive bank.
   - iFHMM and IFDM are additive but sampled.
   - MoM is routed but has no posterior.
   - I found no neighbour with all of these together.
2. **The Beta loading of each move on its destination's addressability, and Prop. 5(b).**
   - The loading is identified only by unaddressed exposure and by moves made while the destination was partly addressed, and its likelihood is exactly flat otherwise (K4).
   - CD3's destination-opportunity clock was "the cleanest single new idea in CD3" (CCD2). The Beta-loading form keeps it and removes CD3's overcertification. It survives.
3. **Prop. 9 against the discrete-time Dirichlet ADF** (Lomax against geometric dwell). This is a correct and specific separation from Omar–Poupart. It needs Jilkov–Li beside it, since the same separation holds against their discrete-time IMM posterior.
4. **The habit block as her policy and his likelihood**, carried by her own order. It survives as CD1's simulation-theory read, now with order.
5. **Prop. 2 in clipped-spectrum form.** It is a small, correct Loewner–Weyl argument. Its use as a guarantee over every θ, gap and act is the line's own.

**Narrowed:** §6.1 item 2 (the row form) to the Beta loadings and ages; Prop. 4 to its consequence for learning; item 4 (the causal act) to its placement on a factorial chain (§7 carries the lineage).

### 2.4 Expressivity

- **Against attention.** Softmax attention reads a cache by key similarity alone. CE1's prior over which content explains the next tick is a **predicted message** per head, so the read anticipates. Multi-head attention over an additive joint model is the surviving part of the old "prior read = attention" claim. It has no verbatim recall.
- **Against linear attention and SSMs.** One CE1 item is a Kalman layer (GKA, KLA, Mesa as special cases). What no single linear recurrence has:
  - a discrete, non-reversible layer of causes with rate posteriors;
  - Π_h(N_h + 1) joint states from Σ_h N_h items.
- **Against MoM and Slot SSMs.** Those are banks whose members do not compete as hypotheses and do not explain one observation additively.
- **Against Hopfield.** The share drive w is the learned, credible analogue of Sompolinsky–Kanter's fixed asymmetric term.
- **Against active inference.** The B^u structure is the same. The difference is continuous action, which acts through addressability and per-cause latent responses learned with posteriors.
- **Not represented:**
  - two co-present causes in one head;
  - order beyond first order within a head (§2.5 m2);
  - multiplicative modulation.

### 2.5 Objections and repairs

**S1 (serious): the row algebra is presented as new where it is the field's default, and the online ancestor in tracking is uncited.**
- Gamma-exit × Dirichlet-jump is the conjugate prior of a Markov jump process (Fearnhead–Sherlock; Rao–Teh; CTBNs).
- Online posteriors over the switch matrix inside IMM are Jilkov and Li (2004).
- Prop. 4's cancellation is the jump-chain affinity identity.

*Repair:*
- Cite all three.
- Restate §6.1 item 2 as "the conjugate Markov-jump row, plus Beta loadings on addressability, tested online by ADF with ages".
- Restate Prop. 4 as a consequence for learning (dwell evidence cannot move order), not as a new identity.
- Add one line contrasting Jilkov–Li: a fixed, designed model set with a discrete-time matrix, against recruited content-addressed states with continuous-time rows and ages. Prop. 9's geometric-versus-Lomax separation applies to them as well.

**m1: Mixture-of-Memories is the closest 2025 ML neighbour of the bank.** *Repair:* add it to §6 beside Slot SSMs. State the difference: routing by a gate against competing hypotheses with posteriors, additivity and order.

**m2: first-order order within a head has a standard higher-order fix that CE1 does not mention.** Cloned HMMs (Dedieu et al., arXiv 1905.00507, 2019) and clone-structured cognitive graphs (George et al., Nat. Commun. 2021; confirmed records) give one emission several hidden "clones". A first-order chain over clones then holds variable-order sequences, and the action-conditioned version (CSCG) is close to CE1's act route. *Repair:*
- state that per-head recruitment can split an item into clones that share a contribution and differ in row;
- cite cloned HMMs as the precedent;
- say whether CE1's recruitment rule can produce clones.

**m3: the causal-act lineage.** CE1 §6.1 item 4 claims "a causal act on a bank of filters". The act's structure is active inference's B^u (cited). Its exclusion of her own output from assignment evidence is the reafference principle and sensory attenuation (§7.2). *Repair:* cite once, and claim only the two learned routes (addressability, the latent response D) on a factorial chain.

---

## 3. CE2: the renewing random clock

### 3.1 Strongest form

A time layer for any host whose units carry dissipative generators. Each unit runs its generator for a random operational time S(Λ_j), with log-exposure

  log Λ_j = log R_j (its rate posterior) + log ē_j (its exposure intensity) + λ_j log Γ (a shared activity, at a learned loading) + (1 − λ_j) log Δ.

The activity Γ is the integral of a **speed that persists while she ticks** and renews:
- at the boundaries of lazy steps;
- at a hazard whose rate has a zero-inflated posterior, held separately for ticks and for lazy steps.

The atom at zero rate keeps the shared latent's variability at every gap length. Bayes cannot remove it from lazy-step data, and certified renewals in session do not touch it.

The layer also provides:
- a host contract (H1–H4) under which predict obeys a precision envelope;
- the cut: units whose blocks are kept out of evidence use the shared clock but never inform it;
- every axis, the world axis included, carries an innate off-intensity at `own.time`.

At its strongest, CE2 is CD6 repaired in the one place where its time law failed. It makes exact what minute data cannot teach.

### 3.2 Prior work, read this round

**The hazard as a learned posterior in online change-point detection (missed).** Wilson, Nassar and Gold (Neural Computation 22(9):2452–2476, 2010, confirmed record) extend Adams–MacKay with a hierarchical layer, so the hazard rate is inferred online from data. They propose it as an ideal-observer model of human learning under change. CE2 §3.3 describes its tick-level update as "BOCPD … with the hazard made a conjugate posterior". That is Wilson–Nassar–Gold's construction, with the run-length posterior collapsed to one Gamma.

**Psychology's internal clock with a variable rate (missed).**
- The pacemaker–accumulator models (Treisman 1963; Gibbon's scalar expectancy theory; prior reading) and the behavioural theory of timing (Killeen and Fetterman, Psych. Rev. 95(2):274–295, 1988, confirmed record) hold elapsed time as the count of a Poisson pacemaker whose **rate varies** with arousal and with the rate of reinforcement.
- Variability in that rate is the classical account of scalar timing.
- That is the cognitive ancestor of "one shared speed, persisting over a run, multiplying every unit's exposure". It is the ancestor of the design's *idea*, not its algebra. It matters for this project, because the brief asks that every component have a theory basis in cognitive science.

**The persistent stochastic clock in finance (cited by CE2, checked).** Calvet–Fisher's Markov-switching multifractal and BN–S's superposed OU volatility are correctly placed. CE2 says that if Calvet–Fisher already treat their renewal frequencies as online posteriors, claim 1 narrows. As far as the records show, MSM estimates them by maximum likelihood, offline, as fixed parameters. The renewal-rate **posterior with an atom** is not there.

**Standard parts.**
- Prop. P(a)'s f(x) = 2(x − 1 + e^{−x})/x² is the variance of the integral of a stationary process with exponential autocorrelation (Doob's formula; prior reading).
- The persistence of an atom under likelihoods positive at zero is the same mechanism as the cure fraction (Maller–Zhou, cited).
- Prop. 2′(b)'s identification is a one-factor model (Anderson–Rubin, cited).
- The cut is Plummer's (cited).

### 3.3 What survives

1. **Long-gap persistence of a shared latent as a statement about a posterior atom** (Prop. P(c)–(d)), with the tick-rate and lazy-rate posteriors kept apart, so that in-session evidence cannot erase off-time persistence.
   - Wilson–Nassar–Gold learn a hazard but have no lazy, unobserved stretches.
   - MSM and BN–S have persistence but no posterior over the renewal law.
   - The split is new, and it is the right answer to CCD1 S1.
2. **The clock as a shared factor over a learned state's own units, online,** with per-unit loadings, competition inside each unit's score (Prop. 5′(b)), and a log-bounded influence of one surprise (Prop. 5′(c)). The relaxed-clock and shared-frailty ancestors are cited. The online form in a sequence state survives as last round.
3. **Prop. 7 (non-interference) and Prop. 8 (full-range off-time)** as properties of a time layer. Plummer's cut is the tool. Proving that the operator's K4 setting and `own.time` each act at one exact place, with nothing else reaching off-time, is CE2's own.
4. **The host contract H1–H2 with the precision envelope** (Prop. 1′). Lyapunov arguments are standard. Stating them as the interface any member must satisfy, uniformly in her act (CE6 Prop. 6(a) asks the same), is a useful piece of design.

**Narrowed:**
- the in-session speed update (Wilson–Nassar–Gold);
- Prop. P(a)–(b) (Doob);
- Prop. 6(b)'s Kronecker ratio. It is a correct and neat route to identifying ψ̄. Its use of ψ̄(2s) against 2ψ̄(s) is subadditivity of Bernstein functions, which is textbook.

### 3.4 Expressivity

- **A layer, not a state.** CE2 adds nothing to what a host represents at a fixed time. It changes how time between ticks acts.
- **Against Mamba's selective Δ_t:** that is a deterministic time change. CE2's is random, held as a posterior, shared and loaded.
- **Against ALiBi and the Forgetting Transformer:** keys age by their own posteriors, and all of them re-age together at first contact.
- **Against linear attention, SSMs and fast weights:** plateau, power-law and stretched-exponential forgetting as posteriors, with exact second moments.
- **Against the HGF:** a log-volatility clock for one stream, against a clock shared across units with its own renewal posterior.
- No sequence model I found holds elapsed time as a posterior shared by everything that lived through it. CCD2 found the same last round, and nothing this round changes it.

### 3.5 Objections and repairs

**S1 (serious): the tick-level update and the guiding idea each have a direct ancestor that is uncited.**
- The hazard-learning BOCPD is Wilson, Nassar and Gold (2010).
- A shared, variable-rate internal clock is the pacemaker tradition in timing (Treisman 1963; Killeen and Fetterman 1988; Gibbon).
- §8's table makes the design look as if its idea came from finance and phylogenetics alone. For an engine that the brief requires to be grounded in cognitive science, the psychological ancestor is the one that matters.

*Repair:*
- Cite both.
- Restate the in-session update as Wilson–Nassar–Gold collapsed to one Gamma.
- Add a sentence on what the timing literature predicts that CE2 inherits: scalar variability of judged durations from a variable clock rate. With λ_j > 0 and a non-renewing speed, CE2 produces exactly that. Say whether scalar timing is a derived consequence of Prop. P at π_ρ > 0.
- Claim as new only the split atom (tick against lazy), the sharing across a state's units, the cut and Prop. 8.

**m1: Prop. P(a) is Doob's variance of an integrated exponentially correlated process.** *Repair:* cite it as the identity it is. Keep (c)–(d), which are CE2's.

**m2: one renewal rate per axis.** §15 names Calvet–Fisher's product of multipliers as the extension. A second way would be the timing literature's multiple oscillators or a bank of pacemakers (Church and Broadbent's connectionist model; prior reading). *Repair:* name both. Pick the one whose Prop. P holds per factor with the fewest innate atoms, since each factor adds innate quantities at the switches.

**m3: the claim "complete list of what minute data cannot teach" (Prop. 4′, Prop. 8)** is complete only relative to the hosts described in §5. CE5's geometry plasticity in silence and CE4's off-interval warp c^off are further off-time places. *Repair:* phrase Prop. 8 as "complete for units that meet H1–H4". List, per member, the off-time places outside the clock (CE4's c^off, CE5's plasticity-in-silence switch).

---

## 4. CE3: the ordered law filter

### 4.1 Strongest form

Each item is an MNIW posterior over one **law of change**, a bilinear, command-modulated operator on a lifted state. Which law holds is carried by CE1-type rows (Gamma total × Dirichlet shares, plus Gamma opportunity rates). The bank is filtered by IMM recursion with exact row tests.

Every clock is integer, a Gamma-mixed Poisson count. Gaps, horizons, latent covariances and evidence loss are then all one matrix function, (I + c(I − X))^{−α}, which is PSD and stationarity-preserving for every θ.

Forgetting uses a gate frozen at the last write:
- it is an exact semigroup and Loewner-decreasing at every step;
- freezing is justified by the invariance of canonical directions under tempering.

The reads:
- an MJLS horizon in which a law gives way to the laws that follow it;
- a self-read that filters **his trajectory** through her own laws and order;
- an act scored by expected relief under her belief, with command effects learned only from her own lived commands (sequential ignorability), because the innate prior's command columns are restricted to her own plant.

At its strongest, CE3 is the line's most complete "memory of dynamics". Laws, their order and their durability are all lived posteriors.

### 4.2 Prior work, read this round

**Online posteriors over switching probabilities inside IMM (missed).** Jilkov and Li (2004, §2.2) do exactly the "chain rows as posteriors inside an IMM" half of CE3, for a fixed model set, in discrete time. CE3 §7 says "the online relatives (VS-IMM, Breschi–Piga–Bemporad) hold no posterior on laws or switches". For switches, that is false as stated.

**Online learning of both regime parameters and switch probabilities (sampled).**
- Particle learning (Carvalho, Johannes, Lopes and Polson, Stat. Sci. 25(1):88–106, 2010, confirmed abstract) carries particles over states together with **conjugate sufficient statistics** of the fixed parameters. It explicitly generalises Chen and Liu's mixture Kalman filter to parameter learning, and its applications include mixture and switching models.
- So "online conjugate posteriors over regime laws and switch rates" exists, in sampled form.
- CE3's version is deterministic (IMM plus ADF), continuous-time, with ages, opportunity clocks and a forgetting gate. The batch neighbours (rSLDS, HDP-SLDS, recurrent explicit-duration SLDS) are correctly placed.

**The NB horizon family.**
- (NB) is the generating function of a Gamma-mixed Poisson count, and its continuous analogue is Yang's gamma rates (cited).
- As a horizon for a predictive representation, a Gamma mixture of exponential discounts is the multi-scale successor representation (Momennejad and Howard 2018; prior reading). It is also the hyperbolic-from-exponentials construction of Fedus et al. (2019; prior reading).
- CE3 cites Dayan's successor representation for α = 1 only.

**Directional forgetting.** Forgetting that acts differently along directions of the information matrix, and only where information was gained, is the directional-forgetting family of RLS (Kulhavý 1987; Cao and Schwartz 2000; prior reading). SIFt-RLS was cited last round. CE3's canonical-correlation choice of directions, and Prop. 3's invariance argument for freezing them, are not in that family as far as I know.

### 4.3 What survives

1. **A deterministic, continuous-time, content-addressed MJLS whose laws and switching rates are both conjugate posteriors written online.** It has ages, destination-opportunity rates and re-entry with forgotten doubt (Prop. 11). Against Jilkov–Li it adds online law estimation, recruitment and continuous time. Against particle learning it adds determinism, ages and the gate. The conjunction survives. Claim 1 must say "the online relatives hold no posterior **on laws** together with switches, deterministically".
2. **The integer NB clock algebra, PSD for every θ** (Prop. 1, K2: +0.179 against CD2's −1.22). The identity is the NB generating function. Its use, which removes every fractional power of a non-normal contraction from the line, is a clean structural repair.
3. **The frozen-operator gate** (Props. 2–3). Self-adjointness in the moving metric, the exact semigroup, and the invariance of canonical directions under tempering together make laziness exact. I found no forgetting rule in RLS or discount-DLM practice with this property.
4. **Prop. 6 as a class statement.** A sticky bank satisfies detailed balance, so it cannot hold order. The fact is one line. Its use to separate CD2 from CE3 by class, not by dimension, is what CCD1 asked for.
5. **Prop. 9: the dynamic self-read separates laws with equal stationary moments,** and order enters how she reads him. This is the strongest self-read of the round.
6. **Command columns of the innate law restricted to her plant** (§3.10). CE6 Prop. 4 derives this independently for the whole family (§9.5).

### 4.4 Expressivity

- **Against attention:** each retrieved "value" is an iterable law, and the prior over which value applies next is a predicted succession.
- **Against SSMs, GKA, KLA and DeltaNet:** CE3's Prop. 7 is the right class statement. No finite linear-Gaussian filter reweights laws multiplicatively by how well each explains the latest observation. A mixture of experts over Kalman layers would, so the specific advance is that the mixture's prior is a learned, non-reversible chain.
- **Against Hopfield:** isolated attractors in the carried latent come from switching among estimated affine laws (Prop. 8(a)), and one law can be bistable under habit feedback (8(b)).
- **Against predictive coding and active inference:** the per-law solve is planning as inference, scored under belief, not under preference.
- **Not represented:** additive composition on shared coordinates. CE3 defers this to CE1, and its item drops into CE1 as a payload.

### 4.5 Objections and repairs

**S1 (serious): §7's statement of the online relatives is incorrect for switch posteriors, and the sampled online ancestor of the whole construction is uncited.** Jilkov and Li (2004) hold an online posterior over the switch matrix of an IMM. Particle learning (Carvalho et al. 2010) holds online conjugate posteriors over regime parameters in switching and mixture models.

*Repair:*
- Cite both.
- Correct the sentence.
- Restate claim 1 as "deterministic online conjugate posteriors on laws **and** continuous-time switch rates with ages, in a content-addressed bank with recruitment and canonical forgetting".
- Derive the one separation from particle learning that matters here. With deterministic projections, the training loss is differentiable end to end through the tick (§5), whereas particle learning's resampling breaks the gradient. That is what lets the outer loss learn the lift and keys. Say so.

**m1: the NB horizon is the multi-scale successor representation.** *Repair:* cite Momennejad–Howard and Fedus et al. Keep the claim that one integer algebra serves gaps, horizons, covariance and evidence.

**m2: canonical forgetting belongs to the directional-forgetting family.** *Repair:* cite Kulhavý and Cao–Schwartz. Claim Prop. 3 (invariance of canonical directions under tempering) as the reason to freeze, which they lack.

**m3: Lemma 0's proof is the scalar PGF plus the holomorphic functional calculus,** and it is correct. CE3's statement that the family "has no exact delays, a structural choice" should also say what it costs against the delay-line and Laplace-transform memories of timing (Shankar and Howard's scale-invariant timeline; prior reading). Those represent "how long ago" sharply at every scale. *Repair:* one sentence. A read sharper than Poisson needs a different subordinator, so this is a stated limit on CE3's horizon reads, not a defect.

---

## 5. CE4: estimated transport as the latent of an item

### 5.1 Strongest form

Per head, a small bank of items. Each item is a transport state G_j in the parabolic group (key frame, value frame, content). Every stretch of experience acts on G_j by right multiplication with:
- a rotation driven by spatial increments and areas (reversible) and by time (not reversible);
- the exact flow of a floored write-and-erase driven by warped time and path length (unsigned).

Each item carries a matrix-normal posterior over the **lived half of its own connection**. The posterior is written by a Kalman step whose precision is an exact Kronecker sum (degree one in the weights), and it is forgotten by congruence in the evidence's metric.

Items compete by marginal predictive likelihood, including their epistemic variance. There is no state mixing, so an out-weighted reading is still transported by its own law and returns current. A fork shares the present and differs only in law.

The self-read has two parts:
- an inversion over her own laws;
- a counterfactual transport of her present state by his recent movement.

The act intervenes on the base path.

At its strongest, CE4 is the only design whose state composes transformations, now with competing laws of composition, each with earned certainty.

### 5.2 Prior work, read this round

**EFLA and Gated DeltaNet-2 (CCD2 S1, checked).** CE4 read both in the original. It drops CD4's claim 3, shows EFLA to be the unfloored rank-one corner (C6), and shows Gated DeltaNet-2's erase can expand (C7: 1.148). Both are correct as far as the abstracts I saw allow me to check. CCD2 S1 is answered.

**Action-driven group transport of a latent in neuroscience (missed).**
- Gao, Xie, Wei, Zhu and Wu (NeurIPS 2021, arXiv 2006.10259, confirmed abstract) represent self-position as a vector acted on by self-motion through a transformation. They show that path integration requires a **group representation**, and that in the linear case the transformations form a matrix Lie group of rotations.
- The Tolman–Eichenbaum Machine (Whittington et al., Cell 2020, confirmed record) factorises structural knowledge, carried by action-dependent transitions of an entorhinal code, from sensory content bound to it in a hippocampal memory.
- Whittington, Warren and Behrens (ICLR 2022, arXiv 2112.04035, confirmed abstract) show a transformer with recurrent position encodings is mathematically related to that model.
- This is the neuroscience lineage of CD4 and CE4's frames: "rotation of addressing frames driven by the odd part of the path, content bound to the frames". Neither CD4 nor CE4 cites it. It is the strongest prior on the frame half, and it is also the theory basis Principle 5 asks for.

**Banks of separate memories.** Mixture-of-Memories (§2.2) routes tokens to several linear memories. CE4's bank differs: its members are hypotheses about the **law** of composition, competing by marginal likelihood, never mixed. The non-interacting multiple-model bank (Magill 1965) is correctly cited. Forking from the present is the branching step of multiple-hypothesis tracking and of particle splitting (prior reading), applied to laws.

**Standard parts, correctly marked by CE4 as not new:**
- the exact inverse of a sum of two Kronecker products through generalised eigenbases (EKFAC's device);
- the first-order Trotter bound;
- dual control;
- the delta method.

### 5.3 What survives

1. **A bank of posteriors over lived 1-forms,** each the law of its own transported state, with forks that share the present and no state mixing. A returning item comes back up to date under its own law (Prop. M (ii)).
   - TEM and the grid-cell models learn their transition maps by gradient, offline, with no posterior and one law.
   - MoM has no laws.
   - Lie-SSMs and the holonomy cluster have no lived half.
   - It survives.
2. **Earned precision for a Kronecker posterior over a law** (Prop. E with the exact trace residual (c), and G′ valid for every choice of directions). The residual identity in E(c) is a useful monitor that I did not find in the K-FAC literature.
3. **The three-class split with P1 and P2′:** retrace restores spatial addressing, modulo what time drove. As a statement about which part of an affective state is reversible, it has no neighbour in either the ML or the neuroscience lineage.
4. **The holonomy-variance split** into within-law and which-law parts (P7′). It is total variance. Its use as a read is new.

**Narrowed:** "order by non-commuting frames driven by movement" is the group-representation path-integration idea. What is CE4's own is that the path is a path through her multimodal feature space, not physical self-motion, and that the connection has a lived posterior half.

### 5.4 Expressivity

- **The strongest state-tracking class of the round** (non-solvable groups in SO(n), n ≥ 3, with the readout caps stated in §5.3). The bank adds hypotheses, not group-theoretic power, as CE4 says.
- **Against attention:** composition, not averaging. No verbatim recall.
- **Against SSMs and the delta rule:** contains the first-order layers as corners (§5.2 table, now honest about limits).
- **Against TEM:** TEM binds content to frames by Hebbian conjunctive memory and retrieves it by attention-like recall. CE4 writes content by a floored flow and has no retrieval of an old binding at a revisited frame. Retrace restores the frame, but content is not looked up by it. This is the main expressive gap that the neuroscience lineage shows, and it marks where a join would help (§9.3).
- **Against CE1–CE3:** multimodality only over laws (F2). Two contents under one law need a content bank.

### 5.5 Objections and repairs

**S1 (serious): the frame half has a direct neuroscience ancestor that is uncited.** Group-representation path integration (Gao et al. 2021) and the factorisation of action-driven structure from bound content (TEM, with its transformer link) are the closest prior work to transported frames carrying content. They also give the theory basis that Principle 5 requires.

*Repair:*
- Cite Gao et al., Whittington et al. 2020 and Whittington, Warren and Behrens 2022.
- State the differences:
  - the driving path is her multimodal experience, not self-motion;
  - the transport has a lived posterior half;
  - the content side is an unsigned flow, forced by P1, not a Hebbian conjunctive store.
- Then derive the one thing TEM's conjunctive store does that CE4 cannot: retrieving content at a frame revisited after an excursion. Say whether a read of B through a key indexed by the restored frame (P2′) would give it, and at what cost to P3.

**m1: Mixture-of-Memories is the ML neighbour of the bank.** *Repair:* cite it, and state the difference (laws against contents; likelihood competition against a learned router; no mixing).

**m2: forking from the present is MHT branching or particle splitting, applied to laws.** *Repair:* cite once. The fork rule's trained threshold (straight-through or score function) is the design's own.

**m3: the act's bank form is η = 1 in CE6's family** (§9.6). π(a) ∝ q Σ_j r_j e^{−cost_j(a)} weights each law by how well the act would work under it. *Repair:* either adopt CE6's expectation (Σ_j r_j cost_j inside one exponential) or state the optimism as chosen. Commitment by first drawing an item does not require η = 1. Drawing the item ∝ r_j Z_j is CE6's tilt over options only if the items are her options, and they are not: they are hypotheses about the world.

---

## 6. CE5: a Poisson multi-Bernoulli filter of causes

### 6.1 Strongest form

Her state is a random finite set of causes in the conjugate form of multi-object filtering:
- a **Poisson part** of untracked causes (Gaussian modes with mass and provenance);
- **labelled Bernoulli components** of tracked causes. Each has an existence probability, a small Gaussian mixture density (so "one cause in one of two places" is one Bernoulli), Gamma frailties on two clocks and a volatility.

Blocks compose additively, as CD1's heads. Between arrivals:
- each mode relaxes by an exact OU moment map toward a well of a learned **resting landscape**;
- mass moves between wells by a non-reversible chain with conjugate rows;
- untracked amount relaxes toward the resting count;
- tracked causes lose existence by Lomax survival, and ending **returns their mass to the untracked part with their label as provenance**.

An arrival is a tempered TOMB/P update with merged measurements. Births come from untracked mass, and the return of a dormant cause competes with an anonymous birth.

One function Φ̃ (count + shape + exclusivity), closed form on the run state, is non-increasing along every silent part, the non-reversible chain included. The act intervenes on the landscape's input terms and reads the body intensively, so it cannot buy relief by holding less.

At its strongest, CE5 is the most general state of the round, and it contains CD1, CD5, the Kalman filter and an HMM as stated limits (§4).

### 6.2 Prior work, read this round

**PMBM, TOMB/P, merged measurements, GM-PHD and labelled RFS** are correctly cited, with what each gives.

**Relative entropy to the invariant law is a Lyapunov function for every Markov semigroup,** reversible or not. This is the H-theorem for master equations (Schnakenberg 1976; prior reading; in information theory, the monotonicity of relative entropy under a Markov channel). CE5 states this itself in Prop. 1's F2 argument, but then claims "order is inside the Lyapunov statement" as new item 1. The F2 part is a known fact applied to well masses.

**Hybrid Poisson/multi-Bernoulli recycling** (Williams, Fusion 2012; prior reading, cited by CE5) moves low-existence Bernoullis into the Poisson part. CE5's "ending is transfer back to untracked mass" is recycling. Keeping the **label as provenance**, and scoring a later birth as the **return of that label**, is not part of recycling.

**b(r) = KL(Bernoulli(r) ‖ Poisson(r)) = r + (1 − r)log(1 − r)** is one line of algebra. The PHD is the KL-best Poisson approximation of a multi-object density (Mahler 2003; prior reading). Prop. 2's identification of b(r) as the exact gap between the two, over labelled splits, is CE5's. I did not find it stated as such.

**Kuntz–Lim–Johansen and the Neal–Hinton view** are cited and conceded (CCD2 S1 answered). Lambert et al.'s Bures–Wasserstein flow is correctly credited for (F1).

**Landscape births in tracking.** PMBM's undetected Poisson intensity is a **sensor-and-birth model**, designed or adapted from measurements (Ristic–Clark–Vo; CCD2). No tracking filter I know uses its own motion model's resting population as the undetected intensity.

### 6.3 What survives

1. **The undetected part of a multi-object filter as the agent's own resting landscape:**
   - births from it;
   - no double counting as a stationary point (Prop. 3);
   - ending as transfer back into it, with provenance, so that dormancy, return and birth are one move.
   No tracking filter and no ML memory I found has this. It is the most original idea of the round (§11).
2. **Φ̃ as a Lyapunov function on the state that is run,** with b(r) as the exact price of exclusivity over the PHD (Prop. 2) and the slow manifold of amount (Prop. 4). The H-theorem for the count term is classical. Assembling count, shape and exclusivity on Gaussian modes, together with descent under merges, transfers and Armijo-accepted plasticity, is not.
3. **The lag–evidence identity, now exact on Gaussian modes** (Prop. 7). It survives as last round.
4. **An act with no route to mass or existence** (Prop. 6(c)). This is the cleanest structural answer to CCD3's E3 in the round.

**Narrowed:** "order inside the Lyapunov function" is the H-theorem. What is new is that the line's order now lives where a Lyapunov function can see it. CD5's continuous non-gradient drift could not be seen that way.

### 6.4 Expressivity

- **Against attention:** at detection 1 with no births, the association weights are a softmax over held causes with a null key and a clutter key. That is attention with a sink that means something.
- **Against SSMs:** contains the continuous–discrete Kalman filter (one Bernoulli, one well).
- **Against memory networks, NTM and DNC:** allocation is a birth from untracked mass, erase is missed detection, and ending is dormancy with provenance.
- **Against Hopfield and EBMs:** the resting intensity is an energy landscape whose geometry is written by descent of the same function the state descends.
- **Against CE1:**
  - CE5 holds **amount** (an uncertain number of causes) and exclusivity at once. CE1 holds at most one cause per head.
  - CE1 holds order between **items** per head. CE5 holds order only between **wells** (coarse).
  - The join gives Bernoulli labels CE1's per-head chains (§9.4).
- **Not represented:** correlations between existences (TOMB/P drops them; F1), order finer than wells, multiplicative interaction.

### 6.5 Objections and repairs

**S1 (serious): novelty item 1 claims as new a classical fact and an existing filter step.**
- "Order inside the Lyapunov statement" is the H-theorem: relative entropy to the invariant law decreases under any Markov semigroup.
- "Ending as transfer to untracked mass" is Williams's recycling.

*Repair:*
- Cite the H-theorem (Schnakenberg; Cover–Thomas) and recycling.
- Restate item 1 as: "a Lyapunov function of the PMB **run state**, whose exclusivity term b(r) is the exact gap to the PHD (Prop. 2), and whose count term is referenced to the stationary law of a learned non-reversible chain, which is what lets order and stability coexist where CD5's continuous drift could not".
- Restate item 2 so that provenance and return-by-label, not the transfer, are the claim.

**m1: b(r) as KL(Bernoulli ‖ Poisson) is elementary.** Prop. 2's minimisation over labelled splits is what is new. *Repair:* say so in one line.

**m2: the field is tracking again.** CE5 is the third consecutive design built on random finite sets. CF is a widening round (§12). *Repair:* none inside CE5. In CF this line should be deepened only in the join slot.

**m3: the well chain's barrier prior** (Kramers between Gaussian wells) and its input loadings η are learned row by row from **tracked** transitions only. That is the right adjustment set, but it is CE3's and CE6's argument (sequential ignorability) under another name. *Repair:* cite CE6 Prop. 4 (or Robins's sequential ignorability) for §6.3's argument, so the three designs carry one argument, not three.

---

## 7. CE6: intervene, do not condition

### 7.1 Strongest form

A derivation that adds no state. For any member of the family (a filter with a predict under a law of change that takes her command as input, and an update):
- **the act is a predict, not an update.** A candidate command replaces her habitual command mechanism for a committed stretch, held for an Exp(λ_c) time and then returned to habit. It is scored by the expected need cost of her body under the normalised occupation of that interventional prediction. It is drawn from her habit tilted by exp(−score).
- **every coordinate computed from her own state is cut** from every likelihood about causes. It enters the law as an input and the habit as a target.

The derivations:
- exact satiation and zero pull without effect (Prop. 1);
- the evidential bias as a covariance identity, and the optimism of control as inference as a Jensen gap (Prop. 2);
- the cut as the exact posterior of the correct self-model (Prop. 3);
- identification from lived commands, with the offline self-model confounded by other people's states (Prop. 4);
- a pull bound independent of leverage (Prop. 5);
- closed-loop invariants, the echo loop, and soft policy improvement (Prop. 6);
- the degeneracy of one-tick interventions (Prop. 7).

An exact split against expected free energy shows EFE = 𝒥 − I_π + const, so EFE does not vanish at satiation.

At its strongest, CE6 is the round's single most clarifying contribution. It places every act of round CD in one two-parameter family and says exactly what was wrong with each.

### 7.2 Prior work, read this round

**The cut's lineage in neuroscience (missed).**
- The **reafference principle** (von Holst and Mittelstaedt 1950) and **corollary discharge** (Sperry 1950) hold that the nervous system cancels the sensory consequences of its own commands by an efference copy, so that self-produced input is not taken as news about the world. The cerebellar forward-model account of why one cannot tickle oneself (Blakemore, Wolpert and Frith 1998) is the computational form. All prior reading.
- In active inference itself, **sensory attenuation** (Brown, Adams, Parees, Edwards and Friston, Cognitive Processing 14(4):411–427, 2013, confirmed record and abstract summary) is "the Bayes-optimal withdrawal of precise sensory evidence during movement". It is derived because a precise reading of one's own movement would prevent the movement. The paper ties failures of attenuation to delusion in schizophrenia.
- CE6's K6 "echo loop" (belief from 0.6 to 1 − 10⁻⁶ in 20 silent ticks without the cut) is the same structural point seen from the other side: self-generated evidence confirms the belief that generated it.
- CE6 §5.1 item 5 says active inference "can be evidential" in its continuous forms. That is true of the bare scheme, but active inference's own repair is attenuation, and it is uncited.

**The degeneracy of single-tick actions (missed).**
- Tallec, Blier and Ollivier (ICML 2019, confirmed record) prove that the effect of each individual action vanishes as the time step δt → 0. In their words there is "no continuous-time Q-function" (Q → V). They repair it with Baird's (1994) advantage updating.
- CE6's Prop. 7(b) (a one-tick intervention's pull is O(h) and vanishes in the continuous limit) is the same fact for an interventional score.

**Committed actions with exponential termination.** CE6's (O) is the discounted occupation of "hold u until an Exp(λ_c) time, then follow habit". In RL this is an option (Sutton, Precup and Singh 1999; prior reading) with a constant termination rate and the habit as the policy over the remainder. Its value is the semi-MDP resolvent. Action repetition as a remedy for small time steps is also standard (dynamic frame skip, Lakshminarayanan et al. 2017; temporally extended exploration; prior reading).

**Standard parts.**
- The (κ, η) placement uses Jeffrey's, Lewis's and Gibbard–Harper's decision theories (cited), Levine's control-as-inference optimism (cited) and Jacobson–Whittle risk sensitivity (cited).
- Prop. 2(a)'s identity E[ℓV]/E[ℓ] − E[V] = Cov(ℓ, V)/E[ℓ] is one line.
- Prop. 5(a)'s bound is σ/(1 + σ²) ≤ ½.
- The G-split is the known risk-plus-ambiguity, or extrinsic-plus-epistemic, reading of EFE (Friston et al. 2015, prior reading; Millidge, Tschantz and Buckley 2021, cited), specialised to a Gaussian preference.
- The confounded self-model from offline data is causal confusion in imitation learning (de Haan, Jayaraman and Levine 2019; prior reading), which sits beside Ortega et al.'s self-delusions (cited).

### 7.3 What survives

1. **The family-wide definition and placement.** Every act in round CD is a point of S_{κ,η}, and CE6 says which point each one is. This is new to the line, and in this form I found it nowhere. Decision theory has the κ axis and control-as-inference has the η axis. Neither places concrete filter acts on both.
2. **The evidential defect read as a self-model confounded by other people's data,** with the cut as the exact posterior of the correct self-model (Prop. 3(c)–(d), Prop. 4(c)). Ortega et al. and de Haan et al. state the phenomenon. CE6 gives its size (the covariance) in a filter whose habit block was learned on recorded listeners, and gives a structural prior (zero-mean u-columns except the plant) that keeps the first acts unconfounded. That is specific to this project's data situation, and it survives.
3. **The cut defined by a rule that names no channel** ("a coordinate is cut iff it is computed from her state"). The rule is the reafference principle stated as a graphical-model cut. Its use to separate her face (cut) from his face (perceived) in one state, and to explain why the self-read stays legitimate, is CE6's.
4. **EFE does not vanish at satiation** (G-split item 2), set against Principle 6. The decomposition is known. Its use as a criterion that rules out EFE as this engine's act, and the statement that any curiosity term must carry its own satiable precision, is a useful result for the project.
5. **Uniformity in u over Y** as the obligation on members (Prop. 6(a)). It is a small point, and the right one.

**Narrowed:**
- Prop. 7 (Tallec–Blier–Ollivier) and (O) (an option with constant termination);
- the pull bound and covariance identity (elementary);
- the echo loop (the converse face of sensory attenuation).

### 7.4 Expressivity

CE6 adds no state. Its expressive claim is that no standard sequence operation separates an input from evidence: "a token is a token". That is correct for attention, SSMs, fast weights, memory networks and Hopfield networks as usually trained. It is the sequence-model form of Ortega et al.'s point. Two caveats:
- **Decision Transformer-style models and action-conditioned world models** (Dreamer, RSSM) do take actions as inputs to the transition, not as observations. The family's distinctive part is the cut **plus** belief-averaged expected cost **plus** exact satiation. The input/evidence split alone is not distinctive.
- **Active inference** has the split through B(u) and its attenuation.

### 7.5 Objections and repairs

**S1 (serious): the cut, and the self-confirming loop it prevents, have a neuroscience lineage and an active-inference repair that are uncited.**
- The reafference principle and corollary discharge (von Holst and Mittelstaedt 1950; Sperry 1950), with the forward-model account (Blakemore, Wolpert and Frith 1998).
- Sensory attenuation in active inference (Brown et al. 2013), which is derived because precise self-generated evidence defeats action.
- §5.1 item 5 presents active inference as possibly evidential without its own repair.

*Repair:*
- Cite all four.
- State the relation precisely:
  - attenuation is a **graded, state-dependent precision** on self-generated input, learned and lowered during movement;
  - the cut is the **zero-precision limit**, justified by Prop. 3 as exact under the correct self-model;
  - Prop. 6(b)'s echo loop is attenuation's failure case.
- Then say what the graded version would add. Facial feedback (her own face informing her state) is a hypothesis Principle 3's mimicry may need, and the cut forbids it as evidence about causes, while it may still enter as an input. Name where a graded attenuation would sit (the per-block ω), and leave the choice open.

**S2 (serious): Prop. 7 and the commitment occupation (O) are presented as found here, but both are known in RL.**
- The vanishing of single-step action effects as δt → 0 is Tallec, Blier and Ollivier (2019; Baird 1994).
- A held command with exponential termination followed by a default policy is an option with constant termination (Sutton, Precup and Singh 1999), whose discounted occupation is (O).

*Repair:*
- Cite both.
- Restate §0.1's "not raised by the critics, found here (i)" as a known fact imported.
- Claim only the calibration of λ_c by her own realised hold times (Prop. 7(c)), which is a self-prediction and not an outcome objective, and its harmlessness to the pull bound.

**m1: the G-split is the known risk/ambiguity reading of EFE.** *Repair:* cite Friston et al. 2015 beside Millidge et al. 2021. Claim the satiation criterion (item 4 of §7.3), not the split.

**m2: causal confusion in imitation learning** (de Haan, Jayaraman and Levine 2019) is the offline-data form of Prop. 4(c). *Repair:* cite it beside Ortega et al.

**m3: §3's specialisations to CE1 and CE4 are wrong about the parameter η** (§9.6). CE6 specialised CE1–CE5 from their slot descriptions without seeing them. CE1's and CE4's acts as written are η = 1. *Repair:* none in CE6, which could not see them. The join slot (§12, CF6) must set η = 0 across the family, or state the optimism as chosen.

---

## 8. Expressivity of the round, against the standard operations

| Operation | What the joined family (CE1 host, CE3/CE4 payload, CE2 clock, CE6 act) does that it cannot | What it does that the family cannot |
|---|---|---|
| Softmax attention | a predicted, ordered prior over which content applies next; joint additive explanations; existence; elapsed time as a shared posterior | verbatim recall of any past token; unbounded context; parallel training without frozen supports |
| Linear attention, GLA, DeltaNet, Mamba-2, MoM | competing hypotheses with posteriors; order; additivity across heads; earned certainty; composition (CE4) | scale; trained throughput |
| S4, Mamba | random, shared, posterior time changes (CE2); laws estimated from lived transitions (CE3) | long-range exact convolutional memory at fixed cost |
| Fast weights, TTT, Titans | posteriors over the written law (CE3, CE4), forgetting that never adds certainty | gradient-written nonlinear memories |
| Memory networks, NTM, DNC | allocation as birth from untracked mass and erase as missed detection (CE5); order as a tested posterior | addressable verbatim storage |
| Hopfield networks | attractors from switching among estimated laws (CE3 Prop. 8); a landscape written by descent of the state's own Lyapunov function (CE5) | content-addressable completion of arbitrary stored patterns |
| Predictive coding, active inference | exact satiation of the act; zero pull without learned effect; the cut as exact (CE6) | an epistemic drive (CE6 leaves it to a satiable precision not yet written) |
| Cognitive-map models (TEM, CSCG) | posterior order and dwell; additivity; lived-law posteriors | content retrieval at a revisited frame (TEM); higher-order order via clones (CSCG) |

The last row is new this round. It is the reason for CF slot 2.

---

## 9. Joins and special cases

### 9.1 CE3 and CE4 are payloads of CE1

- CE3 states that its item drops into CE1's heads unchanged, as a law in place of a content block.
- CE4 states that any host chain can replace its sticky T, and it supplies per-item predictive likelihoods.
- So CE1 is the **host**. CE1's content item, CE3's MNIW law and CE4's transport are three **payloads** of one bank.
- The rows must agree. CE1 uses Beta loadings on addressability. CE3 uses separate Gamma opportunity rates per pair, which is the additive form that CE1's Prop. 5(b) shows overcertifies. This is the one place the two designs differ in the shared chain. CE1's form should win, on CE1's own Prop. 5(b).

### 9.2 CE2 hosts all members

- CE1 §4.10 writes the interface explicitly.
- CE5 §2.7 requires only a nonnegative time change.
- CE3's integer Gamma–Poisson clocks are CE2's discrete subordination (§3.1 of CE2) with loading λ = 0 and ψ̄(s) = s.
- CE4's warped time c_θ is a deterministic time change. CE2 would make it random and shared.
- CE6 Prop. 6(a) and CE2's H1 meet in one obligation: the host contract must hold uniformly in her command over Y.

### 9.3 CE4 × CE1: content hypotheses whose latent is a transport

CE4 F2 and CCD2 §8.5 name the same join: CE1 items whose latent is a CE4 state. The neuroscience lineage (§5.2) suggests a cheaper form: CE4's frames as the **key** of CE1's items, so that a content item is addressed by the frame in which it was written (TEM's binding). That is CF slot 2's question.

### 9.4 CE5 ⊇ CD1, and CE5 × CE1

- CE5 §4: no Poisson part, one mode per Bernoulli, wells equal to birth priors gives CD1's bank.
- CE1 adds per-head chains over items. CE5 has a chain over wells.
- The join gives each block's Bernoulli labels a CE1 row (order among tracked causes) while keeping the well chain for untracked mass. CE1's "one cause per head" then becomes "at most one tracked cause per block per item", which CE5's PMB already enforces, with amount held separately.
- This is the most general state the line has.

### 9.5 CE3's restricted M_0 is CE6's Prop. 4 structural consequence

Both designers derived independently that the innate law's command columns must be zero-mean except for her own plant, because offline estimates are confounded. Two independent derivations of one structural choice strengthen it. It should be adopted across the family.

### 9.6 The family's acts on CE6's (κ, η) axes

| Act | κ (evidential) | η (risk) | Note |
|---|---|---|---|
| CE1 (Act) need term | 0 | **1** | −log Σ_J ω_J(u) Π_k 𝒩(·)^{g_k}: a log-expectation of e^{−cost} over tuples |
| CE3 (Act) | 0 | 0 | ER = Σ_i r_i Σ_m log 𝒩(·): an expected cost under belief |
| CE4 (2.14) | 0 | **1** over items | π(a) ∝ q Σ_j r_j e^{−cost_j(a)} |
| CE5 𝒮 | 0 | 0 | expected squared deficit on the do-copy |
| CE6 (J) | 0 | 0 | — |

By CE6's Prop. 2(b), CE1 and CE4 are optimistic about which world holds. That is the control-as-inference tilt that CCD3 asked to remove in CD2. Both are easily repaired (one log moved outside a sum).

---

## 10. Sources

**Confirmed this round (abstract, record or summary page):**
- Jilkov, V. P. and Li, X. R., Online Bayesian estimation of transition probabilities for Markovian jump systems, IEEE TSP 52(6):1620–1630, 2004 (abstract via dblp/XJTU record).
- Orguner, U. and Demirekler, M., An online sequential algorithm for the estimation of transition probabilities for jump Markov linear systems, Automatica 42(10):1735–1744, 2006 (abstract).
- Rao, V. and Teh, Y. W., Fast MCMC sampling for Markov jump processes and extensions, arXiv 1208.4818, §3.4 (Gamma exit and Dirichlet jump priors, following Fearnhead and Sherlock 2006); CTBN learning, arXiv 1212.2498.
- Du, Sun, Lan, Hu and Cheng, MoM: Linear sequence modeling with Mixture-of-Memories, arXiv 2502.13685 (ICLR 2026).
- Wilson, R. C., Nassar, M. R. and Gold, J. I., Bayesian online learning of the hazard rate in change-point problems, Neural Computation 22(9):2452–2476, 2010.
- Killeen, P. R. and Fetterman, J. G., A behavioral theory of timing, Psychological Review 95(2):274–295, 1988 (record; the pacemaker-rate reading from secondary summaries).
- Carvalho, Johannes, Lopes and Polson, Particle learning and smoothing, Statistical Science 25(1):88–106, 2010.
- Gao, Xie, Wei, Zhu and Wu, On path integration of grid cells: group representation and isotropic scaling, NeurIPS 2021, arXiv 2006.10259.
- Whittington et al., The Tolman–Eichenbaum Machine, Cell 2020 (PMC7707106 record); Whittington, Warren and Behrens, Relating transformers to models and neural representations of the hippocampal formation, ICLR 2022, arXiv 2112.04035.
- Dedieu et al., Learning higher-order sequential structure with cloned HMMs, arXiv 1905.00507; George et al., Clone-structured graph representations enable flexible learning and vicarious evaluation of cognitive maps, Nat. Commun. 2021 (record).
- Brown, Adams, Parees, Edwards and Friston, Active inference, sensory attenuation and illusions, Cognitive Processing 14(4):411–427, 2013 (record and summary).
- Tallec, Blier and Ollivier, Making deep Q-learning methods robust to time discretization, ICML 2019, PMLR 97:6096–6104.
- For CF: Littman, Sutton and Singh, Predictive representations of state, NIPS 2001; Smithe, Bayesian updates compose optically, arXiv 2006.01631, and Compositional active inference I, arXiv 2109.04461; Hansen and Ghrist, Opinion dynamics on discourse sheaves, arXiv 2005.12798; Bodnar et al., Neural sheaf diffusion, arXiv 2202.04579; Wang and Busemeyer's quantum question-order model (Topics in Cognitive Science 5, 2013; records and secondary summaries).

**From prior reading, not re-checked:**
- Fearnhead and Sherlock 2006; Nodelman, Shelton and Koller (CTBNs); Schnakenberg 1976; Cover and Thomas.
- Treisman 1963; Gibbon (scalar expectancy theory); Church and Broadbent; Doob (integrated stationary processes).
- Momennejad and Howard 2018; Fedus et al. 2019; Shankar and Howard (scale-invariant timeline); Kulhavý 1987; Cao and Schwartz 2000.
- Williams 2012 (hybrid Poisson/MB recycling); Mahler 2003.
- von Holst and Mittelstaedt 1950; Sperry 1950; Blakemore, Wolpert and Frith 1998.
- Sutton, Precup and Singh 1999 (options); Baird 1994; Lakshminarayanan et al. 2017; de Haan, Jayaraman and Levine 2019; Friston et al. 2015 (epistemic value).
- Jaeger 2000 (observable operator models); Hsu, Kakade and Zhang 2012 (spectral HMM learning); Boots, Siddiqi and Gordon 2011 (Hilbert-space PSRs; not found by my search, cite with care); Capucci, Gavranović, Hedges and Rischel 2021 (categorical cybernetics; not found by my search, cite with care); Fong, Spivak and Tuyéras 2019; Busemeyer and Bruza 2012.
- Designers' own confirmed sources (EFLA and Gated DeltaNet-2 in CE4; Calvet–Fisher, BN–S and Adams–MacKay in CE2; recurrent explicit-duration SLDS in CE3; Friston et al. 2017, Ortega et al. 2021 and Meek–Glymour in CE6; iFHMM and IFDM in CE1) are taken as they report them.

---

## 11. Picks

**Most original: CE5.**
- Multi-object filtering has had an undetected Poisson part for a decade, but always as a sensor and birth model.
- Reading it as the agent's **own resting landscape** makes three things one move: births, dormancy and return. A cause that ends goes back into the population it came from, keeps its name, and can be recognised again by evidence.
- Putting b(r) and the count term on a Lyapunov function of what is actually run makes exclusivity and order costs that stability can see.
- Its ingredients are all published (PMBM, recycling, the H-theorem, Gaussian VI flows). The construction is not, and no ML memory or cognitive model I found holds amount, exclusivity and identity this way.

**Boldest: CE4.**
- It keeps a bank of competing **laws of composition**, each transporting its own copy of her state every tick. A returning reading therefore comes back up to date, and certainty is earned per law.
- It rebuilt CD4's algebra after the time-parity failure (P2′), and stated the Trotter-bounded return honestly.
- The neuroscience ancestor of its frames (§5.2) makes it more grounded, not less bold. Nothing in TEM or the grid-cell models has a lived posterior over the transport.

**Runner-up on both:** CE6. It is the clearest and most useful document of the round. Its originality is in placement and diagnosis, not in a new mechanism.

---

## 12. Strongest operations, and slots for round CF

**Strongest operations.**
- **(a) The joined item bank:** CE1 host, CE3 or CE4 payload, CE2 time law, CE6 act and cut, with CE1's row form. Its novelty is a conjunction, and every part now has its ancestor cited or named here.
- **(b) CE5's PMB state,** which contains (a)'s CD1 core and adds amount, exclusivity, births and a run-state Lyapunov function.

**Fields used so far** (per the brief): attention, dynamical systems, Bayesian evidence and clocks, optimal transport, operator theory, path algebra, nonequilibrium physics, multi-target tracking and random finite sets, causal decision theory. Slots 1–5 below start from fields outside that list. Slot 6 deepens.

| Slot | Kind | Field and primary references | Content and obligations |
|---|---|---|---|
| **CF1** | widen | **Predictive state representations and observable operator models.** Littman, Sutton and Singh (NIPS 2001); Jaeger (Neural Comput. 2000, OOMs); Hsu, Kakade and Zhang (JCSS 2012, spectral learning); Boots, Siddiqi and Gordon (UAI 2011, Hilbert-space PSRs) | **State as action-conditioned predictions of observable futures, with no latent causes at all.** The act is causal by construction, because tests are conditioned on her actions. Learning is spectral (a method of moments), which suits little data. A weighted-automaton form relates it to linear attention. Must derive: what a PSR state represents that the item bank's latent causes cannot, and the reverse; how satiation and the cut look when there is no latent; how needs select tests (need-conditioned queries over futures) |
| **CF2** | widen | **Hippocampal cognitive-map models.** Whittington et al. (Cell 2020, TEM); Whittington, Warren and Behrens (ICLR 2022); George et al. (Nat. Commun. 2021, CSCG); Dedieu et al. (2019, cloned HMMs); Gao et al. (NeurIPS 2021); Stachenfeld, Botvinick and Gershman (Nat. Neurosci. 2017, SR) | **Structure factorised from content: an action-driven code of "where in experience she is" bound to sensory content, and clones for higher-order order.** Must start from the neuroscience, not from the family. Must say what conjunctive binding and recall at a revisited structural state add over CE4's transport and CE1's items, and derive the relation to attention (TEM-t) |
| **CF3** | widen | **Compositional systems theory and categorical cybernetics.** Smithe (arXiv 2006.01631; 2109.04461, Bayesian lenses and statistical games); Fong, Spivak and Tuyéras (LICS 2019, backprop as functor); Capucci, Gavranović, Hedges and Rischel (2021, categorical cybernetics, to be checked) | **One operation as a lens:** a forward map (predict, act) and a backward map (update) that compose. CE6's intervention/conditioning split is the forward/backward split of an optic. Must address the brief's open problem of **two agents as one dyadic system**: her lens composed with her model of his. Must say what composition gives that one monolithic filter does not, and the laws that exact Bayesian lenses fail (Smithe 2109.04461) |
| **CF4** | widen | **Cellular sheaves and sheaf diffusion.** Hansen and Ghrist (J. Appl. Comput. Topol. 2019; arXiv 2005.12798, opinion dynamics on discourse sheaves); Bodnar et al. (NeurIPS 2022, neural sheaf diffusion) | **Needs and states structured over people, relationships, episodes and topics** (the brief's demand) as sections of a learned sheaf over a graph. Each node has its own state space, each relation its own discourse space, and dynamics drive toward local consistency. Must give the expressivity against GNNs and attention (sheaf Laplacians separate what diffusion on a trivial sheaf cannot), and say how lived evidence writes the restriction maps |
| **CF5** | widen (bold) | **Quantum probability in cognition.** Busemeyer and Bruza (2012); Wang and Busemeyer (Top. Cogn. Sci. 2013, QQ model); open-system (Lindblad) dynamics for state change between measurements | **A density-operator state in which judgments are measurements that change the state** (Lüders or general instruments). Order effects and ambivalence are native: incompatible readings that do not have joint probabilities. Must state what a classical mixture of the item bank cannot represent (the QQ identity is a testable constraint), how learning writes the operators, and how needs select measurements. Its weak points must be named in the slot (critiques of quantum-like models of the conjunction fallacy, arXiv 1606.03430). An alternative for this slot, if the operator prefers a less speculative widening: **rate–distortion and efficient coding of memory** (Sims 2016; Still 2014; Bialek, Nemenman and Tishby 2001) |
| **CF6** | deepen | **The joined family, reconciled** (§9) | CE1's host with CE3 and CE4 payloads, CE2's clock, CE6's act at η = 0 everywhere, CE1's Beta-loaded rows in CE3, CE5's Poisson part for untracked causes. Must cite Jilkov–Li, particle learning, the reafference and sensory-attenuation lineage, and Tallec et al. Must give one stated operation, not a list of modules |

That is five widening slots of six, above the brief's "at least half". If the operator wants only three, CF1, CF2 and CF3 carry the most for the core operation: they bear on, respectively, state without latents, structure versus content, and the dyad.

---

## 13. For the operator

- **No operator switch is decided** in this file.
- **I have no operator question from the originality angle.** One fact bears on a switch's place without deciding it. CE6's cut forbids her own face as evidence about her state. In neuroscience, the graded version (sensory attenuation) is lowered precision, not zero (§7.5 S1). Whether her own expression may inform her state (facial feedback) is a question that a later round may need to put to the operator. I note it, and decide nothing.
- **Facts the operator should know:**
  - **Online Bayesian estimation of switch matrices inside IMM filters** is a 2004 tracking result (Jilkov and Li). The line's "rows as online posteriors" is its continuous-time, content-addressed descendant.
  - **The causal act's central move**, that what she does is not evidence of what she is, is the reafference principle of 1950. Active inference's own form of it is sensory attenuation (2013). The family's version is exact and is justified by the confounding of a self-model learned from other people's data. That justification is new.
  - **Action-driven rotations of a latent code** (CE4's frames) are a current model of grid-cell path integration (NeurIPS 2021) and of the hippocampal formation's relation to transformers (ICLR 2022).
- **Repository hygiene.** I wrote nothing but this file. I downloaded nothing, ran no code, left /tmp/claude-0/cce2/ empty, and committed nothing.
