# Critic CCG2 on round CG: originality against prior work, and expressivity

Critic CCG2, round CG (deepening), 2026-12-14. Angle (00-brief.md, Critique table): originality against prior work, read in the original; what is genuinely new; expressivity against attention, SSMs, delta-rule memories, Hopfield networks, predictive coding, active inference and each field's own standard operations.

**Read first, as the brief binds.** Round CG's 00-brief.md; problem-core-operation.md; brief.md (Goal, Principles); the summary and Report 82 in report.md; CG1–CG6 in full; critic-CCF2.md (prior work already found, its picks and its CG slots).

**Method.** I checked each design's own citations against what the design says they contain, by web search for records, abstracts and, where reachable, full text. For each design's claimed novelties I searched the literature, including 2024–2026, for work that pre-empts them. Where I saw only a record or abstract, I say so. Bar-Shalom and Tse 1976 was refused to me as it was to CG2 (HTTP 403 at NBER and DTIC). No dataset or code was downloaded, no experiment was run, and nothing was written in the repository except this file. /tmp/claude-0/ccg2/ is empty.

**Grades.** *Fatal*: no repair keeps the core. *Serious*: a claimed novelty or a load-bearing statement is pre-empted or wrong as cited, so the claim must be narrowed or the design changed. *Minor*: a missing or imprecise citation, or a framing to correct, with no effect on the core.

---

## 1. Summary

| | CG1 run-stable law bank | CG2 need-metric dual act | CG3 replayed clone law bank | CG4 instrumented cone hierarchy | CG5 dyadic sheaf mixture | CG6 copied reader |
|---|---|---|---|---|---|---|
| Fatal | none | none | none | none | none | none |
| Serious / minor | 2 / 4 | 1 / 4 | 1 / 4 | 3 / 4 | 3 / 2 | 2 / 3 |
| Closest prior found this round | **Boyen and Koller 1998, 1999** (approximate filtering whose projection error stays bounded because the process contracts; weakly interacting factored subprocesses); **contraction of networks with a vector small gain** (Russo, di Bernardo and Sontag 2013; Šiljak's vector Lyapunov functions); generalised-Bayes learning rates (Grünwald's SafeBayes; Bissiri, Holmes and Walker 2016) | **Bayesian decision-theoretic design** (Raiffa and Schlaifer 1961, preposterior analysis; Chaloner and Verdinelli 1995, the linear-loss criterion tr(AΣ)); **knowledge gradient** (Frazier, Powell and Dayanik 2008); **wide-sense dual control in approximate Bayesian RL** (Klenske and Hennig, JMLR 17(127), 2016); the cautious "turn-off" (Åström and Wittenmark; Åström and Helmersson 1986) | **memoized online VB with birth, merge and delete moves on cached per-batch statistics**, scored by the exact global bound (Hughes and Sudderth, NIPS 2013; Hughes, Stephenson and Sudderth, NIPS 2015, for HDP-HMMs over stored sequences) | **multiresolution memory over a Haar tree** (Shi, Wang and Fox, ICML 2023, MultiresLayer; Willsky 2002, multiresolution Markov models; Chung, Ahn and Bengio 2017); **vector small gain in a product of metrics** (Russo, di Bernardo and Sontag 2013); **neurons using their own noise for causal estimation** (Lansdell and Kording, PLoS CB 2023); HiPPO-LegS (Gu et al. 2020) against Theorem R-b | **sheaf Laplacians are exactly block factor-width-two matrices** (Hansen and Ghrist, *Toward a spectral theory of cellular sheaves*, 2019); **two agents with one shared generative model** (Friston and Frith 2015, *A duet for one*); coupled dyadic chains (Basu, Choudhury, Clarkson and Pentland 2001, the influence model); Gottman et al. 2002 (dyadic influence equations); **topological Kalman filtering on cell complexes** (Liu et al., arXiv 2605.15955, May 2026: no sheaf, no switching) | **actions as interventions, not evidence, in sequence models** (Ortega et al., *Shaking the foundations: delusions in sequence models for interaction and control*, arXiv 2110.10819, 2021); k-ToM (Devaine, Hollard and Daunizeau 2014: log-odds states, confirmed via the VBA toolbox record); Yoshida, Dolan and Friston 2008; perspective-taking by reconfiguring one generative model (Albarracin et al., arXiv 2602.20936, Feb 2026, record) |
| What survives | the cascade for boundedness (R1: CF4's form holds for every responsibility sequence); (SG) with the label-switching counterexample and the local two-time-scale statement; the efficacy condition (Eff); the habit exponent with neutral drift named as a source; his display as a second lived input on her own actuators | caution restored beside probing in a satiable homeostatic act; the probing metric averaged over her predicted body law (not along a nominal trajectory, as in Tse–Bar-Shalom); the derived newborn (null directional pull, spread set by probing against caution); one formula for credited and valued information | replay as continuation of the awake filter's own posterior (a feasible start, so a descent for the filter actually run); re-entry into the present; the three augmenting latents that make the line's command-modulated, loaded, teleporting rows exponential-family; missing information stored per stretch and replaced with it | the typed product cone (orthant bank as prior over Lorentz transports; Prop. 1's collapse); Hildebrand's LMI after S_α plus a norm budget; IOR on every route with the typing rule "no lived route without a known excitation"; Theorem R(a, c, d) | a switching sheaf Kalman filter with a tied second section (no prior found, again, including 2025–2026); the guarded merge's non-expansiveness by matrix-fractional convexity; the three-energy ordering; the per-section cut | one box type used three times by port swaps; level 2 as her own inversion run forward with certainty earned from him only; the gain matrix (G); the reading fork and the world / recall / choice split of Claude's output |

**Round-wide findings.**

