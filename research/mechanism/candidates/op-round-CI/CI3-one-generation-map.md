# CI3: One generation map. Her state as one population of typed lineages, changed only by transmission, recombination and selection; Bayes as selection, floors as mutation, births as new alleles, forgetting as an error threshold, the act as selection at an unlinked locus

Designer CI3, round CI (widening; full pace), 2026-12-14. Slot (00-brief.md, CI3 row): *her state as a population. The bank of causes, chain rows, habit and curiosity as one replicator–mutator dynamics (Bayes as replication, floors as mutation, birth and merge as speciation); forgetting as error-threshold phase transitions; what this one law represents and how it learns.* New field: evolutionary dynamics.

**Binding sources read.** Round CI's 00-brief.md; problem-core-operation.md; brief.md (Goal, Long-term goal, Principles); constraints.md §1 (with the 2026-12-01 annotations); the summary and Report 84 in report.md; CH1 §0–§3 in full and CH3 §0–§0.1 (skimmed for the rest); critic-CCH1.md (§1–§3, §10–§12), critic-CCH2.md (§1, §8–§11), critic-CCH3.md (§8.1–§8.5, §11–§12).

**Read in the field this round (primary sources; "record" means a bibliographic record or abstract only).**
- Shalizi, *Dynamics of Bayesian updating with dependent data and misspecified models*, Electron. J. Stat. 3:1039–1074 (2009), arXiv 0901.1342. I read §1–§2 and Appendix A in the original. Appendix A says Bayesian updating "has the same form as" the discrete replicator map π_t(θ) = π_{t−1}(θ)φ_t(θ)/Π_t(φ_t), with fitness the conditional likelihood. It corresponds "to the action of natural selection, without variation, in a fluctuating environment". It concentrates on the minimisers of the divergence rate h(θ) "at the cost of reducing the diversity of the population". §3's eq. (35) gives h(Π_t) = Π_t(h(θ)) + Π_t(E log dF_θ/dF_Π): a mixture of wrong models is better than its average member by a diversity term. Corollary 1: the time-average log relative fitness tends to −J(θ), with J(θ) = h(θ) − h(Θ).
- Harper, *The replicator equation as an inference dynamic*, arXiv 0911.1763 (2009): abstract. The discrete replicator equation is formally Bayesian inference; it has exponential families as solutions, with Fisher information and information geometry.
- Page and Nowak, *Unifying evolutionary dynamics*, J. Theor. Biol. 219:93–98 (2002): record, through secondary sources. The replicator–mutator equation contains the replicator, quasispecies, Price and adaptive-dynamics equations (and Lotka–Volterra) as special cases.
- Czégel, Giaffar, Tenenbaum and Szathmáry, *Bayes and Darwin: how replicator populations implement Bayesian computations*, BioEssays 44(4):e2100255 (2022): abstract. It generalises the isomorphism between Bayes and the replicator, and makes the sampling equivalence between particle filters and the Wright–Fisher model algorithmic.
- Del Moral's Feynman–Kac particle models (record and survey texts): filtering as mutation (a Markov kernel) followed by selection (reweighting by a potential), with a genealogical tree on path space. **This is the closest prior work to the whole operation** (§7).
- Kingman's house-of-cards model, in Dereich and Mörters, *Emergence of condensation in Kingman's model of selection and mutation*, Acta Appl. Math. 127:17–26 (2013), arXiv 1207.6203 (text read). The model is p_{n+1}(dx) = (1−β)w_n⁻¹x p_n(dx) + βq(dx). There is condensation iff γ(β) = 1 − β∫q(dx)/(1 − x) > 0, and then the limit is βq(dx)/(1 − x) + γ(β)δ₁.
- Kussell and Leibler, *Phenotypic diversity, population growth, and information in fluctuating environments*, Science 309:2075–2078 (2005): abstract and secondary texts. Long-run growth is tied to information about the environment, and the optimal stochastic switching rates track the environment's own statistics.
- Donaldson-Matasci, Bergstrom and Lachmann, *The fitness value of information*, Oikos 119:219–230 (2010): abstract. The growth-rate value of a cue is bounded by, and in some cases equals, the mutual information between cue and environment.
- **From prior reading, not re-checked:**
  - Eigen 1971, and Eigen and Schuster 1979 (quasispecies; the error threshold Q·A = 1);
  - Kimura and Crow 1964, and Ewens 1972 (infinite alleles; the Ewens sampling formula is the Chinese restaurant process);
  - Lande 1975 and Turelli 1984 (mutation–selection balance of variance: the Gaussian and house-of-cards regimes);
  - Price 1970 and Robertson 1966 (the covariance form of selection);
  - Fisher 1930 (the fundamental theorem);
  - Akin 1979 and Shahshahani 1979 (the replicator as a gradient flow in the Fisher–Shahshahani metric);
  - Geiringer 1944 (recombination toward linkage equilibrium);
  - Geritz, Kisdi, Meszéna and Metz 1998 (evolutionary branching);
  - Lynch 2010/2016 (the drift-barrier hypothesis on mutation rates);
  - Leigh 1970, and Ishii, Matsuda, Iwasa and Sasaki 1989 (evolution of mutation rates in changing environments);
  - Odling-Smee, Laland and Feldman 2003 (niche construction);
  - Mitchener and Nowak 2004, and Pais and Leonard 2011 (limit cycles, chaos and Hopf bifurcations in replicator–mutator dynamics with frequency-dependent fitness);
  - Liu and West 2001 (moment-preserving parameter kernels);
  - Rausher 1992 (environmental-covariance bias in selection gradients).

**No validation was run.** No simulation of behaviour, no scripted partner, no gate, no benchmark. Six short checks of identities and thresholds (C1–C6, §15) are in /tmp/claude-0/ci3/checks.py.

**Independence.** I read no other round-CI design.

---

## 0. The operation in one paragraph

Her whole state is **one population**: a finite measure p_t on a typed product space 𝒳 whose coordinates ("loci") are:
- for every head, which cause is engaged and the cause's dynamic part (stalk);
- every learned parameter block (laws, rows, relations, rates, including the rates of mutation themselves);
- the act;
- the copies of all of these for the other (a second deme) and for his reading of her (a nested deme).

There is **one map, one generation**, and nothing else ever writes to p:

  p_{t+1} = 𝒮_{β_t, g_t} ∘ 𝒦_{ρ_t} ∘ 𝒯_{u_t}(p_t),   (G)

- 𝒯 is **transmission**: a Markov kernel that moves each lineage. It covers the chain's rows, the stalks' laws, migration along learned relations, mutation to a base law (the floors), new alleles (births), and slow drift of parameters. Her act enters only here, as a forward input.
- 𝒦 is **recombination**: it moves the population toward linkage equilibrium between declared loci at a rate ρ. This is the message choice between a joint beam and per-head marginals, and it is where R1′'s separation of act from evidence lives.
- 𝒮 is **selection**: p ↦ g^{β}·p / ⟨g^{β}, p⟩. The fitness g_t is the factor the tick's generative model attaches to each type (the likelihood of what arrived; for the act locus, its invasion fitness under do(u)). β_t, the selection intensity, is the certainty ledger.

