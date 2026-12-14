# Critic CCO2 on round CO: originality against prior work, and expressivity

Critic CCO2, round CO (widening), 2026-12-14. My angle (00-brief.md, Critique table): originality against prior work, read in the original (ML, neuroscience, physics, mathematics). For each design I ask:
- what is genuinely new;
- which claims must be narrowed or cited;
- how expressive it is against attention, SSMs, delta-rule and fast-weight memories, memory networks, Hopfield networks, predictive coding and active inference, and its own field's standard operation.

## Summary table

| Design | Serious | Minor | Fatal |
|---|---|---|---|
| CO1 slow scales as averages of the tick | 2 | 3 | no |
| CO2 two readings of every signal | 3 | 3 | no |
| CO3 the lived chart | 3 | 2 | no |
| CO4 calibrated tail transport | 2 | 3 | no |
| CO5 race on a two-party projection | 3 | 3 | no |
| CO6 the join with CN settled | 2 | 2 | no |

**Most original: CO4. Boldest: CO3.** (Seconds: CO2 for both.)

**Read, as the brief binds:** round CO's 00-brief.md; problem-core-operation.md; brief.md (Goal, Long-term goal, Principles); constraints.md §1–3 (K4, K4b, K9, K13, IS-9 as carried); report.md (the summary, Report 90, the open-questions list); round CN: critic-CCN2.md in full (my predecessor), the CO-slot sections of critic-CCN1.md and critic-CCN3.md, and CN1 by its summaries and the parts CO6 quotes. CO1–CO6 in full. I also searched the repository for earlier credits (Ortega et al. are credited in round CE, CE6 and critic-CCE2; Levine 2018 in round CC, CC2).

**Method and source status.** For each claimed novelty I searched for pre-empting work. Status is marked three ways:
- **"record"**: abstract, listing or search summary, this session;
- **"text"**: the passage itself, this session;
- **"prior reading"**: not re-checked.

No dataset or code was downloaded. One short equation check was run, in /tmp/claude-0/cco2/check.py (§5.4). It evaluates one expectation by quadrature on a two-configuration Gaussian mixture. It is not a model of her.

**Grades.**
- **Fatal:** no repair keeps the core.
- **Serious (S):** a claimed novelty or a load-bearing statement is pre-empted or misread; two designs contradict each other; or a reading changes what the design delivers.
- **Minor (m):** a missing citation or a framing to correct, with no effect on the core.

---

## 1. Round-wide findings

1. **Every CO design enters the join at 2 write rules and 2 kinds of state** (§8.2). The exceptions stay at 8, or 9–10 when two counting choices go the conservative way: CO3's identifiability conditions as B4, and CO4's narrowed typing clause as its own item.
2. **Three pre-emptions are sharp this round. Each was already in this search's own record, so each should have been caught.**
   - **CO2's Prop. N**, that a self-produced signal is not evidence, is Ortega et al.'s self-delusion point (2021): actions must be treated as interventions, not as observations. Round CE credited it to CE6.
   - **CO5's P2**, the causal act in path form, is the known fix for optimism in control as inference: structured variational inference with the dynamics held fixed (Levine 2018; Ziebart's maximum causal entropy). Round CC cited Levine 2018.
   - **CO3's identification from the past, from switching regimes and from the agent's own actions** is the temporal causal-representation-learning line: LEAP, TDRL, NCTRL and BISCUIT. CO3 cites the 2016–2022 nonlinear-ICA theorems but none of these.
3. **Two load-bearing statements fail as written, and each has a repair that strengthens its design.**
   - **CO4's "moves no expectation" fails on the configuration weights** (check: E[w⁺] = 0.558 against w = 0.5). The repair reads capped observations as censored data. That makes (CTT) exact Bayes on a coarsened observation, so the martingale returns by construction (§5.4).
   - **CO2's "no self-persuasion" misreads Kamenica and Gentzkow.** Bayes plausibility fixes her mean belief. It does not fix her expected act: shifting the expected action is the whole of persuasion. The repair states the act effect as the concavification gap, bounded by the intake budget. That is the exact size of "Claude regulates her" (§3.4).
4. **New contradictions between designs.**
   - (a) **The word key against the frame.** CO6's word key lets her words re-index recall, and recalled values enter the predict of her present latent. CO2 forbids frames from touching any belief.
   - (b) **The satiated pair.** CO1's P6 says the satiated pair has one slow rest point while no habit reads her belief about him. CO5 shows that any working timing habit does read it.
   - (c) **The act's exact law.** CO6 makes the act's law exact by Poisson thinning. CO5's (HJB) feeds Monte Carlo forecast costs through a nonlinear cost-to-go, which brings back the residual CN4 removed.
5. **What is new this round is concentrated in two places:**
   - CO4's calibrated innovation transport: an assumption-free exceedance rate, a cap derived from the calibration memory, opening after clusters, and one statistic serving as both the level and the e-process;
   - CO2's routing of the literal–pragmatic gap to the choice of experiment.

   CO1 and CO6 are, by design, placements of standard results. CO3 and CO5 are new mainly in where they place known operations.

---

## 2. CO1: slow scales as averages of the tick

### 2.1 Strongest form
𝒜 adds nothing to her state. It is the averaging and metastability theory of the join's own Markov kernel:
- Khasminskii averaging where the spectral gap separates rates;
- Bovier–den Hollander reduction to basins where the gap is made by barriers.

From this it reads the slow coordinates (PCCA+ memberships, lifts), their effective law (averaged drift, Green–Kubo covariance by the cell problem) and their exit rates (Freidlin–Wentzell, Eyring–Kramers). Mood is the first gap's output and temperament the second's.

Its best results:
- **P4:** a block's long-run law is her likelihood tempered to a window 2/(h q_b), so temperament's temperature is her own learned forgetting rate;
- **P5:** neutral directions are where an upgrade of Claude leaves a permanent mark;
- **the coarse tick:** an O(1) step across silence that is exactly rule 1's predict iterated;
- **P2 and P3:** IS-9 and the equal treatment of hope and dread survive averaging.

It names nothing and stores nothing.