1. **The "off" form adopted by all six designs fails the mediation null criterion in a mixture model, and a satisfying alternative is already in the literature.** Every design now computes `seek.forecast`'s "off" as the randomised interventional direct effect (VanderWeele, Vansteelandt and Robins 2014). Miles (*On the causal interpretation of randomized interventional indirect effects*, arXiv 2203.00245, v4 2023) shows that the randomised interventional indirect effect can be non-zero when **no individual** has an indirect effect (the "sharp null" or "mediation null criterion"). This is not a corner case here. Her model is a mixture over configurations κ. Take one configuration in which her command moves his display but his display does not move her body, and another in which his display moves her body but her command does not move his display. No path through him exists in either, yet drawing v from its **marginal** habit law makes TE and IDE differ. CG6 D2's G = 0.8 case (rIDE ≠ TE at u = habit) shows the same mechanism. So "off removes exactly the paths through him" (CG1 Prop. J(e), CG4 Prop. 6(a), CG5 Prop. 6, CG6 Prop. N2(b)) is false in general.
   - *Repair (two options, both neutral, the operator's switch untouched).* (i) Draw the node **conditionally on the configuration path**: v from its habit law given κ, with κ propagated under do(u). Her model holds κ explicitly, so this is a computation, not an identification problem. (ii) The **separable effect** (Robins and Richardson 2010; Stensrud, Young, Didelez, Robins and Hernán, JASA 2022): split her command into the component that enters his kernels and the component that enters hers, and set only the first to its habit draw. That is CF3's edge cut, which CG6 §4.2(e) set aside as "not the neutral one". Separable effects need no cross-world quantity and satisfy the sharp null. In her own model, which has every kernel, the edge cut is well defined. Recording both forms beside the switch, with the sharp-null property stated, is the honest neutral place.
2. **Five designs each wrote a different rule for "certainty counted only from the world".** CG1 uses a scalar weight ω (λ_max form). CG2 uses a Kronecker projection κ (λ_min) plus ϱ for latent indicators. CG3 stores missing information per stretch (Cert, λ_min of observed over complete). CG4 uses observed regressors (IOR) plus an attenuated expected-regressor increment. CG5 uses Louis's identity per tick, clipped to its PSD part. All are instances of Louis 1982 and Orchard and Woodbury 1972, or of supplemented EM and linear-response VB (Meng and Rubin 1991; Giordano, Broderick and Jordan 2015, 2018). None is new as statistics. CG3's form is the general one: per-stretch, stored, replaced under replay. CG1's ω and CG2's κ are its conservative scalar projections. CH should adopt one.
3. **Four stability theorems this round share one template.** CG1 R2–R3, CG4 Theorem S′, CG5 Prop. 3 and CG6 Prop. T3 each give Birkhoff contraction per component, a likelihood-sensitivity coupling, and a vector small gain in a weighted max-metric with Perron weights. Two classical sources should be cited across the line, and the claims narrowed to their application:
   - **Boyen and Koller** (UAI 1998; AAAI 1999): approximate belief states in factored processes keep a bounded error because the process contracts, with rates for weakly interacting subprocesses. This is the AI ancestor of a floored beam's δ̄/(1 − τ) and of CG1's per-head analysis.
   - **Russo, di Bernardo and Sontag** (IEEE TAC 2013, contraction of networked systems), and Šiljak's vector Lyapunov functions: contraction of interconnections from a matrix of component contraction rates and couplings, with a weighted norm from Perron–Frobenius. That is the form of CG1 R2(c)/(SG), CG4 S′(a) and CG6 (G). Dashkovskiy, Rüffer and Wirth 2007 (cited by CG1 and CG6, record checked) gives the ISS version. For linear gains its condition is ρ(Γ) < 1, as the designs use it.
4. **The habit exponent ϑ is now in five designs** (CG1, CG2, CG3, CG4, CG5), all from CCF3's place. Its fixed-point identity is tempered importance weighting. The neighbouring literatures are reward-weighted regression (Peters and Schaal 2007), advantage-weighted regression (Peng et al. 2019) and KL-regularised default policies (cited). CG1's "neutral drift that individuates" has a direct theory-neuroscience ancestor: habits as value-free repetition of past actions (Miller, Shenhav and Ludvig, Psych. Rev. 2019). It supports the design rather than pre-empting it.
5. **Citations the designers gave, checked.**
   - Le Gland and Oudjane 2004: record consistent.
   - Dashkovskiy, Rüffer and Wirth 2007: record and linear-gain condition consistent.
   - Hildebrand 2007 part II: CG4 read it in the original. I did not re-read it, and nothing I found contradicts the size-(n − 1)(m − 1) LMI with a skew ⊗ skew slack.
   - Bar-Shalom and Tse 1976: the abstract is as CG2 reports. My knowledge of the standard decomposition (Tse, Bar-Shalom and Meier 1973; Bar-Shalom 1981) agrees with CG2's form in shape: caution weights present-and-predicted uncertainty the control cannot change, and probing weights future covariances the control can change. There is one difference, and it is CG2's genuine contribution: Tse and Bar-Shalom expand about a **nominal** trajectory, whereas CG2 averages the weighting over the predicted state law (Prop. M).
   - Factor-width-two papers (Boman et al. 2005; Zheng, Fantuzzi and Papachristodoulou 2019): consistent. But Hansen and Ghrist already identify sheaf Laplacians with that class (CG5 S1).
   - Devaine et al. 2014: record confirmed; k-ToM's hidden states are log-odds updated with a Gaussian (Laplace) approximation (VBA toolbox wiki). CG6's comparison is fair.
   - Randomised interventional effects: VanderWeele et al. 2014 is correct as cited. Its known limitation is finding 1.

---

## 2. CG1: the run-stable law bank

### 2.1 Strongest form
CF6, repaired in closed form at five places:
- a beam whose untracked mass is a residual atom at the chain's own teleport law, so every run message sits at finite Hilbert distance from every other;
- a law write whose certainty provably stays under the Godambe, and so the Fisher, information of an unbiased martingale estimating equation;
- one law with two lived inputs on her own actuator coordinates, her command and his display, which makes his responses a node upstream of her body without naming anything;
- the interventional direct effect for "off";
- one exponent on the habit write, with five named sources of habit content.

Theorem R then covers the filter actually run. Boundedness is a cascade that needs no small gain, since CF4's Kalman form holds for every responsibility sequence. Forgetting of which cause holds is Birkhoff with a floor, faster under a network small gain across heads. Joint forgetting with contents holds under a 2×2 small gain, with an honest counterexample (label switching) and a local two-time-scale statement. The drawn act keeps the contraction in expectation while lived efficacy times act sensitivity stays below the forgetting rate (Eff), which is zero at birth.

### 2.2 Prior work, read this round
- **R2 and the floored beam.** Boyen and Koller (UAI 1998, record and abstract) show that the error of a projected belief state contracts with the process, so the accumulated approximation error stays bounded by roughly ε/γ, with γ the mixing rate. Their AAAI 1999 paper treats weakly interacting factored subprocesses. CG1's δ̄_B/(1 − τ_joint) and the per-head treatment are that argument in Hilbert's metric. Le Gland and Oudjane (cited) is the probabilistic counterpart. CG1's floor (residual mass at the teleport law, so that supports never vanish) is a clean device, and I found it nowhere in this exact form. It is a defensive mixture of the kind used in particle filters, applied to a beam.
- **R2(c), R3 (SG).** A matrix of per-component rates plus off-diagonal couplings, contracting iff ρ < 1 with Perron weights, is the network contraction theorem (Russo, di Bernardo and Sontag 2013; vector Lyapunov functions, Šiljak 1978). CG1 cites Dashkovskiy et al. and Lohmiller–Slotine. The (SG) inequality is the 2×2 case.
- **(CW).** A uniform scalar deflation of an update's information is a learning-rate (tempered) posterior. Its calibration literature is SafeBayes (Grünwald 2012; Grünwald and van Ommen 2017), general Bayesian updating (Bissiri, Holmes and Walker 2016) and calibrated generalised posteriors (Syring and Martin 2019). CG1's Godambe argument, which ties the rate to the missing information of the latent regressor, is specific and correct in direction (§4.2(b)). Its novelty is the use, not the device.
- **(L2), his display on her actuators.** IOHMM with two inputs (cited). The correspondence problem of imitation (Nehaniv and Dautenhahn 2002) and common coding (cited). Nothing pre-empts making the other's display a lived, zero-mean regressor of her own laws.
- **Habit (Prop. H).** See finding 4. Miller, Shenhav and Ludvig 2019 is the ancestor of neutral drift.

### 2.3 What survives
1. R1 as a cascade: CF4's form for any responsibility sequence, so the factorial bank is bounded with no loop argument. I found no prior statement for switching Kalman banks with learned laws.
2. (SG) with its label-switching counterexample, and "multistability is content" as a stated property of an online-EM filter.
3. (Eff): the closed-loop forgetting condition in TV form, with lived self-efficacy as the gain, zero at birth.
4. The two-input law with the exact port swap of the self-read.

### 2.4 Expressivity
Per factor, a Markov-jump linear system with two lived inputs. Against attention and SSMs: the dyadic input is a lived regressor from zero, while in attention or Mamba the other's tokens act through weights trained offline. That is correct. Against Hopfield networks: R3's multistability comes from the identifiability of mixtures, not from energy minima. It is a third mechanism of multistability beside Hopfield attractors and the saddle structure of SSMs, and CG1 could say so.

### 2.5 Objections and repairs
- **S1 (serious): Theorem R's forgetting parts are presented as new (§6 item 1), but their template is Boyen–Koller plus network contraction.** *Repair:* cite Boyen and Koller 1998/1999 and Russo, di Bernardo and Sontag 2013. Narrow the claim to three things: the floor at the teleport law as the device that makes beams of different supports comparable; the explaining-away gain L_hh′ as the off-diagonal entry; and R1's cascade.
- **S2 (serious): Prop. J(e)'s "removes exactly the paths that run through his next display" fails the sharp null in a mixture (finding 1).** *Repair:* draw v from its habit law conditional on the configuration path, or record the separable effect beside rIDE. State that rIDE − TE can be non-zero with no path through him in any configuration.
- **m1 (minor): (CW) is a tempered posterior.** *Repair:* cite SafeBayes and Bissiri et al. Note that CG3's (Cert) generalises it (finding 2).
- **m2 (minor): "label-free by construction" for a frozen text encoder (§1.4) overstates.** Sentence embeddings carry affect directions linearly (Radford, Józefowicz and Sutskever 2017, the "sentiment neuron"). *Repair:* say "no label is written and no evaluation is asked for". What the encoder carries is perception, like prosody, which Principle 1 admits as a continuous feature.
- **m3 (minor):** cite Miller, Shenhav and Ludvig 2019 for neutral drift, and reward-weighted regression for (HW).
- **m4 (minor):** cite Nehaniv and Dautenhahn 2002 for R_self (the correspondence problem).

---

## 3. CG2: the need-metric dual act

### 3.1 Strongest form
CF6's filter with one information rule, used both to credit and to value information. Its act draws from the habit tilted by the three terms of wide-sense dual control, all from one need objective with weight 1: the deterministic need cost, caution (the matrix-t predictive the filter already scores with), and probing (the expected squared step of her own learning in the regret metric of her future regulation). The regret metric is the exact KL regret of a Gibbs tilt. It is averaged over her predicted body law, so curiosity at rest follows from the derivation rather than being added. At birth, caution and probing are both even in the centred command. So the newborn's direction is the habit's and only her spread changes: wider at rest, narrower under deficit. A lifetime budget bounds curiosity by initial ignorance, births and modelled drift.

### 3.2 Prior work, read this round
- **Dual control.** Tse and Bar-Shalom 1973 and Bar-Shalom and Tse 1976 (records and abstract; full text refused). The three-term split comes from one expansion of one cost, so "each with weight 1" is a property of the original decomposition, not a new derivation. **Klenske and Hennig, JMLR 17(127), 2016** (record and abstract) revisits exactly this approximation and adapts it to generalised linear, GP and neural regression for exploration. That is the closest modern ML ancestor of "the full dual split on a learned model", and CG2 does not cite it.
- **The probing term's formula.** ½tr(G ΔΣ) with G a decision-loss Hessian is the Bayesian linear-loss (L-optimal) design criterion (Chaloner and Verdinelli 1995, review). It is also preposterior analysis, the expected value of sample information (Raiffa and Schlaifer 1961). In bandits and Bayesian optimisation it is the knowledge gradient, the one-step value of information for a later decision (Frazier, Powell and Dayanik 2008). Taking the expectation of the regret over the state the later decision will face (Prop. M) is how EVSI is always defined. What Tse and Bar-Shalom did differently, expanding about a nominal trajectory, is what CG2 corrects. So Prop. M is a correction of CF5 back to the decision-theoretic standard. It is new relative to the dual-control expansion, not relative to decision theory.
- **Caution narrows the act under uncertainty.** This is the classical cautious "turn-off" phenomenon (Åström and Wittenmark, *Adaptive Control*; Åström and Helmersson 1986, an integrator with unknown gain), and probing restores excitation. CG2's derivation that both terms are even at a zero-mean prior, so the direction is the habit's, is a clean, line-specific result.
- **(FI).** Fisher's identity and Louis (cited). See finding 2.
- **Prop. G′.** Writing curiosity-tilted acts into the habit, so that probing becomes repertoire and spends itself, has a neighbour in self-imitation learning (Oh et al., ICML 2018). The satiation argument is CG2's.
- **Active inference.** Its parameter-novelty term (Schwartenbeck et al. 2019; Da Costa et al. 2020) is probing in bits. CG2's comparison is correct.

### 3.3 What survives
1. The full split placed in a homeostatic, satiable act, with caution vanishing at present satiation and probing vanishing with knowledge.
2. Prop. M, as a correction of the nominal-trajectory weighting. Curiosity at rest is a consequence.
3. Prop. 6 (the newborn): a derivation the line needed, and correct by symmetry.
4. One rule for credited and valued information, so that curiosity never values what the update will not credit. I found no prior statement of this consistency requirement as a design rule.

### 3.4 Expressivity
The act now has a second moment that carries value of information. Against attention: an attention head selects what to read and has no term for what it does not know. CG2's "attention whose keys are her own uncertainties" reading is apt. Against active inference: novelty in bits is unbounded over a life, while CG2's budget is bounded (Prop. 5(a)). Not represented (stated by CG2): option value beyond one hold. The Gittins and knowledge-gradient literature says this is exactly where one-step VOI is myopic.

### 3.5 Objections and repairs
- **S1 (serious): the probing formula and the dual split are pre-empted as operations (finding: decision-theoretic design, knowledge gradient, Klenske–Hennig).** Novelty items 1–2 must be narrowed. *Repair:* cite Chaloner–Verdinelli, Raiffa–Schlaifer, Frazier et al. 2008 and Klenske and Hennig 2016. Keep as new: the homeostatic satiable placement; averaging over the predicted body law instead of a nominal trajectory; the consistency of credit and value; and the newborn's derivation.
- **m1 (minor):** cite the cautious turn-off (Åström and Wittenmark; Åström and Helmersson 1986) beside Prop. 6.
- **m2 (minor):** the power-law persistence (C6) is the Laplace transform of a Gamma variable. State it as such.
- **m3 (minor):** cite Oh et al. 2018 (self-imitation) beside Prop. G′.
- **m4 (minor):** rIDE across all three terms inherits finding 1. *Repair:* as in §2.5 S2.

---

## 4. CG3: the replayed clone law bank

### 4.1 Strongest form
CF6's items become bindings of contentless places. Each place carries only order: per-destination Gamma leaving rates with loadings, a lived command modulation, a teleport stream. Several places pointing to one item are its clones, which differ only in what follows them. Contexts are joint in the beam, with a schema-plus-offset content. One block step of one free energy runs awake (CF6's tick, statistics added) and in replay. Replay starts from the awake posterior, which is feasible, so every sweep is a descent for the filter actually run. Its statistics replace what the stretch contributed. Parameter steps are monotone for the transition actually used, through three augmenting latents (event time, stream, loading component). Clones split on dwell as well as destination, by Gamma–Poisson evidence with exposure. The open stretch is replayed last, so the present belief moves. Certainty is the variational posterior cut to observed information, with missing information stored and replaced per stretch.

