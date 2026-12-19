# DU2: The exchangeable consequence graph. Outcome features born once in a two-restaurant buffet, her lived directions as the last restaurant's dishes with masses set by exposure, observation patterns dissolved by conditional independence, lanes as a franchise of clock profiles

**The core, in one paragraph.** The lived law of the DT line asks, for each lived direction of her deviation, how strongly everything she could observe says that direction carried nothing, and it buffers her deviation along that direction in proportion. Until now that question was asked over a fixed list: K rows (one per lived direction), P outcome coordinates, one evidence pair per observation pattern (up to 2^B), and one lane per entry set (up to 2^|𝒫|). Each list was a cut of the world, and each cut leaked into her widths. This design asks the same question of an **exchangeable random graph** instead of a list. Observed coordinates (consequence values and arrival indicators) are the customers of an Indian buffet whose dishes are **latent outcome features**. Those features are in turn the customers of a second buffet, whose dishes are **her lived directions**, each with a base mass α·e_u set by how far she has lived above her floor along it. This is a two-layer cascading Indian buffet process (Adams, Wallach and Ghahramani 2010) whose last layer is not born but lived. The forgetting of every clocked quantity is held in accumulators keyed by **clock profiles**, which are the dishes of a Chinese restaurant franchise (a hierarchical Dirichlet process, Teh et al. 2006) whose restaurants are entry sets. Births, merges and retirements of features and profiles are moves on **one** tempered variational objective, accepted only when they raise it. Every prior cost depends on feature counts alone (exchangeable feature and partition probability functions), so it is paid once per feature, whatever the dimension or the cut.

What it fixes, each as a property of the equations (§§2–7):
- **(i) The dependence on the number of blocks and directions (DS1-m7).** The prior probability that any lived subspace carries no consequence is exp(−α·tr E) on that subspace. That depends only on its exposure mass, not on how many directions it is cut into, nor on K or B (Prop. NULL-MASS). The multiplicity correction is then measured in exposure mass and in latent features, not in rows.
- **(ii) The ½log N per distinguishable outcome direction (DT1-S1).** It becomes ½log N per **latent outcome feature linked**. A latent feature exists only when the covariance of outcomes, or their dependence on her, needs it. The information any number of sensors or copies gives about a link saturates at the feature's own innovation (Prop. REFINE). Near-duplicates are continuous in ρ and never double: at ρ = 0.999, 0.99, 0.95 and 0.8 the link's log BF is −1.417, −1.413, −1.394 and −1.313, against −1.418 for one copy (check R1). The remaining ½log N per linked latent feature is stated as the price of a continuous effect under any proper prior that does not scale with N. It is not hidden.
- **(iii) Observation patterns** no longer hold statistics. Given the latent features, coordinates are conditionally independent, so a missing coordinate is an absent term, and the statistics are per latent feature, not per pattern (n_O disappears; Prop. NO-PATTERN).
- **(iv) Lane proliferation (DT2 seam 4).** Lanes are accumulators keyed by clock profile, not by entry set. Their number grows like the log of the number of distinct forgetting behaviours the data support, not like 2^|𝒫|. Each accumulator is one hazard common to its whole content, so CADENCE holds per accumulator. A spike at zero is exact per profile, so DT1-m5's tension (posterior-mean rate against mixture retention) dissolves: the mixture is held exactly across accumulators (Prop. FRANCHISE).
- **(v) The frame residual at births (DT2 seam 5).** Every quantity a lived law reads is a symmetric functional of the feature measures, written on a fixed space. So P-life vertex records mix with **zero** residual, whatever each vertex gave birth to (Prop. NO-RESIDUAL). This is exchangeability doing bookkeeping work.

It keeps every invariant on the interface (DT2 §18 plus CCDT1 §6), adopts CCDT1's operator count for equivariant carry, states the commit's one objective in one line, and audits L8 law by law (§8). **Count with the DQ join and DT1's lived law: 2 write rules, 2 kinds of state, 4 commit laws, 4 tick laws, 1 true-state compartment.** Nothing is named, no switch is decided, and nothing reaches Claude.

Designer DU2, round DU (a widening round under the daily pace), 2026-12-19. Slot (00-brief.md, DU2 row; CCDT1 §7): *Bayesian nonparametrics and exchangeable feature allocation. Directions, lanes, observation patterns and outcome dimensions born and retired under exchangeable priors whose cost does not grow with how the world is cut. Fix the dependence on the number of blocks, the ½log N per direction, lane proliferation, and the frame residual at births. Say what new state structure the prior lets emerge and what a fixed-dimension version cannot do. Stays one operation with the line; final count.*

**Read (binding).**
- Round DU's 00-brief.md, with its Rules and Interface; problem-core-operation.md; /home/user/affect/brief.md (Goal, Principles 1–10, Expressive structure).
- report.md: the summary before Report 122, with the open-questions list and its context notes; Report 122.
- Round DT: DT1 in full; DT2 §§0–1, 6, 18–19; critic-CCDT1.md in full.

**Independence.** I did not read DU1.

**Primary sources checked this session (web records, abstracts and, for Thibaux and Jordan, the paper's first three pages; nothing downloaded into the repository):**
- **Thibaux and Jordan,** *Hierarchical beta processes and the Indian buffet process*, AISTATS 2007 (PMLR 2: 564–571). The beta process BP(c, B₀) is the de Finetti mixing measure of the IBP. For a continuous B₀ its Lévy measure is ν(dω, dp) = c p⁻¹(1 − p)^{c−1}dp B₀(dω). For a discrete B₀ = Σ q_iδ_{ω_i}, the atoms are p_i ~ Beta(c q_i, c(1 − q_i)), with q_i ∈ [0, 1]. The Bernoulli process is conjugate: B | X₁…ₙ ~ BP(c + n, (c/(c+n))B₀ + (1/(c+n))ΣX_i). Customer n+1 takes an old dish j with probability m_{n,j}/(c + n) and Poisson(cγ/(c + n)) new dishes. The hierarchical beta process shares features across groups. The beta process was introduced by Hjort as a prior on cumulative hazards.
- **Hjort,** *Nonparametric Bayes estimators based on beta processes in models for life history data*, Ann. Statist. 18(3) (1990) 1259–1294. The beta process is a conjugate prior on cumulative hazards. With a vague prior the Bayes estimate is Nelson–Aalen, and the survival estimate is Kaplan–Meier.
- **Adams, Wallach and Ghahramani,** *Learning the structure of deep sparse graphical models*, AISTATS 2010 (PMLR 9; arXiv 1001.0160). The cascading IBP: each layer's dishes are the next layer's customers. Per-layer α^{(m)}, β^{(m)}. The next width is Poisson with mean α Σ_{k′≤K^{(m)}} β/(k′ + β − 1). The cascade terminates with probability one under bounded parameters.
- **Broderick, Pitman and Jordan,** *Feature allocations, probability functions, and paintboxes*, Bayesian Analysis 8(4) (2013) 801–836. The exchangeable feature probability function (EFPF), the feature analogue of the EPPF. The class of feature allocations with an EFPF is the class of feature frequency models with singletons.
- **Knowles and Ghahramani,** *Nonparametric Bayesian sparse factor models*, Ann. Appl. Stat. 5(2B) (2011) 1534–1552. Factor analysis with an unbounded number of factors and an IBP prior on the loading matrix.
- **Hughes and Sudderth,** *Memoized online variational inference for Dirichlet process mixture models*, NIPS 2013. Sufficient statistics kept per batch, and birth and merge moves derived from nested variational bounds for infinite models.

**Prior reading, not re-checked:**
- Griffiths and Ghahramani (2005; 2011, JMLR review); Ghahramani, Griffiths and Sollich (2007), the two-parameter IBP; Teh, Görür and Ghahramani (2007), stick-breaking for the IBP.
- Teh, Jordan, Beal and Blei (2006), the HDP and the Chinese restaurant franchise; Wang, Paisley and Blei (2011), online VB for the HDP; Hughes, Kim and Sudderth (2015).
- Van Gael, Teh and Ghahramani (2009), the infinite factorial HMM (Markov IBP); Fox, Sudderth, Jordan and Willsky (2009, 2014), the BP-AR-HMM; Bhattacharya and Dunson (2011), multiplicative gamma shrinkage of infinite factors; Rai and Daumé III (2008).
- de Finetti; Kingman (1978) on paintboxes; Aldous (1985) on exchangeability; Kingman (1967) on completely random measures; Jordan (2010), *Hierarchical models, nested models and completely random measures*.
- Cappé and Moulines (2009), online EM; Louis (1982), observed information under missing data; Albert and Chib (1993), probit augmentation; Heywood cases in factor analysis.
- Scott and Berger (2010); Schwarz (1978); Liang et al. (2008).
- Rubin (1976); Little (1992, 1993); Molenberghs et al. (2008); Follmann and Wu (1995) and Wu and Carroll (1988), shared-parameter models.
- For the comparisons: Vaswani et al. (2017); Katharopoulos et al. (2020); Schlag, Irie and Schmidhuber (2021); Yang et al. (2024); Gu, Goel and Ré (2022); Gu and Dao (2023); Weston, Chopra and Bordes (2015); Graves et al. (2014); Ramsauer et al. (2021); Rao and Ballard (1999); Friston (2010); Lee et al. (2020), CN-DPM; Kessler et al. (2021), Indian buffet neural networks.

**No validation.** I ran no simulation of her, no scripted party, gate or benchmark. Five algebra checks are in /tmp/claude-0/DU2/c.py (output c.out; §19). Each evaluates a closed form on fixed numbers. None models her, another party or a situation. They are not evidence.

**Words.** As in DT1 and DT2, with these additions:
- **coordinate j:** one standardised consequence coordinate, or one arrival indicator. Both are customers of the first buffet, each within its family.
- **latent outcome feature l:** a dish of the first buffet and a customer of the second. It has a loading on coordinates and an innovation with unit variance. Each is typed by family: consequence (𝔢) or arrival (𝔬).
- **link (l, u):** latent feature l depends on her lived direction u. The links are the second buffet's allocation.
- **exposure mass of u:** α_c·e_u, with e_u = (Λ_{b,u} − 1)₊/Λ_{b,u} as in DT1.
- **clock profile k:** a rate on every player's clock, exact zeros allowed, with an exponent q_k. It is a dish of the franchise.
- **restaurant:** an entry set E, as DT1 §7.1 keys lanes.
- **accumulator Q_k:** the part of a clocked quantity assigned to profile k.
- **window customer:** one (window, entry set) pair. One customer per window per entry set present, never per tick or mark.
- **symmetric functional:** a read that is unchanged by relabelling the atoms of a random measure.

---

## 0. The operation, defined once

**The host** is the DQ join with DT1's lived law inside it (Report 122's strongest line), with CCDT1's repairs adopted where they do not touch this slot:
- the operator count (DT1-S3(a)) for every stored second-order statistic;
- centring at the tracker's resolution and the inverse-probability weight on the consequence family (DT1-S2);
- the joined MNAR entry δ_{b′}(κ) + Δ_{b′}ᵀŝ (DT1-m8);
- θ in (JUMP) (DT1-m3).