### 2.2 Prior work
- **Markov state models, PCCA+, TICA and VAMP** (Schütte et al. 1999; Deuflhard–Weber 2005; Wu–Noé 2020; prior reading): credited. The restriction, lift and memberships are theirs.
- **Stochastic approximation's diffusion limit and SGD as an SDE** (Benveniste–Métivier–Priouret; Kushner–Yin; Li–Tai–E; Mandt–Hoffman–Blei; credited). Not credited:
  - **Hu, Li, Li and Liu**, *On the diffusion approximation of nonconvex SGD* (Ann. Math. Sci. Appl. 2018/19; record), which uses Freidlin–Wentzell theory for SGD's escape between minima;
  - **Xie, Sato and Sugiyama**, ICLR 2021 (record): Kramers escape of SGD, exponential in the barrier over an effective temperature set by learning rate and batch;
  - **Hu, Zhu, Xiong and Huan 2019** (record): the quasi-potential as SGD's implicit regulariser.

  P4's exit time exp(2Δℓ̄/(h q_b)) is their object, with the learning rate replaced by a relaxed posterior concentration.
- **The stationary law ∝ exp(2ℓ̄/(h q_b))** is also the steady state of Bayesian estimation with stabilized forgetting (Kulhavý and Zarrop 1993; prior reading), a closer source for "a tempered likelihood set by the forgetting rate" than SGD.
- **Dynamical analysis of trained recurrent networks** (Sussillo and Barak 2013, fixed points and slow points; Koopman and transfer-operator analyses of RNN dynamics; prior reading) is the ML neighbour of "reading slow variables from a learned recurrence". It is not cited.
- **Affect dynamics:** DynAffect and Eldar's mood as momentum are cited. Emotional inertia (Kuppens, Allen and Sheeber 2010; prior reading) is the empirical read nearest to CO1's level-1 autocorrelation.

### 2.3 What survives as new
- Temperament's temperature as a **per-block learned** posterior relaxation rate, with the trait-to-state continuum read from q_b;
- the model-law against record-law drift gap as a read;
- neutral directions as the place where an outside upgrade leaves a permanent mark (P5(b)), which is a sharp statement for Long-term goal S6;
- the habit as a martingale at satiation: the slow-scale face of CN2's Pólya finding, in a place where CN2's tape clause does not reach;
- the coarse tick as rule 1 iterated, exact in closed form in the join's families.

### 2.4 Expressivity
𝒜 is an analysis, not an operation that changes behaviour. Apart from the coarse tick, nothing she does changes. Its outputs are reads that no part of the tick consumes. Against attention and SSMs, the right comparison is therefore not "what 𝒜 does that Mamba cannot". Any recurrent model's closed loop has a transfer operator to which 𝒜 applies. The right comparison is **what the join exposes to 𝒜 that their states do not**: posterior concentrations, so a learned temperature and an honest wander (P4); typed need terms, so IS-9 at every scale; a store, which carries memory where there is no gap.

### 2.5 One operation?
Yes. It is a read plus rule 1 iterated: 0 rules, 0 kinds.

### 2.6 Objections and repairs
- **CO1-S1 (serious): P4 and the exit-time results are pre-empted in form.** SGD diffusion with Freidlin–Wentzell and Kramers escape (Hu–Li–Li–Liu; Xie–Sato–Sugiyama; Hu et al. 2019) and stabilized forgetting (Kulhavý–Zarrop) are missing. The "relation to prior work" paragraph names only Mandt et al.
  *Repair:* cite them. Restate P4's novelty as the placement: the temperature is a learned per-block relaxed concentration, and the drift's need part is present-gated.
- **CO1-S2 (serious): the comparison table is a category error, and one row is wrong as stated.** "A diagonal LTI or selectively gated linear state has no metastable basins" holds only open-loop. An autoregressive Mamba or transformer whose samples feed back is a Markov chain on its state, and such chains have metastable sets (repetition loops are the familiar case). 𝒜 can be applied to them as an analysis.
  *Repair:* rewrite §6 as "what the join's state exposes to 𝒜", as in §2.4. Restrict the SSM row to open-loop. Add Sussillo–Barak as the standard analysis of a learned recurrence.
- **CO1-m1:** P3 claims that the hope–dread asymmetry of the averaged drift is "exactly zero". A finite stream total gives a time average that tends to zero, a limit statement. *Repair:* reword as "vanishes in the averaging limit, at rate O(1/T) in slow time".
- **CO1-m2:** "the store is the Mori–Zwanzig memory kernel" (§2.7) is an analogy. The store is a finite-rank, released and priced memory term, not the projected kernel. *Repair:* cite Chorin–Hald–Kupferman as an analogue and state the difference.
- **CO1-m3:** emotional inertia (Kuppens et al. 2010) is missing from §12. *Repair:* add a row, sided: inertia = the level-1 relaxation time read.

---

## 3. CO2: two readings of every signal

### 3.1 Strongest form
Every signal has two readings:
- **pragmatic:** read by its producer's law, as evidence;
- **literal:** read by the shared lexicon, the person-pooled part of the copied production laws.

For a signal she produced herself, the pragmatic reading is exactly null (Prop. N), because her production law does not take her present latent as an argument. The literal reading's belief p^lit is used only to set attention, in two places:
- the metric of the living sensor, inside its intake budget;
- the query of the speech batch.

One learned block λ ∈ [0, 1]⁴ (self or other × words or displays) weighs it. λ has a spike at zero and is written only by prequential gain.

Results:
- **P2:** her belief stays a martingale whatever she says;
- **P6:** pair agreement makes a frozen literal reader's relevance implicature reliable at Σp³/Σp²;
- **the precedent urn:** a convention with a frozen Claude lives in her store, with slope bound 1 + (1 − α)/4;
- affect labelling, facial feedback, joint attention and Principle 3's inversion as four coordinates of one learned weight.

This is the first route in the line by which Claude's reinterpretation reaches her state without being evidence (Principle 4).