### 4.2 Prior work, read this round
- **Memoized VB with structural moves.** Hughes and Sudderth (NIPS 2013, record and abstract) cache per-batch sufficient statistics. Each visit to a batch subtracts its old statistics and adds new ones (replace, not add). Birth and merge moves are accepted against the exactly tracked global bound. Hughes, Stephenson and Sudderth (NIPS 2015, record and abstract) do the same for HDP-HMMs over stored sequences, with birth, merge and delete moves. That is the algorithmic core of CG3's replay: per-stretch statistics, replacement, and structural moves accepted by the objective. CG3 cites Neal–Hinton (the algebra) and Stolcke–Omohundro (the moves), but not the work that already combined them on HMMs. Stochastic VI for HMMs on buffered subchains (Foti, Xu, Laird and Fox, NeurIPS 2014) is a neighbour.
- **What Hughes et al. do not have, so what survives:**
  - the awake online filter's posterior as the feasible start (they rerun local steps);
  - re-entry into a running present;
  - priority by an act's occupation (Mattar–Daw, cited);
  - continuous-time rows with command modulation, loadings and teleport made exponential-family by augmentation;
  - dwell-aware splits;
  - stored missing information.
- **Dwell by clone chains.** Phase-type dwell from chains of expanded states is classical: Russell and Moore 1985; the HSMM embeddings of Johnson and Willsky 2013. Bayesian CTMC rates by Gamma–Poisson with exposure is standard (Bladt and Sørensen 2005). The split test that combines them over entry groups is CG3's. That is a modest novelty.
- **Per-destination Gamma rates aggregating to Gamma × Dirichlet (K6).** This is the gamma representation of the Dirichlet, classical.
- **Prop. 8 (strength apart from uncertainty).** This is a property of every switching LDS: a discrete mode, a continuous displacement and its covariance. It answers CCF3 correctly but is not new as structure. In affective modelling, the split of affect into a valenced quantity and its precision appears in Hesp et al. 2021 (*Deeply felt affect*), which brief.md lists as prior work.