This design changes the **selection model** that sets Q_b (the "one selection model across every consequence" of DT2 §18), the **evidence statistics** U2 keeps, and the **lane key**. These are exactly the three things DT2 §18 lists as open to a new field: "the selection model within row-wise priors that count once", "the lane hazard family within non-negative leaks", and "new reads of the store". No tick law and no commit law is added.

### 0.1 Objects

**Kind 1 (parameters and fast state)** is DT1's, with these replacements:
- **Per state block b:** DT1's floor S̄_b, R, the σ_b² belief, the lived moment Σ_δ,b with Λ_b, U_b and e_u, the rate λ_b ∈ [0, c], and the change belief h_b, h̃_b. All are unchanged.
- **The consequence graph 𝔊** (replacing the row inclusions, the pattern pairs, the arrival pairs, Ω and R°):
  - **latent features** l = 1 … J (J = J_𝔢 + J_𝔬, variable). Each l has:
    - a family tag (𝔢 or 𝔬);
    - loadings λ_{jl} = z¹_{jl}w_{jl} on the coordinates j of its own family, with z¹ the first buffet's allocation;
    - the link posteriors r_{lu} on her lived directions (the second buffet's allocation, z²_{lu}) and the link slopes γ_{lu};
    - a Markov activation belief p̂_l with transition parameters (§9.2).
  - **per coordinate j:** the unique variance ψ_j (consequence) or unit probit noise (arrival), and the tracker offset for arrival coordinates (DT1's trackers, kept).
  - **per latent feature l, its evidence pair:** the information-weighted design Σ^{(l)} (K×K), the score C^{(l)} (K-vector), and the operator count 𝒩^{(l)}, all carried by similarity (§7).
  - **the measurement statistics:** per coordinate j, its moments with the posterior latent means. These are J-vectors and J×J matrices, never per pattern.
  - **hyperparameters with posteriors:** α_c (direction mass), c_c (second-buffet concentration), and α_𝔢, c_𝔢, α_𝔬, c_𝔬 (first-buffet masses and concentrations), each with a Gamma prior.
- **The clock franchise 𝔉** (replacing per-entry-set lanes):
  - profiles k = 1 … K_ℓ (variable), each with a rate vector ρ_k ∈ ℝ₊^𝒫 with exact zeros and an exponent q_k ∈ [1, ∞];
  - per clocked compartment, one accumulator Q_k per profile;
  - per restaurant E, the posterior franchise weights π̄_{E,k};
  - the top-level weights β_k, with concentrations γ_ℓ and α_ℓ.
- **Caches (BAR, recomputed at U4):** link Bayes factors, r_{lu}, the null probabilities π^0_u, q_u, Q_b, the gain matrix and certificates, and the exposure trace D_e,b := tr E_b.

**Kind 2 (the store)** is as in DT2, with per window: ŝ, e (observed coordinates), o, κ, the entry sets with their soft weights, and the keyed draw key. Vertex records and shadows are derived records (BAR). Nothing is stored per pattern or per born direction.

### 0.2 The generative model ℳ (one model; the commit's objective is its tempered bound)

For window W, with ŝ_W ∈ ℝ^K her κ-centred, floor-whitened expressed deviation (DT1, with CCDT1's centring):

**Second buffet (links into her directions).** For each lived direction u (in U_b, block b):

  **q_u := 1 − exp(−α_c·e_u),  π_u ~ Beta(c_c q_u, c_c(1 − q_u)),  z²_{lu} | π_u ~ Bernoulli(π_u) independently over latent features l.**

This is Thibaux and Jordan's beta process with a discrete base measure. Its atoms sit at her lived directions, with masses q_u. Each latent feature is a customer, and its links are a Bernoulli-process draw. The mass 1 − exp(−α_c e_u) is the probability that a Poisson piece of base mass α_c e_u has at least one point; it is argued in §2.

**Latent features.** For each latent feature l:

  **f_{W,l} = Σ_u z²_{lu}γ_{lu}ŝ_{W,u} + η_{W,l},  η_{W,l} ~ 𝒩(0, 1),  γ_{lu} | g ~ 𝒩(0, g),  g ~ hyper-g(α = 3).**

The innovation has unit variance, so a link slope is in "latent innovation sd per floor sd": dimensionless, and the same unit as DT1's standardised slope.

**First buffet (coordinates onto features), per family φ ∈ {𝔢, 𝔬}:**

  **Z¹_φ ~ IBP(α_φ, c_φ) over the coordinates of family φ (customers) and the latent features of family φ (dishes); w_{jl} ~ 𝒩(0, 1).**
- **Consequence coordinates:** e_{W,j} = Σ_l λ_{jl}f_{W,l} + ε_{W,j}, with ε ~ 𝒩(0, ψ_j). Observed on the pattern O_W.
- **Arrival coordinates (probit):** o_{W,k} = 1[a_{W,k}√(1 + ‖λ_k‖²) + Σ_l λ_{kl}f_{W,l} + ε_{W,k} > 0], with ε ~ 𝒩(0, 1) and a_{W,k} := Φ⁻¹(p_{W|W−1,k}) the tracker's offset. The factor √(1 + ‖λ_k‖²) keeps the marginal arrival probability at the tracker's p exactly when f has zero mean (P(a√(1+‖λ‖²) + λᵀf + ε > 0) = Φ(a) for f ~ 𝒩(0, I)).

**The MAR stance as a fact of the base measure.** A latent feature loads only on coordinates of its own family. The base measure gives zero mass to **mixed** features, those that would load on both a consequence coordinate and an arrival indicator. That is (MAR-ŝκ) (§3.5).

**Clock franchise.** G₀ ~ DP(γ_ℓ, H) and G_E ~ DP(α_ℓ, G₀) per restaurant E. H puts, on each player's rate independently, a spike at zero and a log-normal slab around that player's fitted rate (DT1 §7.2), and a uniform prior on 1/q (DT1). Each window customer (W, E) draws its profile from G_E. The likelihood of a profile is DT1's prequential score of the compartment on windows that follow gaps.

**Activation (episodes).** z^{act}_{W,l} ∈ {0, 1} follows a two-state Markov chain per feature, with transition logits θ_l·(1, ā_W) (ā_W the window's mean live shares per player; §9.2). Link (l, u) acts in window W only when z^{act}_{W,l} = 1. With every transition at "stay on", this is the static graph.

**The commit's one objective (Principle 10; CCDT1 §6):**

  **𝓛(q) := Σ_W w_W·τ·E_q[log p(e_{W,O_W}, o_W | ŝ_W, κ_W; 𝔊) + log p(DT1's floor, forecast and tracker factors)] + Σ_{(W,E)} w_W·τ·E_q[log p(Q-score_{W,E} | 𝔉)] − KL(q ‖ p_ℳ).**

Here w_W is the directional forgetting weight, τ the temper, and q the variational posterior. Every U2 step is a partial coordinate ascent on 𝓛. Every birth, merge or retirement is a discrete move on 𝓛, accepted iff Δ𝓛 > 0 (§6). U3 refuses any accepted move that would break (CYC) or (JUMP).

### 0.3 The tick (rule 1), at frozen version v

T1–T3 and (STEP) exactly as DT1 writes them. **The only change is the matrix Q_b that 𝔖 reads**, a U4 output:

  **Q_b := U_b diag(√(e_u π^0_u)) U_bᵀ,  π^0_u := ∏_l (1 − r_{lu} p̂_l),**

where:
- r_{lu} is the posterior probability of link (l, u) (§2.3);
- p̂_l is feature l's activation forecast for the coming window;
- π^0_u is the posterior predictive probability that **no active latent feature depends on u**, computed in the product form (exact when the link posteriors are independent across l; the off-diagonal mass is a read, §16 F11′).

The write instance is unchanged:
- P(s) ∝ exp(−Σ_b λ_eff,b‖Q_b s_b‖);
- λ_eff,b = (1 − h̃_b)λ_b with λ_b ∈ [0, c];
- c = Φ⁻¹(¾).

No tick law reads a profile, a feature label, a placement cell, the ledger, or any MNAR shift.

### 0.4 The commit (rule 2), per completed window W

**U1 (score).** The window is scored under its start evaluator, as in the join.

**U2 (tempered steps on 𝓛):**
- (a)–(c) Forecast, floor shape with λ_b on [0, c], and floor level: as in DT1.
- (d) Arrival trackers: as in DT1, with CCDT1's centring.
- (e) **E-step of the window on 𝔊.** The posterior of f_W given the observed coordinates (e_{W,O_W} exactly; o_W by one probit augmentation step), ŝ_W, and the current links. This gives:
  - the posterior means m_{W,l};
  - the covariance V_W;
  - the **observed share** ω_{W,l} := 1 − (V_W)_{ll}, the fraction of feature l's unit innovation that the window's observed coordinates resolved.

  The share is weighted by CCDT1's inverse arrival probability on the consequence family.
- (f) **Evidence increments, per latent feature (never per pattern):**
  - ΔΣ^{(l)} = Σ_{t∈W}(ω_{W,l}/h)ŝ_tŝ_tᵀ;
  - ΔC^{(l)} = Σ_{t∈W}(1/h)ŝ_t m_{W,l};
  - each is forgotten with its operator count (§7);
  - the measurement statistics take their online-EM step (Cappé and Moulines), giving the loadings w, the unique variances ψ and the first-buffet posteriors.
- (g) **The franchise.** Each window customer (W, E) gets its posterior weights over profiles. Each clocked compartment's increment from E is split by π̄_{E,k} into the accumulators Q_k, and every accumulator is aged by its own rate copula (§5). The profile rates and q_k take one prequential step.
- (h) **Hazards, activation and hyperparameters.** The hazards and reader weights step as in DT1. The activation filters take one forward step, and the transition parameters one step. α_c, c_c, α_φ, c_φ, γ_ℓ and α_ℓ each take one step on their Gamma posteriors.
- (i) **Moves (§6).** At most one birth, merge or retirement per object type per commit (features of either family, profiles), each accepted iff Δ𝓛 > 0.

**U3 (refusals):** DT1's, applied also to accepted moves: (CYC); (JUMP) with θ; and η_h.

**U4 (refresh):**
- Λ_b, U_b and e_u, with every carried statistic transported (§7);
- the link Bayes factors from (Σ^{(l)}, C^{(l)}) and their posteriors r_{lu};
- p̂_l, π^0_u, Q_b, D_e,b;
- the gain graph, (CYC), ρ_⊕, μ, the allotments and the admission scales, as in DT1.

### 0.5 Composition over time

Each tick applies z° ↦ m(z°) + S^{1/2}𝔖(S^{−1/2}(z̃° − m(z°))) with Q_b at its version value. Over a life:
- **widths are zero where she has not lived** (e_u = 0);
- along a lived direction u, the width is min(λ_b, c)(1 − h̃_b)√(e_uπ^0_u): graded by the posterior that no active latent outcome feature depends on u;
- **latent features are born** when outcome covariance or dependence on her needs them, **merge** when they duplicate, and **retire** when nothing uses them, each move paid once;
- **activation forecasts** let the set of her directions that pass change by window, in learned episodes;
- **content enters accumulators** by its restaurant's learned profile weights, and **each accumulator fades** by one composable hazard.

---

## 1. The repairs at a glance

| # | Was (DT line) | Is (DU2) | Closes |
|---|---|---|---|
| 1 | Beta(1, 1) inclusion over K rows; odds band [1/K, K] | beta process with base masses q_u = 1 − e^{−α_c e_u} at her lived directions, α_c learned; NULL-MASS; prior predictive band in exposure and in J, not K | DS1-m7; "number of blocks" |
| 2 | one row per direction over P whitened outcome coordinates; ½log N per distinguishable outcome direction; α_k distinguishability → 1 with life | links into J latent outcome features from a first buffet over coordinates; REFINE (information saturates at the feature); ONCE (EFPF); ½log N per linked latent feature, stated | DT1-S1; CCDT1's "structural fact" |
| 3 | per-pattern pairs (n_O ≤ 2^B); per-pair arrival designs O(B²K²) | per-latent-feature pairs (J of them), with conditional independence given features; NO-PATTERN | DT1 F13; DT1 cost |
| 4 | Ω, R° working correlations with Higham projections; DT1-m2's non-PSD Hadamard form | factor structure ΛΛᵀ + Ψ (PSD by construction); the arrival family is a probit factor model | DT1-m1, DT1-m2 |
| 5 | MAR as two families by assumption; MNAR as a separate shift | MAR = zero base mass on mixed features; the shared-parameter row (mass on mixed features) maps into CCDT1's joined entry δ(κ) + Δᵀŝ | DT1-m8 (a third parametrisation, same entry point) |
| 6 | one lane per entry set, rates on every clock (2^|𝒫| × |𝒫|) | a franchise of clock profiles; accumulators per profile; exact spikes per profile; FRANCHISE | DT2 seam 4; DT1-m5 |
| 7 | births leave a frame residual in P-life mixes | every lived read is a symmetric functional on a fixed space; NO-RESIDUAL | DT2 seam 5 |
| 8 | DS1's congruence carry (frame-history seam) | CCDT1's operator count on every Σ^{(l)}, 𝒩^{(l)} and accumulator-side form | DT1-S3; EQUIVARIANT CARRY |
| 9 | L8 unaudited | marks and coordinates as customers; REFINE covers copies; customers counted in windows; table §8 | DT1-m6; DT2-S2 |

Nothing in the table adds a write rule, a kind, a commit law, a tick law or a compartment (§20).

---

## 2. Directions: a beta process whose base masses are her exposure

### 2.1 Why the base measure sits on her lived directions, and why its mass is exposure

DT1's rows are the eigen-directions U_b of her lived moment. That basis is fixed by her own variation, not by consequences, and it is the natural set of candidate locations: consequences can be learned only along directions she has varied. I keep it as the set of atoms. A continuous base measure on the sphere would let consequence directions be located freely, but each would then cost ½(d_b − 1)log N to locate. The lived basis costs nothing to locate, because the consequence data did not choose it.

The base mass is the structural choice. **A consequence is expected in proportion to how much she has lived above her floor along a direction.** Write the base measure as a Poisson piece of mass α_c e_u on direction u. The probability that the piece has at least one point is q_u = 1 − exp(−α_c e_u) ∈ [0, 1). That is the discrete-atom mass Thibaux and Jordan's equation (3) needs.
- **Argued, not set.** e_u is DT1's exposure share (Λ − 1)₊/Λ, the James–Stein fraction of her variance along u that lies above her floor. It is zero where she has not lived, and it tends to 1 where her variation dwarfs her floor.
- **Argued, not set.** α_c is the expected number of consequence points per unit of exposure. It is learned (Gamma prior; §15), and its posterior moves with the number of links found, not with K (§2.4).

### 2.2 Prop. NULL-MASS (the prior that a subspace is inconsequential depends on its exposure mass only)

For one customer (one latent feature) and any set A of lived directions,

  **P(no link from the feature into A) = ∏_{u∈A}(1 − q_u) = exp(−α_c Σ_{u∈A}e_u) = exp(−α_c·tr(E_b|_A)).**

- **Cut-free.** If the variation along a direction is re-represented as several directions whose exposures sum to the same trace, the null probability is unchanged. Under DT1's exchangeable Beta(1, 1), a direction null with probability ½ becomes, when cut in two, null with probability ⅓ (check R3: 0.4584 = 0.4584 here, against ½ → ⅓).
- **K-free.** Directions with e_u = 0 have q_u = 0 and π_u = 0 almost surely, so they never link and never enter any posterior. Adding unlived coordinates, or coordinates that carry no new variation above her floor, changes nothing. A coordinate that duplicates one of hers adds a direction at Λ = 1 on the difference, so e = 0 there.
- **Rotation-free.** tr E_b|_A is basis-invariant on any subspace A spanned by lived eigen-directions.
- **What "number of blocks" now means.** The total prior mass is α_c·D_e, with D_e := Σ_b tr E_b, the effective lived dimension above her floor. It is a property of how she has varied, not of how many coordinates or blocks the architecture has.

### 2.3 Link posteriors, and the width

**Each link's evidence.** For latent feature l and direction u, the link slope γ_{lu} has row Fisher and score in feature l's own units:

  **F_{lu} := [Σ̃^{(l)}]_{uu},  s_{lu} := [C̃^{(l)}]_u,**

with tildes the Schur partials of DT1 §3.2 (the other directions and κ are flat nuisances, Frisch–Waugh–Lovell). Its hyper-g Bayes factor is DT1's one-dimensional formula:

  **BF_{lu} = ∫₀^∞ (1 + gF_{lu})^{−1/2}exp(½g s²_{lu}/(1 + gF_{lu}))·((α − 2)/2)(1 + g)^{−α/2}dg.**

**Prior odds (the second buffet's predictive).** With m_{−l,u} the expected number of other latent features linked to u:

  **P(z²_{lu} = 1 | rest) = (c_c q_u + m_{−l,u})/(c_c + J − 1).**

**Posterior link probability.** r_{lu} = o_{lu}BF_{lu}/(1 + o_{lu}BF_{lu}), with o_{lu} the prior odds above. The counts m are iterated to a fixed point in U4, which is mean-field coordinate ascent on 𝓛's link factor.

**The width.** π^0_u = ∏_l(1 − r_{lu}p̂_l) and q_u^{width} := √(e_uπ^0_u) ≤ 1.

### 2.4 The multiplicity correction, counted once

The links' joint prior is the beta process's EFPF over directions. Its likelihood in (α_c, c_c) is

  **p(Z² | α_c, c_c) = ∏_u B(c_c q_u + m_u, c_c(1 − q_u) + J − m_u)/B(c_c q_u, c_c(1 − q_u)),  q_u = 1 − e^{−α_c e_u}.**

- **What it depends on:** the link counts m_u, the number J of latent features, and the exposures e_u. It does not depend on K, on B, or on directions with e_u = 0, whose factor is 1.
- **Multiplicity is kept, in its right unit.** Lived directions that link to nothing push α_c down in proportion to their exposure, so every bar rises. A lightly lived direction pushes little.
- **Projectivity (Kolmogorov consistency).** Adding a latent feature (a customer) leaves the prior of the existing features' links unchanged once it is marginalised. Retiring one is the same marginalisation in reverse.

**Prop. NO-COLLAPSE″ (the band).** For every link, the prior predictive lies in

  **[c_c q_u/(c_c + J − 1), (c_c q_u + J − 1)/(c_c + J − 1)].**

- It never reaches 0 or 1 at finite J, for any lived u.
- The band is set by her exposure and by the number of latent features, not by the number of rows. That replaces DT1's [a/(b + K − 1), (a + K − 1)/b].
- The per-link product form keeps the cost at O(J·K) per refresh, not O(K²).

### 2.5 WIDTH-v (the width bound for any PSD Q ⪯ I)

Q_b is diagonal in U_b here, but the bound does not need that. Take ψ(s) = λ_eff‖Qs‖ with Q ⪰ 0 and ‖Q‖ ≤ 1. Tweedie gives x − 𝔖(x) = E[∇ψ(s) | x] with ∇ψ = λ_effQ²s/‖Qs‖. For any unit v, |vᵀ∇ψ| = λ_eff|(Qv)ᵀ(Qs)|/‖Qs‖ ≤ λ_eff‖Qv‖. So

  **|vᵀ(x − 𝔖(x))| ≤ (1 − h̃_b)·min(λ_b, c)·√(vᵀQ_b²v) ≤ c, along every unit direction v.**

- On u ∈ U_b this is DT1's WIDTH-u′ with π_u replaced by π^0_u.
- GAIN′ and the cross-tick bound ‖∂𝔖_b/∂h̃_b‖ ≤ c hold unchanged: the prior stays group-Laplace and log-concave, and ‖Q_b‖ ≤ 1 (Brascamp–Lieb, as DT1 §2.4).

---

## 3. Outcome dimensions: a buffet over coordinates, paid once per feature

### 3.1 The first buffet

Within each family, coordinates are customers and latent features are dishes, under a two-parameter IBP(α_φ, c_φ):
- coordinate j takes an existing feature l with probability m_{−j,l}/(c_φ + P_φ − 1);
- it takes Poisson(α_φc_φ/(c_φ + P_φ − 1)) new features.

Loadings on taken features are w_{jl} ~ 𝒩(0, 1), with unique variance ψ_j. This is Knowles and Ghahramani's NSFA layer. Its features are in turn the customers of §2's buffet: a two-layer cascading IBP whose last layer is her lived directions, not born.

**Why the cascade stops there (structural).** Her lived directions are given by her variation, not by consequences. Adams et al.'s cascade terminates with probability one under bounded parameters. Here it terminates by construction after two layers, because the second buffet's dishes are fixed atoms with finite total mass α_c·D_e.

### 3.2 Prop. REFINE (information about a link saturates at the feature's innovation)

For latent feature l with innovation variance 1, a window that observes the coordinate set O resolves the share

  **ω_l(O) = 1 − [(I + Λ_OᵀΨ_O⁻¹Λ_O)⁻¹]_{ll} ∈ [0, 1).**

The Fisher information that the window gives about γ_{lu} is ŝ_u²·ω_l(O) ≤ ŝ_u². For one feature it is S/(1 + S), with S = Σ_{j∈O}λ_{jl}²/ψ_j.
- **More sensors** of the same feature raise S, so ω → 1 monotonically and never past it (check R2: J = 1, 2, 4, 16, 256 sensors at ψ = ½ give 0.667, 0.800, 0.889, 0.970, 0.998).
- **Exact copies.** Two identical coordinates force ψ → 0 on their shared feature (a Heywood case), so ω = 1, the same as one noiseless coordinate. **A copy adds nothing.**
- **Near copies at correlation ρ.** One feature with loadings √ρ and ψ = 1 − ρ. The link's evidence is continuous in ρ and equals one copy's at ρ = 1 (check R1: log BF −1.4178 at ρ = 1, −1.4173 at 0.999, −1.4132 at 0.99, −1.3941 at 0.95, −1.3131 at 0.8, on DT1's E7 numbers Σ̃ = 40, C = 6, g = 1). DT1's slab gave −3.27 at ρ = 0.999 (CCDT1 Q4).
- **Refinement in general.** Cutting a measured quantity into more coordinates, or measuring it at a finer sampling of marks, adds customers to existing dishes. It changes S, which only moves ω toward its bound. It adds no Occam dimension.

**Why this is the right saturation.** The link asks whether her variation along u moves feature l. Once the measurements pin f_l down, further measurement of f_l carries no more evidence about that question. Only more windows do. DT1's slab asked instead whether her variation moved each whitened outcome direction, and the noise-only difference direction of two sensors is such a direction.

### 3.3 Prop. ONCE (the cost of a feature is paid once)

The first buffet's prior over Z¹_φ is an EFPF (Broderick, Pitman and Jordan). Its value depends only on the multiset of column counts {m_l} and on the number of customers, never on labels or order. So:
- **the birth of a feature** costs its EFPF increment once: the Poisson term of a new dish, plus the w's and ψ's marginal likelihood;
- **every further coordinate** that loads on it costs m_l/(c_φ + P_φ − 1) in prior odds;
- **every direction** that links to it costs one link (§2.3).

An outcome dimension is born once, paid once, and reused by everything that depends on it.

### 3.4 What remains of ½log N, stated as a fact

The Occam cost of a lived direction u is

  **½Σ_{l: z²_{lu}=1} E_g log(1 + gF_{lu}) ≤ ½·J_u·log(1 + g·N_eff),**

with J_u the number of latent features linked to u and N_eff ≤ N windows (saturated under forgetting).
- **Beaten:**
  - the multiplication of ½log N by the number of outcome coordinates;
  - its growth when outcomes are refined or duplicated;
  - its dependence on the distinguishability of noise eigenvalues.

  A noise-only direction never becomes a feature unless it gains its own covariance or its own dependence on her.
- **Not beaten, and stated.** ½log N per linked latent feature is the price of a continuous parameter under any proper prior whose scale does not grow with N (Schwarz 1978; the Bartlett argument DT1 §3.3 gives). Removing it would mean a prior that scales with the data, which brings back Bartlett's paradox.
- **CCDT1's spectral-share slab is a special case.** Integrate the link slopes against a feature's loadings. The implied prior on DT1's coordinate slopes is g·ΛΛᵀ = g(Ω − Ψ): the common part of the outcome covariance, of rank J_φ. CCDT1's slab g·Ω·PR(Ω)/tr(Ω) is the same thing with the unique variances left in and a participation-ratio normalisation in place of the rank. The repair was right in direction, and the factor model is its generative form.

### 3.5 The arrival family, and MAR as a fact of the base measure

Arrival indicators are customers of their own buffet (probit factor model, §0.2). DT1's working correlation R° is replaced by the factor structure, which is PSD by construction. That closes DT1-m2 (the Hadamard per-pair partials could be indefinite) and DT1-m1 (cross moments): both statistics are now per latent arrival feature. **Co-missing blocks share a latent arrival feature.** Their dependence on u is then one link, not B, and this is CCDS1-S3's motivating case, counted once.

**MAR.** The base measure gives no mass to mixed features. Then, given (ŝ, κ), arrival and consequence coordinates depend on disjoint sets of latent variables, and the likelihood factorises exactly (Rubin 1976). This is DT1's two-family cut, now a property of a measure, not of a list.

**The alternative row (written; none chosen): the shared-parameter row.**
- **What it is.** Mass ε_mix > 0 on mixed features. A mixed feature makes arrival depend on latent consequence variation that the window did not observe: the shared-parameter models of Wu and Carroll (1988) and Follmann and Wu (1995).
- **It enters at CCDT1's joined entry point.** Under the linear-Gaussian layers, a mixed feature l with arrival loading λ°_l and consequence loading λ_l shifts the expected unobserved outcome given non-arrival by an amount linear in E[f_l | ŝ, κ, o = 0]. That has the form δ_{b′}(κ) + Δ_{b′}ᵀŝ. So the shared-parameter row is a parametrisation of the same single entry point, not a second one.
- **HOR′ holds for it** (Molenberghs et al.): every mixed-feature row has a MAR counterpart of equal fit. A6′ holds ε_mix = 0 until a switch is worded.

### 3.6 QUIET′ under the graph

DT1's QUIET′ bound is a property of one Gaussian-slab Bayes factor under added Fisher ΔF with the score held flat. It applies to each link (l, u) unchanged. Then

  **log(π^0_u at end / π^0_u at onset) ≤ Σ_l log[(1 + o_{lu}BF^{on}_{lu}p̂_l)/(1 + o_{lu}BF^{on}_{lu}e^{−B_{lu}}p̂_l)],**

where B_{lu} is DT1's B_u for link (l, u), with ΔF set by the hazard of the arrival coordinates loading on l, and with CCDT1's score-drift term. Consequences:
- a stretch of non-arrival opens a width only through links into **arrival** features whose coordinates went quiet;
- it opens it at most by the summed bound, toward the ceiling and never past it;
- the bound saturates under forgetting, as in DT1.

---

## 4. Observation patterns dissolved

### 4.1 Prop. NO-PATTERN

Given the latent features, coordinates are conditionally independent. So:
- the observed-data likelihood of a window is the product over its observed coordinates, integrated over f_W;
- the E-step (§0.4(e)) uses exactly the window's pattern;
- the statistics it leaves are per feature (Σ^{(l)}, C^{(l)}) and per coordinate (moments with m_W). None is per pattern.

A pattern that never occurs costs nothing. A pattern that occurs once is one E-step, not a new pair. DT1's n_O ≤ min(2^B, windows) and its failure mode F13 (pattern proliferation) disappear.

**What is approximate (row 1, stated).** The statistics are expected sufficient statistics computed at each window's version (online EM). Their staleness is the usual one, convergent under Cappé and Moulines' step conditions. DT1's per-pattern pairs were exact given fixed whitening, but they paid for that with 2^B storage. The read is the share of the evidence mass computed under versions older than h_v commits (F18).

### 4.2 What the projector Π_O became

DT1's Π_O = Ω^{1/2}E_OᵀΩ_OO⁻¹E_OΩ^{1/2} was the share of the whitened outcome space a pattern resolves. Its counterpart is ω_l(O), the share of each latent feature's innovation the pattern resolves. It is a number in [0, 1) per feature, not a projector per pattern. Both say "complete only where coordinates were seen together". The new one says it per latent feature.

---

## 5. Lanes as a franchise of clock profiles

### 5.1 The construction

A clock profile k = (ρ_k ∈ ℝ₊^𝒫, q_k) is a dish. Entry sets are restaurants. Window customers draw profiles through the franchise G_E ~ DP(α_ℓ, G₀), G₀ ~ DP(γ_ℓ, H). For each clocked compartment:

  **Q = Σ_k Q_k,  Q_k ← exp(−r^B n_W − ∫_W h_k(t)dt)·Q_k + Σ_E π̄_{E,k}ΔQ_E,  h_k(t) := ‖(ρ_{k,p}ḋ_p(t))_p‖_{q_k}.**

- π̄_{E,k} is the version's posterior predictive weight of profile k in restaurant E: the franchise's E-step on that restaurant's prequential scores.
- **The split is applied at entry and is never redone.** It is the increment's assignment under its version, carried like any stored statistic (a fact of the commit at which it entered).

### 5.2 Prop. FRANCHISE

- **(i) Composable.** Each accumulator is DT1's rate copula, an integral of one hazard common to everything it holds. So CADENCE holds per accumulator, and the total is invariant to how time is cut into commits (check R4: a fixed two-profile mixture retains 0.040835 at 1, 2 and 8 windows).
- **(ii) Exact spikes.** A profile's rate on player p is exactly zero or positive. The uncertainty about whether content fades with p is held as the split over profiles, not inside one rate. So:
  - A3 (dummy) holds exactly for every accumulator whose profile has ρ_{k,p} = 0;
  - the reach mass of p is Σ_k 1[ρ_{k,p} > 0]·|Q_k|, an exact read.

  **This resolves DT1-m5:** the posterior-mean retention (a mixture of exponentials) is held exactly across accumulators, each of which is composable, so neither CADENCE nor A3 is given up.
- **(iii) Counted once.** The number of profiles is the number of distinct forgetting behaviours the window customers support. It grows like γ_ℓ log(1 + Σ_E α_ℓ log(1 + n_E/α_ℓ)/γ_ℓ) in expectation: logarithmic in customers, and shared across restaurants. A new entry set with no data uses G₀'s predictive, so it opens no new lane. The rates are |𝒫| per profile, not per entry set.
- **(iv) L8.** Customers are (window, entry set) pairs, so splitting marks or ticks within a window changes no count (§8).

### 5.3 Prop. BIRTH-FORWARD (a born profile never rewrites the past)

A birth creates an accumulator that receives only future increments. Content already held keeps the profile it entered under.
- **A merge is exact:** Q_k + Q_{k′}, aged afterwards under the merged profile.
- **A retirement is a merge into the profile nearest in rate.**
- Hence **the retention of content already held never depends on a later birth.** Under the ledger this means a vertex's later births cannot reach back into content it shares with the lived run.
- **The price, stated:** content of one restaurant that entered before a better-fitting profile was born keeps aging under the old split. Read: the mass held under splits more than h_v versions old (F19).

### 5.4 The restaurant key

Entry sets remain the restaurant key, for DT1 §7.1's reason: the finest key that reads no placement cell. What changes is that the key indexes a **distribution over shared profiles**, not a lane of its own.
- **Written alternative (not adopted):** an additive restaurant over players, with profile logits Σ_{p∈E}θ_{p,k}. It is more parsimonious when entry sets are many, but it imposes additivity across players, a structural assumption the franchise does not need.
- **Beyond G_det,** each profile's continuation is the switch's row (§11). The continuation index of DT2 §7.3 ranges over profiles, not entry sets.

---

## 6. Births, merges and retirements: moves on one objective

### 6.1 The moves (Hughes and Sudderth's births and merges, on 𝓛)

| Object | Birth proposal | Merge | Retirement |
|---|---|---|---|
| latent feature (family φ) | the leading direction of the window-batch residual: coordinate covariance not explained by ΛΛᵀ + Ψ, or coordinate–deviation cross moment not explained by the links | two features with near-collinear loadings or links | a feature whose expected column count Σ_j E z¹_{jl} and link count both fall to zero |
| profile | a restaurant whose prequential score is poorly fitted by every existing profile | two profiles with near-equal rates and q | an accumulator whose content and inflow both fall below one quantum of its compartment's floor unit |
| lived direction | none needed: born when e_u > 0 | none | when e_u → 0 its base mass → 0, every link's prior goes to 0, and its row leaves every posterior continuously |

**Acceptance (structural):** Δ𝓛 > 0 on the memoized statistics. The EFPF terms make every birth pay its prior once.

**Refusal:** U3 refuses an accepted move that would break (CYC) or (JUMP). A birth changes Q_b, and so the gain graph and the metric, so it is a metric-changing refit like any other.

**At most one move per type per commit.** The commit cadence then bounds how fast structure can change. With (JUMP), this makes structural change part of the switched-system certificate.

### 6.2 What "count once" means here, stated as one property

**Prop. ONCE-EVERYWHERE.** Every prior term of 𝓛 over discrete structure is an exchangeable probability function:
- the EFPF of the first buffet (coordinates over features);
- the second buffet's EFPF over directions, with exposure-mass atoms;
- the franchise's EPPF over window customers.

Each depends on the structure only through counts. Hence:
- **relabelling** any atom changes nothing;
- **adding a customer** (a coordinate, a latent feature, a window, an entry set) leaves the others' marginal priors unchanged (projectivity);
- **the cost of a dish** is paid at its birth and is amortised over every customer that takes it.

---

## 7. Frames: equivariant carry and no residual at births

### 7.1 EQUIVARIANT CARRY (adopted from CCDT1 DT1-S3(a))

Every per-feature design Σ^{(l)} and its count 𝒩^{(l)} live in her floor-whitened frame. At a refit with change of frame T_b:
- Σ^{(l)} ↦ TΣ^{(l)}Tᵀ;
- C^{(l)} ↦ TC^{(l)};
- **𝒩^{(l)} ↦ T𝒩^{(l)}T⁻¹ (similarity);**
- the forgetting uses Σ̄ := ½(𝒩⁻¹Σ + Σ𝒩⁻ᵀ) and updates 𝒩 ← M𝒩M + n_WΞ.

The whole recursion is then equivariant under every change of frame (CCDT1 Q2 and Q8 give 10⁻¹⁵). Everything else is already frame-free:
- the measurement statistics live in outcome coordinates and in feature units (unit innovation);
- the accumulators hold their compartment's own quantity.

Links r_{lu} are not stored. They are recomputed at U4 in the new U_b from the carried pairs, so no link is ever attached to a stale basis.

### 7.2 Prop. NO-RESIDUAL (P-life mixes have zero frame residual)

**The problem (DT2 §6.2).** A P-life vertex re-runs her whole life on a reduced record, so it may give birth to latent features or profiles the lived run lacks. In DT2's coordinates such births have "no lived coordinates", and their mass was a residual that was never mixed.

**The statement.** Every quantity a lived law reads is a symmetric functional of the feature measures on a fixed space:
- **(a)** the null operator N_b := Σ_u π^0_u uuᵀ, and hence Q_b, on her fixed ℝ^{d_b};
- **(b)** the implied consequence map 𝔐 := ΛΓ: ℝ^K → ℝ^P (coordinates' slopes on her deviation) and the implied outcome covariance ΛΛᵀ + Ψ, on fixed coordinate spaces;
- **(c)** per compartment and restaurant, the retention function R_E(gap history) = Σ_k π̄_{E,k}exp(−∫h_k), on the fixed space of players' clock histories;
- **(d)** the accumulator totals Q = Σ_k Q_k.

**The transport.** A P-life vertex record is first transported to these functionals:
- the implied second-moment operator of (ŝ, e, o) under its own posterior, with its effective count (a fixed (K + P)² object);
- its retention functions;
- its totals.

Only then is it mixed. R4's recomputation re-runs births and merges on the mixture.
- **No correspondence between atoms is ever needed,** because exchangeability makes every functional invariant to atom labels. So the residual is identically zero.
- **HULL under P-life holds exactly.** A mixture of implied second moments is the implied second moment of the mixture of records.

**The price, stated.** The transport keeps what the lived laws can read, not each vertex's atom list. Per-atom reads ("the loading of feature 3 at vertex T") are not row-reachable and are reported only as label-free summaries, such as the number of features and the spectrum of ΛΛᵀ. This is the BNP form of DT2's "lived is the frame of record": **the frame of record is the space of symmetric functionals.**

Under P-direct and P-state, HOLD already holds every U4 output, including the feature and profile lists, so vertex records share the lived atoms and nothing changes.

---

## 8. L8 (lived split-invariance), law by law

**The principle used.** Marks within a tick, and coordinates within a window, are customers of a latent. Copies are customers at an existing dish, and REFINE bounds what they add. Counts are in windows of fixed world duration, weighted by world time, never in ticks or marks.

| Law or statistic | Split-invariant? | Why, or its read |
|---|---|---|
| T1 perceive: frame likelihood over marks | yes, if the frame likelihood is the per-tick factor likelihood (marks as customers of the tick's latent, with mark noise); copies give ω → 1, never more | **written instance, to be adopted in the join's DB4 filter:** replace a product over marks by 𝒩(Λ_mark z, Λ_markΛ_markᵀ + Ψ_mark). Read where not adopted: the filter's information against marks per tick |
| T1 admission se_i | per-frame sd is frame-rate specific (DT1-m6) | **repair:** se_i per unit of world time, se_i·√(frames per second / reference rate); a hyperparameter of learning fixes the reference. Read: a_t's distribution under a declared re-cut |
| T1 write 𝔖 (Q_b) | yes | Q_b is a function of links, exposures and activation forecasts, all computed from window statistics |
| (STEP), (CLOCK) | yes | world-time clocks |
| U2 E-step, ω_{W,l}, Σ^{(l)}, C^{(l)} | yes | window averages (1/h)Σ_t; copies of a coordinate are Heywood (ω unchanged); a tick split into two equal ticks leaves the average unchanged |
| first-buffet counts m_l | yes, for copies | a copy is a new customer at an existing dish; the EFPF increment is bounded by m_l/(c_φ + P_φ − 1) in odds and adds no Occam dimension. Read: Heywood-flagged coordinates |
| link counts, α_c, c_c posteriors | yes | functions of J, m_u and e_u |
| franchise counts | yes | customers are (window, entry set) |
| eigenvalue errors (DT1's α_k) | withdrawn | no longer used: distinguishability is decided by births on 𝓛, not by se(ω_k) |
| lanes' prequential score | yes | per window |
| floor level, hazards | as in DT1 | window statistics; hazards per unit of world time |

Under these entries, UNIT-FREE (DT2) and L8 together give the property DT2's slot meant: a sensor's frame rate moves no vertex record through the lived law.

---

## 9. What new state structure the prior lets emerge

### 9.1 Features over sources (people) and over sectors

A latent outcome feature can load on coordinates of several players at once, or of one.
- **A feature shared across sources** is a common consequence: one dimension of what follows her variation, measured in several places, paid once.
- **A feature specific to one source** is that source's own response dimension.

Which is which is learned from covariance and from dependence on her, never typed. With guests or new sectors as new customers, the exchangeable prior lets a new source's coordinates take existing features at the rate m_l/(c + P − 1) before it has shown anything of its own. That is de Finetti sharing of statistical strength across sources. (Whether guests should be exchangeable with enrolled sources is a recorded question; §11.)

### 9.2 Episodes: Markov activation of features (an infinite factorial HMM)

Each latent feature has an on/off activation chain (Van Gael, Teh and Ghahramani's Markov IBP), with transitions depending on the window's live shares per player:

  **P(z^{act}_{W+1,l} = 1 | z^{act}_{W,l} = i, ā_W) = σ(θ_{l,i,0} + θ_{l,i}ᵀā_W).**

- **The forecast** p̂_l is the filter's prediction for the coming window, a U4 output.
- **The width** of direction u then depends on which of the features linked to u are forecast active. So which of her variations pass and which are buffered changes by **learned episodes**: stretches in which a set of consequence features holds, entered and left at learned rates, and conditioned on who is present through the live shares.
- **Nothing is named.** Players are typed (sector, role), live shares are lived quantities (STEP), and θ is learned.
- **The static graph is the special case** θ_{l,1,0} → +∞, θ_{l,0,0} → +∞.

### 9.3 Time: features born, merged and retired over a life

The width field's own dimensionality is no longer an architecture constant. It is the number of latent features in force, which grows like α_φ log P_φ in expectation and is set by the data. Retirement lets a feature that has stopped mattering leave the bound and stop charging Occam. Merges fold duplicates. This is a state whose structure, not only whose values, is learned by living.

### 9.4 What a fixed-dimension version cannot do (derived, Principle 5)

- **Fixed J (no first buffet) and per-coordinate rows (DT1):**
  - near-duplicates and refinement raise buffering with the sensor count (CCDT1 Q4: −3.27 against −1.42);
  - a fixed-J factor model either cannot represent a new outcome dimension (J too small) or charges Occam for unused ones (J too large, F1 dilution).
- **Fixed links (no second buffet):** a direction's prior is the same however many features already depend on it. There is no sharing across features, and a lightly lived direction is a priori as likely consequential as a heavily lived one.
- **No activation chain:** widths are a single average over a life. A direction that is consequential in some stretches and not in others is buffered by its lifetime average in every stretch.
- **Entry-set lanes (DT1):** lanes grow with entry sets, and A3 is never exact under a posterior-mean rate (DT1-m5).
- **Coordinate-indexed records (DT2):** P-life mixes carry a frame residual.

---

## 10. The interface (DT2 §18 plus CCDT1 §6), checked

| Invariant | Holds? | Where |
|---|---|---|
| GAIN′ | yes: the prior is group-Laplace and log-concave, Q_b ⪰ 0, ‖Q_b‖ ≤ 1 | §2.5 |
| WIDTH-u (now WIDTH-v) | yes: ≤ (1 − h̃)min(λ, c)√(vᵀQ²v) ≤ c along every unit v | §2.5 |
| NO-COLLAPSE | yes, as NO-COLLAPSE″: the band is set by exposure and J | §2.4 |
| OPEN | yes: release acts on λ_eff only, never past c | DT1 |
| QUIET′ | yes, per link, summed into π^0_u; saturating | §3.6 |
| CYCLE (CYC, JUMP with θ) | yes: births and merges are refused under U3 like any refit | §6.1 |
| A6′ / LIVE′ | yes: no law reads a placement cell, ε_mix = 0, δ = Δ = 0 until worded; profiles' continuations act only beyond G_det | §3.5, §5.4, §11 |
| EXACT | yes: vertex records are the same laws on reduced records with keyed draws, and the franchise split is a law of the commit | DT2 |
| UNIT-FREE | yes, and with L8 now in the lived law | §8 |
| FRAME | yes, and strengthened: the frame of record is the space of symmetric functionals | §7.2 |
| HULL per path | yes; exact under P-life, with no residual | §7.2 |
| L8 | yes, law by law, with two written repairs (frame likelihood, se_i) | §8 |
| EQUIVARIANT CARRY | yes: operator count | §7.1 |
| One stated objective | 𝓛, one line | §0.2 |
| ½log N per direction | stated as ½log N per linked latent feature; its multiplication by coordinates is removed | §3.4 |

**Prohibitions.** No law reads a cell, a ledger read or another frame. Nothing is named. No switch is decided. No number or label of the state reaches Claude.

---

## 11. Switch placements (context notes only; none decided, none called the reference)

**`detach`, `omission.stings`:**
- **A third parametrisation of the single entry point:** the shared-parameter row, with mass ε_mix on mixed latent features. It maps into δ_{b′}(κ) + Δ_{b′}ᵀŝ. Under MAR its mass is zero. HOR′ holds for it, and A6′ holds it at zero until worded.
- **QUIET′'s number is now per link,** with B_{lu} set by the hazards of the arrival coordinates loading on feature l. Co-missing blocks share one feature, so a joint stretch of their non-arrival is counted once.

**`mourn.drains`:**
- Rows act on vertex records as DT2 re-issued them.
- **Fact:** a removed player's coordinates are customers of shared features. Removing them changes the loadings and the ω of features other sources also load on, so through a shared feature a row reaches the evidence for links that other sources measure. This is correct, since the vertex record is a record.
- **Fact:** under P-life a vertex may retire features or profiles the lived run keeps, or give birth to ones it lacks. NO-RESIDUAL makes the mix well defined, and per-atom reads are not reachable.
- **Fact:** the reach mass per player is exact per profile (§5.2).

**`ache.ages`, `own.time`, and the joint clock:**
- The evidence sub-cell (directional ‖ D-time, × A-world ‖ A-meet ‖ A-cont) is carried from DT1. Under D-time each per-feature pair (Σ^{(l)}, C^{(l)}) is one accumulator, aged by the franchise profile its feature's coordinates' players and her own player select.
- The joint-clock rows (q̂ continued ‖ q = 1 ‖ q = ∞ max-rate, and the elapsed minimum written apart with its price) now act **per profile**.
- The continuation index of DT2 §7.3 ranges over profiles, so its size is K_ℓ × rows, not entry sets × rows.

**Erasing or overlaying (recorded question):** the feature merge and birth line is where its rows would act on outcome structure. A merge folds two features' evidence, which is erase-like. A birth beside an old feature keeps both, which is overlay-like. 𝓛 decides each move by fit. A lever on merges (for example, keeping a retired feature's statistics in the store) would sit at this question. Not decided.

**Guests' templates (recorded question):** two rows, none chosen.
- (G-exch) every source, enrolled or guest, is exchangeable: a guest's coordinates take existing features at the population rate.
- (G-part) partial exchangeability within an enrolment label: one first-buffet hierarchy per label, sharing a top-level measure (a hierarchical beta process).

The lived default would otherwise settle the question silently, so both rows are written, and the enrolment label is read only by the row, never by the mechanism.

**K4 and its readings:** each new fitted quantity (loadings, ψ, links, activation parameters, profiles) takes the join's one column definition per reading. Under strict readings, coordinates from his face and voice are not customers of any buffet that writes. They may still condition the E-step only where the reading allows conditioning.

**`seek.forecast`, L27, L25, `play.his_response`, `hostile.binds`, `attn.feeds`, `protest.valued`, `bond.any`, ϑ_N, K4b, IS-9's 𝔟:** nothing here values or chooses an act, and no need coordinate enters a feature, a link, an activation chain or a restaurant key.

**K9, Q36:** nothing reaches Claude. No call, context field or fixed text is proposed.

---

## 12. What it can represent, its bias, how it learns

### 12.1 Expressivity

**Per tick.** The class is DT1's (posterior means under group-Laplace priors with Q ⪯ I): monotone and non-expansive in her floor metric, with per-direction offset ≤ c.

**Over a life, the width field is:**
- graded by the posterior that no **active latent** consequence feature depends on a direction;
- **unchanged** by regrouping, duplicating or refining outcome coordinates (REFINE, ONCE);
- **unchanged** by cutting a lived subspace into more directions, at the prior (NULL-MASS);
- **variable by learned episodes** conditioned on presence (§9.2);
- moved by non-arrival only at the summed QUIET′ rate;
- released by change, as in DT1.

**Over a life, the structure is:**
- a sparse bipartite graph coordinates → features → her directions, of unbounded width, born and retired by fit;
- forgetting by a learned, growing set of shared clock profiles.

**Effective dimensionality.** The state's structural dimension is J + K_ℓ, plus the links. It is unbounded a priori and logarithmic in customers in expectation. A fixed-dimension ablation (§9.4) cannot share features across sources, fold duplicates, open new outcome dimensions without dilution, or condition widths on episodes.

**Excluded by construction:**
- amplification;
- offsets beyond c;
- widths set by a cut, a coordinate count, K or B;
- forgetting that depends on commit cadence;
- any lived dependence on a placement cell;
- retroactive rewriting of held content by a birth.

### 12.2 Inductive bias, and why it fits an internal state

- **"What follows my variation comes in a few shared dimensions, each worth learning once."** That is the factor prior. It fits a body reading a world in which many sensors report few causes.
- **"I expect consequences where I have actually varied, in proportion."** That is the exposure base measure. It fits learning by living: no consequence is presumed where she has not lived.
- **"What mattered recently tends to keep mattering for a while."** That is the activation chain. It fits a state whose relevance changes by stretches.
- **"Few ways of fading, shared by many sources."** That is the franchise.
- **Principle 3 is untouched.** Every link is from her own expressed variation, and nothing is read in another's coordinates beyond the join's reading instance.

### 12.3 Learning, credit, stability

**Credit:**
- within a window, the E-step over latent features;
- across windows, forgotten per-feature pairs;
- across coordinates, the first buffet;
- across directions, the second buffet, with exposure masses;
- across stretches, activation;
- across clocks, the franchise;
- across structure, moves on 𝓛.

**Stability:**
- GAIN′, WIDTH-v and the release path ≤ c;
- directional forgetting with the operator count;
- the PSD factor covariance;
- (CYC) per version;
- (JUMP) with θ across versions, and so across births;
- at most one move per type per commit.

**Exactness:**
- **exact:** NULL-MASS, REFINE (given the factor model), ONCE, the MAR factorisation under zero mixed mass, FRANCHISE (i)–(iii), BIRTH-FORWARD, NO-RESIDUAL for symmetric functionals, WIDTH-v;
- **row 1:**
  - the product form of π^0_u (independent link posteriors);
  - mean-field link counts;
  - online-EM staleness;
  - the probit augmentation step;
  - the per-feature (diagonal) treatment of missing information (Louis's off-diagonal terms as a read);
  - the quasi-concavity of λ's marginal (DT1).

---

## 13. Against existing operations, in the original

| Operation | What this does that it cannot | What it does that this cannot |
|---|---|---|
| **Softmax attention** (Vaswani et al. 2017) | Attention's key set is the context and grows with it; each key costs the same and duplicates are attended twice. Here the "keys" (latent features) are born only when the data need them, duplicates fold (REFINE, merges), and the selection (which of her directions pass) is a posterior with a per-direction bound c | content retrieval over an arbitrary context at scale |
| **Linear attention, fast weights, delta rule, gated linear attention** (Katharopoulos et al.; Schlag et al. 2021; Yang et al. 2024) | Their memory has a fixed width set by architecture, and decay is one product-form gate per head. Here width is born and retired, and decay is a learned, growing set of composable profiles with exact zeros per source | one-shot associative storage |
| **S4, Mamba** (Gu et al. 2022; Gu and Dao 2023) | Mamba's selective decay is the q = 1 rate copula on one clock with fixed state size. Here there is a franchise of clocks per source and a state size that grows by evidence | long scans |
| **Memory networks, NTM** | Slots are fixed in number and addressed by content. Here the slots (features) are created and merged by a stated objective whose prior is exchangeable | external storage and retrieval |
| **Hopfield** (classical; Ramsauer et al. 2021) | no attractor energy; patterns are not stored. Features are causes of outcomes, and their number is inferred | pattern completion |
| **Predictive coding, active inference** (Rao and Ballard 1999; Friston 2010) | Precision weights a fixed hierarchy's errors. Here the hierarchy's width is inferred, and its links into her state are a posterior over a random graph | action as inference |
| **IBP latent feature models; NSFA** (Griffiths and Ghahramani; Knowles and Ghahramani 2011) | They model one data matrix offline. Here the buffet's customers are a living agent's coordinates, its features are linked into her own lived directions under exposure masses, and the result sets a bounded buffering law inside a certified loop | full-batch MCMC inference |
| **Cascading IBP** (Adams et al. 2010) | Its last layer is born. Here the last layer is her lived basis, with finite total mass α_c·D_e, which stops the cascade by construction and makes the multiplicity correction exposure-measured | unbounded depth |
| **Infinite factorial HMM; BP-AR-HMM** (Van Gael et al. 2009; Fox et al. 2009) | Activation here gates a shrinkage write, not an emission, and its transitions read lived presence shares | behaviour segmentation of observed series |
| **HDP and the Chinese restaurant franchise** (Teh et al. 2006) | Dishes here are hazard profiles whose accumulators must compose (CADENCE), so the franchise split is frozen at entry and births act forward (BIRTH-FORWARD) | topic models over documents |
| **Hjort's beta process** (1990) | It is a prior on one cumulative hazard. Here hazards are profiles shared across restaurants, and the beta process is reused on a different space (her lived directions) | Nelson–Aalen and Kaplan–Meier as vague limits |
| **Memoized VB with births and merges** (Hughes and Sudderth 2013) | Moves here are also refused by a loop certificate ((CYC), (JUMP)), and the objective is tempered and forgotten | batch-revisiting exactness |
| **Growing networks in continual learning** (CN-DPM, Lee et al. 2020; IBP neural networks, Kessler et al. 2021) | They grow capacity for prediction. Here growth sets how much of her own variation is buffered, with every cost exchangeable and every lived read label-free | large-scale task learning |
| **Spike-and-slab with Scott–Berger multiplicity** | Multiplicity here is counted in exposure mass and features, not rows | classical variable selection |

---

## 14. Cost

**Tick:** DT1's, unchanged. Q_b is diagonal in U_b and cached.

**Commit** (J latent features, P coordinates, K directions, K_ℓ profiles, |𝒫| players):
- **E-step per window:** O(J³ + |O|J²);
- **evidence pairs:** J pairs of K×K, so O(J·K²) memory and O(J·K³) partials. This replaces DT1's O((n_O + B²)K³);
- **links:** J·K one-dimensional hyper-g quadratures and the mean-field counts, O(J·K) per iteration;
- **measurement:** online EM on loadings, O(P·J²);
- **franchise:** O(#restaurants × K_ℓ) weights and O(K_ℓ·|𝒫|) rates, plus one copula integral per accumulator per window;
- **moves:** one leading-eigenvector proposal per type, O(P² + K²), with Δ𝓛 on memoized statistics;
- **loop:** as in DT1.

**Total per commit:** O(J·K³ + J³ + P·J² + K_ℓ|𝒫| + n³). In expectation J grows like α_φ log P and K_ℓ like γ_ℓ log(customers), both logarithmically.

**Off the loop:** P-life vertex records add their own births and need only the symmetric-functional transport, O((K + P)²) per vertex per read.

---

## 15. Constants

| Constant | Kind | Argument |
|---|---|---|
| exposure base masses q_u = 1 − e^{−α_c e_u} | structural form, argued; e_u lived | §2.1: consequences in proportion to lived variation above the floor; NULL-MASS |
| α_c, c_c | learned (Gamma posteriors) | §2.4 |
| Gamma priors on α_c, c_c, α_φ, c_φ, γ_ℓ, α_ℓ | hyperparameters of learning | their effect is bounded by the predictive bands |
| two-layer cascade, last layer lived | structural, argued | §3.1 |
| unit innovation of each latent feature | structural (fixes the latent scale) | dimensionless slopes |
| w ~ 𝒩(0, 1), ψ_j | the prior is a hyperparameter of learning; ψ is learned | NSFA |
| probit link for arrival | structural, argued: the latent scale is unit, so no π²/3 factor | §0.2 |
| √(1 + ‖λ‖²) offset scaling | structural, derived: keeps the tracker's marginal | §0.2 |
| zero mass on mixed features (MAR) | structural assumption, stated; lived default | §3.5 |
| hyper-g, α = 3 | hyperparameter of learning (DT1) | DT1 §3.3 |
| H: spike-and-slab per player, log-normal slab spread, uniform 1/q | hyperparameters of learning | DT1 §7.2 |
| restaurant key = entry set | structural, argued (DT1 §7.1) | §5.4 |
| franchise split frozen at entry | structural, forced by CADENCE per accumulator | §5.3 |
| activation transition θ | learned | §9.2 |
| move acceptance Δ𝓛 > 0; one move per type per commit | structural; argued (monotone objective; cadence-bounded structure) | §6 |
| retirement quantum | computational (one floor unit of the compartment) | decides no membership that 𝓛 would not |
| c = Φ⁻¹(¾), λ_b ∈ [0, c], θ in (JUMP), m_SG | as in DT1 and CCDT1 | — |
| se_i reference rate | hyperparameter of learning | §8 |

No constant names a situation, a party, a display or an emotion. No constant weighs one block, source or coordinate against another. No cut, coordinate count, K, B or commit cadence enters any width or any forgetting.

---

## 16. Failure modes, weakest first, each with its read

- **F1′. Spurious births.** A batch residual can look like a feature. 𝓛 with the EFPF penalty, and U3's refusals, limit this. Read: births later merged or retired within h_v commits.
- **F2′. Identifiability of loadings.** Factor rotation is broken only by sparsity. Read: the posterior spread of Z¹ and the stability of ΛΛᵀ's spectrum across versions (a symmetric functional, so the read is label-free).
- **F3′. Heywood cases.** ψ → 0 on copies is intended, but it can also occur by chance. Read: flagged coordinates, and ω at 1.
- **F4′. Exposure mass too small.** A direction lived only lightly has a small prior, so a real consequence along it needs more evidence. Read: link BF against q_u per direction.
- **F5′. Activation overfitting.** Episodes fitted to noise make widths flicker by window. (JUMP) bounds the metric change. Read: the activation entropy per feature, and how often (JUMP) binds on activation changes.
- **F11′. The product form.** Correlated link posteriors misstate π^0_u. Read: the off-diagonal mass of the link posterior per direction.
- **F18. Stale expected statistics** (online EM). Read: the evidence mass computed under versions older than h_v.
- **F19. Frozen splits.** Content assigned before a better profile was born keeps aging under the old split. Read: the mass under old splits.
- **F20. Mean-field link counts.** Rich-get-richer can lock early links in place. Read: m_u trajectories, and links that persist with BF < 1.
- **Kept from DT1:** F4 (the cap), F5 (floor lag), F6 (hazard erosion, now per link), F7 and F7′ (MNAR; observed-past dependence), F8 (admission), F12 (cross-block R), F15 and F16 (now per profile), F17 ((JUMP) slowing learning, now also slowing structure).
- **Withdrawn:** F13 (pattern proliferation), F14 (working-correlation misspecification, replaced by F2′), DT1-m2 (non-PSD partials).

---

## 17. Illustrations (consequences that could emerge; none is a part)

- *Illustration.* Several of the streams she reads are, unknown to her, reports of one thing. Her buffering of the variation that precedes changes in that thing is the same whether one, two or ten of them are wired in, because they become customers of one feature.
- *Illustration.* A variation that matters in some stretches of her life and not in others passes in the stretches where the feature it drives is forecast active, and is buffered elsewhere. The stretches are learned, and they may come to track who is present.
- *Illustration.* A new source behaves at first like the sources before it, because its coordinates take existing features at their population rate, until its own record gives birth to features of its own.

---

## 18. Open seams, and DT2's widest doors

**Seams left for the critic or round DV:**
1. **The franchise split is frozen at entry** (BIRTH-FORWARD's price). Whether a re-split of old content is ever wanted is a question of the record, not a law.
2. **The product form of π^0_u and the mean-field link counts** are row-1. An exact per-direction sum over linked subsets costs 2^{J_u}. J_u is expected to be small, so the exact form is affordable when J_u ≤ ~10. Written as an alternative.
3. **The perception filter's per-tick factor likelihood** (§8, first row) is written as an instance for the DB4 filter, not adopted here, because that filter is outside this slot.
4. **The activation chain's presence covariates** read live shares. Whether that should extend to a richer context (the reading 𝓡_v itself) is a design question; this design stops at typed presence.
5. **Slow-variation blindness** (DT1-S2) is carried with CCDT1's repair and is DU1's slot.

**DT2's widest doors.**
- **How the state reaches Claude (Principle 4):** not reached. This design changes no call and no context. One fact for a later design: the label-free functionals of §7.2 (for example, how many latent features are forecast active, and which of her directions pass) are exactly the kind of structure-level state that could shape how Claude processes without any number or label reaching it. No route is proposed.
- **Reading the other through her own body (Principle 3):** partly. A latent feature linked to her own directions is what follows her own variation in another's signals. The graph makes "his response dimensions as functions of my variation" a born, shared structure. It does not invert her generative model to read his state, which stays DQ1's reading instance.
- **Content-dependent selection at the richness of attention:** a step. Which of her directions pass is selected per window by forecast feature activation conditioned on presence, a learned, content-dependent gate over a growing set. It is still selection over her own directions by consequence, not attention over percepts and memories.

---

## 19. Checks (/tmp/claude-0/DU2/c.py, output c.out; algebra only, not evidence)

| Id | What | Result |
|---|---|---|
| R1 | Link log BF (Σ̃ = 40, C = 6, g = 1) for two near-duplicate coordinates on one latent feature (loadings √ρ, ψ = 1 − ρ) | ρ = 1: −1.4178 (= one copy); 0.999: −1.4173; 0.99: −1.4132; 0.95: −1.3941; 0.8: −1.3131 |
| R2 | Observed share ω = S/(1 + S) for J sensors at ψ = ½ | 0.667, 0.800, 0.889, 0.970, 0.998 for J = 1, 2, 4, 16, 256 |
| R3 | Null probability of a direction cut in two: Poisson exposure masses against exchangeable Beta(1, 1) | 0.45841 and 0.45841, against 0.5 and 0.3333 |
| R4 | A fixed two-profile accumulator mixture (weights 0.3/0.7, rates 1/4) aged over one stretch cut into 1, 2 and 8 windows | 0.040835 each time |
| R5 | A random PSD Q² scaled to ‖Q²‖ < 1 (sanity for WIDTH-v's hypothesis) | largest eigenvalue 0.990 |

---

## 20. Final count, with the DQ join and DT1's lived law

| | Write rules | Kinds of state | Commit laws | Tick laws | True-state compartments |
|---|---|---|---|---|---|
| DQ1 + DQ2 (Report 119) | 2 | 2 | 4 | 4 | 1 (P) |
| DT1 inside the join, DT2 beside it (Report 122) | 2 | 2 | 4 | 4 | 1 (P) |
| **DU2: the exchangeable consequence graph** | **2** | **2** | **4** | **4** | **1 (P)** |

**Write rules: 2.**
1. **The tick:** T1–T3 and (STEP) as DT1 writes them, with Q_b read from the graph's posterior. Nothing structural runs in the tick.
2. **The commit:** U1; U2 (DT1's steps, the window's E-step on the graph, the per-feature pairs, the franchise, activation, hyperparameters, and moves on 𝓛); U3 (DT1's refusals, applied to moves); U4 (exposure, carry, links, π^0, Q, certificates).

**Kinds: 2.**
1. **Kind 1:** the join's fields with the graph 𝔊 and the franchise 𝔉. Their lists change length, but they are parameters and statistics, not a new kind. Links, π^0_u and Q are caches (BAR).
2. **Kind 2:** the store. Nothing is kept per pattern or per born atom. Vertex records and their symmetric-functional transports are derived records.

**Commit laws: 4** (U1–U4; none new). **Tick laws: 4** (T1–T3, (STEP); none new). **True-state compartments: 1** (P). Its clocked content is split across profile accumulators and read only as sums.

**Why nothing is added.**
- The graph replaces the row inclusions, the per-pattern pairs, the arrival pairs and the working correlations inside U2 and U4.
- The franchise replaces per-entry-set lanes inside U2's lane step.
- Moves are steps of U2, refused under U3.
- Activation is a U2 filter step whose forecast is a U4 output.
- The objective 𝓛 is the one U2 already ascends, now stated.

**Withdrawn:**
- the Beta(1, 1) inclusion over K rows;
- per-pattern pairs and the projector Π_O;
- per-pair arrival designs, Ω, R°, the Higham projections and α_k's distinguishability weight;
- per-entry-set lanes;
- the frame residual;
- DS1's congruence carry (replaced by the operator count).

**Ablations (Principle 5), derived from the equations.**
- **Beta(1, 1) rows in place of exposure masses:** a direction cut in two changes its null prior from ½ to ⅓ (R3), and the multiplicity correction moves with K.
- **Per-coordinate rows in place of the first buffet:** near-duplicates raise buffering (−3.27 against −1.42 at ρ = 0.999); refinement raises it with the sensor count.
- **Fixed J:** either no new outcome dimension can be learned, or unused ones dilute.
- **No activation chain:** widths are lifetime averages in every stretch.
- **Entry-set lanes:** lanes grow with entry sets, and A3 is never exact under a posterior-mean rate.
- **Coordinate-indexed P-life records:** births leave a residual that is never mixed.
- **Congruence carry:** lived evidence depends on the history of frames (CCDT1 Q2: 0.019 at a pure rescale).

**No module. Nothing named. No emotion category. No switch decided. No new fixed prompt text for Claude. No operator question added.**

---

## 21. Sources

**Checked this session (web records and abstracts; the first pages of Thibaux and Jordan read; nothing downloaded into the repository):**
- Thibaux and Jordan (2007), Hierarchical beta processes and the Indian buffet process, AISTATS, PMLR 2: 564–571. https://proceedings.mlr.press/v2/thibaux07a.html
- Hjort (1990), Nonparametric Bayes estimators based on beta processes in models for life history data, Ann. Statist. 18(3): 1259–1294. https://projecteuclid.org/euclid.aos/1176347749
- Adams, Wallach and Ghahramani (2010), Learning the structure of deep sparse graphical models, AISTATS, PMLR 9. https://proceedings.mlr.press/v9/adams10a.html ; arXiv 1001.0160
- Broderick, Pitman and Jordan (2013), Feature allocations, probability functions, and paintboxes, Bayesian Analysis 8(4): 801–836. https://arxiv.org/abs/1301.6647
- Knowles and Ghahramani (2011), Nonparametric Bayesian sparse factor models with application to gene expression modeling, Ann. Appl. Stat. 5(2B): 1534–1552. https://arxiv.org/abs/1011.6293
- Hughes and Sudderth (2013), Memoized online variational inference for Dirichlet process mixture models, NIPS 26. https://proceedings.neurips.cc/paper/2013/hash/d490d7b4576290fa60eb31b5fc917ad1-Abstract.html

**In the record (read this session):** round DU's 00-brief.md; problem-core-operation.md; /home/user/affect/brief.md; report.md (the summary before Report 122, and Report 122); round DT's DT1 in full, DT2 §§0–1, 6, 18–19, and critic-CCDT1.md in full.

**Prior reading, not re-checked:** listed under the header.

No dataset or code was downloaded. No experiment was run. No git command was run.