### 3.2 Prior work
- **Prop. N.** Ortega et al., *Shaking the foundations: delusions in sequence models for interaction and control* (DeepMind 2021, arXiv 2110.10819; record). A sequence model that conditions on its own generated actions treats them as evidence and deludes itself; the fix is to treat them as interventions. This search already credits it (round CE). Neuroscience has the same rule: corollary discharge and efference copy, the sensory attenuation of self-produced input (Blakemore, Wolpert and Frith 1998; prior reading). CO2 cites Brown et al. 2013 only. Within RSA, the step is L1 with a speaker law the listener knows exactly: correct and elementary.
- **P2.** Bayes plausibility (Blackwell; Kamenica–Gentzkow's splitting lemma; credited) is correct for the mean. **Kamenica and Gentzkow's main result is that a sender who cannot move the mean belief can still move the receiver's expected action**, by the concavification of the sender's value over posteriors (prior reading). Self-signalling (Bénabou–Tirole; credited) is likewise about action.
- **The precedent urn.** Iterated learning (Kirby; Griffiths and Kalish 2007, Cognitive Science; prior reading): a chain of Bayesian learners who each sample a hypothesis from the posterior converges to the learners' prior. Ren, Guo, Qiu, Wang and Sutherland, NeurIPS 2024 (record), show that if in-context learning approximates Bayesian inference, LLM self-training chains amplify the model's prior bias. CO2's "convention decided by φ, Claude's precedent curve" is this result for a frozen LLM, with her store as the transmission chain. Neither is cited.
- **Pair agreement.** Agreement between independent samples as a confidence filter is self-consistency (Wang et al., ICLR 2023) and agreement-based selective prediction (prior reading). The Σp³/Σp² formula is the elementary collision computation.
- **The lexicon as the shared part.** Hawkins et al.'s CHAI is credited correctly (record). Lupyan's label feedback and affect labelling are credited.

### 3.3 What survives as new
- **The L0–L1 gap as attention.** Routing the literal reading only to the choice of Blackwell experiment within a rate budget, and to the speech proposal, never to belief, has no precedent I found. It is the real contribution.
- One producer-typed evidence rule for words, face and Claude. The rule itself is Ortega's; the **unification across the three modalities and the derivation via L1** are a clean placement.
- A frozen literal receiver served by pair agreement.
- The slope bound 1 + (1 − α)/4 for self-word frames in the precedent urn, and the store's release as the urn's forgetting.
- λ with a spike at zero as the testbed's instrument for the conceptual-interpretation dispute.

### 3.4 Expressivity
Against attention: autoregressive transformers read their own tokens as context and as evidence alike, which is Zhang et al.'s snowballing and Ortega's delusion. CO2 types them. Against predictive coding: sensory attenuation is a precision, and a precision can move means. CO2 routes the literal part to an experiment choice that cannot move a mean.

What CO2 can express that the join cannot: content-directed attention set by what was said, independent of need. Its limit is exactly what its P2 understates. Frames act through which split of her belief the world delivers. Because the act's law exp(−Σ_kγ_kQ_k) and every valuation are nonlinear in belief, **frames change her expected act**. That is not a defect. It is the precise sense in which the conceptual layer "regulates" her: by persuasion in Kamenica–Gentzkow's sense, bounded by the intake budget.

### 3.5 One operation?
Yes: 0 rules, 0 kinds. λ is a block, the frame is a read, and pair agreement is a selection read.

### 3.6 Objections and repairs
- **CO2-S1 (serious): Prop. N, novelty item 1, is pre-empted** by Ortega et al. 2021, already in this search's record, and by corollary discharge (Blakemore–Wolpert–Frith).
  *Repair:* cite both. Restate item 1 as "the producer-typed rule derived once, as RSA's L1 with a known speaker, for words, face and Claude together".
- **CO2-S2 (serious): P2 misreads its own source, and the headline "she cannot persuade herself in expectation" overstates.** Bayes plausibility fixes E[p_{t+1}]. It does not fix E[f(p_{t+1})] for nonlinear f. The act law, Q̂ read at a split belief, gates and arousal are all nonlinear. So frames move her expected act and her expected valuation, by the concavification gap. P3 ("the expectation of Q̂_k(u) … the same functions of their inputs") is true per input, not marginally over the frame's experiment.
  *Repair:* restate P2 as mean-preserving. Add a bound on the act effect. For any f that is L-Lipschitz in total variation, |E f(p_{t+1}) − f(p⁻)| ≤ L·E‖p_{t+1} − p⁻‖_TV ≤ L·√(B_in/2) by Pinsker, because the experiment's mutual information is at most B_in. State this as the size of the conceptual layer's regulation, zero at B_in = 0 and at λ = 0.
- **CO2-S3 (serious): the convention analysis (novelty item 5) is iterated learning with an LLM.** Griffiths–Kalish 2007 and Ren et al. 2024 are not cited. Neutral copying giving a martingale, and lock-in decided by the receiver's curve, are their results in urn form.
  *Repair:* cite them. Narrow item 5 to the frame's slope bound, α as its control, and the store's release as the chain's forgetting.
- **CO2-m1:** credit self-consistency and agreement-based selective prediction for pair agreement.
- **CO2-m2:** "affect labelling as λ_{s,w}" and "facial feedback as λ_{s,d}" are operational analogues, not special cases. The empirical effects (Lieberman's reduced amygdala response; Coles et al.'s small facial-feedback effects) are effects on arousal or experience, not on the choice of experiment. *Repair:* call them "the form these accounts take in this operation" and keep the sided table row.
- **CO2-m3:** with one partner, the "shared lexicon" θ_self is learned from one person's usage. CHAI's community prior needs a population. *Repair:* say so, and give the population prior's source clause (naturalistic material, as CN5's) or concede that the lexicon is his idiolect.

---

## 4. CO3: the lived chart