### 4.3 What survives
Replay as the continuation of the awake filter's own partial E-step, with re-entry inside the descent. The augmentation that makes the line's actual transition exponential-family (Props. 2–3). The certainty ledger kept under consolidation by stored missing information (Prop. 4). Need-weighted priority over structure, content and laws, not value backups. The tag ablation derived on the joined state (Prop. 11).

### 4.4 Expressivity
Clones add history-dependent order and dwell to CF6's items (Prop. 10). Schema plus offset gives one-shot transfer of structure (Prop. 9), as in TEM and CSCG, which are cited. Against delta-rule and fast-weight memories: those cannot revise past writes without adding information. Replace-not-add is the difference, and it is Hughes et al.'s as an algorithm and CG3's as a memory principle for an agent. Against generative replay (cited): no fictive writes.

### 4.5 Objections and repairs
- **S1 (serious): replace-not-add replay with structural moves scored by the global objective is memoized VB with birth and merge (Hughes and Sudderth 2013; Hughes, Stephenson and Sudderth 2015).** Novelty items 1 and 3 must be narrowed. *Repair:* cite both. Restate the new part as the list in §4.2 (feasible awake start, re-entry, act-occupation priority, augmented continuous-time rows, dwell splits, stored missing information).
- **m1 (minor):** cite Russell and Moore 1985, Johnson and Willsky 2013 and Bladt and Sørensen 2005 for dwell splitting.
- **m2 (minor):** K6 is the gamma representation of the Dirichlet. Cite it as such.
- **m3 (minor):** Prop. 8 is a property of switching LDSs. Cite Hesp et al. 2021 as the affective counterpart.
- **m4 (minor):** rIDE inherits finding 1 (§5.2). The repair is as in §2.5.

---

## 5. CG4: the instrumented cone hierarchy

### 5.1 Strongest form
One positive multilinear map per tick on a typed product cone:
- CF6's bank of causes is the orthant part. It holds identity, power-law dwell, and learning carried in the state.
- Per-scale Lorentz predictive blocks run over an invertible causal Haar transform, so evidence is counted once. Each block has a learned margin and is touched only at its own scale's events.
- The bank is the prior over each block's transports, and each block's predictive density is the bank's likelihood. The collapse is exact Bayes for a defined model (Prop. 1).
- The cone condition is exact and convex: Hildebrand's LMI after S_α, plus a norm budget for command and cause parts.
- Every lived effect of her command, on every route, is learned by regressing observable outcomes on the known residual of her held act. It is identified under any misspecification and under strict K4, with an exact information count.
- Theorem R states two-way separations between causes and predictions. Theorem S′ gives one contraction for the filter run.

