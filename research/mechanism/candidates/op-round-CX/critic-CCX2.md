# Critic CCX2 on round CX: originality against prior work, and expressivity

Critic CCX2, round CX (a widening round; full pace), 2026-12-14. Angle (00-brief.md, Critique table): originality against prior work, read in the original (ML, neuroscience, physics, mathematics); what is genuinely new; expressivity against attention, SSMs, memories and each field's own standard operations.

## Summary table

| Design | Serious | Minor | Fatal |
|---|---|---|---|
| CX1 need as her own response mechanism | 2 | 3 | no |
| CX2 need as a privacy loss | 2 | 4 | no |
| CX3 one certificate for every switching sequence | 1 | 4 | no |
| CX4 the tropical frontier | 2 | 4 | no |
| CX5 what she did not cause selects what lasts | 3 | 3 | no |
| CX6 the join typed by its readers | 2 | 3 | no |

**Most original: CX4.** It is the only design this round that adds a forward capability no operation in the join, and none of attention, SSMs, delta-rule memories or Hopfield memories, has: refresh without accumulation (idempotency) beside the join's counting members, with a period theory read from learned arcs. It also ties that member to the join's own conditioning step by dequantization, so it is one operation at two temperatures rather than a second algebra. Second: CX1, for the agent as her own response mechanism, with a model-free design weight taken from her own tilt.

**Boldest: CX5.** It replaces ℛ♯ on every learning block, drops wall-time ageing altogether, and gives up ignorable gated evidence to buy a per-path statement with no repair. Second: CX2, which claims one composable number bounds every corner of W‴ in law.

**Read, as the brief binds.**
- Round CX's 00-brief.md; problem-core-operation.md; brief.md (Goal, Long-term goal, Principles); constraints.md §§1–3 with the annotations (K2, K5, K9, K13); problem-internal-state-v2.md (IS-9 as carried).
- report.md: the summary after round CW, Report 99, the open-questions list.
- Round CW: 00-brief.md; CW1 skimmed; critic-CCW2.md (my predecessor) in full; the CX slot tables and the objections against each parent in critic-CCW1.md and critic-CCW3.md.
- CX1–CX6: CX1, CX3, CX4, CX5 in full; CX2 §§0–16 in full; CX6 §§0–0.1, the ledger head, §§2.5–2.6, 4, 5 in full, the rest skimmed.

**The repository was searched before anything is called uncredited** (markdown under research/, round CX excluded). Terms: differential privacy, Rényi, exponential mechanism, privacy amplification, joint spectral radius, polytopic, switched, dwell, max-plus, tropical, Maslov, clonal, immun, co-stimulation, anergy, Fixed-Share, Forget-me-not, Grossberg, Precup, IPCW, Shimodaira, Takagi.
- **In the record, and not credited by the design that needs it:**
  - an RDP ledger over every route, closed under adaptive composition and post-processing, with its sign-blindness stated: research/influence-bounds-synthesis.md (2026-11-26, from the notes on Mironov 2017, Kairouz et al. 2015, Rogers et al. 2016, Jain et al. 2021) and research/foundations/design-cayley-ledger.r1.md (a Gaussian-RDP lifetime ledger for a held episode) → CX2;
  - a mode-dependent polytopic certificate under state-dependent switching (Costa, Fragoso and Marques): CQ1 Prop. F(a) and CQ2 F′; common quadratic Lyapunov functions and the JSR named as precedent in CCF2 and CG1 → CX3;
  - max-plus timing proposed as a slot twice (CCQ1's CR3, CCT1's CU2) and judged "notation, not a mechanism" for a core in research/new-core-search-synthesis.md (after Zhang, Naitzat and Lim) → CX4;
  - clonal selection with two-signal co-stimulation, anergy to self-kind input, homeostatic competition for niches, memory as a secondary response and need licensing: IS-v2 round A's P4 (with critics C6, C7) and round C's C9 → CX5;
  - Fixed-Share as "Bayes with uniform mutation", and populations of memories (Suchow, Bourgin and Griffiths 2017): CCI2 → CX5.