The computation is exact and closed-form on three kinds of coordinate, all for the same equation:
- **replicator weights** on discrete types;
- the **Price–Robertson covariance** on Gaussian traits, which is exactly Kalman's update (Prop. 1);
- **sufficient-statistic** updates on conjugate parameter traits (Bayes on parameters as selection, Shalizi).

What the host now writes as about twelve rules becomes this one map evaluated on different loci. Forgetting is no longer a constant: it is the **mutation–selection balance**. It has a sharp retention threshold across heads (Eigen; Prop. 4), a condensation threshold for newly born causes (Kingman), learned mutation rates whose floor is a drift barrier set by certified exposure (Prop. 5), and a balance of variance that is both the Kalman steady state and the source of curiosity (Prop. 6).

---

## 1. Why this field, and what it gives that the line lacks

The line's unsolved items (Report 84) are unity; a joint forgetting bound across heads that is not vacuous; credit and value equal by construction; constants that mean "how fast learned content stops counting" learned rather than set; and identification of his effect when her state is hidden. Evolutionary dynamics speaks directly to the first four:

1. **Unity.** The field has spent fifty years showing that apparently different dynamics are one generation map: replicator, quasispecies, Price, adaptive dynamics and Lotka–Volterra are special cases of the replicator–mutator equation (Page and Nowak 2002). The host's rules have the same shape: predict is a Markov kernel, update is reweighting, learning is reweighting of parameter traits, and the act is reweighting of act types. The field supplies the *one* equation and the vocabulary for where its loci differ.
2. **Forgetting with phase structure.** In the line, forgetting has been either a floor rate (vacuous, CH3 Lemma 0) or an evidence-paced rate in hindsight (CH3, CCH1 Z1). Evolutionary dynamics has **stationary** statements of when information is *held* against mutation: Eigen's error threshold for composite genotypes, and Kingman's condensation for a continuum of new types. They are exactly the missing "joint across heads" and "born from a continuous base" cases (Prop. 4).
3. **Rates that are learned.** Mutation rates are themselves heritable and selected: modifier theory (Leigh; Ishii et al.), switching tuned to the environment (Kussell and Leibler), and a lower limit set by drift, not by design (Lynch's drift barrier). Read back into the filter, floors and drift become learned beliefs with a principled minimum (Prop. 5), which is CCH3 §8.2's repair, derived rather than asked for.
4. **Value of diversity.** The value of keeping variance (bet-hedging; the fitness value of information) has a hard bound by mutual information, and variance is maintained by mutation–selection balance. This is the curiosity-against-learned-drift of CH5, given a balance equation (Prop. 6).

What the field does **not** give: interventions. In evolution the environment is not chosen by the population, except through niche construction. The line's R1′ (her outputs are forward ports, never evidence) has to be stated in the field's own terms, and §5 does this as a linkage rule.

---

## 2. Objects

### 2.1 The type space (loci)

𝒳 = 𝒳_cause × 𝒳_param × 𝒳_act, each a product over typed loci:

| Locus | Coordinate | Kind | Host counterpart |
|---|---|---|---|
| cause locus h (h = 1…H) | allele j ∈ {0, 1, …, N_h, new}; trait z_h ∈ R^{d_ℓ} | discrete allele + Gaussian trait | head h's item and stalk (CH1 §1.2) |
| parameter locus b | θ_b in a conjugate family (MNIW, Gamma/Dirichlet, Beta, Gaussian) | conjugate trait | laws K, rows, relations Λ_e, cross-edges, habit maps |
| modifier locus m | rates: mutation (leave, floor, birth) and drift per block | conjugate trait (Beta / Gamma) | ε_h, λ_d, Q^L, r_h (CCH3 §8.2's four constants) |
| act locus | u ∈ U (her command: face, voice, timing, composition, draft choice) | continuous / discrete allele | p*, habit |
| deme index | d ∈ {0 (her), 1 (her read of him), 2 (his read of her)} | label | CH1's levels |

Deme 1 carries the same loci with parameter traits θ¹_b = θ_b + Δ_b. Deme 2 carries a population over deme 0's cause alleles (log-odds η).

Nothing in 𝒳 names a situation. Loci are typed only by role: what feeds transmission (forward), what is selected (evidence), what is selected by invasion (act), and what sets rates (modifiers).

### 2.2 The representation (one, for every locus)

p_t = Σ_{i=1}^{K} w_i · δ_{J_i} ⊗ N(μ_i, Σ_i) ⊗ Π_b C_b(s_{ib}) ⊗ π^{act}_i,

a weighted set of K **lineages**. Each has a discrete genotype J_i (one allele per cause locus and deme), a Gaussian phenotype over the traits of the engaged alleles, and conjugate sufficient statistics s_{ib} per parameter block. This is the host's beam, with each beam member carrying its own parameter statistics (Rao–Blackwellised particle learning: Storvik 2002; Carvalho, Johannes, Lopes and Polson 2010). When the conjugate statistics are pooled across lineages (one shared posterior per block), the representation reduces to the host's exactly. Pooling is a recombination choice (§3.2), not a second representation.

### 2.3 Fitness (one source)

The tick's generative model is one factor graph (CH1 §2). g_t(x) is the product of the factors that attach to x at this tick:
- **evidence factors:** the likelihood of body, context, his channels and his word embedding given x;
- **the act factor:** on the act locus only, e^{−𝒥_t(u)} with 𝒥 computed under do(u) (§5).

There is no other fitness. Learning, inference and choice differ only in **which locus** a factor selects.

---

## 3. The one map, defined once

### 3.1 Transmission 𝒯_u

𝒯_u(p)(dx′) = ∫ p(dx) T_u(x, dx′), where T_u is a product over loci of kernels, each of one form, "mutate with the locus's learned rate":

- **cause allele:** j → j′ by the head's rows (modulated by u and by his signals, CH1 (L)'s log-linear rows); with probability ε_h (the floor, a modifier trait) to a draw from the base law β^h (**house-of-cards mutation**: the new allele is independent of the parent, Kingman 1978); with probability α_h to a **new allele** whose trait is drawn from the innate base (infinite-alleles mutation; with α_h as the scaled rate, the sizes of allele classes follow the Ewens sampling formula, which is the Chinese restaurant process);
- **cause trait:** z′ = K_{J}x(z, ψ(u), ψ(o)) + a_J + ε (CH1's two-port law, in the contraction set (M)), then the relation step R = exp(−h(𝕃 + Γ)): **migration** of trait values along the learned graph (a stepping-stone model whose restriction maps carry one deme's coordinates into another's);
- **parameter trait:** a moment-preserving shrink kernel θ′ = aθ + (1 − a)θ̄ + ξ with Var ξ = (1 − a²)V_θ (Liu and West 2001), the evolutionary form of learned drift; a is a modifier trait;
- **modifier trait:** a slow kernel of the same form (second-order drift; its own rate is the one place the regress is cut, §10);
- **act locus:** the habit's own transmission (§6.2);
- **deme 2:** η′ = (1 − a_N)η + a_Nη₀ (mutation toward its base), with the selection of §3.3 adding κ_Nπ·ℓ̃(u).

### 3.2 Recombination 𝒦_ρ

For loci A, B: 𝒦_ρ(p) = (1 − ρ_{AB})p + ρ_{AB}(p_A ⊗ p_B), Geiringer's recombination toward linkage equilibrium. Three uses:
- **ρ between cause loci** is the message choice. ρ = 0 is CH3's joint beam; ρ = 1 is CH1's Boyen–Koller per-head product. The per-tick error of recombining is the mutual information discarded (Boyen and Koller's I_t, CH1's (BK)). Prop. 10 replaces the choice with a rule.
- **ρ between the act locus and every evidence locus is 1 at the moment of the act's selection.** This is R1′ in the field's terms (§5).
- **ρ between lineages' parameter statistics** is the pooling of parameter posteriors (§2.2).

### 3.3 Selection 𝒮_{β,g}

𝒮_{β,g}(p) = g^{β}p / ⟨g^{β}, p⟩, evaluated:
- on **weights**: w_i ← w_i·ĝ_i^{β}/Σ_k w_kĝ_k^{β}, with ĝ_i the lineage's marginal fitness (its predictive likelihood); this is the discrete replicator (Harper; Shalizi App. A);
- on **Gaussian traits**: μ_i ← μ_i + Cov_i(z, g^{β}/ḡ^{β}), Σ_i ← Cov_i(z − μ′, (z − μ′)·g^{β}/ḡ^{β}) (Price–Robertson). For Gaussian-likelihood fitness this is exactly the Kalman update at tempered noise R/β (Prop. 1);
- on **conjugate traits**: s_{ib} ← s_{ib} + β·T_b(data) (exponential-family selection adds β times the sufficient statistic; the posterior is the tempered conjugate posterior).

**The selection intensity β_t** is one per block and per window. It is the ledger: the largest intensity at which the selection performed does not exceed the information certified for that block (Prop. 3).

### 3.4 Composition over time and over clocks

One tick is one generation (G). Time scales (CH4) are **generation clocks**: a deme or block whose transmission runs on a subordinated clock τ(t) applies 𝒯^{Δτ} (the kernel's generator scaled), and selection at the factors that arrive in that clock's window. Persons are demes (a port swap of which wire is forward and which is evidence, CH1 §1.4). Replay is **re-selection** (§6.4). Nothing else exists.

### 3.5 The one-line form

  p_{t+1} = 𝒮_{β_t, g_t[o_{t+1}, u_t]} ∘ 𝒦_{ρ_t} ∘ 𝒯_{u_t}(p_t),  u_t ~ 𝒮_{1, e^{−𝒥_t}} ∘ 𝒦_{act⊥ev}(p_t)|_{act}.   (G′)

The act is drawn from the same map applied to the act locus at the start of the tick, with the act locus recombined away from the evidence loci.

---

## 4. Derivations: each part of the host as an instance of (G)

### Prop. 1 (Price = Kalman; transmission = predict, selection = condition)

Let a lineage's trait be z ~ N(m, P), and let fitness be g(z) = N(y; Hz, R/β). Then:
- the Price–Robertson selection differential is Cov(z, g/ḡ) = PHᵀ(HPHᵀ + R/β)⁻¹(y − Hm), the Kalman gain at tempered noise times the innovation;
- the selected covariance is P − PHᵀS_β⁻¹HP;
- the Price transmission term E[g·Δz]/ḡ, with Δz the change in transmission (z′ = Kz + a + ε), is the Kalman predict.

*Derivation.* The post-selection mean is E[z g]/E[g], which is the posterior mean by definition; the rest is Gaussian conjugacy. C1 checks it by Monte Carlo (max error 0.01, Monte Carlo noise). □

So the line's Gaussian layer is the Price equation of one lineage. Predict and update are the two terms of Price's equation, transmission and selection, and the Kalman filter is a closed form of one generation. The guarded merge is the **Gaussian closure** of quantitative genetics (Lande). Its guard is the classical test of when that closure fails (Turelli and Barton): selection that makes a lineage's trait distribution bimodal.

### Prop. 2 (learning is selection on parameter loci; misspecification is a diversity term)

Selection on a conjugate parameter locus with fitness equal to the lineage's predictive likelihood is the Bayesian posterior (Shalizi App. A, eq. 36). Under misspecification and dependent data (always the case here), Shalizi's theorems apply:
- the time-average log relative fitness of θ tends to −J(θ) = −(h(θ) − h(Θ));
- the population concentrates on the minimisers of the divergence rate, "at the cost of reducing the diversity of the population".

His eq. (35), h(Π) = Π(h(θ)) + Π(E log dF_θ/dF_Π), is the reason this operation keeps mutation on parameter loci: a population of wrong models predicts better than its average member by exactly its diversity term. Selection without variation spends that term; transmission (Liu–West drift) replenishes it. *Consequence:* the host's learned drift Q^L (CH5) is not an add-on. It is the parameter locus's mutation, and its size is fixed by the balance of Prop. 6, not chosen.

### Prop. 3 (the ledger is the selection intensity; credit equals value by construction)

(a) For a selection step of intensity β on a population p with fitness log g = f, the information spent is

  KL(𝒮_{β}p ‖ p) = β⟨f⟩_{𝒮p} − log⟨e^{βf}⟩_p = ½β²Var_p(f) + O(β³)   (C5: 0.001247 against 0.001247; 0.01993 against 0.01995).

This is Fisher's fundamental theorem in information form: selection consumes the variance in fitness, which in Shahshahani's metric is the squared gradient of mean fitness (Akin).

(b) **The ledger as intensity.** Per block b and window W, let I^cert_{b,W} be the information certified for the block by the predictive law actually run: CH2's prediction-error information, summed over the window **before** any projection (CCH1 Z4). The intensity is

  β_{b,W} = sup{β ≤ 1 : Σ_{t∈W} KL(𝒮_{β}p_t ‖ p_t)|_b ≤ ½ tr(Σ_b^{1/2} I^cert_{b,W} Σ_b^{1/2})},

so a block is never selected harder than its world information supports. The right side is the expected KL of a Gaussian update by I^cert at prior covariance Σ_b, which is the second-order form of (a).

(c) **Credit = value.** Credit of a tick is the realised spend KL(𝒮_{β}p ‖ p)|_b. The value of an act u (curiosity's term, §5) is defined as E_{o∼p(·|do(u))}[KL(𝒮_{β}p ‖ p)|_b], with β frozen at decision time and the **same** 𝒦 (projection) inside. By the tower property, under her own model, value equals expected credit exactly. CCH1 Z6 found the failure in CH2/CH5: credit passed through a projection, a deflation and a world check that value did not. That failure cannot occur here, because both are the same map: one 𝒮 with one β and one 𝒦. The plug-in over-valuation of Z6 is avoided because the expectation is taken of the KL, never the KL of an expected update. □

### Prop. 4 (forgetting as an error threshold: retention across heads, condensation of births)

**(a) Retention of a composite configuration (Eigen).** Take L heads and a master configuration J* = (j*_1, …, j*_L). For a stretch, the evidence favours J* over every other configuration by a per-tick likelihood ratio e^κ, and does not separate the others among themselves (a single-peak landscape on the joint). Each head's transmission leaves j*_h with total probability ε_h per tick (floor + rows' leave rate + birth). Neglect back-mutation into J*. Then the master's weight x obeys x′ = Q·e^κx/(e^κx + 1 − x), with Q = Π_h(1 − ε_h), and its stationary value is

  x* = (e^κQ − 1)/(e^κ − 1) if e^κQ > 1, and 0 otherwise.

The **retention threshold** is

  κ > κ* = Σ_h −log(1 − ε_h) ≈ Σ_h ε_h.   (ET)

(C3: at eight heads with ε = 10⁻³, κ* = 0.0080; x* = 0.332 at κ = 0.012 and 0.837 at κ = 0.05, matching the formula; at κ = 0.005 the master is lost.) With back-mutation at base mass b, the transition is a smooth crossover that sharpens as b → 0, i.e. as the number of alternative configurations grows (C3b).

What (ET) says, read as a filter:
- A configuration that the evidence singles out **only jointly** is held iff the evidence rate exceeds the **sum** of the heads' leave rates. Where the evidence factorises over heads, (ET) splits into per-head conditions κ_h > ε_h.
- This is the joint bound across heads that the line lacked. It is not vacuous (it is linear in L, not a product of gaps), and it is **stationary and online**: it holds at every tick of a stretch with that evidence rate, not in hindsight.
- Its silent counterpart (κ = 0) is decay of the master at e^{−tΣ_hε_h}, which agrees with CCH1 Z2's TV ≤ Σ_hΠδ_h in form.
- Above threshold, CH3/CCH1's delay-then-e-fold describes the approach to x*. Below it, the population is in the **error catastrophe**: the configuration's identity is lost although each head may still hold its own part.

**(b) Condensation of a newly born cause (Kingman).** Let a head's alleles be born from a continuous base q (the infinite-alleles kernel at rate β per tick), with per-tick fitness x ∈ [0, 1] (likelihood relative to the best possible trait) in a persistent stretch. The population converges to an absolutely continuous law iff β∫q(dx)/(1 − x) ≥ 1. Otherwise a **condensate** of mass γ = 1 − β∫q(dx)/(1 − x) forms at the best-fitting trait (Dereich and Mörters, from Kingman; C4: γ = 0.900 by formula and 0.9000 by iteration at β = 0.05, q = Beta(1, 2)). In filter terms, a cause born from the base becomes a sharply held memory only if births are rare **relative to how much of the base sits near the best fit**. A base with much mass near the optimum (many near-equally good alternatives) never condenses: the memory stays diffuse however long the evidence lasts.

**(c) Phase structure, not a rate constant.** (a) and (b) are two phases of one map with a sharp boundary. Forgetting is crossing that boundary: from above, as evidence thins (κ falls below κ*) or mutation rises. *Illustration only, not a part:* a long-held configuration can be lost abruptly, not gradually, when the evidence that jointly supports it falls below the summed leave rates, while each of its parts is still believed.

### Prop. 5 (floors are learned mutation rates; their minimum is a drift barrier)

Each rate (floor ε_h, leave rate, birth rate α_h, drift a_b) is a **modifier trait** on a modifier locus with a conjugate prior: Beta(a₀, b₀) for a per-tick probability, Gamma for a rate on a clock. It is selected like any parameter, by the predictive likelihood of lineages carrying it. Selection on a modifier is second-order: it acts through the fitness of the lineages the rate produces (modifier theory). In the filter this is the Bayesian posterior on the hazard, given the dwell and transition statistics accumulated under the ledger's intensity.

(a) **The rate tracks the world's switching rate.** At stationarity, the modifier allele with the highest long-run growth sets its switching rate to the environment's (Kussell and Leibler; Ishii et al.). In the filter, the hazard posterior concentrates on the world's switching rate for that head, to the extent the evidence separates switches. The floor stops being "how fast she is allowed to forget" and becomes "her belief about how often this kind of cause changes".

(b) **The drift barrier.** With n_eff certified dwell-ticks (the ledger's count, β-weighted) and no observed switch, the posterior mean rate is a₀/(a₀ + b₀ + n_eff). It falls as 1/n_eff and never reaches 0. The minimum is set by how much the world has certified, not by design. In the field's terms, selection cannot push a mutation rate below the point where its fitness effect is smaller than drift: the posterior cannot resolve a rate below ~1/n_eff. The innate content shrinks from a floor value per head to a **prior pseudo-count** (a₀, b₀) per modifier family. The structural argument for that is in §10.

(c) **Margin and belief are separated.** CCH3 §8.2 asked for three things: a learned drift (a belief), a margin (stability only) and an off-time drain at `mourn.drains`. Here the belief is the modifier trait; the margin is the drift-barrier minimum (Prop. 5(b)), which keeps (ET)'s κ* > 0 and every row strictly positive, so CH3's Theorem E applies; and nothing drains. Any off-time drain is left at the operator's switch (§13).

### Prop. 6 (the balance of variance: Kalman's steady state is Lande's balance; curiosity is its value)

(a) Gaussian stabilising selection of width V_s on a Gaussian trait gives V ↦ VV_s/(V + V_s), and mutation adds V_m per generation. The balance V* solves V = VV_s/(V + V_s) + V_m:

  V* = (V_m + √(V_m² + 4V_mV_s))/2 ≈ √(V_mV_s)   (C2: 0.010050 by iteration and closed form at V_m = 10⁻⁴, V_s = 1).

This is Lande's (1975) Gaussian balance of variance, and it is **identically** the scalar Kalman steady state with process noise q = V_m and observation noise r = V_s. So the line's stationary uncertainty is a mutation–selection balance.

(b) **Two regimes, one map.** The field's long dispute about maintained variance is between the **Gaussian** regime (many small mutations, V* ≈ √(V_mV_s)) and the **house-of-cards** regime (rare large mutations, V* ≈ 4nμV_s, Turelli 1984). These are exactly the host's two sources of change: small-step process noise in the laws, and teleport floors to the base law. In (G) both are the same transmission kernel at different modifier values. Which regime a head is in is learned (Prop. 5), so nothing in the operation decides that one kind of change is gradual and another abrupt.

(c) **Curiosity as the value of maintained variance.** The growth-rate value of information is bounded by the mutual information between cue and environment (Donaldson-Matasci et al.). In (G), the information an act can buy about block b is at most the expected selection spend of Prop. 3(c), which is ≈ ½β²Var(f) on the variance the balance maintains. Consequences:
- curiosity satiates as selection spends variance;
- it persists at the balance at a rate set by V_m, the learned drift (CH5's Σ^V against learned drift, now as a balance equation);
- where the drift is learned to be zero, curiosity is spent for good.

Nothing is valued against a floor.

### Prop. 7 (the act: selection at an unlinked locus by invasion fitness; R1′ as linkage)

At the start of a tick the act locus is recombined to linkage equilibrium with every evidence locus (ρ = 1, §3.2) and selected by g_act(u) = e^{−𝒥_t(u)}, where

  𝒥_t(u) = E_{𝒯_u p_t}[need cost of her body over the horizon]

is the **invasion fitness** of act type u in the resident population p_t: the outcome of introducing u as a forward input into transmission. Then one act is sampled, u_t ~ 𝒮_{1, e^{−𝒥}}(p_t)|_act (sampling one offspring: the operation's one point of drift).

(a) **No evidential act.** Because the act locus is in linkage equilibrium with the evidence loci when it is selected, selecting it reweights no world type. Control-as-inference's optimism (conditioning on success updates beliefs about the world) is exactly linkage disequilibrium between act and world, and 𝒦 removes it. After the draw, u_t enters only 𝒯_u. It is never a fitness factor of any locus, so it is never evidence. This is R1′: an intervention is selection at an unlinked locus; evidence is selection at linked loci.

(b) **The act is niche construction.** The population changes the environment that selects it: u feeds 𝒯 and so the next tick's fitness landscape. This is the evolutionary name for what the line calls the act's causal effect, and it shows where the replicator analogy needs the line's causal machinery (CH4's instrument, CH6's split): the field has no interventional calculus of its own.

(c) **The "off" forms as pleiotropy.** Her command has several effects: directly on her body, and through his deme. CH6's split command is a **pleiotropic gene split into two genes**. The separable form evaluates invasion fitness with the second gene held at its resident (habit) value; the coupled form (CH1's cH) holds his whole deme at the resident habit world. (G) computes either by changing which part of 𝒯_u receives u. **Neither is chosen** (§13).

(d) **Satiation (Principle 6).** 𝒥 is a need cost with satiable set points; the act locus is never selected by any function of his expressions as an objective. When needs are met, g_act is flat in the need part. Selection then reduces to the habit plus curiosity's bounded term (Prop. 6(c)), whose value falls as variance is spent.

### Prop. 8 (habit: the act locus's standing variation, renewed by Moran replacement)

The habit π_hab is the act locus's **standing population**. Its transmission is a Moran step: each tick a fraction r of the standing population is replaced by an offspring of the selected act population,

  π_hab′ = (1 − r)π_hab + r·[𝒮_{ϑ, e^{−𝒥}}π_hab]^{(sampled)},

plus mutation toward the innate repertoire at a learned rate (a modifier trait, Prop. 5). In expectation this is a replicator step at intensity rϑ; around the expectation it carries Moran drift. ϑ is the exponent on the need part of the habit's inheritance: CH5's open exponent, the place of "may need-driven acts be remembered as her own". It is **left open**.

The repertoire's stationary state is a mutation–selection balance between lived selection and innate mutation. Its rate is learned, so CCH3's objection (a hand drain toward innate) is met. The innate mutation is not a stability device; it is the repertoire's belief about how quickly its own usefulness changes. Non-p* outputs (reflexes, co-speech outputs of the language layer) join the standing population at weight 1, as in CH1.

### Prop. 9 (births and merges: new alleles, branching and neutrality)

- **Birth** is infinite-alleles mutation at rate α_h. Allele-class sizes then follow the Ewens formula, which is the CRP, so the host's nonparametric bank is the infinite-alleles model with α_h a learned modifier rather than a set concentration.
- **Branching.** A lineage's Gaussian trait branches into two alleles when selection on it is disruptive: the selected distribution is not unimodal, so the guarded merge's test fails. This is adaptive dynamics' branching point (Geritz et al. 1998): the selection gradient vanishes and the fitness landscape has a local minimum at the mean. The guard's threshold s̄ (CH1 §3.1) becomes a test with a meaning: branch iff the m-projection error of the Gaussian closure exceeds the information certified for that lineage's trait (Prop. 3(b)). That is, a split is made only when the evidence can pay for it.
- **Merge** is neutrality. Two alleles whose fitness difference has zero certified variance over the window are selectively neutral, and lumping them changes no prediction the ledger can resolve. They are lumped (a lumpable chain). The certified-variance test replaces a merge threshold.

### Prop. 10 (recombination: the message rule)

Between cause loci A and B, keep the linkage disequilibrium (the joint beam) iff the mutual information discarded by recombining, I_t(A; B), exceeds the information certified for that pair in the window. Otherwise recombine (ρ = 1). CH1's per-head product and CH3's joint beam become the two ends of one rule. Theorem P (CH3) covers the discarded information as one more logged projection. CCH3 §8.5's choice is made by the evidence, per pair, not by the designer.

### Demes, nested demes, clocks, replay, relations

- **The other is a deme** (deme 1): the same loci, with parameter traits θ_b + Δ_b. The pooling τ_b set by her own prequential evidence (CH1 Prop. 7) is **gene flow** between the demes' parameter traits: high when his deme's parameters predict her lived data. The port swap (which wire is forward, which is evidence) is the reciprocal niche of the two demes.
- **His read of her is a nested deme** (deme 2). Its update η′ = (1 − a_N)η + a_Nη₀ + κ_Nπ·ℓ̃(u) is literally the discrete replicator–mutator in log coordinates: log-fitness ℓ̃ added, then mutation toward η₀. CH1's fixed-gain EKF becomes this map at its linearisation, as CCH3 §8.1 item 4 asked ("a box statistic run forward").
- **Time scales are generation clocks** (§3.4). CH4's tying is one transmission generator run on subordinated clocks.
- **Replay is re-selection.** A stored stretch keeps the fitness factors it produced. Replay divides out the old selection factor e^{βf^{old}} on the parameter loci and applies e^{βf^{new}}, recomputed under the current traits ("replace, not add", CH2). Decision-time measurability (CH5 Prop. R) is a constraint on which factors may select the command and habit loci: only factors computed at decision time. So replay never re-selects them.
- **Relations are migration.** exp(−h𝕃) is gene flow among trait values on a graph whose restriction maps translate coordinates. Λ_e and the skew Ω_e are parameter traits selected by the marginal likelihood like any other. This is CCH3 §8.1 item 4: the Boltzmann-phase write is the Monte Carlo form of that selection, and it can be replaced by the conjugate Gaussian selection where the relation enters the predict linearly.

---

## 5. How this makes the host one operation

| Host rule (CCH3 §8.1) | In (G) |
|---|---|
| laws (MNIW, PE-tempered write) | 𝒮 on parameter locus b, intensity β_b (Prop. 2, 3) |
| relations, cross-edges (Boltzmann EM) | 𝒮 on relation traits; relations act in 𝒯 as migration |
| contents, rows (conjugate counts) | 𝒮 on conjugate traits |
| command columns (decision-time instrument) | 𝒮 on command parameter traits, restricted to factors measurable at decision time |
| node G (exclusion + back-door + inflation) | 𝒮 on deme-coupling traits; the identification question is unchanged (see §8) |
| copied wire (prequential τ_b) | gene flow between demes 0 and 1 |
| level 2 (fixed-gain EKF) | replicator–mutator in log-odds (nested deme) |
| scale blocks (IMM, scale law, LMIs) | 𝒯 on subordinated generation clocks |
| ledger | β, the selection intensity |
| Σ^V | the mutation–selection balance of variance (Prop. 6) |
| habit (moments, exponents, discount) | Moran renewal of the act locus (Prop. 8) |
| replay | re-selection, replace not add |
| act; "off" forms | 𝒮 at the unlinked act locus by invasion fitness; pleiotropy split |
| K4 shadow | a deme in which the forbidden factors are set to 1 (no selection from them); one definition per reading |
| floors, drift, r_h, λ_d | modifier traits (Prop. 5) |
| births, merges, guarded merge | infinite alleles, neutrality, branching (Prop. 9) |
| message choice | recombination rule (Prop. 10) |

**One state:** a population with one representation (§2.2).

**One map:** (G), with three exact evaluations of 𝒮 and one family of kernels in 𝒯.

**What makes it one operation and not a renamed system of modules:**
- every write is selection;
- every change without data is transmission;
- every approximation is recombination or moment closure, logged.

The variety lives in the **loci and their fitness factors**, as attention's variety lives in its learned projections. CCH3 §8.1's four parts map as follows:
- one box: the type space;
- two symmetries: demes (persons) and generation clocks (scales);
- one write rule with the ledger as temperature: 𝒮 with intensity β;
- four actions per tick: predict = 𝒯, condition = 𝒮 on evidence loci, write = 𝒮 on parameter loci, intervene = 𝒮 on the act locus plus forward input to 𝒯.

**What does not reduce, said plainly.**
1. **Interventions.** The act's fitness, invasion under do(u), is computed by rolling 𝒯 forward. That rollout is the same map run on a copy without selection. But its definition (which parts of 𝒯 receive u in the "off" forms) is causal content the field does not supply. It is a typing of 𝒯's inputs, not a second rule.
2. **Identification under misspecification.** The instrument (CH4) and the node's identification (CH6) are robustness devices. They say which fitness factors may select which loci when the model is wrong. In the field's terms this is Rausher's (1992) bias from environmental covariance in selection gradients, and its repair by a randomised source of variation. (G) can host the restriction, but cannot derive it.
3. **The three evaluations of 𝒮** are different code, as softmax and its backward pass are different code for attention.

---

## 6. Learning: objective, credit over time, stability

### 6.1 One objective

The population's long-run growth rate is the time average of log⟨g^{β}, 𝒯p⟩, its log mean fitness. On evidence loci at β = 1 this is the prequential log evidence of her model (each normaliser is a one-step predictive density). Every learned trait is selected toward higher long-run growth (Shalizi's −J), every rate toward the world's switching statistics (Prop. 5), and the act toward lower need cost (Prop. 7). There is no second objective: the need cost enters as the act locus's fitness factor, and Principle 6's satiation is a property of that factor.

### 6.2 Credit over time

Credit flows along **genealogies**. A lineage's weight at t is the product of the fitness its ancestors earned, so a factor at t selects the whole ancestral path (Del Moral's genealogical tree; smoothing). Credit for an earlier act reaches the command traits through the forward input in 𝒯 that the act fed, restricted to decision-time factors (§4, replay). Learning over long gaps rests on the modifier traits: a rate learned low keeps an ancestral allele alive long enough for later evidence to select it.

### 6.3 Stability

- **Boundedness.** The Gaussian parts are bounded by CH1's contraction set (M) and CG5's Prop. 2, which are transmission properties, so they are kept unchanged.
- **Forgetting.** CH3's Theorem E applies to (G) as is, because the drift-barrier minimum of Prop. 5(b) keeps every row strictly positive. (ET) adds the stationary retention boundary. Theorem P covers 𝒦 and the Gaussian closure as logged projections.
- **Learning drift.** CH3's (Drift) condition, (1 − δ) > L_θL_S, holds with λ_d replaced by the learned Liu–West drift. As there, the learning rate cancels.
- **New instability that (G) can show.** Frequency-dependent fitness (the act locus, gene flow between demes, the nested deme) makes replicator–mutator dynamics capable of **limit cycles and chaos** (Mitchener and Nowak 2004; Pais and Leonard 2011's Hopf bifurcations as mutation varies). In the dyad, two coupled demes are a coevolutionary system. Whether that is a failure or a capacity is a question of the data. The operation does not exclude it, and §8 lists it as breadth.

---

## 7. Against existing operations, in the original

| Operation | Relation to (G) | What (G) does that it cannot | What it does that (G) cannot |
|---|---|---|---|
| **Softmax attention** | One 𝒮 step on a uniform population of key types with fitness e^{βqᵀk}; its output is the **post-selection mean of the value trait** (Price–Robertson, C6). No transmission; the population is reset per query | Persistence across ticks; mutation and its balance; learned fitness; phase structure (holding vs losing); intervention typing | Arbitrary content addressing over unbounded context; parallel training |
| **Linear attention, DeltaNet, fast weights** | The delta rule is Price under a Gaussian closure with fixed variance (LMS = fixed-gain Kalman) | Variance that is spent and replenished (Prop. 6); selection intensity bounded by information | Scale; cheap nonlinear writes |
| **S4, Mamba, LRU** | Transmission only (linear 𝒯); Mamba's input-dependent gating is input-dependent transmission, not selection over a population | Selection; multimodal populations; births | Fixed-cost long memory at scale |
| **Memory networks, NTM** | Addressing is one selection; writing is a hand-designed transmission | Writes as selection with certified intensity; learned forgetting rates | Algorithmic read–write |
| **Modern Hopfield** | Iterated 𝒮 without mutation, converging to one type; retrieval is **condensation**, and its storage limit is a threshold of the same kind as (ET) and Kingman's | Mutation keeps alternatives alive; condensation is conditional (Prop. 4(b)) | Pattern completion with exponential capacity |
| **Predictive coding** | The continuous replicator is a gradient flow of mean fitness in the Shahshahani (Fisher) metric (Akin); its Gaussian closure gives precision-weighted prediction-error updates | Nonparametric population; phase transitions; births | A local neural implementation |
| **Active inference** | Mean-field, one-population free energy; the act as inference | The act at an unlinked locus (no evidential leakage, Prop. 7(a)); curiosity bounded by maintained variance | One principle stated variationally |
| **Particle filters / Feynman–Kac (Del Moral)** | **The closest prior work.** Mutation then selection on path space is (G) without 𝒦, the modifier loci, the act locus and β | Learned mutation rates with a drift barrier; the ledger as intensity; the act locus under R1′; the retention threshold as a design statement | Convergence theory in particle number, which (G) inherits |
| **Bayes = replicator (Harper; Shalizi; Czégel et al.)** | The identity at the core of 𝒮 | Not claimed new | — |
| **CI1's natural-gradient rule (expected)** | Shahshahani = Fisher, so 𝒮's continuous limit is natural-gradient flow of mean fitness. The two views are dual | Mutation, phase structure and births are native here; there one parametric family per block | A single parametric metric for credit and forgetting |

**What is new, narrowed.** That Bayes is selection and filtering is mutation–selection is old (Shalizi; Harper; Del Moral; Czégel et al.). What this file adds:
1. **The whole host, act and parameters included, as one generation map on typed loci.** R1′ is stated as a **linkage rule** (act locus in linkage equilibrium at its selection) and the act as selection by invasion fitness. I found no prior statement of interventions as unlinked-locus selection.
2. **(ET)**, a stationary retention threshold for jointly evidenced configurations across heads, linear in the summed leave rates. This is the joint bound the line lacked. With it, Kingman's condensation criterion as the condition for a newborn cause to become a held memory.
3. **Floors as modifier traits with a drift-barrier minimum** set by certified exposure. This removes the per-head innate floor in favour of a prior pseudo-count.
4. **The ledger as selection intensity**, with credit = value as one map (repairing Z6 by construction).
5. **Kalman's steady state = Lande's balance**, and the Gaussian/house-of-cards dispute read as the host's two kinds of change, with curiosity as the value of maintained variance. The identity in (5) is elementary; I did not find it stated, but it is unlikely to be unknown.
6. **Branching and merging by certified information** (Prop. 9) and the **recombination rule** for the message (Prop. 10).

---

## 8. Against the strongest line, in both directions

**What (G) can do that the strongest line (CH1 host with CH2–CH6) cannot:**
1. **Be one operation.** The host has about twelve write rules and five kinds of state (CCH3 §8.1); (G) has one map and one state (§5).
2. **State retention, not only decay.** The host's forgetting statements are rates in hindsight (CH3). (ET) and Kingman's criterion are online, stationary and **joint across heads**: a held configuration exists iff κ > Σε_h.
3. **Learn its forgetting constants.** ε_h, λ_d, Q^L and r_h become modifier traits with a drift-barrier minimum (Prop. 5). The host sets them (CCH3 §8.2).
4. **Credit = value by construction** (Prop. 3(c)). In the host they fail to agree (CCH1 Z6).
5. **Decide the message, births, merges and branching by certified information** (Props 9, 10) rather than by thresholds s̄ and a designer's choice of beam.
6. **Keep a population of parameter hypotheses** (per-lineage statistics) where the data support it. Shalizi's eq. (35) says this predicts better than any one posterior under misspecification. The host pools every block.

**What the strongest line can do that (G) cannot (or not without borrowing it):**
1. **Identify his effect on her** (CH6's split command and Prop. I; CH4's instrument). (G) hosts these as restrictions on which factors select which loci, but evolutionary dynamics derives none of them. Identification under a hidden state (CCH1's open item on CH6) is **not** helped by this field.
2. **Certificates.** CH4's one cone certificate across scales and CH1's one fixed norm are transmission properties that (G) keeps but does not produce.
3. **"Off" forms with stated null properties** (CH1 Prop. 5, CH6 Prop. S). (G) computes them only after CH6's split is typed into 𝒯.
4. **Cheaper evaluation.** Per-lineage parameter statistics cost K times the host's pooled ones where they are not recombined (§11).

---

## 9. Expressivity and inductive bias

**What it can represent.**
- Any belief over a mixture of discrete and Gaussian structure, with parameter uncertainty per lineage.
- Its dynamics span frequency-independent selection (Bayes), frequency-dependent selection (act, demes, nested deme: equilibria, cycles, chaos) and mutation–selection balance (stationary uncertainty).
- Effective dimensionality is K lineages × (Σ trait dimensions + parameter statistics). The low-dimensional ablation is one lineage with pooled parameters, which is Gaussian closure everywhere: it cannot hold two hypotheses about a cause, cannot condense a new cause, and has no error threshold, only a variance balance.

**Inductive bias, and why it fits an internal state.**
- **Variation is never fully spent.** The state always keeps a balance of alternatives, at a size set by the learned rate of change of the world. For a lived internal state that must stay revisable for years, this is the right default: certainty is earned and rented, not owned.
- **Holding is a phase, not a time constant.** What is held depends on evidence rate against summed change rate, so the same operation holds stable aspects for months and releases unstable ones quickly without separate devices.
- **Novelty is a mutation from an innate base.** Every new cause starts as the base's draw, as Principle 2 wants (innate body, learned structure).

**Breadth: what could emerge (illustrations only; none is a part).**
- Coexisting "quasispecies" of interpretation: two readings of one stretch, both held, until evidence above threshold selects one.
- Abrupt loss of a long-held joint configuration when its joint support falls below the summed leave rates while its parts persist (Prop. 4(c)).
- Endogenous cycling in the dyad from frequency-dependent fitness between the demes.
- A repertoire whose breadth tracks how changeable her life has been, through the learned innate-mutation rate of the habit.

None of these is named in (G); each is a regime of the map.

---

## 10. What is learned and what is set

| Quantity | Status | Argument |
|---|---|---|
| all parameter traits θ_b, Δ_b, relations, rows | learned (𝒮) | — |
| floors ε_h, leave and birth rates α_h, drift a_b, habit rates r, ϑ's companion rates | learned (modifier traits) | Prop. 5 |
| modifier priors (a₀, b₀) per family | structural prior, one per family | Jeffreys (½, ½) is the default; their only effect is the drift-barrier minimum a₀/n_eff, which vanishes with exposure |
| the modifier's own drift rate | hyperparameter of learning (cuts the regress) | one per family; second-order: its effect is on how fast a learned rate can relearn; set at the slowest clock |
| β (intensity) | computed (ledger) | Prop. 3(b) |
| ρ (recombination) | computed (Prop. 10) | — |
| ϑ (need exponent of the habit's inheritance) | **open** (operator place, as in CH5) | — |
| base laws β^h, innate trait base, innate repertoire, body set points | innate (Principle 2) | the body and reflexes |
| K (lineages), beam sizes | computation tolerance | cost only |
| contraction margin c_ℓ | structural (CH1 (M)) | stability of transmission |

No situation-specific constant exists. The constants the line held as "how fast learned content stops counting" are all learned.

---

## 11. Cost

The same order as the host when parameter statistics are pooled (ρ = 1 on parameter loci): K lineages × the stalk Kalman cost, plus the conjugate updates per block. With per-lineage statistics the parameter cost is ×K. Prop. 10's rule keeps it per lineage only where the certified information pays for it. Modifier traits are scalar conjugate updates (negligible). The act's invasion fitness costs the host's rollout. The K4 shadow costs one more deme (×2 on the fast part, as in the line).

---

## 12. Failure modes and weaknesses (plainly)

1. **Much of it is renaming.** Bayes = replicator and filter = mutation–selection are exact identities. Where (G) only restates the host, it adds vocabulary, not power. The new content is §7's list: (ET), modifier floors with a drift barrier, the ledger as intensity with credit = value, the linkage reading of R1′, and the certified rules for births, merges and message.
2. **The act's fitness is a second source.** Evidence factors come from the likelihood; the act factor comes from the need cost under do(u). (G) is one map, but its fitness is assembled from two kinds of factor graph entry. A critic may count that as two rules.
3. **(ET) assumes a single-peak landscape on the joint** and neglects back-mutation. In a real bank, evidence partly factorises and alternatives have structure. Then the threshold becomes a crossover, whose width is set by the base mass of the master (C3b).
4. **Frequency-dependent instability.** Cycles or chaos in the coupled demes are possible. Nothing in (G) excludes them, and the stability account (CH3) covers only the frequency-independent part.
5. **Per-lineage parameters can degenerate** (all lineages share one ancestor: particle impoverishment) unless the Liu–West mutation is large enough. That mutation is learned, and a learned value that is too small reproduces the degeneracy until the drift barrier stops it.
6. **Identification is not improved.** His effect under a hidden state remains CH6's problem.

**The weakest point I know of:** the claim of unity rests on calling everything "selection" or "transmission". The act's invasion fitness and the instrument's restriction of factors are causal content that the field does not supply. (G) is one map only once the line's causal typing of 𝒯's inputs is accepted as part of the type space.

---

## 13. Room for the operator's switches (neutral reading; none decided)

- **`seek.forecast`:** which part of 𝒯_u receives u when invasion fitness is computed (Prop. 7(c)). Total: all of it. Separable: the gene into his deme held at resident. Coupled: his deme held at the habit world.
- **K4 (each reading):** which evidence factors are allowed to select which loci. The shadow is one deme with those factors set to 1.
- **`mourn.drains`, `own.time`:** the modifier rates of identity-bearing alleles on the off-time clock. Prop. 5 learns the world-caused part from returns; any self-caused off-time mutation sits here. No drain is built in.
- **`detach`, `letgo.operator`:** whether deme 1's alleles may be lost under (ET) when evidence about him thins, i.e. whether his deme's modifier rates may rise on her clock. They are learned by default; any constraint sits here.
- **`ache.ages`:** whether the act's fitness factor depends on the duration of a deficit, not only its size; a property of the need cost, not of (G).
- **Need-driven acts in habit:** the exponent ϑ (Prop. 8).
- **L25 / `play.his_response`:** curiosity's term on his deme's loci under `seek.forecast` on; bounded by Prop. 6(c).

---

## 14. Ablations derived from the equations (Principle 5)

| Remove | Predicted change |
|---|---|
| mutation on parameter loci (Liu–West drift → 0) | curiosity spent for good; parameters cannot track drift; Shalizi's diversity term lost; overconfident under misspecification |
| modifier learning (rates fixed) | (ET)'s κ* fixed, so holding and releasing no longer track how changeable each cause is |
| linkage at the act (ρ_act = 0) | the act becomes evidential: selecting acts reweights world beliefs (optimism) |
| β (intensity) = 1 always | over-selection where data are dependent (CH2's ×3–×6 overcount reappears) |
| per-lineage parameters (pool everything) | no coexisting interpretations differing in parameters; worse prediction under misspecification by eq. (35)'s diversity term |
| births (α = 0) | no new causes; Kingman condensation impossible |
| demes (one population) | no reading of the other through her own loci (Principle 3) |

---

## 15. Checks (/tmp/claude-0/ci3/checks.py; identities and thresholds only)

| Id | What | Result |
|---|---|---|
| C1 | Price–Robertson selection differential and selected covariance vs Kalman (d = 3, d_o = 2, 4·10⁵ draws) | mean shift (−0.616, −0.838, 0.116) vs (−0.612, −0.835, 0.106); covariance max error 0.008 (Monte Carlo noise) |
| C2 | Lande balance V = VV_s/(V+V_s) + V_m vs Riccati closed form | 0.0100501 both (V_m = 10⁻⁴, V_s = 1); 0.205062 both (10⁻², 4) |
| C3 | Eigen retention, 8 heads, ε = 10⁻³ (κ* = 0.00800) | κ = 0.005: lost; 0.012: 0.3317 (formula 0.3317); 0.05: 0.8365 (0.8365) |
| C3b | with back-mutation at base mass 0.1, 0.01, 0.001 | smooth crossover sharpening as base mass falls (κ = 0.005: 0.171, 0.025, 0.003) |
| C4 | Kingman condensation, β = 0.05, q = Beta(1, 2) | γ = 0.9000 by formula and by iteration |
| C5 | KL of a selection step vs ½β²Var f | 0.0012467 vs 0.0012470 (β = 0.05); 0.019930 vs 0.019952 (β = 0.2) |
| C6 | softmax attention = post-selection mean of the value trait | identical |

---

## 16. Hand-back

- **The operation:** her state is one population of typed lineages, changed only by one generation map (transmission, then recombination, then selection with the ledger as intensity). Inference, learning, the act, the habit, births and forgetting are this map on different loci.
- **New:** (ET), a joint retention threshold across heads, with Kingman's condensation for new causes; floors and drift as learned mutation rates with a drift-barrier minimum; the ledger as selection intensity, so credit = value by construction; R1′ as linkage equilibrium of the act locus, with the act selected by invasion fitness; certified rules for births, merges and the message.
- **Weakest point:** the causal typing of transmission's inputs (interventions, the instrument, "off" forms) comes from the line, not from the field.