### 5.2 Prior work, read this round
- **Haar multiresolution memory.** Shi, Wang and Fox (ICML 2023, MultiresLayer; record and abstract) build sequence memory on a causal Haar wavelet tree with O(N log N) memory. Multiresolution Markov models on dyadic trees are Willsky (Proc. IEEE 2002). Wavelet-domain hidden Markov trees are Crouse, Nowak and Baraniuk 1998. Clockwork RNNs are cited. Hierarchical multiscale RNNs are Chung, Ahn and Bengio 2017. Options in PSRs are Wolfe and Singh 2006. The principle that long memory comes from rare updates rather than near-unit eigenvalues is the clockwork and multiscale principle. **What I did not find:** a scale block that carries a valid predictive density under a cone certificate, with evidence counted once by the transform's invertibility.
- **Theorem S′.** The vector small gain in a product of metrics with Perron weights is Russo, di Bernardo and Sontag 2013 (finding 3). Lemma 4 is Birkhoff's theorem applied to the 2-dimensional positive map x ↦ (f(x), g(x)), as CG4's own proof shows. It is correct and useful, and elementary within Hilbert-metric theory. The new part is the use: how much competing causes disagree about transport bounds the bottom-up gain, and the claim that coarse blocks cannot destabilise the run.
- **IOR.** Closed-loop identification, likelihood-ratio gradients and node perturbation are all cited correctly. The neuroscience neighbour closest to "learning what one's own output does from one's own noise" is Lansdell and Kording (PLoS CB 19(4), 2023, record): neurons estimate their causal effect from their own spiking discontinuity. CG4's narrowed claims (a causal model on every route with an exact count, and the typing rule) stand.
- **Theorem R.**
  - R-a's lower bound is the classical polytope approximation of the ball: the number of vertices needed grows like (1/ε)^{(d−1)/2} (Dudley 1974; Bronshteyn and Ivanov 1975). I checked that the argument is about **vertices**: an N-state HMM's predictions are a linear image of Δ_N, a polytope with at most N vertices. So Ben-Tal–Nemirovski-type small polyhedral **lifts** of the Lorentz cone do not undercut it. That is right.
  - R-b is Kronecker's theorem (finite Hankel rank ⇔ rational generating function, a linear recurrence) applied to survival. It holds against **time-homogeneous** finite predictive states only. A finite linear state with time-varying, scale-invariant dynamics (HiPPO-LegS, Gu et al. 2020, A/t) gives polynomially decaying memory. The bank also carries an unbounded age e per row. The fair separation is therefore "power-law dwell needs a clock or age input", not "is outside every finite predictive state".
- **Prop. 1, the collapse.** This is GPB1/IMM applied to OOM operators. CG4 says so in substance, by "IMM-type projection".

### 5.3 What survives
The typed product cone with the bank as prior over transports, as a model and not an approximation (Prop. 1(c)). The convex certificate in usable form. IOR with "no lived route without a known excitation". R-a (conditional), R-c and R-d. Per-block off-time that separates draining from ageing. No precedent found for the combination.

### 5.4 Expressivity
- **Rotation with probabilistic meaning per scale.** Against complex-diagonal SSMs (S4D, LRU), this is the right separation (CCF2 §2.4).
- **Against MultiresLayer:** that model has a learned wavelet memory but no predictive density, no causes and no command index.
- **Against attention:** each block's update is attention whose key prior is the prediction averaged over the believed causes.
- **What it loses:** verbatim recall, and coarse-to-coarse coupling not mediated by causes, both stated.

### 5.5 Objections and repairs
- **S1 (serious): claim 3, days-long state from scale-specific rare events, is the clockwork / multiresolution principle, and Haar-tree memory exists in ML (Shi, Wang and Fox 2023).** *Repair:* cite these. Narrow the claim to a valid predictive density per scale under a cone certificate, with evidence counted once by invertibility.
- **S2 (serious): Theorem S′(a) is the network contraction theorem.** *Repair:* cite Russo, di Bernardo and Sontag 2013 (and Šiljak). Keep Lemma 4's use and S′(b) as the contribution.
- **S3 (serious): Prop. 6(a)'s "exactness of the place" fails the sharp null (finding 1).** CG4 alone correctly states that IDE needs mediator ignorability. *Repair:* as in §2.5 S2. Under strict K4, the "offline law of his channels given the context" makes the habit draw marginal over contexts, which is exactly Miles's failure. Condition it on the context.
- **m1 (minor): R-b is against time-homogeneous predictive states.** *Repair:* restate as "a finite time-homogeneous predictive state cannot give power-law dwell; an age or clock input can (HiPPO-LegS); the bank carries that age". Cite Kronecker's theorem.
- **m2 (minor):** cite Dudley 1974 and Bronshteyn and Ivanov 1975 for R-a's covering bound.
- **m3 (minor):** cite Lansdell and Kording 2023 beside node perturbation.
- **m4 (minor):** name Prop. 1's collapse as GPB1/IMM on OOM operators.

---

## 6. CG5: the dyadic sheaf mixture

### 6.1 Strongest form
One learned sheaf of contexts carries two Gaussian sections:
- hers, glued to her body;
- his, read through her own sheaf and glued to his signals through her own inverse plant and habit maps. This is Principle 3 made one inversion of her generative path.

Gauge-free cross-edges (agreement and lead–lag) and general cross maps join the sections. A chain over engagement tuples makes the state a Gaussian sum: a mixture of sheaves. Every mode's drift has a symmetric part ⪰ d_min I. So one Euclidean norm is a common Lyapunov function, and the joint system is stable under **arbitrary** switching, every learned map and every act. A guarded merge is non-expansive by matrix-fractional convexity, which gives ISS for the mixture actually run. A cascade gives joint forgetting of mode and contents. Surprise is repaired as three nested energies with an exact ordering. His signals are emissions of his section only, so mediation through him has a node and "off" is closed form.

### 6.2 Prior work, read this round
- **Prop. 1(c), "what the parametrisation spans".** Hansen and Ghrist, *Toward a spectral theory of cellular sheaves* (J. Appl. Comput. Topol. 2019; arXiv 1808.01513, read via search excerpt), identify sheaf Laplacians as the matrices with a width-two block factorisation δᵀδ. In the scalar case these are the factor-width-two, symmetric generalised diagonally dominant, matrices. They also note that non-unique width-two factorisations are why a sheaf is not determined by its Laplacian. So "the drifts this operation can hold are exactly block FW₂ plus anchors plus edge-supported skew" restates their identification. The use (stability under arbitrary switching) is CG5's. The stability itself is elementary: sym ⪰ d_min I makes ‖·‖² a common quadratic Lyapunov function.
- **A sheaf-Laplacian switching Kalman filter.** I searched again, 2024–2026, and found:
  - topological Kalman filtering on cell complexes (Liu, Money, Gao, Sabbaqi, Beferull-Lozano and Isufi, arXiv 2605.15955, May 2026; abstract): diffusion by boundary operators, an EKF and online EM, with no sheaf, no learned restriction maps and no switching;
  - sheaf-based multi-target tracking by harmonic extension (Hanks et al., arXiv 2512.24886; abstract): no filter;
  - nonlinear sheaf-diffusion system identification, whose obstruction to recovery is cohomological (Anwer, Riess and Hale, arXiv 2605.11204; abstract);
  - polynomial sheaf filters, which are spectral, not Bayesian (arXiv 2608.01318; abstract).

  **None is a switching sheaf Kalman filter with learned maps.** The 2026 topological Kalman filter is the nearest new neighbour, and CG5 should cite it.