- **In the record and credited:** Rubin 1976 and design ignorability (CW3, CCW2, CCW3); off-policy ratios as site weights (CQ2's design weight, CW3); Rothblum, Rantzer, Mason–Shorten (CCW2, CW6); K5's latch (CX4 credits it); the secure multi-execution reading of labels (CCW2).

**Source status.** "Checked" means I saw an abstract, record or summary this session by web search. "Prior reading" means I did not re-check it. See §10.

**Checks** (/tmp/claude-0/ccx2/check.py → check.out). Five identities on random or fixed numbers. None models her, a partner or a scenario.

| Id | What | Result |
|---|---|---|
| K1 | CX4's refresh rule, v(t) ≥ H(t−1) − δ, on an input held at a constant level for 10 ticks | 10 refresh events, one per tick. A held input is an event at every tick |
| K2 | CX1's design derivative ω^∅ (RN), multiplied over 5 ticks of random tilted draws, against CX2's realised loss L_T | L_T + Σ log ω^∅ = 2.8·10⁻¹⁶. The two designs compute one quantity: ω^∅ = e^{−L_T} per path |
| K2b | CX2's Prop. IW against CX1's variance formula | E_π[w²] = exp D₂ to machine precision; the same identity |
| K3 | CX5's (SEL) with uninformative co-stimulated sites, ε = 0.05, M = 5 | abundances relax to uniform; deviation 0.035 after 60 reactivations = 0.76·(1 − ε)⁶⁰. The floor is a relaxation on the reactivation clock |
| K4 | CX4's Prop. CW6-T on CX3's X4 open mode A = [[1, −0.5], [0.4, 0]] | λ_⊗(log|A|) = 0, so the test reports "cannot contract", while ρ(A) = 0.724. Only the comparison certificate fails (ρ(|A|) = 1.171) |
| K5 | CX3's product weights over the need cube, K = 3 | sum 1.0 (the multi-affine interpolation of polytopic LPV) |

**Grades** (as CCW2). Fatal: no repair keeps the core. Serious (S): a claimed novelty is pre-empted, a load-bearing statement fails as written, or two designs contradict each other on something the join must settle. Minor (m): a missing credit or a framing to correct, with no effect on the core. Every objection carries a repair.

---

## 1. Round-wide findings

1. **No design adds a write rule or a kind of state.** All six stay at 2 and 2. Three (CX2, CX3, most of CX6) are reads; CX1 is a typing of messages; CX4 adds a carried statistic and blocks; CX5 enlarges index roots that already exist. The round widens what the join can *say* about itself more than what it can *represent*; CX4 is the exception.

2. **One quantity, found twice.** CX1's design derivative to the never-needy design and CX2's realised privacy loss are the same per-path log-likelihood ratio of her life, with opposite sign (K2). CX2's Prop. IW and CX1's 𝔡 = ∞ variance are the same Rényi-2 identity (K2b). CX6's (DES) is the same ratio again, clipped. The join should carry it once, as one read with three uses: a weight for design readers (CX1), a ledger (CX2), a clipped site weight in a misspecification row (CX6).

3. **One switched bound, found three times.** CX3's union comparison matrix N^∪, CX4's entrywise max N̂ (Prop. SW) and the common r that CX2's (MARK)(e) needs are the same object. CX3 gives the upper side and the switched Jordan chains; CX4 gives a cheap lower side (a tropical circuit witness); CX2 runs its hidden-mark recursion on it. CX5's Prop. ST adds one uniform piece (the index root is Doeblin-minorised by the floor).

4. **Contradictions the join must settle.**
   - **Which self a block's design refers to.** CX1 takes the reference from the block's *sites* (J_b, the common gate factor of its site monomials). CX5 (𝒦_b) and CX6 (R(b)) take it from the block's *readers*. They disagree on one corner: a block with ungated readers whose every site is gated.
     - CX1 ages it on its own sampling design, so need's past intensity enters a read at zero deficit (CX1 states this as the positivity corner).
     - CX6 counts no R-exposure, so only `own.time`'s Δ can revise it (lock-in unless that switch is set).
     - CX5 never writes its lasting fields at all.
     Three answers, one corner. This is the round's main open seam.
   - **Whether evidence is reweighted.** CX1: likelihood readers are never weighted (Rubin's first tier; Shimodaira: unweighted is optimal under correct specification). CX6: write-copy sites of others' conduct are weighted to the habit's design by a clipped act-law ratio. CX5: gated evidence is dropped from need-free-read lasting state. CX4 (Prop. CI) and CW3 agree with CX1.
   - **The certificate under a moving kernel.** CX6 keeps per-tick Γ_t and a ‖T_{t+1} − T_t‖ term; CX3 shows per-tick typing misses switched Jordan chains (its X1) and that the tilt-variation distance never decays on held directions, and replaces both by union typing and the filtered fibre.
   - **The leak beyond the voices she has made.** CX2 (Prop. SENS: a declared worst-case sensitivity over her innate range), CX5 (Prop. LK: lasting state masked on her declared emission support), CX6 (a conformal envelope; outside it, occlusion). CX1's Prop. POS says why the last is the identified one.

5. **Pre-emptions from outside and inside the record**, each with the design that needs it:
   - CX1's (RN) is per-decision importance sampling with a known behaviour law; its Poisson estimators are the Poisson estimator of exact-simulation methods; its variance is the Rényi-2 bound of importance weighting.
   - CX2's ledger is the repository's own influence-budget synthesis with a different secret; the Rényi loss of a tilt is the closed form for exponential families.
   - CX3's polytope is multi-affine polytopic LPV (Takagi–Sugeno and TP-model form), and a polytopic switched certificate was already in CQ1/CQ2.
   - CX4's bracket is Friedland's and Gaubert's; max-plus identification from data exists (De Schutter, van den Boom and Verdult).
   - CX5's frame is IS-v2's P4 and C9; its floor is Fixed-Share; its return to old regimes is the Forget-me-not process.
   - CX6's reader-set intersection is the effective reader set of the decentralized label model.

---

## 2. CX1: need as her own response mechanism

### 2.1 Strongest form
Experience reaches her state only as site messages, and CX1 decides which message each reader takes. Because she causes her own missingness from what had already reached her, it is sequentially MAR relative to her full record with no model (SELF-MAR). Readers split into likelihood readers (beliefs, block evidence, branch weights, takeover), which take need-shaped sites as observed and drop the mechanism, and design readers (age, exposure, jump mass, the hazard's labels), which take their sites at a reference design through an exact Radon–Nikodym weight computed from her own tilted act law. That weight has full support, a per-tick bound, unit value at satiation and an unbiased estimator from the sampler she already runs. The fill is never data (observed information only). Positivity decides between reweighting and typing a statistic missing, and CW1's envelope rule follows. MNAR is reached only by coarsening, misspecification and the world's own hiding, each with a treatment. Three clauses become one.

### 2.2 Prior work
- **Sequential ignorability of an adaptive design** (Robins 1986; Hadad et al. 2021; Zhang, Janson and Murphy 2020, all credited): SELF-MAR is this, stated for an agent; CX1 says so.
- **Off-policy evaluation with a known behaviour law** (Precup, Sutton and Singh 2000; Retrace; V-trace; credited): (RN) is the per-decision ratio with target = the same agent with gates closed.
- **Unbiased estimators of e^{±Q} by Poisson thinning** (prior reading): the "Poisson estimator" of exact simulation of diffusions (Beskos, Papaspiliopoulos and Roberts 2006) and random-weight particle filters (Fearnhead, Papaspiliopoulos and Roberts 2008); Wagner's unbiased estimators of exponentials. Not credited.
- **Variance of importance weights as exp D₂** (Cortes, Mansour and Mohri 2010; Metelli et al. 2018 for policy optimisation; prior reading). Not credited.
- **Missing information principle, Kenward–Molenberghs, ACMV, δ-tilt sensitivity** (credited and correctly used).

### 2.3 What survives as new
- Reader tiers as the typing of one agent's messages, so the weights never enter the tick's contraction.
- The reference design per block read off its sampling grammar (J_b).
- The reading of the join's draft labels as a pattern-mixture model with the complete-case restriction.
- The model-free design weight, which exists only because the agent's act law is an exact tilt she samples herself.

### 2.4 Expressivity
None added about the world, as CX1 says. Against attention: softmax weights are a Radon–Nikodym derivative of a Gibbs tilt over keys, and (RN) is its inverse applied only to design statistics; linear attention has no normaliser and cannot form it. Against Mamba: the selective step is a content-driven clock with no known sampling law, so it cannot be corrected; (AGE^J) is a selective clock with the selection undone where it describes the design. That is a real and well-argued distinction.

### 2.5 Objections and repairs
- **CX1-S1 (serious; load-bearing derivation). The design tier is not Rubin's second tier.**
  - *Problem.* Rubin's sampling-distribution result (checked) is about frequentist inference on the *same* parameter θ, and needs MAR plus "observed at random", with inference conditional on the observed pattern. CX1's design readers (information age, injected jump mass, the hazard's labels) are not sampling-distribution statements about θ. They are estimands *defined under a counterfactual design*: "how much would the self this block serves have seen". That is an off-policy estimand (the target-policy value of a functional of the record), whose identification is the g-formula or importance sampling, not ignorability. Under the actual design and MAR, a sampling-distribution statement about age is perfectly valid for the actual life; it is wrong only because the estimand is the never-needy life's age. So the principle "ignorable for likelihood, not for the design" is right in effect but derived from the wrong theorem, and Kenward–Molenberghs (expected versus observed information) does not bear on it.
  - *Repair (keeps the core).* State (d″) as **estimand typing**: a reader whose estimand is a law of the world takes observed messages unweighted (Rubin's first tier); a reader whose estimand is defined under a reference design of her own conduct takes the off-policy weight to that design. Credit OPE and the g-formula as the derivation, keep Rubin for the first tier only. The statement is then exactly CX6's (RT-e), and the two designs converge on one clause.
- **CX1-S2 (serious; contradiction with CX5 and CX6). The reference comes from sites in CX1 and from readers in CX5 and CX6.**
  - *Problem.* For a block whose readers include an ungated one and whose every site type is gated, J_b ≠ ∅ while R(b) = 𝒦_b = ∅. CX1 refers its age and revisability to J_b's design, so need's past intensity reaches a read at zero deficit (its stated positivity corner). CX6 locks the block unless `own.time` lets Δ inject mass; CX5 never writes it. The brief asked for one principle; the round gives three answers on exactly the corner where positivity fails.
  - *Repair.* Take the reader-typed reference (it is the one IS-9 needs) and make CX1's J_b the identified fallback, entered only as a priced row that the commit may switch on per block, with the positivity corner reported. Alternatively give such blocks a gated reader (CX5's suggestion), which removes the corner by wiring. The join must write one of the two; neither decides a switch.
- **CX1-m1. Credits.** The Poisson estimator (Beskos, Papaspiliopoulos and Roberts; Fearnhead, Papaspiliopoulos and Roberts), and exp D₂ as the importance-weight variance (Cortes, Mansour and Mohri; Metelli et al.).
- **CX1-m2. One quantity with CX2.** ω^∅ = e^{−L_T} on every path (K2), and the ESS identity is CX2's Prop. IW (K2b). *Repair:* carry it once as a read of the index root; CX1 uses it as a weight, CX2 as a ledger.
- **CX1-m3. 𝔡 = ∞ without truncation.** The exact weight with variance exp ΣD₂ is a row only, and CX1 names Retrace truncation as its repair; state that truncated weights are the self-normalised/clipped estimators of Ionides (2008) and that clipping breaks "exact" (the same issue as CX6-S2).

---

## 3. CX2: need as a privacy loss

### 3.1 Strongest form
Every route by which a deficit reaches a draw is an exponential tilt of a need-free base law with natural parameter built from gate monomials, so it is zero whenever the gates are. A tilt's Rényi loss is computed exactly from the log-partition the tilt already computes. With the world as an adaptive analyst, the losses compose over routes, ticks and Claude calls into one ledger that bounds the divergence of *any* reader of the record between her life and the never-needy life, under both readings of her voiced words, through closed loops, under kernels that move. Downstream corners are post-processing. The one remainder, hidden marks in class-1 beliefs, is carried in each block's information metric and contracts under shared evidence and forgetting. It doubles as a detector of typing breaches (a deterministic need read by an emitter gives infinite loss).

### 3.2 Prior work
- **Exponential mechanism** (McSherry and Talwar 2007; credited) and **sampling from a KL-regularised policy as an exponential mechanism** (Wang, Fienberg and Smola 2015 credited; recent DP-RL preprints use the same reading, checked).
- **Rényi divergence between exponential-family members in closed form** (Liese and Vajda 1987; Nielsen and Nock 2011; checked through restatements). Prop. RD(a) is this identity; not credited.
- **Adaptive composition, odometers, filters, GDP** (Feldman and Zrnic; Rogers et al.; Dong, Roth and Su; credited).
- **Amplification by iteration** (Feldman, Mironov, Talwar and Thakurta; Altschuler and Talwar; credited).
- **In the record:** research/influence-bounds-synthesis.md and research/foundations/design-cayley-ledger.r1.md built exactly a single RDP ledger over every route of the agent, closed under post-processing and adaptive composition with an adaptive partner, and found it sign-blind. Not credited (see S1).

### 3.3 What survives as new
- The secret: not the partner's data but her own need, one bit per need, with **no added noise**: the noise is her own draws.
- IS-9 as per-tick (0, 0)-indistinguishability, exactly, because the gate is exactly zero.
- (MARK): hidden marks as information-metric shifts obeying the certificate's recursion.
- The equality of (P)-computed per-tick losses with the (S)-level joint divergence in KL, which makes the ledger neutral on the reading.

### 3.4 Expressivity
A read; it restricts nothing. Its useful claim against attention is sharp and correct: need-conditioned attention is an exponential mechanism, and what attention lacks is a query that is exactly off. Against Mamba and delta rules: deterministic need-dependent selectivity has infinite loss unless noise is added, so those operations can carry need's mark but cannot account for it.

### 3.5 Objections and repairs
- **CX2-S1 (serious; pre-empted inside the record). The one-ledger construction is the influence-budget synthesis.**
  - *Problem.* "One additive ledger over every route, adaptive composition with the world as analyst, everything downstream free, one number bounds every observer and learner" is the answer paragraph of research/influence-bounds-synthesis.md (2026-11-26), and design-cayley-ledger.r1 ran it as a lifetime Gaussian-RDP ledger. That synthesis also recorded the limit CX2's §8.2 rediscovers: divergences are invariant to output bijections, so a ledger is a magnitude, never a direction or a support.
  - *Repair.* Credit both, and narrow the claim to §3.3's four items. They are genuinely new against that record: there the secret was the partner's held level and noise had to be added; here the secret is her own need, the noise exists already, and the zero is exact.
- **CX2-S2 (serious; load-bearing claim on the brief's gap). Prop. SENS does not extend a leak bound beyond the voices she has made; it declares one.**
  - *Problem.* The Gaussian mechanism needs a sensitivity Δ over the innate output range. Δ is the sup of the out-of-family room response over every voice she could make, which is exactly the unknown CCW1 found unaudited (the 14× under-prediction). Calling it "declared physics" moves the gap into a constant; DP adds nothing to an H∞- or Lipschitz-type worst case. And the echo mask (Principle 6, IS-9's intake typing) needs a bound on the *magnitude* of her voice in intake; a distinguishability bound at large Δ is vacuous.
  - *Repair.* Keep the need half (need's mark through any voice is post-processing, which is correct and new). For her own voice, adopt the identified answer: CX1's Prop. POS with CX6's conformal envelope (outside the calibrated hull, occlude), and keep SENS as a row that becomes informative only when a physical Δ is certified for the hardware.
- **CX2-m1.** Credit Liese and Vajda (1987) and Nielsen and Nock (2011) for Prop. RD(a).
- **CX2-m2.** L_T is CX1's −log ω^∅ (K2); Prop. IW is CX1's variance (K2b). One read.
- **CX2-m3.** (MARK)(e) needs one r with N^I_t r ≤ κr over every pattern: that is CX3's union matrix N^∪. Cite it, and use CX3's filtered fibre where only κ = 1 holds, so fed accumulation is typed by CX3's growth degree rather than bounded linearly.
- **CX2-m4.** "Privacy" for a two-hypothesis secret is hypothesis-testing divergence of two policies (Pufferfish, credited). Prop. GDP's power bound is the useful reading; say plainly that no neighbouring-dataset structure is used, so group privacy and subsampling amplification do not apply.

---

## 4. CX3: one certificate for every switching sequence

### 4.1 Strongest form
Because the join reads gates only through monomials, its Jacobian at fixed reactivation, branch and occlusion lies exactly in the convex hull of vertex operators of the need cube, and a closed need is a face. The tick is therefore a polytopic switched system, and its certificate can be read once for every sequence: typing on the union comparison graph (which catches switched Jordan chains that per-tick typing misses), the switched growth degree from Rothblum's index on N^∪, a filtered fibre that contracts for life where the current tilt never does, path-complete quadratics on merged cyclic blocks, a gate jump as a bounded mismatch input, IS-9 as agreement of two switching signals, and dwell read, never imposed.

### 4.2 Prior work
- JSR, extremal norms, undecidability, path-complete Lyapunov functions, constrained JSR, growth at JSR 1, dwell time, LDI criteria: all credited, with several checked.
- **Multi-affine scheduling → polytope with product weights.** This is the standard vertex form of polytopic LPV and of Takagi–Sugeno fuzzy systems (Tanaka and Wang; prior reading) and the TP-model transformation (Baranyi; checked), with multi-affine qLPV frameworks (Szabó, Gáspár and Bokor 2010; record seen). Not credited.
- **Mode mismatch as an input** is the asynchronous-switching literature (Zhang and Gao; prior reading). Not credited.
- **For nonnegative sets, JSR ≤ ρ(entrywise max)** is classical (Jungers 2009; Blondel–Nesterov's bounds; prior reading); Prop. U(a) is its blockwise form.
- **In the record:** CQ1 Prop. F(a) and CQ2 F′ gave one mode-dependent polytopic certificate under state-dependent switching (Costa, Fragoso and Marques), and CCF2 named CQLFs and the JSR for the join's margin. Not credited.

### 4.3 What survives as new
- Union-graph typing of a network of learners' unit rows, with Rothblum's index on N^∪ as the switched growth degree, and the counterexample (X1) that per-tick typing misses. I found no counterpart.
- The filtered fibre as the lifetime kernel of semi-contraction under switching. Its mathematics is the forced response of the excited part; its use as the replacement for a moving tilt is new to the line.
- The closed need as a face of the polytope, which makes the verdict gate-free and IS-9 visible in the certificate.

### 4.4 Expressivity
None added to the forward map, by design; CX3 says so and is right to refuse a regime variable (which would be a third kind). Against Mamba (commuting diagonal modes, trivial JSR) and delta rules (modes of norm ≤ 1, common quadratic storage) the comparison is exact and useful: the join needs a switched certificate precisely because its modes do not commute and couple through other nodes.

### 4.5 Objections and repairs
- **CX3-S1 (serious; pre-empted in part, inside and outside the record).**
  - *Problem.* "The tick is a polytopic switched system with a certificate over every switching sequence" was already the line's certificate in round CQ (CQ1 F(a), CQ2 F′), and the multi-affine-to-vertex step is textbook polytopic LPV / Takagi–Sugeno. CX3 does not say why the CQ certificate left the line (the CR–CW rounds moved to comparison matrices and semi-contraction), so the reader cannot see what CX3 adds to CQ1.
  - *Repair.* Credit CQ1/CQ2, LPV and TS forms. State the difference: CQ1 certified the fast pair on a contracting subspace and handed unit roots away; CX3 types the unit-root part itself on the union graph and gives its growth degree and the filtered fibre. Narrow the novelty to §4.3.
- **CX3-m1. Vertex conservatism.** The verdict is "gate-free" because it is the worst case over vertices, including the all-gates-at-1 vertex that her gates (in [0, 1)) never reach. A block whose realised ticks contract can be reported uncertified. *Repair:* a parameter-dependent Lyapunov function over the realised gate box (Gahinet, Apkarian and Chilali 1996; prior reading) as a reported row beside the vertex verdict.
- **CX3-m2.** Credit asynchronous switching for Prop. J and the nonnegative-set bound for Prop. U(a).
- **CX3-m3.** The data-driven automaton certifies only her past sequences (stated); report it always beside the unconstrained row, as CX3 does, and say which one Clause NT's reports use.
- **CX3-m4.** Join CX4's lower bracket: N^∪ = CX4's N̂, so exp λ_⊗(log N^∪) is a free lower bound beside ρ(N^∪); a gap between them says where the union bound is loose.

---

## 5. CX4: the tropical frontier

### 5.1 Strongest form
The tick's feature row gains its zero-temperature member: a bank of max-plus latches with witnesses, which is exactly the Legendre (slope) transform of the record sampled at learned slopes, so it keeps a Pareto hull of strong-or-recent occurrences and never counts. Refreshes are events; arcs between events are Gaussian holding-time blocks the tick conditions with the exact likelihood of a max (or min) of independent arcs, exact censoring, and a critical-antecedent index root whose posterior is an attention queried by time. As holding-time noise vanishes, that posterior becomes the max-plus forward map, so max-plus timing is the join's own conditioning at zero temperature. Cycle times, critical circuits and phase offsets are eigen-reads of learned arcs. Her own channels are antecedents only, and arc age counts only under copy agreement, so need stays out of timing.

### 5.2 Prior work
- Timed event graphs, cyclicity, Karp, min-max functions, topical maps, residuation, stochastic Lyapunov exponents: the field's own, all credited.
- Morphological dilation and the slope transform (Maragos; Dorst and van den Boomgaard): credited.
- Maslov dequantization in the probabilistic reading (Akian, Quadrat and Viot; Puhalskii): credited. Tropical attention (Hashemi, Pasque et al.): credited and correctly distinguished.
- Race logic and space–time algebra (Madhavan et al.; Smith): credited as closest; correct.
- **Max-plus identification from data** (De Schutter, van den Boom and Verdult 2002; van den Boom, De Schutter and Verdult 2003; checked) and process-mining discovery of stochastic Petri nets with arbitrary delays (Rogge-Solti et al. 2013; prior reading). Not credited. Neither uses an exact max-likelihood with a critical root and censoring, so CX4's learning row survives.
- **Prop. SW's bracket**: ρ_max(A) ≤ ρ(A) ≤ ρ(pattern)·ρ_max(A) is Friedland's (1986) with the tropical Collatz–Wielandt form; the max-plus JSR as the circuit mean of the entrywise max is Gaubert's (1995). CX4 cites both among sources, but presents the bracket as its own.
- **In the record:** CCQ1's CR3 and CCT1's CU2 proposed this slot; new-core-search-synthesis.md judged a tropical *core* "notation, not a mechanism". CX4 answers that verdict in substance (dequantization ties max-plus timing to conditioning) but does not cite it.

### 5.3 What survives as new
- The zero-temperature member placed beside the (+,×) members, with the act's learned read choosing between refresh and count. No attention, SSM, delta rule, Hopfield or Hawkes operation offers idempotent refresh as state; xLSTM computes the same latch and discards it (CX4 notes this, correctly).
- Time as the query of an attention whose temperature is the arcs' noise, with dequantization identifying the hard limit as max-plus synchronisation.
- Censored exact learning of arcs inside a generalised-Bayes tick, typed so that need samples arcs but never ages them.
- Period, critical circuit and phase as reads of a learned graph: a spectral theory of loops of waits that the join's (+,×) spectra (growth factors) cannot give.

### 5.4 Objections and repairs
- **CX4-S1 (serious; load-bearing for "events are refreshes" and for idempotency). A held input refreshes every tick.**
  - *Problem.* With (LATCH)'s rule, v(t) ≥ H(t−1) − δ holds at every tick of a constant input (K1: 10 events in 10 held ticks). So the latch's *value* is idempotent, but its *event stream* counts: each held tick is a refresh, each refresh of an accountable node is an arc site, and arc evidence accumulates with the duration of a level. That contradicts Prop. ID at the level where learning happens, makes (SYNC)'s independence across successive refreshes false (consecutive sites share the same antecedent witnesses), and turns "threshold-free onset detection" into presence detection.
  - *Repair (keeps the core).* Define the event as a *witness jump*: an event at t iff W(t) = t and W(t−1) < t − 1 (the start of a run of refreshes), or equivalently iff v(t) exceeds the decayed memory by a margin that is itself the slope δ_m times the run length. Both are max-plus expressions, threshold-free and idempotent at the event level. Book the run's end as an interval-censored offset event if the commit finds offsets informative.
- **CX4-S2 (serious; load-bearing statement fails as written). Prop. CW6-T's test does not show that the excited part cannot contract.**
  - *Problem.* λ_⊗(log N̄_𝔈𝔈) ≥ 0 shows only that the *comparison* (block-norm) certificate cannot certify contraction. The true Jacobians can contract while their comparison root exceeds 1: CX3's X4 mode has λ_⊗ = 0 and ρ = 0.724 (K4). So the "witnessed necessary failure test" is a test of the certificate's method, not of the dynamics. The JSR bracket of Prop. SW has the same scope: it brackets the JSR of the comparison matrices, an upper bound on the true one, not the true JSR.
  - *Repair.* Restate: λ_⊗ ≥ 0 is a polynomial-time witness that block norms cannot certify that loop, which is exactly when CW6's merging and CX3's path-complete quadratics are needed. Then the tropical side is a cheap router to CX3's expensive step, which is a useful and correct role.
- **CX4-m1.** Credit Friedland (1986) and Gaubert (1995) for the bracket, and the Blondel–Nesterov-type bounds for nonnegative JSR.
- **CX4-m2.** Credit max-plus identification (De Schutter, van den Boom and Verdult) and stochastic Petri-net discovery, and state the difference (exact censored likelihood with a critical root).
- **CX4-m3.** Cite the record's slot proposals and the "notation" verdict, and answer it in one line: the semiring is not used as a function class but as the zero-noise face of a timing likelihood.
- **CX4-m4.** Gaussian holding times put mass on negative delays, so a release can precede its antecedent. *Repair:* truncate at 0 as part of the censoring row (the truncated-Gaussian projection CX4 already books in A1).

---

## 6. CX5: what she did not cause selects what lasts

### 6.1 Strongest form
Every learned block holds a bounded repertoire of matured Gaussian posteriors plus a naive pool at the germline prior. Capture is the Bayes posterior over clones (softmax attention with log-abundance bias and a sink). Only co-stimulated sites write lasting state: sites whose presentation she did not cause, by need beyond the needs that gate every reader of the repertoire, or (for world repertoires) by her own emission. A homeostatic floor keeps every clone; loss is only by displacement at capacity. A per-clone self-index learned on agreement windows decides what is hers. The payoff: per-path need-freedom of lasting state with no repair, cheap returns to old regimes, a constant revision barrier, and a Doeblin contraction of the index uniform over evidence. ℛ♯ is its two-component corner.

### 6.2 Prior work
- Clonal selection, two signals, AIRE, homeostatic memory, attrition, affinity maturation, Mayer et al.: credited (several checked).
- Fixed-Share and mixing past posteriors (Herbster and Warmuth; Bousquet and Warmuth): credited; (SEL) is Fixed-Share, Prop. FL(b) is its switching cost, Prop. RT is the MPP effect.
- DP mixtures, latent-cause memory, Bayesian model reduction, DNC allocation, artificial immune systems: credited.
- **The Forget-me-not process** (Milan, Veness, Kirkpatrick, Bowling, Koop and Hassabis, NeurIPS 2016; checked): Bayesian partitioning of a piecewise-stationary, *repeating* source with a memory of past task models that are reused rather than forgotten. That is Prop. RT's secondary response in the online-learning literature. Not credited.
- **Adaptive resonance theory** (Carpenter and Grossberg 1987; prior reading): new categories recruited when nothing matches, no decay of learned categories, stability–plasticity by competition. The closest prior form of "lost only by displacement, nothing relaxes". Not credited.
- **In the record:** IS-v2 round A's P4 ("Clonal Selection") already had mass-action capture by clones and a free state, growth "only if co-stimulated", anergy to self-kind input (Bretscher–Cohn's signal 1 without signal 2) with a reafference model, homeostatic competition, memory baselines as the secondary response, and need licensing; round C's C9 crossed it into a chemostat. Not credited.

### 6.3 What survives as new
- **The inversion of P4.** In P4, need *was* a co-stimulator (need licensing). In CX5, need-caused presentation *never* co-stimulates lasting state, except for repertoires whose every reader is gated by that need. That inversion is what IS-9 needs, and it is computed exactly from her gates and efference rather than measured as "danger".
- A bounded repertoire of matured posteriors inside one generalised-Bayes tick, with ℛ♯ as its corner.
- A per-clone self-index fitted only on agreement windows.

### 6.4 Expressivity
Real and stated: M_b + 1 modes per block against ℛ♯'s one held mode; returns to old regimes in bounded evidence; interference rather than decay as the account of forgetting. Against modern Hopfield/attention the difference (weights written back as priors, keys renewed by displacement, typing of which queries may write) is correct.

### 6.5 Objections and repairs
- **CX5-S1 (serious; pre-empted inside the record). The immunological frame, two-signal tolerance and secondary-response memory are P4 and C9.**
  - *Repair.* Credit P4, C9 and their critiques (C6, C7), and claim §6.3 only. State the inversion of need licensing explicitly: it is the design's real contribution against its own ancestor.
- **CX5-S2 (serious; load-bearing claim fails as written). "Nothing relaxes, and there is no clock" is false: the floor is a constant hazard on the co-stimulated-reactivation clock.**
  - *Problem.* (SEL) mixes with uniform at rate ε at every reactivation with co-stimulated sites. Under uninformative sites the abundances relax geometrically to uniform at (1 − ε) per reactivation (K3). That is Fixed-Share: a switch with constant probability per step, where a step is a co-stimulated reactivation. So CX5 at M_b = 1 is ℛ♯ with a constant hazard on a need-free count of reactivations, which is CW5's need-free clock in discrete form with α = 0. The real differences from CW5 are M > 1 and a constant hazard instead of a learned survival law, not the absence of a clock.
  - *Repair.* Restate: "no wall-time ageing; a constant hazard per co-stimulated reactivation; lifetime set by displacement". Then CX5's own row (the naive share set by a learned survival law, Prop. R♯) becomes the bridge to CW5/CX6's ℛ♯^R, and the join can take ℛ♯ with M clones as one operation.
- **CX5-S3 (serious; contradiction with CX1, CX4 and CX6). Co-stimulation discards ignorable evidence.**
  - *Problem.* For 𝒦_b = ∅ repertoires, gated sites neither mature nor select. CX1 (SORT(a)), CX4 (Prop. CI), CW3 and CX6 ("need may sample evidence") all hold that need-shaped sampling is ignorable for evidence under correct specification. CX5 states the efficiency loss honestly (§6.1) but the join cannot hold both.
  - *Repair.* CX5's own row is the reconciliation: **maturation** (the clone moments) on all admitted sites is a likelihood reader; **selection, abundance and displacement** on co-stimulated sites only are design readers. That is CX1's tiering exactly, and it keeps CX5's per-path statement for what lasts (which clone survives) while giving back CW5's efficiency in what each clone believes. The centre dependence on non-quadratic sites returns and is booked as CX6 books it (θ^ν).
- **CX5-m1.** Credit the Forget-me-not process and ART.
- **CX5-m2.** The self-index is echo-path detection per clone (coherence of the capture with her own waveform at physical lags), as in acoustic echo cancellation's double-talk statistics (credited in the record as CW2's). State that it identifies a physical loop, not agency in general, and that mimicry of her prosody by a party (Principle 3) is not waveform-locked, which CX5 argues correctly.
- **CX5-m3.** The positivity corner (CX1-S2) appears here as a repertoire with ungated readers and only gated sites, which never writes. Report it per block, as CX1 does.

---

## 7. CX6: the join typed by its readers

### 7.1 Strongest form
Round CW's parts in their repaired forms on CW1's host, with one clause, Clause RT: every learned or carried quantity takes its data, its design, its clock and its gate from whoever reads it. Every serious CW objection has a written disposition; the smooth gate keeps the certificate across satiation; the strict label is the reference, exact under both readings; the reader-set clock keeps lessons learned under need revisable without reaching an act at a closed need. The count is 2/2, 8 folded, 14 apart. Its claim of novelty is honestly limited to composition.

### 7.2 Prior work
- Missing information, conformal prediction under covariate shift (checked), OPE, change-point filters, contraction and positive systems, secure multi-execution: credited.
- **Reader sets.** R(x) := ∩ R(ρ_i) over a quantity's readers is the *effective reader set* of the decentralized label model (Myers and Liskov 1997; checked), here over gate supports instead of principals; typing by what the consuming context demands is coeffect typing (Petricek, Orchard and Mycroft 2014; prior reading). Not credited.
- **Clipped importance weights** (Ionides 2008, truncated IS; Retrace; prior reading): (DES)'s min(ϖ̄, ·).

### 7.3 What survives as new
Clause RT as one typing over a whole agent (CW1's "reader typing by consumption", extended to design, clock and gate); the act-law ratio as a need-removing site weight; the reader-set clock; the conformal envelope turned into occlusion; the strict label as reference. All composition, as CX6 says.

### 7.4 Objections and repairs
- **CX6-S1 (serious; contradiction with CX3). The certificate under a moving kernel.**
  - *Problem.* CERT(c) bounds the quotient part with a ‖T_{t+1} − T_t‖·‖z_𝔥‖ term, which on held directions never decays (CX3's X3), and CERT(d) reports per-tick Γ_t, which is zero at every tick on a switched Jordan chain that drifts at slope 2/3 (CX3's X1). So the join's lifetime statement under-reports drift exactly in the ordinary case (a block written on one pattern and read on another).
  - *Repair.* Take CX3's union typing (Γ^∪, ν from Rothblum on N^∪) and the filtered fibre (Prop. FIB) for lifetime claims; keep CW6's SC as the rate between pattern changes. No rule, no kind.
- **CX6-S2 (serious; contradiction with CX1, and an "exact" that is clipped).**
  - *Problem.* (DES) weights evidence sites of others' conduct to the habit's design. CX1 (and Shimodaira, checked by CX1) say likelihood readers should be unweighted under correct specification, with weighting only as a misspecification row, at a variance cost exp ΣD₂. CX6 adopts weighting as the reference and then clips it at ϖ̄, which makes it neither exact nor unbiased; A1 books "the clip bias of ϖ" but §0 and §5 still call the ratio exact.
  - *Repair.* Either (a) take CX1's tiering as the reference (evidence unweighted; (DES) as the misspecification row, with CX1's ESS read), or (b) keep (DES) as the reference and say "exact before clipping; clipped at ϖ̄ with bias booked", citing truncated IS. The join must pick one; I lean to (a), since it keeps the weights out of the tick's contraction (CX1 §9) and matches CX4's Prop. CI.
- **CX6-m1.** Credit the decentralized label model's effective reader set and coeffects for Clause RT's form.
- **CX6-m2.** The conformal weights need the density ratio of emission descriptors between solo and all emission windows, which is estimated, not "a read of her record"; and weighted conformal coverage is marginal over windows, not per window. Book the ratio's error (CX6 does in A1) and say "marginal".
- **CX6-m3.** The reader-set clock leaves the positivity corner (CX1-S2) locked unless `own.time` lets Δ inject mass. State it as an open corner beside CX1's and CX5's answers, without deciding `own.time`.

---

## 8. How the designs join, and the count with each

### 8.1 Joins and special cases
- **CX1 ⊃ CW5's clock and CW1's envelope**, as its J = ∅ cell and its positivity rule. **CX1 ≡ CX6's Clause RT** after CX1-S1's repair (estimand typing), except for the reference (sites vs readers).
- **CX1 and CX2 are one quantity** (K2): the per-path log-likelihood ratio of her life against the never-needy life. CX1 uses it as a design weight, CX2 as a ledger, CX6 (clipped) as a site weight.
- **CX5's two tiers are CX1's**: maturation is a likelihood reader, selection a design reader (CX5-S3's repair). **CX5's 𝒦_b is CX6's R(b).**
- **ℛ♯ is CX5's M = 2 corner**, and CX5 at M = 1 is ℛ♯ with constant hazard on a need-free reactivation count (CX5-S2). So "ℛ♯ with M clones and a learned survival law as the naive share" contains CW5, CX6's ℛ♯^R and CX5.
- **CX3 ⊃ CW6's certificate** (frozen-signal corner) and CX6's CERT; **CX4's N̂ = CX3's N^∪**, with CX4 giving the lower tropical bound; **CX2's (MARK) runs on CX3's r**; **CX5's Prop. ST** is the index root's piece of the switched certificate.
- **CX4's Prop. CI is CX1's SORT(a)** for arcs; its (AGE) copy-agreement test is CX1's design tier at J = ∅, so gated-only arcs meet the same positivity corner.
- **Leak beyond her voices:** CX2's SENS, CX5's mask and CX6's conformal envelope are three answers; CX1's POS says the envelope is the identified one.

### 8.2 The count with each design in the join (CCJ3's convention)

| Design | Write rules | Kinds of state | Exceptions (folded / apart) | My reading |
|---|---|---|---|---|
| CX1 | 2 | 2 | 8 / 13 (three clauses into one, +1 positivity corner) | agreed; the corner must be settled with CX5/CX6 |
| CX2 | 2 | 2 | 8 / 14 | agreed; the running sums are never-read fed fields of the index root |
| CX3 | 2 | 2 | 8 / 14 (+1 if the certificate's condition is counted apart) | agreed; all reads |
| CX4 | 2 | 2 | 8 / 14 (15 if each typing sentence is apart) | agreed: latches and witnesses are carried statistics of the record like the fading members, arcs are blocks, critical roots are index roots projected out |
| CX5 | 2 | 2 | 8 / 14 | agreed: repertoires are index roots over Gaussian components, which 𝒬⁺ already carries; capacity M_b is a commit proposal |
| CX6 | 2 | 2 | 8 / 14 (15–18 by other conventions) | agreed |

The join stays one operation with every design; none adds a rule or a kind.

---

## 9. Picks, strongest operations, slots for round CY

**Most original: CX4** (§5.3). **Boldest: CX5** (§6). Seconds: CX1 for originality; CX2 for boldness.

**Strongest operations.**
- CX1's (ODW), restated as estimand typing and merged with CX6's Clause RT: the one exposure principle.
- CX3's union-graph certificate with the filtered fibre: the certificate under a moving kernel.
- CX4's tropical frontier with witness-jump events: the timing member.
- CX5's repertoire, read as ℛ♯ with M clones and two tiers: what lasts.
- CX2's ledger, as one read shared with CX1's weight.

**Proposed slots for round CY (a deepening round; six).**

| Slot | Deepens | Content |
|---|---|---|
| **CY1** | CX6 + CX1–CX5 (the join) | **The join written once with round CX's parts.** Clause RT derived as CX1's estimand typing; one reference rule for the positivity corner (reader-typed, with J_b as a priced row, or a gated reader by wiring), with CX1, CX5 and CX6's three answers reconciled; evidence unweighted with (DES) as the misspecification row (or the clip stated); CX3's certificate replacing CERT(c)–(d); one per-path need LLR carried once and read three ways; CX4's frontier with witness-jump events; ℛ♯ with M clones as a row; every credit of this critique; the final count |
| **CY2** | CX1 | **One exposure principle, grounded as estimands.** Off-policy estimands for design readers (g-formula, per-decision ratios), Rubin's first tier for likelihood readers; the positivity corner settled without deciding `own.time`; the ESS read and when 𝔡 > 0 is affordable, priced by CX2's Λ(2) |
| **CY3** | CX3 | **The switched certificate for the whole join.** Union typing and filtered fibre over every block, with CX4's tropical lower bound as the router, CX5's Doeblin index root and CX2's hidden marks on the same r; parameter-dependent Lyapunov functions on the realised gate box against vertex conservatism; what CQ1's polytopic certificate covered and why it left the line |
| **CY4** | CX4 | **Timing made idempotent at the event level.** Witness-jump events and offsets as interval-censored events; non-monotone timing (a cue that withdraws a pending release) inside the join's roots and costs, against Smith's inhibition operator; heavy tails without breaking path additivity; the tropical test restated as a test of the certificate's method |
| **CY5** | CX5 | **What lasts as a repertoire of matured posteriors.** ℛ♯ with M clones: maturation on all admitted sites, selection on co-stimulated sites, the naive share from a learned survival law in reader-typed age; credits to P4, C9, Fixed-Share, Forget-me-not and ART; when M > 1 pays at K10's data scale |
| **CY6** | CX2 | **One leak account.** The need LLR as the ledger (shared with CX1), (MARK) on CX3's union r, and one answer to "beyond the voices she has made": CX6's conformal envelope with occlusion as the identified rule, CX5's mask for lasting state, CX2's SENS only with a certified physical Δ. Credit the influence-budget synthesis and say what the exact zero adds to it |

If one slot must wait, CY6 can fold into CY1 as a read.

---

## 10. Sources

**Checked this session (record, abstract or summary, by web search):**
- Rubin, D. B. (1976). Inference and missing data. *Biometrika* 63(3):581–592 (record and restatements: sampling-distribution inference needs MAR and "observed at random"; likelihood and Bayesian inference need MAR and distinctness).
- Milan, K., Veness, J., Kirkpatrick, J., Bowling, M., Koop, A. and Hassabis, D. (2016). The Forget-me-not Process. NeurIPS 2016.
- Baranyi, P. TP model transformation (record and survey); Kuti, J. and Galambos, P. (2018), affine TP model, *Complexity*; Szabó, Z., Gáspár, P. and Bokor, J. (2010), multi-affine qLPV (citation record only).
- Liese and Vajda (1987) through Gil, Alajaji and Linder (2013); Nielsen, F. and Nock, R. (2011), On Rényi and Tsallis entropies and divergences for exponential families, arXiv 1105.3259.
- De Schutter, B., van den Boom, T. and Verdult, V. (2002), identification of max-plus-linear state-space models (TU Delft report); van den Boom, De Schutter and Verdult (ECC 2003).
- Friedland and Gaubert on tropical bounds of spectral radii; Gaubert and Stott, and Bui (2021), on the JSR of nonnegative matrices (records).
- Recent DP-RL work using the exponential mechanism for policies and RDP accounting (records only).
- Myers, A. C. and Liskov, B. (1997). A decentralized model for information flow control. SOSP (effective reader set as intersection over owners; Jif documentation).

**Prior reading, not re-checked:**
- Robins 1986; Precup, Sutton and Singh 2000; Munos et al. 2016; Espeholt et al. 2018; Ionides 2008; Cortes, Mansour and Mohri 2010; Metelli et al. 2018; Beskos, Papaspiliopoulos and Roberts 2006; Fearnhead, Papaspiliopoulos and Roberts 2008; Shimodaira 2000; Kenward and Molenberghs 1998.
- McSherry and Talwar 2007; Mironov 2017; Feldman and Zrnic 2021; Dong, Roth and Su; Feldman, Mironov, Talwar and Thakurta 2018; Wang, Fienberg and Smola 2015; Kifer and Machanavajjhala (Pufferfish).
- Rota and Strang 1960; Jungers 2009; Blondel and Tsitsiklis 2000; Ahmadi, Jungers, Parrilo and Roozbehani 2014; Molchanov and Pyatnitskiy 1989; Gahinet, Apkarian and Chilali 1996; Tanaka and Wang (Takagi–Sugeno LMI design); Zhang and Gao on asynchronous switching; Costa, Fragoso and Marques 2005.
- Baccelli, Cohen, Olsder and Quadrat 1992; Heidergott, Olsder and van der Woude 2006; Gaubert 1995; Friedland 1986; Maragos 1994; Akian, Quadrat and Viot 1998; Rogge-Solti et al. 2013.
- Burnet 1957; Bretscher and Cohn 1970; Matzinger 1994; Herbster and Warmuth 1998; Bousquet and Warmuth 2002; Carpenter and Grossberg 1987; de Castro and Von Zuben 2002.
- Petricek, Orchard and Mycroft 2014 (coeffects); Tibshirani, Barber, Candès and Ramdas 2019.

**Repository:**
- round CX's 00-brief.md and CX1–CX6;
- critic-CCW2.md in full; the CX slot tables of critic-CCW1.md and critic-CCW3.md;
- report.md (summary, Report 99, open questions);
- research/influence-bounds-synthesis.md; research/foundations/design-cayley-ledger.r1.md;
- op-round-CQ/CQ1 and CQ2 (polytopic certificate); op-round-CF/critic-CCF2.md and op-round-CG/CG1 (CQLF, JSR);
- op-round-CQ/critic-CCQ1.md and op-round-CT/critic-CCT1.md (max-plus slots); research/new-core-search-synthesis.md;
- is-v2-round-A/P4-biology-primitive.md with critics C6 and C7; is-v2-round-C/C9-modulated-selection.md;
- op-round-CI/critic-CCI2.md (Fixed-Share; populations of memories).

No dataset or code was downloaded. No experiment was run.