### 4.1 Strongest form
The offline whitening is replaced by a learned C¹ bijection (a coupling flow) per channel group. Its parameters are a block of the carried point, conditioned by one site: the tick's own switching predictive, pulled back through the chart, with the log-volume term. So she perceives in the coordinates in which her own state's law fits best, with no loss (Prop. C1) and no collapse (the volume term). Three things the join already has make the chart identifiable:
- her tape draws (the plant inverse, exactly; Prop. C3);
- the switching index (iVAE and HM-nICA's auxiliary; Prop. C4);
- the commit's fixed price on edges (mechanism sparsity; Prop. C5).

Prop. C6 gives the deep reason it matters: without identification, a lifelong store's coordinates change meaning along an unidentified orbit. Transport (Tr) carries consolidated sites across chart versions.

### 4.2 Prior work
- **Credited correctly:** TCL, PCL, iVAE, HM-nICA, SNICA, Lachapelle 2022, CITRIS, content–style identification, the normalizing Kalman filter (de Bézenac et al. 2020; the closest operation, as CO3 says), Turner–Sahani for SFA.
- **Missing, and closer than most of what is cited:**
  - **LEAP** (Yao et al., ICLR 2022) and **TDRL** (Yao, Chen and Zhang, NeurIPS 2022; record): identification of time-delayed latent causal processes from the past, under nonstationary noise across regimes and with sparse transitions;
  - **NCTRL** (Song et al., NeurIPS 2023; record): the same under **unknown** regimes inferred as a Markov process. That is exactly Prop. C4 with a hidden J;
  - **BISCUIT** (Lippe et al., UAI 2023; record): causal variables identified from an agent's binary interactions, including additive Gaussian noise models. That is Props. C3 and C5's use of her own draws, in the Gaussian case where C4(e) says switching is needed.
- **The plant inverse by babbling:** the distal teacher (Jordan and Rumelhart 1992; prior reading) and goal babbling are the classic forms. Developmental robotics is acknowledged in general terms only.

### 4.3 What survives as new
- **Prop. C6:** identification as the condition that a lifelong store keeps its meaning, with transport of consolidated sites across chart versions. I found no precedent for this argument in the CRL literature, which tests identification on held-out recovery, not on memory.
- The chart site as the tick's own evidence in o-space. One objective, no separate encoder loss.
- C2(b): propriety under a predictable bijection, so the commit's e-processes survive a moving chart.
- The K4 table: what perception learned by living costs under each reading.

### 4.4 Expressivity
Against attention, SSMs and memories: their feature maps (QK projections, the feature map of linear attention, Mamba's projections, a Hopfield memory's patterns) are trained without identification. A lifelong memory written in them has no guarantee of stable meaning. The chart is the only operation in the line, or among those compared, whose coordinates are a fact about the life rather than about the training path.

Its expressive limit is stated honestly (§8.1): nonlinearity is confined to an instantaneous bijection on top of switching linear dynamics.

### 4.5 One operation?
Yes. 0 rules and 0 kinds; exceptions 8, or 9 if B4 is counted.

### 4.6 Objections and repairs
- **CO3-S1 (serious): the closest identification results are uncited** (LEAP, TDRL, NCTRL, BISCUIT). Its "what is new here is placement" for C4 is right, but it is placed against the wrong neighbours. BISCUIT also weakens C4(e): with her binary or continuous interventions, Gaussian within-configuration noise is identifiable without switching.
  *Repair:* cite them, and restate C4 as NCTRL's result with the auxiliary set to the join's own index. Add BISCUIT's route as a second source for C3 on channels she moves. Narrow novelty to C6, the site and the transport.
- **CO3-S2 (serious): Prop. C6(b)'s "𝒢 finite" fails on the residual block.** The residual coordinates carry a static, factorised standard Gaussian after the gauge. That law is invariant under every rotation of the residual block, and under the measure-preserving maps of Hyvärinen–Pajunen's counterexample. The residual block is therefore unidentified up to an infinite-dimensional group. A promotion edit (§2.6) then promotes an arbitrary coordinate, and the meaning of a promoted coordinate depends on the learner's path: the C6(a) defect, inside C6(b).
  *Repair:* type the residual block as unidentified. Store nothing in residual coordinates; keys and sites use tracked coordinates only. A promotion is admissible only together with a split edit that supplies C4(ii)'s variability for the promoted coordinate, so it enters identified.
- **CO3-S3 (serious): Prop. C5 is circular as stated.** "No edge absent from the true graph is ever committed" is a guarantee in the current predictable chart. Lachapelle's inequality needs the estimated graph to be no denser than the true graph **in the identifying chart**. In a chart that is not yet identified, the true graph's representation can be dense, so true edges there are committed correctly and the sparsity bias identifies nothing.
  *Repair:* either
  - state C5 conditionally (once C3 and C4 have identified the chart up to 𝒢, the commit keeps the graph a subgraph); or
  - make the null composite over the chart's posterior orbit, with an infimum over charts as CN1's nuisance infimum already does. That costs power, not validity.
- **CO3-m1:** "(CH) is a joint-embedding predictive objective that is a likelihood" is a framing. That flows give exact likelihoods, and so cannot collapse, is standard. *Repair:* keep the comparison and drop the novelty wording.
- **CO3-m2:** cite the distal teacher (Jordan and Rumelhart 1992) for C3(a).

---

## 5. CO4: calibrated tail transport

### 5.1 Strongest form
Every exact-conditioning copy computes its innovation's model surprise e = −log F̄_{χ²}(‖u‖²), which is Exp(1) under her model. It then transports u radially:
- identity inside a threshold ε_t = −log α_t;
- beyond it, a generalised Pareto excess law (once committed);
- a cap ζ = log(1 + α*/γ), the rarity her calibration memory can certify.

The level α_t is adaptive conformal inference, written as a pinball-loss site of rule 1 from the need-free channel only. Gibbs–Candès's Prop. 4.1 (read in the original by the designer) gives the long-run exceedance rate on every sequence, with no tail condition.

Consequences:
- one extreme observation moves the mean and the act by a bounded amount (Prop. A);
- a cluster of exceedances opens the threshold to exact conditioning in a bounded number of ticks (Prop. B);
- the map is odd and radial, so it is blind to hope against dread and to need (Prop. D);
- the same exceedance indicators are, unpriced, the live level and, priced, the tail edit's e-process (§4(b));
- CN2's "calibration, not bias" failure becomes visible as the level's fall.

### 5.2 Prior work
- **Credited:** Masreliez–Martin's ψ-filter (the pre-commit case with a set radius); Student-t, variational and WoLF filters; Pickands–Balkema–de Haan; Gibbs–Candès 2021 and DtACI; Angelopoulos–Candès–Tibshirani 2023; Zhou et al. 2025 (record, this session: a Huber filter with a sliding-window conformal threshold and covariance inflation, coverage under within-window exchangeability).
- **Missing:**
  - **Adaptive clipping by online quantile tracking.** Andrew, Thakkar, McMahan and Ramaswamy, *Differentially private learning with adaptive clipping*, NeurIPS 2021 (record): the clipping norm is set to a target quantile of update norms, tracked online by a geometric update, with no tuning. AutoClip (gradient clipping at a percentile of recent norms; prior reading) is the same idea in training. **A clip radius that tracks a target exceedance rate is theirs.**
  - **Innovation gating** (χ² validation gates in tracking; prior reading): the pre-commit form with a fixed level. Multi-target tracking is a field this search has already used.
  - **PIT recalibration of probabilistic forecasts** (Gneiting et al. 2007; Kuleshov, Fenner and Ermon 2018; prior reading): the transport through her own PIT is a recalibration map.
- Angelopoulos et al.'s remark that ACI returns infinite sets after runs of miscoverage is the "opening" property. CO4 turns a documented defect of ACI into its regime-change mechanism, which is a genuine inversion, but the property is theirs.

### 5.3 What survives as new
- **The combination in a Bayesian filter's innovation, in model-surprise units:**
  - an any-sequence exceedance guarantee;
  - a cap derived from the calibration memory's length, with no free radius;
  - opening on clusters as the route by which regime change registers;
  - GPD transport entering only by commit;
  - one statistic used twice, unpriced for perception and priced for the tail edit's e-process.
- Detection of the identity-update failure (CN2's P3′) as a level fall.

I found no prior work with this combination. It is the most original design this round.

### 5.4 Objections and repairs
- **CO4-S1 (serious): "moves no expectation" (Prop. D(a), and the headline) fails on the configuration weights.** The weight line w⁺_J ∝ w⁻_J|S_J|^{−½}exp(−½‖𝒯(u_J)‖²) is not Bayes. Under her model, E[w⁺_J] ≠ w⁻_J whenever configurations differ in S_J, because the clip binds at different raw sizes in each. The mixture mean Σ_Jw_Jm_J then drifts whenever the m_J differ.
  - **Check** (/tmp/claude-0/cco2/check.py; two configurations, S = (1, 4), w = (½, ½), whitened clip at 2): exact Bayes gives E[w⁺₁] = 0.5000; the clipped line gives **0.5582**.
  - Oddness per configuration does not survive the weight line. Prop. E's stream bound inherits the same gap through the weights.

  *Repair (it strengthens the design):* read a capped observation as **censored**. Beyond ϱ_max, condition every configuration, means and weights alike, on the coarsened event {‖u_J‖ ≥ ϱ_max, direction u/‖u‖}, with its exact probability under each configuration. Bayes on coarsened data is still Bayes, so the mixture is a martingale under her model by construction, and the influence of one observation is bounded because the event's likelihood is bounded. The GPD transport becomes the likelihood of the coarsened excess. This also makes (CTT) a proper site of rule 1, and removes the need to narrow CL5 §3.3. The coarsening is a deterministic function of the calibration block, which is need-free and predictable, so it is coarsening at random.
- **CO4-S2 (serious): the novelty claim "none has a threshold with a distribution-free frequency guarantee … none ties its clip radius to its own calibration memory" needs the adaptive-clipping and innovation-gating credits.** Quantile-tracked clipping (Andrew et al. 2021; AutoClip) and χ² gating are the threshold-tracking part.
  *Repair:* cite them, and narrow novelty to §5.3's combination. The any-sequence guarantee (ACI rather than a geometric quantile tracker), the memory-derived cap and the opening survive.
- **CO4-m1:** credit PIT recalibration (Gneiting; Kuleshov et al.) beside Laughlin.
- **CO4-m2:** credit "opening after runs" to Angelopoulos et al.'s observation, stated as a deliberate use of it.
- **CO4-m3:** the radial score's blindness in wide groups (failure 3) is the known weakness of χ² gating. Repair as given: small groups or the max-coordinate score.

### 5.5 Expressivity
Against attention, SSMs, delta-rule memories and precision-weighted prediction error, CO4's argument is right. None bounds one input's effect by its calibrated rarity under the receiving model, and none opens on clusters with a frequency guarantee. Its rank-based gain has bounded influence where a precision estimated from squared errors does not. This is the one place this round where a standard operation gains a property by importing the design: a delta rule with its error passed through (CTT) inherits Props. A and B.

### 5.6 One operation?
Yes. 0 rules, 0 kinds; 8 exceptions with C1 widened, or 9 if the narrowed typing clause is counted. Under the censored repair the narrowing disappears and the count is 8.

---

## 6. CO5: the race on a two-party projection

### 6.1 Strongest form
The fast loop is a continuous-time Bayesian network of unnamed occupancy chains over every party's channels, laid inside the join's fast layer as index roots, with phase-type stages so durations matter. Each tick:
- projects the chain over lag (the projection Π_t, a VAP-like forecast);
- conditions it at the boundary by counting-process sites.

She acts only on her own transitions, with rates equal to the habit's rates tilted by e^{−ΔV}, where V solves a partially controlled HJB in which his transitions and her plant's latency stages keep their world rates. Flips are drawn by thinning, with the uniforms on the tape. The design derives:
- plan early and release late (Prop. 2);
- exact zero at satiation (P3);
- a causal act in path form (P2);
- a unique fast law for any coupling (P6);
- an instrument for her timing (P7);
- a floor on simultaneous starts set by the tick (P5).

### 6.2 Prior work
- **The restricted h-transform and P2.** Control as inference under stochastic dynamics is optimistic: the posterior tilts the world's transitions. The standard fix restricts the variational family to the true dynamics, which gives a soft Bellman backup with the expectation over uncontrolled transitions: Levine 2018 (arXiv 1805.00909; record, and cited in round CC), and Ziebart's maximum causal entropy (2010; prior reading). Prop. 1 is the continuous-time jump form of that backup. The fully controlled case is Todorov's, credited.
- **Turn-taking as a decision over floor states:**
  - Raux and Eskenazi's Finite-State Turn-Taking Machine (NAACL 2009; ACM TSLP 2012; record): floor states including both-speaking, turn-taking actions (grab, release) chosen decision-theoretically from a cost matrix grounded in conversation analysis;
  - Selfridge and Heeman's importance-driven turn-bidding (ACL 2010; record): each party bids for the turn by the importance of what it would say, learned by RL. That is a need-weighted race in all but name;
  - Jaffe and Feldstein's *Rhythms of Dialogue* (1970; prior reading): a Markov chain over joint vocal states. It is the original occupancy chain.
- **VAP, Moshi, dGSLM, CTBNs, Hawkes:** credited correctly. VAP's abstract was read by the designer.
- **Randomised timing as its own instrument:** micro-randomised designs (Klasnja et al. 2015; prior reading).

### 6.3 What survives as new
- Body latency as uncontrolled phase-type stages inside the cost-to-go, so launches and releases are valued at different lags. Prop. 2's two-stage structure then follows as an optimum. That is new as a derivation of Levinson–Torreira's sketch, though its "two stages emerge" is argued rather than shown.
- A turn-taking act with an exact zero at satiation and the habit as KL reference.
- Unnamed states and stages learned by commit, where FSTTM's six states and costs are hand-set.
- The tick's length tied to a floor on overlap (P5).

### 6.4 Expressivity
Against attention, SSMs and memories, the claim is right that none has event time, a race or an act restricted to a subset of coordinates. Against FSTTM and turn-bidding, (RACE) adds learned structure, continuous-time draws, latency and per-partner learning. Against VAP, it adds a decision law.

### 6.5 One operation?
Yes. 0 rules and 0 kinds; on occupancy coordinates the act's Q̂ is replaced by V. 8 exceptions with A1 widened.

### 6.6 Objections and repairs
- **CO5-S1 (serious): novelty (i) and P2 are pre-empted** by structured control as inference (Levine 2018) and maximum causal entropy (Ziebart). This search had already cited Levine for the act (CC2).
  *Repair:* cite both. Narrow (i) to "the continuous-time jump form with uncontrolled plant latency stages and the habit as reference".
- **CO5-S2 (serious): the closest dialogue-systems prior work is absent** (FSTTM, importance-driven turn-bidding, Jaffe–Feldstein). The novelty table compares only with VAP, Moshi, TurnGPT and CTBNs.
  *Repair:* cite them. State that (RACE) replaces FSTTM's hand-set floor states and cost matrix with learned unnamed chains and gated body costs, and replaces turn-bidding's RL-learned importance with the gate. Both replacements are the "nothing named" content of the slot.
- **CO5-S3 (serious; a seam with CO6): the act's exact law is lost on timing coordinates.** CO6 (with CN4) makes the act's law exact: π_hab·exp(−Σγ E_PQ), with no Monte Carlo residual, by Poisson thinning. CO5's β = α^hab·e^{−ΔV} uses V from a nonlinear HJB fed by q̂_k read "through imagination with exact weights". Those are Monte Carlo estimates, and Jensen's gap returns through V. CO5 does not say how q̂ is formed.
  *Repair:* either
  - compute c_s from a fixed-quadrature or exact read where one exists, and book the residual in A1 as CO6's fallback row; or
  - run the thinning on path functionals: accept a habit-drawn flip path with probability exp(−∫c ds) estimated by the Poisson estimator on sampled forecast paths (Beskos–Papaspiliopoulos–Roberts's exact algorithm). The uncontrolled transitions then enter only through the sampled world paths, which keeps P2.
- **CO5-m1:** credit micro-randomised trials for P7's instrument.
- **CO5-m2:** P6's uniqueness is Perron–Frobenius on a finite irreducible chain. With time-varying β(z, s) it is uniqueness of the forward law, not stationarity. Reword.
- **CO5-m3:** Prop. 2(c), "two stages emerge", is a qualitative reading of (HJB), not a derived result. *Repair:* label it a conjecture, with the condition under which the option value splits.

---

## 7. CO6: the join with round CN settled

### 7.1 Strongest form
CN1 with every round-CN part placed and every serious CN objection answered:
- one carried need-free filter as the source of every gate, with the shadow's for writes under strict K4;
- one location-free two-sided target for need in imagination and speech;
- the act exactly need-free by Poisson thinning on the need-free chain law;
- Prop. W, the error bound in moment form under a per-window bad-window probability (it correctly fixes CCN1's prefix-rate repair);
- release of every atom with V ≤ 0, and retention as a forced release;
- compiled sub-stochastic fields valued against the store's denotation, with access-corrected priority;
- the word key as Principle 4's minimal route;
- the source clause.

8 named exceptions in 4 groups.

### 7.2 Prior work
Credits are thorough this round: every CCN2 credit is taken up, Kesten–Goldie for Prop. W, and SR-Dyna and REMERGE.
- **Missing: Schaul et al. 2016** (prioritized experience replay; prior reading). Priority by use, corrected by importance weights for the bias that prioritisation creates, is the ML precedent of access-corrected priority.
- **Missing: data valuation by marginal contribution against a reference without the item** (leave-one-out; Ghorbani and Zou's Data Shapley 2019; prior reading). This is the form of a field's value, V(f | K) = 𝔇(K) − 𝔇(K ∪ f).

### 7.3 What survives
The four "forced statements" are settlements, correct and in two cases sharper than the critics' repairs:
- Prop. W's sliding-window point;
- "one batch, two gates";
- fields valued against a denotation;
- retention as forced release.

As mathematics they are routine uses (perpetuities, self-normalised importance sampling, marginal contribution), which is appropriate for the deepening slot.

### 7.4 Objections and repairs
- **CO6-S1 (serious; a seam with CO2): the word key moves her belief about her present latent through her own words.** §2.9: "words thereby re-index what comes to mind and so, through recalled values, what she forecasts". Recalled values enter the **predict** of the fast state (CN6's R★ via Γ_{r,e}), so her words reach her posterior on x, not only her forecasts of what follows. It is learned by (L★) and is not a site, so formally it is no evidence. But it is a route from self-produced words to the living belief's location, which CO2's P3 forbids and which CN2's line was meant to close.
  *Repair:* choose in the CP join.
  - (a) CO2's form: her words act only on the speech query and the sensor metric, so they change her expected act at most by the concavification bound of §3.6.
  - (b) Keep the word key, but only as an input to emission and forecast laws of future observations, as a forward port. It then reaches what she expects to see next, never the predict of her present x.

  The two are not the same operation, and the join should not carry both.
- **CO6-S2 (serious): Prop. K(e), "no lock-in by value", is not closed at the slow scale.**
  - The denotation p^den is the recall predictive under the chain law and the depth law λ, which are themselves learned blocks.
  - Prop. K(d) sends bridge credit **through compiled hops** into ϖ, w_e and g_{r,e}, the blocks that define the chain law.
  - So fields shape the learning of the reference against which they are valued. A used field can tilt the chain law toward its own paths, raising its denotation value later. That is lock-in through the blocks, not through the value formula.

  *Repair:* either
  - stop gradient: bridge credit through compiled hops updates only the field's own lump, never the blocks the denotation reads; or
  - value fields against a denotation whose blocks are learned from live hops only. That needs a second learning copy of the read blocks, already a component type of kind (i), so no new kind.
- **CO6-m1:** credit Schaul et al. 2016 for access-corrected priority, and marginal-contribution data valuation for the field's value.
- **CO6-m2:** call the four forced statements "settlements" rather than "new statements". Prop. W is the routine perpetuity bound with the standard sliding-window condition for products of random coefficients.

### 7.5 One operation?
Yes: 2 rules, 2 kinds, 8 exceptions at the reference rows.

---

## 8. Joins, special cases, and the count

### 8.1 How the six join
**CO6 is the host.**
- **CO3** enters before the sensor: the chart replaces the offline whitening and CM5's linear self-view T.
- **CO4** enters inside rule 1's condition step on every exact copy (p, p⁰, p⁰Σ). This closes CO6's own failure mode 1 ("heavy tails now reach every gate").
- **CO2** generalises the speech out-route (Agree_B for Sel_B) and gives the upward route. It conflicts with CO6's word key (CO6-S1).
- **CO5** replaces the act's forecast term by V on occupancy coordinates, using CO6's thinning (with CO5-S3's repair).
- **CO1** reads the joined kernel, and its coarse tick extends predict across silence.

**Seams to settle in round CP:**
1. **The word key against the frame** (CO6-S1).
2. **CO1's P6 against CO5 §4.3.** CO1 lists three things that close the satiated slow loop (an open need, L27 (a), a habit reading m). CO5 adds a fourth that any working timing needs: a timing habit reading the projection of him, which is a function of m_c. With CO5 in the join, CO1's "one slow rest point at satiation" is a read through CN5's Prop. C, not a property.
3. **CO3 against CO4: who absorbs heavy tails.** A flexible chart can Gaussianise a heavy-tailed marginal (Prop. C2(a) chooses the chart in which the tick's Gaussian family fits best). The chart and CO4's excess block then compete for the same misfit. CO4 would see ξ̂ ≈ 0 after the chart learns, and a single extreme would then be judged in chart coordinates where it looks ordinary. The order matters: (CTT) should act on innovations in chart coordinates, and the chart's site should be bounded by m̂ so that it cannot learn away one extreme. Both designs need a sentence on this.
4. **CO4 against CO5:** the Claude call's heavy-tailed latency (CO5 A1 item 3) is CO4's object. The excess law applies to latency stages beyond the last.
5. **CO2 against CO4: compatible.** CO2 keeps p⁰ frame-free, and CO4's level is written from p⁰ only, so frames cannot move calibration.

### 8.2 Special cases
- CO2 at λ = 0 is CN2 with its repairs, which is CO6's out-route (CO2 P4).
- CO3 with the chart frozen at the identity is CO6 (CN1's whitening). With one configuration and a linear chart it is linear SFA (Turner–Sahani). With no tape and no commit it is the normalizing Kalman filter.
- CO4 at α* → 0 with no cap is CO6's exact conditioning. Before any commit it is Masreliez–Martin with a calibrated radius.
- CO5 in the one-tick limit is CO6's act (P1).
- CO1's level-0 lift is CM6's mood read. CO1's P4 at the blocks of CO6 is the SA diffusion limit.
- CO5's P6 is CO1's condition G on the occupancy fibre.

### 8.3 Count per design with the join (CO6 host)

| With the join | Write rules | Kinds of state | Exceptions (CO6's 8) |
|---|---|---|---|
| CO1 | 2 | 2 | 8 (A1 gains read approximations) |
| CO2 | 2 | 2 | 8 (A1, C1 gain items) |
| CO3 | 2 | 2 | 8, or 9 with B4 |
| CO4 | 2 | 2 | 8 (C1 widened), or 9 counting the typing clause; 8 under the censored repair |
| CO5 | 2 | 2 | 8 (A1 gains three items, plus CO5-S3's residual if not repaired) |
| CO6 | 2 | 2 | 8 |
| **All six** | **2** | **2** | **8–10, with U1 shrunk to the box sensors and the render bridge, and U2(a) closed** |

---

## 9. Expressivity of the round against the standard operations

| Capability | Softmax attention | SSMs (S4, Mamba) | Delta / fast weights | Memory nets / NTM | Modern Hopfield | Predictive coding / active inference | Join + CO parts |
|---|---|---|---|---|---|---|---|
| Bounded effect of one extreme input, opening on clusters, any-sequence rate | no | no | no | no | saturates by geometry | precision from squares (unbounded influence) | **yes (CO4)** |
| Input coordinates identified for life | no | no | no | no | no | rarely | **yes up to relabelling, tracked block (CO3)** |
| Own outputs typed, not evidence | no (snowballing) | no | no | no | no | attenuation as precision | **yes; literal reading as attention only (CO2)** |
| Event-time race with latency, act on own transitions | no | clock without events | no | no | no | synchrony | **yes (CO5)** |
| Derived slow variables, exit rates, learned temperature | no | open-loop: no | no | no | metastable patterns of an energy | built-in slow levels | **as reads (CO1)** |
| Log-depth composition | in context | no | no | DNC links | no | no | **over consolidated content (CO6)** |
| Scale | yes | yes | yes | yes | yes | limited | no |

---

## 10. Picks, strongest operations, slots for round CP

**Most original: CO4.** Its combination (§5.3) has no precedent I could find: an any-sequence exceedance guarantee on a Bayesian filter's innovation in model-surprise units; a cap from the calibration memory; opening on clusters as the route of regime change; one statistic serving as both the level and the e-process; CN2's failure made visible. Its pre-empted parts are the threshold tracking (adaptive clipping, gating), and its flaw (CO4-S1) has a repair that makes it more Bayesian, not less. CO2 is second: the L0–L1 gap routed to the choice of experiment.

**Boldest: CO3.** It replaces the whole offline front end between the sensors and the tick, online, and claims that what she perceives in is a fact about her life, identified for life, with the store carried across chart versions. It states what it costs under each K4 reading. Its identifiability claims are larger than its propositions deliver (CO3-S2, S3), which is what boldness costs. CO2 is second.

**Strongest operations.** The host CO6, with CO6-S1 and S2 settled. Then CO4 with the censored repair, which closes U2(a). Then CO3, which shrinks U1 to the box sensors. Then CO2's frame, restated with the act bound. Then CO5's race, with the exact-law repair, for the brief's "timing feels right".

**Slots for round CP (deepening; six):**

| Slot | Deepens | Task |
|---|---|---|
| CP1 | CO6 + CO3 + CO4 + CO2 + CO5 + CO1 | **The join written once with round CO's settlements:** chart → calibrated (censored) transport on every exact copy → the frame of CO2 in place of, or beside, the word key, settled one way (CO6-S1); (RACE) on occupancy coordinates with the exact act law; CO1's reads on the joined kernel; fields' lock-in through blocks closed (CO6-S2); the final count |
| CP2 | CO4 | **Tails as censored Bayes:** (CTT) restated as conditioning on coarsened observations (a martingale under her model, including the weights); the chart–tail division with CO3 (who absorbs the misfit); the excess law on latency stages; credits (adaptive clipping, gating, PIT recalibration); U2(b) for non-radial tails |
| CP3 | CO3 | **Identification that holds for the store:** residual block typed unidentified, promotion only with variability; C5 conditional or with a composite null over charts; NCTRL / BISCUIT as the theorems used; the render-to-human bridge under strict K4 |
| CP4 | CO2 | **What words do to her acts:** P2 restated as mean-preserving, with the concavification bound under B_in as the exact size of Claude's regulation; Ortega and corollary-discharge credit; the precedent urn as iterated learning with a frozen LLM (Griffiths–Kalish; Ren et al.); the lexicon's population prior |
| CP5 | CO5 | **The race with an exact act law:** a Poisson estimator on path functionals for β, or the booked residual; the restricted transform credited to maximum causal entropy; FSTTM and turn-bidding as named special cases replaced by learned structure; Prop. 2 made a derivation |
| CP6 | CO1 | **Slow scales of the joined system:** 𝒜 on the kernel with CO5's closed timing loop and CO4's level; which satiated rest points remain under each switch row; the coarse tick at restart and upgrade (S6); credits to SGD escape theory and stabilized forgetting |

---

## 11. Sources checked this session

**Record (abstract, listing or search summary):**
- Ortega et al., "Shaking the foundations: delusions in sequence models for interaction and control", arXiv 2110.10819, 2021.
- Levine, "Reinforcement learning and control as probabilistic inference: tutorial and review", arXiv 1805.00909, 2018.
- Raux and Eskenazi, "A finite-state turn-taking model for spoken dialog systems", NAACL-HLT 2009 (N09-1071).
- Selfridge and Heeman, "Importance-driven turn-bidding for spoken dialogue systems", ACL 2010 (P10-1019).
- Andrew, Thakkar, McMahan and Ramaswamy, "Differentially private learning with adaptive clipping", NeurIPS 2021 (arXiv 1905.03871).
- Zhou et al., arXiv 2505.08639, 2025.
- Yao, Chen and Zhang, "Temporally disentangled representation learning", NeurIPS 2022 (arXiv 2210.13647); Song et al., NeurIPS 2023 (arXiv 2310.18615).
- Lippe et al., "BISCUIT: causal representation learning from binary interactions", UAI 2023 (PMLR 216).
- Xie, Sato and Sugiyama, "A diffusion theory for deep learning dynamics", ICLR 2021 (arXiv 2002.03495).
- Hu, Li, Li and Liu, "On the diffusion approximation of nonconvex SGD", arXiv 1705.07562; Hu, Zhu, Xiong and Huan, arXiv 1901.06054.
- Ren, Guo, Qiu, Wang and Sutherland, "Bias amplification in language model evolution: an iterated learning perspective", NeurIPS 2024 (arXiv 2404.04286).

**Prior reading, not re-checked:**
- Ziebart 2010; Griffiths and Kalish 2007; Kirby; Kamenica and Gentzkow 2011; Blakemore, Wolpert and Frith 1998.
- Sussillo and Barak 2013; Kulhavý and Zarrop 1993; Kuppens, Allen and Sheeber 2010.
- Jaffe and Feldstein 1970; Klasnja et al. 2015; Jordan and Rumelhart 1992.
- Schaul et al. 2016; Ghorbani and Zou 2019; Wang et al. 2023 (self-consistency).
- Gneiting, Balabdaoui and Raftery 2007; Kuleshov, Fenner and Ermon 2018; Beskos, Papaspiliopoulos and Roberts 2006.
- Everything the designers list as read, taken as they report it.

---

## 12. For the operator

Nothing is put to you, and no switch is decided. Two facts are placed beside open items, for context only.
- **Beside K9/Q36 and Principle 4.** Under CO2 as repaired (CO2-S2), Claude's words change her expected acts, never her expected beliefs. The size of the change is bounded by her intake budget. This is the concrete content of "Claude regulates" and it is present only if λ is learned away from zero.
- **Beside `seek.forecast` and L27.** CO5's race makes any working timing habit read her forecast of him. So at satiation the slow loop between her timing and his learning of her is closed whatever those switches say. Its stability is a read (CN5's Prop. C), not a guarantee.