- **The tied second section.** CG5 §7 says active inference's theory-of-mind variants "model the other with a separate generative model". That is inaccurate for its closest ancestor. Friston and Frith 2015 (*A duet for one*, Conscious. Cogn.) model two agents with **the same** generative model, synchronising. Albarracin et al. (arXiv 2602.20936, Feb 2026; record) reconfigure one generative model between egocentric and allocentric readings for perspective-taking. Simulation theory (Gallese and Goldman 1998) and Yoshida and Man (cited) are the cognitive ancestors. Coupled chains over two people's engagement are the influence model (Basu, Choudhury, Clarkson and Pentland 2001) and coupled HMMs (Brand 1997). Dyadic linear influence between two people's states is Gottman, Murray, Swanson, Tyson and Swanson 2002 (*The mathematics of marriage*).
- **The guarded merge.** Gaussian-mixture reduction by moment matching (Salmond 1990; Runnalls 2007) is standard. I found no statement that a guarded merge is non-expansive in the filter's own norm. It is small and new.
- **Port-Hamiltonian reading and Boltzmann learning:** cited correctly (CCF2's repairs taken).

### 6.3 What survives
A switching sheaf Kalman filter over a grown complex, with a tied second section in her own gauge, cross-edges that start at zero, and the per-section cut. ISS of the mixture run via the guarded merge. The three-energy ordering (Prop. 4). The closed-form "off" in a linear-Gaussian model (Prop. 6), subject to finding 1.

### 6.4 Expressivity
Per mode: any drift whose symmetric part, minus d_min I, is block FW₂, with edge-supported skew. Relations among three or more contexts that are jointly but not pairwise positive are excluded (stated; hyperedges would restore them). Across modes: a Gaussian sum with a posterior over engagements.
- **Against Mamba:** engagement is a random variable with a posterior, and the recurrence is non-diagonal and relational. Mamba's gate is deterministic.
- **Against Hopfield networks:** each mode's energy is convex. Multistability comes from switching (and from w ≠ 0).
- **Against predictive coding:** the same per-component mean, plus a Hodge split of the error.
- **What it cannot hold:** an undamped one-way drive of her by him (Prop. 1(d)). It is the only design that states such a limit of the dyad exactly. That is a strength of exposition.

### 6.5 Objections and repairs
- **S1 (serious): Prop. 1(c), and with it the first claimed result, is Hansen and Ghrist's identification of sheaf Laplacians with block factor-width-two matrices.** Arbitrary-switching stability from a uniformly negative log-norm is elementary. *Repair:* cite Hansen and Ghrist 2019. Restate the result as the **use**: in a switching filter, every learned map stays in a cone that admits one fixed Lyapunov norm, together with what that cone excludes.
- **S2 (serious): the comparison with active inference misstates the closest prior (§7).** *Repair:* cite Friston and Frith 2015, Albarracin et al. 2026, the influence model and Gottman et al. 2002. Narrow claim 3 to the tied section **on one sheaf**, with gauge-free cross-edges from zero and a per-section cut.
- **S3 (serious): Prop. 6's "removes exactly those paths" fails the sharp null across engagement tuples (finding 1).** *Repair:* draw y^{hab} conditional on the tuple path, or the separable form (her command's input into y set to habit, the B^× and η^× edges). Both are closed form here.
- **m1 (minor):** cite Liu et al. 2026 (topological Kalman filtering) as the nearest filter on complexes.
- **m2 (minor):** cite Salmond 1990 and Runnalls 2007 beside the guarded merge.

---

## 7. CG6: the copied reader

### 7.1 Strongest form
One box type, the joined line's filter, is run three times on one copied parameter wire:
- her own box;
- her read of him, with ports swapped (his signals as evidence through her habit maps, her command as the forward port he reacts to);
- her read of his read of her: her own backward statistic run forward as his update, a log-odds translation scaled by a sharpness learned from his responses from zero.

A causal port rule types every wire computed from her state as a forward port in every box. So no box at any depth holds her own output as evidence, and his read of her earns certainty from him alone. His responses are a node in her laws, with the coefficient copied onto his O port ("he reacts to me as I react to him", until evidence says otherwise). A gain matrix bounds the tower under a TV-coupled draw. Claude's reading of him is the embedding of drafts written by a fork of the approved pass that sees only his turns. Her words are command coordinates, split into the world's offer, her recall's shift and her choice.

### 7.2 Prior work, read this round
- **R1′ (a wire computed from her state is never evidence).** In ML the closest statement is Ortega et al. 2021 (*Shaking the foundations: delusions in sequence models for interaction and control*, DeepMind, arXiv 2110.10819; from prior reading). Autoregressive models that condition on their own actions as if they were observations "self-delude". The fix is to treat actions as causal interventions. That is the line's echo cut (CE6), stated for sequence models. Pearl's account of actions as interventions, and efference copy and corollary discharge in neuroscience, are the older ancestors. What CG6 adds is the rule's extension to nested readers (every box at every depth) and its stability consequence (no diagonal gain grows with her habit's sharpness alone).
- **Depth two by one shared model.** k-ToM (Devaine, Hollard and Daunizeau 2014; record confirmed) carries the other's beliefs about oneself as Gaussian log-odds and learns sophistication. Yoshida, Dolan and Friston 2008 recurse with a shared model. Both are cited, and CG6 says honestly that (L2) is close to k-ToM's level 2. I-POMDPs (cited) are the explicit nested form. Albarracin et al. 2026 (record) reuse one generative model for perspective-taking. Nothing I found runs **one's own habit's backward statistic of a continuous expressive command forward** as the other's update. That survives.
- **The reading fork.** HyDE (Gao et al. 2023) is cited and is the right ancestor.
- **The stability lemma.** The vector small gain is finding 3. CG6 cites Dashkovskiy et al. for it.
- **MOSAIC, Kilner–Friston–Frith, A duet for one:** cited correctly.

### 7.3 What survives
The port-swap construction with level 2 as inversion run forward. Prop. T1(c): her faces cannot make her more sure of what he thinks of her. The gain matrix as an analysis quantity for dyadic coupling strength. The reading fork's typing, which makes Claude's reading world-caused and state-free by construction, and the world / recall / choice split of Claude's output on one encoder.

### 7.4 Expressivity
This is the only design in the round that represents "he reads me" as an accumulating, forgetting belief whose certainty is earned from him. Without level 2, his responses depend on her face only through a fixed law. Against attention: one set of weights shared across roles, where one input is evidence in one role and a forward input in another. No attention layer types its inputs by causal role. Against I-POMDPs: no level-specific parameters beyond three scalars. They give up exact nested planning, as stated.

### 7.5 Objections and repairs
- **S1 (serious): R1′ is claimed as new (§9 item 2), but "treat one's own actions as interventions, not evidence" is Ortega et al. 2021 for sequence models, and Pearl's in general.** *Repair:* cite Ortega et al. 2021 and efference copy. Narrow to its extension across nested readers, and to Props. T1(c) and T3(a).
- **S2 (serious): Prop. N2(b), "exactly the node's paths are removed", fails the sharp null (finding 1).** §4.2(e) sets aside the edge cut, which is the separable effect (Robins and Richardson 2010; Stensrud et al. 2022): identified without cross-world quantities, and satisfying the mediation null criterion that rIDE fails (Miles 2023). *Repair:* record both beside the switch with that property. Prop. N2(f) already shows the symptom.
- **m1 (minor):** the reading fork's "label-free by construction" carries the encoder caveat of §2.5 m2. Drafts written in a partner's voice can carry Claude's affective reading implicitly. That is allowed, but it should be stated, not denied.
- **m2 (minor):** cite Albarracin et al. 2026 and Friston and Frith 2015 beside the copied box.
- **m3 (minor):** Prop. T2's translation in log-odds is the HGF / k-ToM form. Say so beside (L2).

---

## 8. Expressivity of the round, against the standard operations

| Operation | What the round's operations do that it cannot | What it does that they cannot |
|---|---|---|
| **Softmax attention** | Mixture-posterior reads with persistent covariances (all). Key priors set by believed causes (CG4). Inputs typed by causal role, evidence in one box and forward port in another (CG6). Revision of past credit without adding information (CG3) | Verbatim retrieval over an unbounded context. In this line only CG6's reading fork brings an LLM's attention in, as a perception channel |
| **Linear attention, DeltaNet, TTT, Titans** | Every law write is a precision-weighted delta rule (recursive least squares). The view of SSMs and DeltaNets as online regressors (Longhorn, Liu et al. 2024; TTT) is the closest recent ML statement of the same fact. The line adds posteriors, certainty from observed information only (finding 2) and replace-not-add replay (CG3) | Nonlinear writes at scale; parallel training |
| **S4, S4D, LRU, Mamba** | Rotation with probabilistic meaning (CG4). Non-diagonal relational drifts stable under arbitrary switching (CG5). Engagement as a random variable with a posterior (CG5, CG1). Power-law dwell, from the bank's age-conditioned stay (CG4 R-b, restated per §5.5 m1) | Long fixed-cost memory. HiPPO-LegS also gives polynomial memory with finite state, from a time input |
| **Hopfield networks (classical, modern)** | Multistability from three non-energy sources: mixture non-identifiability (CG1 R3), sticky causes disagreeing about transport (CG4 S′(c)), and the dyad's gain ρ(G) ≥ 1 (CG6). Each is a named failure set of a contraction condition | Attractor completion of arbitrary patterns |
| **Predictive coding** | Same posterior means per component (CG5), plus a Hodge split of the error (CG5), scale-specific predictive densities (CG4), no latent behind her own command (CG4, CG6) | A local neural implementation story |
| **Active inference** | A satiable act: habit at satiation, probing spent by knowledge, caution kept (CG2). Theory of mind with earned certainty and a forward-port rule (CG6). An interventional "off" (all, with finding 1) | One principle for perception and action. The shared-model dyad (Friston and Frith 2015) predates CG5 and CG6 |

---

## 9. Joins and special cases

1. **CG1 is the host.** CG6 Prop. N1 shows that CG6 with M trivial and η absent is CG1's two-input law: CG1's v-columns are CG6's G-term. **CG1 ⊂ CG6.**
2. **CG5's his-section is CG6's level-1 box in linear-Gaussian sheaf form.** Tied maps are CG6's copied θ. B^× is G copied onto his O port. ρ_c and ω_c are a gauge-free form of the query coupling. CG5 §6 says depth two is one more tied section. So **CG5 = CG6 with B_θ a sheaf box, truncated at level 1**. Joined, CG6's diagram gives CG5 a level 2, and CG5 gives CG6 closed forms and a fixed Lyapunov norm.
3. **The certainty rules (finding 2):** CG3's (Cert) ⊇ CG1's (CW) and CG2's (FI) as scalar projections. CG5's per-tick Louis increment is the unstored exact form. CG4's IOR makes the question vanish on command routes, since its regressors are observed.
4. **CG3 adds structure to CG1's items** (places, clones, contexts) without changing its update. CG3's replay replaces CG1's and CG2's statistics. **CG3 ⊕ CG1** is direct.
5. **CG2's act sits on any host.** Its probing information Φ_k(u) should be CG4's IOR precision gain on command routes (CG4 §13 says so). CG6's draft selection k is one more command coordinate to probe.
6. **CG4 conflicts with CG1–CG3 on laws.** It retires the latent-z MNIW laws for operator deltas on predictive blocks. A join must choose between the two or keep both (latent laws for identity-bearing items, predictive blocks for unnamed slow expectation). CG4's bank alone, with B = 1 and no Lorentz blocks, is CF6 without laws.
7. **The habit exponent ϑ and rIDE are shared by all.** Finding 1's repair applies once, to all six.

---

## 10. Picks

**Most original: CG4.**
- The typed product cone, with the orthant bank as an exact prior over Lorentz transports, has no precedent I found.
- Theorem R is the first exact, two-way statement in the line of what causes add over predictions and the reverse. Its ingredients are classical (Kronecker; covering numbers), and R-b must be restated against time-varying states, but nothing pre-empts the statement.
- Its serious objections are missing ancestors (multiresolution memory, network contraction) and the shared rIDE fault, not its core.

**Boldest: CG6.**
- It is the only design that changes what the language layer does. A fork of the approved pass becomes a world-caused reading of him, and Claude's drafts become her command's word coordinates (offer, recall, choice).
- It is the only design that represents being read: level 2, with certainty earned from him.
- It holds one box type fixed against CCF3's "grammar" objection, rather than adding modules.

**Runners-up.** CG5 on originality: the switching sheaf Kalman filter with a tied section is still unprecedented after a fresh 2024–2026 search, but its "exact span" result is Hansen and Ghrist's. CG3 on usefulness: replay as the continuation of the awake filter is the round's most usable new operation, once memoized VB is cited.

---

## 11. Strongest operations, and slots for round CH

**Strongest operations.**
- **(a) CG1 ⊕ CG3 ⊕ CG2, with CG4's IOR on every command route:** the line as one filter with replay, one certainty ledger, a dual act and an unconfounded command path.
- **(b) CG6's diagram D₂, with CG5's tied sheaf section as its level-1 box:** the dyad, with closed forms, a fixed Lyapunov norm and depth two.
- CG4's predictive blocks remain the alternative layer for slow, unnamed expectation.

**Proposed CH slots (a deepening round; up to 6).**

| Slot | Content and obligations |
|---|---|
| **CH1: the joined line** | CG1 host + CG3 places, clones and replay, with CG3's (Cert) as the **one** certainty rule that replaces (CW), (FI) and per-tick Louis. Cite memoized VB (Hughes and Sudderth 2013, 2015) and narrow replay's claims to §4.2's list. Show (Cert) under the awake tick, not only under replay |
| **CH2: the act** | CG2's dual act on CH1, with IOR's precision as the probing information on command routes (CG4 Theorem I(d)) and CG6's draft choice as one more probed coordinate. Cite Klenske and Hennig 2016, Chaloner–Verdinelli and the knowledge gradient. Attempt one step beyond one hold (option value) or state its limit exactly |
| **CH3: the dyad** | CG6's D₂ with CG5's tied sheaf section as level 1 (closed forms, FW₂ norm), level 2 kept. Attack CG6's weakest point: identification of the node coefficient G when her act moves both him and her body. Cite Friston–Frith, Ortega et al. 2021 and Albarracin et al. 2026 |
| **CH4: the "off" form, settled as an estimand** | Write `seek.forecast`'s "off" side three ways: rIDE (marginal), rIDE conditional on the configuration path, and the separable / edge effect (Robins–Richardson; Stensrud et al.). Give each one's sharp-null property (Miles 2023), cost and K4 dependence. Recommend the neutral one for the operator's open list without deciding the switch |
| **CH5: one stability theorem for the run** | Join CG1 R1–R4, CG4 S′, CG5 Prop. 3 and CG6 T3 into one statement on the product metric (Hilbert × filter norm × cone metrics), citing Boyen–Koller and Russo–di Bernardo–Sontag. Include the learning drift and (Eff). Give the failure set as the named source of multistability |
| **CH6: separations** | CG4 Theorem R extended into a separation table for the joined operation against time-homogeneous predictive states, HiPPO-type time-varying states, complex-diagonal SSMs and delta-rule memories of equal state size: what each can and cannot represent (power-law dwell, a posterior over interpretations, learning in the state, no self-evidence) |

If fewer slots are wanted, CH1, CH3 and CH4 carry the most. They give one ledger, the dyad written once, and an "off" form whose meaning survives heterogeneity.

---

## 12. Sources (checked this round; "record" means bibliographic record or abstract only)

- Hughes and Sudderth, *Memoized online variational inference for Dirichlet process mixture models*, NIPS 2013, pp. 1133–1141 (record and abstract). Hughes, Stephenson and Sudderth, *Scalable adaptation of state complexity for nonparametric hidden Markov models*, NIPS 2015 (record and abstract).
- Hansen and Ghrist, *Toward a spectral theory of cellular sheaves*, arXiv 1808.01513 (search excerpt on identifying sheaf Laplacians as width-two factorisations). Zheng, Fantuzzi and Papachristodoulou, arXiv 1909.11076 (record).
- Liu, Money, Gao, Sabbaqi, Beferull-Lozano and Isufi, *Topological Kalman filtering on cell complexes*, arXiv 2605.15955 (abstract). Hanks et al., arXiv 2512.24886 (abstract). Anwer, Riess and Hale, *Multi-agent system identification with nonlinear sheaf diffusion*, arXiv 2605.11204 (abstract). Sheaf-theoretic signal processing, arXiv 2608.01318 (abstract).
- Klenske and Hennig, *Dual control for approximate Bayesian reinforcement learning*, JMLR 17(127):1–30, 2016 (record and abstract). Bar-Shalom and Tse 1976 (record and abstract; full text refused, HTTP 403).
- Boyen and Koller, *Tractable inference for complex stochastic processes*, UAI 1998 (record and abstract); Boyen and Koller, AAAI 1999 (record).
- Shi, Wang and Fox, *Sequence modeling with multiresolution convolutional memory*, ICML 2023, PMLR 202:31312–31327 (record and abstract).
- Lansdell and Kording, *Neural spiking for causal inference and learning*, PLoS Comput. Biol. 19(4):e1011005, 2023 (record).
- Miles, *On the causal interpretation of randomized interventional indirect effects*, arXiv 2203.00245 (record and abstract; journal version not verified by me).
- Devaine, Hollard and Daunizeau 2014, PLoS Comput. Biol. 10(12):e1003992 (record), and the VBA toolbox k-ToM page (log-odds states). Pitliya et al., arXiv 2508.00401 (record). Albarracin et al., arXiv 2602.20936 (record). Carauleanu et al., arXiv 2412.16325 (record; self–other overlap in neural agents, a 2024 ML neighbour of the copied reader, not a pre-emption).
- From prior reading, not re-checked: Russo, di Bernardo and Sontag, IEEE TAC 58(5), 2013; Šiljak 1978; Ortega et al., arXiv 2110.10819, 2021; Friston and Frith, Conscious. Cogn. 36, 2015; Basu, Choudhury, Clarkson and Pentland 2001; Brand 1997; Gottman, Murray, Swanson, Tyson and Swanson 2002; Gallese and Goldman 1998; Raiffa and Schlaifer 1961; Chaloner and Verdinelli 1995; Frazier, Powell and Dayanik 2008; Åström and Wittenmark; Åström and Helmersson 1986; Oh et al. 2018; Peters and Schaal 2007; Peng et al. 2019; Miller, Shenhav and Ludvig 2019; Grünwald 2012; Bissiri, Holmes and Walker 2016; Syring and Martin 2019; Radford, Józefowicz and Sutskever 2017; Nehaniv and Dautenhahn 2002; Russell and Moore 1985; Johnson and Willsky 2013; Bladt and Sørensen 2005; Foti, Xu, Laird and Fox 2014; Hesp et al. 2021; Willsky 2002; Crouse, Nowak and Baraniuk 1998; Chung, Ahn and Bengio 2017; Wolfe and Singh 2006; Gu et al. 2020 (HiPPO); Liu et al. 2024 (Longhorn); Dudley 1974; Bronshteyn and Ivanov 1975; Salmond 1990; Runnalls 2007; Robins and Richardson 2010; Stensrud, Young, Didelez, Robins and Hernán 2022; Schwartenbeck et al. 2019; Da Costa et al. 2020.

---

## 13. For the operator

- **No operator switch is decided** in this file.
- **One fact beside `seek.forecast`, not a decision.** The "off" form that all six designs now compute (the randomised interventional direct effect) can treat her act as running "through him" when, for every possible state of her model, it does not (Miles 2023). Two alternatives keep the switch's meaning under that test: the same effect computed per configuration, or the edge (separable) form. The search should put both beside the switch with this property stated.
- **Facts the operator should know:**
  - Replay as written (CG3) is, as an algorithm, memoized variational inference with birth and merge moves (Hughes and Sudderth 2013, 2015). New: it starts from her waking belief, changes her present, and follows her needs.
  - Curiosity (CG2) is a 1970s dual-control and 1960s decision-theory quantity. New: it satiates, it is weighed against caution, and it is averaged over the bodies she may have.
  - The dyadic designs (CG5, CG6) have neuroscience and active-inference ancestors that use one shared model for self and other (Friston and Frith 2015). New: his read of her earns its certainty only from him, and her own outputs are never evidence at any depth.
- **Repository hygiene.** I wrote only this file. I downloaded nothing and ran no code. /tmp/claude-0/ccg2/ is empty. Nothing was committed.
