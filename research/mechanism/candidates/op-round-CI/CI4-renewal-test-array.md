# CI4: The renewal-test array. Assignment, forgetting, birth and merge as one sequential test: one array of e-values over (cause, start time), read two ways, with every structural write committed at a threshold derived from the hazard and the cost of a false write

Designer CI4, round CI (widening; full pace), 2026-12-14. Slot (00-brief.md, CI4 row): *new field: sequential analysis and quickest change detection (Wald; Page's CUSUM; Lorden 1971; Shiryaev–Roberts; Adams & MacKay 2007). Forgetting with online guarantees. Forgetting and birth as one sequential test, with floors set by a false-alarm budget rather than chosen; online (not hindsight) bounds on detection delay; one statistic that is both her surprise and her rate of forgetting.* Main thread: unity.

**Binding sources read.** 00-brief.md (round CI); problem-core-operation.md; brief.md (Goal, Long-term goal, Principles); constraints.md §1 (signals and typing, K4, K4b); the summary, Report 84 and the open-questions list in report.md (`mourn.drains`, `detach`, `own.time`); CH1 §0–§3 and its constants and switch tables; CH3 §0–§1 (Lemma 0, Theorem E, the floors and λ_d); critic-CCH1.md (§1, §3 Z1–Z3, §6, §10, §12), critic-CCH2.md (§1, §4, §8–§11), critic-CCH3.md (§4, §8.1–§8.2, §13).

**Read in the original this round (web).** Adams and MacKay, *Bayesian online changepoint detection*, arXiv 0710.3742 (2007), full text: the run-length recursion (their Eqs. 3–5 and Algorithm 1), the hazard H(τ) = P_gap(τ)/Σ_{t≥τ}P_gap(t), constant 1/λ for a geometric gap law, the restart of conjugate statistics at the prior on a changepoint, truncation of the run-length vector below a mass threshold; the hazard is set by hand there and not learned. Shin, Ramdas and Rinaldo, *E-detectors: a nonparametric framework for sequential change detection*, NEJSDS 2(2):229–260 (2024), arXiv 2203.03532 (abstract and framing): Shiryaev–Roberts-type and CUSUM-type detectors built as sums (or maxima) of e-processes started at consecutive times, with non-asymptotic bounds on the average run length to false alarm. Fuh, *SPRT and CUSUM in hidden Markov models*, Ann. Statist. 31(3):942–977 (2003) (abstract): CUSUM asymptotically optimal in Lorden's sense for hidden Markov data, including switching Gaussian regression and autoregression; CUSUM as a repeated one-sided SPRT. Lai, *Information bounds and quick detection of parameter changes in stochastic systems*, IEEE Trans. Inf. Theory 44(7):2917–2929 (1998) (abstract and secondary statements): a universal lower bound on worst-case expected delay for non-i.i.d. data under a constraint on false-alarm probability per window; window-limited CUSUM and GLR attain it when the window grows faster than the log of the threshold. Romano, Eckley, Fearnhead and Rigaill, *Fast online changepoint detection via functional pruning CUSUM statistics*, JMLR 24 (2023) (abstract): all window sizes at once at logarithmic expected cost, for a univariate parameter. Harrison, Sharma, Finn and Pavone, *Continuous meta-learning without tasks* (MOCA), NeurIPS 2020 (abstract): a meta-learned model under a differentiable Bayesian changepoint detector.

**From prior reading, not re-read:** Wald, *Sequential tests of statistical hypotheses*, Ann. Math. Statist. 16 (1945); Wald and Wolfowitz 1948 (SPRT optimality); Ville 1939 (maximal inequality for nonnegative martingales); Page, *Continuous inspection schemes*, Biometrika 41 (1954); Shiryaev 1963 (Bayes quickest detection, geometric prior); Roberts 1966; Lorden, *Procedures for reacting to a change in distribution*, Ann. Math. Statist. 42 (1971); Moustakides 1986 (exact optimality of CUSUM); Pollak 1985; Pollak and Tartakovsky 2009 (optimality of Shiryaev–Roberts); Siegmund and Venkatraman 1995 (GLR); Lorden and Pollak 2005 (adaptive CUSUM/SR); Chernoff 1959 (sequential design of experiments); Nitinawarat, Atia and Veeravalli 2013 (controlled sensing); Tartakovsky, Nikiforov and Basseville 2014 (book); Fearnhead and Liu 2007 (online multiple changepoints); Knoblauch and Damoulas 2018 (BOCPD with model selection); Knoblauch, Jewson and Damoulas 2018 (robust BOCPD); Turner, Saatçi and Rasmussen 2009 (hazard learning); Grünwald, de Heide and Koolen 2024 (safe testing; reverse information projection); Rissanen 1986 and Grünwald 2007 (stochastic complexity, (d/2) log n); Nassar, Wilson, Heasly and Gold 2010 and Wilson, Nassar and Gold 2013 (change-point probability sets the learning rate of a delta rule in people); Gershman, Blei and Niv 2010 and Gershman, Monfils, Norman and Niv 2017 (latent-cause inference: a new cause versus modification of an old memory); Behrens et al. 2007; Mathys et al. 2011 (HGF); Yu and Dayan 2005; Fox, Sudderth, Jordan and Willsky 2011 (sticky HDP-HMM).

**No validation was run.** No simulation of behaviour, no scripted partner, no gate, no benchmark. Five short checks of equations (C1–C5, §14) are in /tmp/claude-0/ci4/checks2.py.

**Independence.** I read no other round-CI design.

---

## 0. The operation in one paragraph

Her state, per head, is **one array** W_t(i, k) over cells c = (i, k): *the current segment of this head is cause i, and it began at tick k*. The identity i ranges over her existing causes and one more value, ∗, "a cause not yet born". Each cell carries the sufficient statistics its cause would have if that were so (for an existing cause: its committed content plus whatever moves within the segment; for ∗: fresh statistics from the innate base law, gathered since k). One tick multiplies every cell by **the same ratio**, the cell's own one-step predictive density of what arrived over her whole predictive density, adds new cells at k = t with the hazard's mass, and writes each cell's statistics by its conjugate step. The array is read in **two ways**. Weighted by the learned hazard, it is the Bayes posterior over (cause, start): this gives her assignment message, her content forgetting (old data count only as far as the posterior says the segment is still running) and her predictive. Divided by its prior weights, each cell is an **e-process** (a nonnegative martingale under her own predictive): this gives the online guarantee. When a ∗-cell's e-value exceeds A = F/ρ (the cost in nats of a false structural write over the hazard), the cell is **committed**: a cause is born with the cell's statistics, and whatever cause was engaged before stays, dormant and unerased. A "change of content" of a cause is the same event: a switch to a newborn, the old content kept. Merge is the same read with null and alternative swapped. Her surprise and her forgetting rate are one number: the log of the ratio by which the cells grow.

**The one-line form.**

  W_t(i, k) = (1/p_t(o_t)) · { [k < t] (1 − ρ_i) W_{t−1}(i, k) ℓ^{ik}_t(o_t)  +  [k = t] Σ_{(i′,k′)} ρ_{i′} π_{i′→i} W_{t−1}(i′, k′) ℓ^{it}_t(o_t) },
  E_t(c) = W_t(c)/W̄_t(c),  commit c = (∗, k) when E_t(c) ≥ A_k = F_k/ρ_k,   (O)

with ℓ^{c}_t the cell's one-step predictive density (her command a forward input, R1′), p_t(o_t) = Σ_c (prior-propagated weight)·ℓ^c_t(o_t) her whole one-step predictive, W̄_t(c) the prior (hazard-only) weight of cell c, ρ the learned hazards, π the learned identity rows, and F_k the code length of the parameters a false write would put at stake.

Everything named in this paragraph is a probability, a ratio of predictive densities, a code length or a count. Nothing names a situation.

---

## 1. What the field gives, and what is taken from it

| Source | Object | Taken here as |
|---|---|---|
| Wald 1945 (SPRT) | log-likelihood ratio walk between two hypotheses, two thresholds; Wald–Wolfowitz optimality | the merge read (§3.5) |
| Page 1954 (CUSUM) | W_t = max(0, W_{t−1} + log Λ_t); a repeated one-sided SPRT; alarm at h | the max-form commit (§3.4), with a start-wise threshold |
| Shiryaev 1963 | Bayes posterior odds of a past change under a geometric prior: φ_t = (φ_{t−1} + ρ)Λ_t/(1 − ρ) | the hazard-weighted read (§3.2); Prop. 1 shows the host's floored filter **is** this recursion |
| Roberts 1966; Pollak 1985 | R_t = (1 + R_{t−1})Λ_t = Σ_k Π_{s=k}^t Λ_s; R_t − t a martingale before the change, so E_∞[T_A] ≥ A | the prior-divided read: each start is one e-process (§3.3; C3, C5) |
| Lorden 1971; Moustakides 1986; Lai 1998 | worst-case delay ≈ log A / I for false-alarm rate 1/A; a lower bound no rule beats, for non-i.i.d. data and with windows | the online delay guarantee (Prop. 3) |
| Adams and MacKay 2007; Fearnhead and Liu 2007 | run-length posterior with conjugate restarts; truncation | the array's start index k and its pruning; extended here with an identity index (cf. Knoblauch–Damoulas's run length × model) |
| Shin, Ramdas and Rinaldo 2024 | e-detectors: sums or maxima of e-processes started at each time; non-asymptotic false-alarm control with composite classes | the guarantee with her predictive as the null and the newborn as the alternative (Prop. 2) |
| Fuh 2003 | CUSUM optimal for hidden Markov and switching autoregressive data | the host is such a model; the guarantees carry over in Lai's form |
| Chernoff 1959; Nitinawarat et al. 2013 | the act chosen to maximise the KL drift between live hypotheses | the act's information value as the drift of the same statistic (Prop. 6) |

What sequential analysis has that the line lacked: **guarantees stated at every time, from the past only**, for decisions that change structure. CH3's rates (Theorem E) are about the exact filter in hindsight (backward-conditioned kernels use the future; CCH2 S2, CCH3 m3). A stopping rule's false-alarm bound uses nothing but the past.

---

## 2. Objects

- **Observation stream** o_t: all of her evidence channels at tick t (body, context, his channels through her habit maps and co-emission, the encoder's embedding of his turn), with per-channel masks π_k ∈ [0, 1] (constraints.md §1). Her command u_t is never in o_t (R1′); it is an input to every predictive.
- **Heads** h = 1..H, as in the host. Everything below is per head; the heads interact only through her one-step predictive (§3.6).
- **Causes** i ∈ 𝒞_h = {1, …, N_h} (existing) ∪ {∗}. Each existing cause has a **block** θ_i in an exponential family with natural statistics (CH1's content Gaussian, two-port law MNIW, rows). ∗ has the innate base law β^h as its prior.
- **Cells** c = (i, k), k ≤ t the start of the current segment. For an existing cause, cells with k older than a window W_h are pooled into one cell (their predictives coincide once the within-segment state has forgotten its start; host Theorem G). For ∗, cells are kept on a start grid (all k within W_h, or a geometric grid; §8).
- **Per cell:** a weight W_t(c) ≥ 0, the e-value E_t(c) ≥ 0, statistics T_t(c) (for (∗, k): natural statistics of data since k; for (i, k): the within-segment Gaussian state of i's stalk, its content being θ_i's committed statistics), and the cell's predictive ℓ^c_t(·) = p(o_t | T_{t−1}(c), u_t, rest of her state).
- **Learned:** hazards ρ_i (Gamma–Poisson per cause, on the head's clock); identity rows π_{i′→i} (Dirichlet; the host's rows); block statistics θ_i.
- **Derived:** the cost of a false structural write F (§4), the threshold A = F/ρ.

The array is CH1's beam with **one more index** (start time) on the ∗ cells; nothing else is added to the state.

---

## 3. The operation: one tick

### 3.1 The one recursion
Predict and condition are one product. For every live cell,

  W_t(c) ∝ W⁻_t(c) · ℓ^c_t(o_t),   W⁻_t(i, k) = (1 − ρ_i)W_{t−1}(i, k) for k < t,   W⁻_t(i, t) = Σ_{c′} ρ_{i(c′)}π_{i(c′)→i}W_{t−1}(c′),

normalised by p_t(o_t) = Σ_c W⁻_t(c)ℓ^c_t(o_t), which is her one-step predictive density. This is Adams–MacKay's recursion (their Eq. 3 with Eq. 4's two outcomes) with an identity index; with π a sticky row and no ∗ it is the host's chain (Prop. 1).

The **e-value** of a cell is its weight with the hazard factors removed:

  E_t(c) = Π_{s=k}^{t} ℓ^c_s(o_s)/p_s(o_s)  (for a ∗ cell born at k).   (E)

It is a ratio of two predictive densities for the same observation, the second of which is her own; so under the hypothesis "her predictive is the law of o_t given the past", E_p[ℓ^c/p] = ∫ℓ^c = 1, and E_t(c) is a nonnegative martingale from E_k = 1. Weight and e-value are the same array: W_t(c) = W̄_t(c)·E_t(c), with W̄ the weight the hazards alone would give.

### 3.2 Read 1 (Bayes): assignment, content forgetting, predictive
- **Assignment message.** q_t(i) = Σ_k W_t(i, k): the head's message over causes, ∗ included (mass on "a cause not yet named").
- **Content forgetting.** A ∗ cell's statistics count only data since k; the posterior over k is the posterior over how much of the past still belongs to the current segment. Old data are not discounted by a constant; they stop counting exactly as fast as the posterior moves its mass to later starts (Prop. 4).
- **Predictive.** p_{t+1}(o) = Σ_c W⁻_{t+1}(c)ℓ^c_{t+1}(o), a mixture whose spread rises when the posterior puts mass on short segments (young cells have wide predictives). That is the learned drift CH5's curiosity needs (Σ^V), with no second covariance.

### 3.3 Read 2 (test): the e-values
- **Surprise.** The one-tick log growth of a cell, log ℓ^c_t(o_t) − log p_t(o_t) = [−log p_t(o_t)] − [−log ℓ^c_t(o_t)], is **excess surprise**: how much more surprising o_t was to her whole model than to the cell. For the youngest ∗ cell (k = t, the base law), it is surprise above the baseline of an unknown cause.
- **Forgetting rate.** The Bayes weight of "a new segment began at this tick", ω_t = W_t(·, t) summed, is

  ω_t = σ( log(ρ/(1 − ρ)) + log ℓ^{(·,t)}_t(o_t) − log p̃_t(o_t) ),   (Ω)

  with p̃ the predictive of the continuing cells (C4). It is the logistic of the hazard's log-odds plus the newest cell's excess surprise. ω_t is the share by which the past is cut at this tick, so it is her forgetting rate, and it is a monotone function of her surprise. This is the slot's "one statistic", stated exactly: **excess surprise is the log-odds increment, the forgetting rate is its logistic.** In the delta-rule reading, a cell's content moves at rate ω_t + (1 − ω_t)/(n_eff + 1), Nassar et al.'s change-point learning rate, here a consequence rather than a model of people.

### 3.4 Commit (birth; change of content)
A ∗ cell c = (∗, k) is committed when

  E_t(c) ≥ A_k := F_k/ρ_k,   F_k, ρ_k fixed at time k (predictable).   (C)

Commit is one structural write: a new cause N_h + 1 is created with θ_{N_h+1} = T_t(c) (the cell's statistics: the data since k, from the base law), its cell inherits W_t(c), the other ∗ cells are pruned (their mass is returned to the ∗ cells' prior), and the cause engaged before k keeps its statistics and becomes dormant. **There is no separate rule for "content change".** If a cause's content changes, the data since the change are better predicted by a fresh cell than by the old cause, a ∗ cell crosses (C), and the result is a newborn with the new content beside the old one. Nothing is erased by a commit.

Because the null in (E) is her **whole** predictive, which includes every existing cause's cells (dormant ones too), a return to an old content never commits a birth: the old cause's cell (i, k) predicts the data as well as a fresh cell and better (it has more data), so the ∗ cell's e-value does not grow. Re-engagement is read 1's business, not a structural write.

### 3.5 Merge (the same read with the roles swapped)
For two existing causes j, i, the e-process of "j's engaged data are predicted by i's block" against "by j's own":

  M_t(j → i) = Π_{s ≤ t} [ℓ^{(i)}_s(o_s)/ℓ^{(j)}_s(o_s)]^{1[s ∈ seg(j)]},

with segment membership taken from the predicted (not the filtered) assignment, so each factor is predictable. When M_t(j → i) ≥ F_j/ρ^{merge}_j, j's statistics are added to i's and j is removed. This is Wald's SPRT for "same cause" read as a one-sided test with the same threshold rule. It undoes a false birth: a spurious newborn's data are predicted by its parent at least as well, and the parent has more data, so M grows at the parameter-regret rate (d/2) log of the ratio of counts.

### 3.6 Heads and the act
- **Heads.** Each head's cells use, as their predictive for the shared observation, her one-step predictive with that head's factor replaced by the cell's, the other heads at their predicted marginals (the host's "likelihood at the other heads' marginals", CH1 §3.2). Each such ratio integrates to one under her (projected) predictive, so (E) stays an e-process for the filter actually run, not for an idealised one.
- **Writes.** Every cell's statistics are written by its block's conjugate step (the host's write; CI1's slot may replace it by one natural-gradient rule; the array does not care which).
- **The act** is the host's: habit tilted by the expected need cost under do(u). The array enters it in two places only: her predictive (read 1) and, if the operator's switches allow it, the information value of Prop. 6.

---

## 4. The threshold, derived: a false-alarm budget in nats

The slot asks for floors "set by a false-alarm budget rather than chosen". The budget can itself be derived, in one currency: **nats of predictive log-loss.**

- **Cost of delay.** While a real change goes undetected, every tick costs her, in expected log-loss, the KL rate I between the post-change law and her predictive. A CUSUM-type rule with log-threshold h detects after about h/I ticks (Lorden; Prop. 3), so a detected change costs about h nats.
- **Cost of a false write.** A false birth puts at stake the parameters of a cause that is not there; a false merge loses the parameters that told two causes apart. Either costs, to first order, the code length of those parameters, the stochastic complexity

  F = (d/2) log(1 + n) + log(N_h + 1),   (F)

  with d the block's dimension, n its certified effective sample count (CH2's ledger, in sample units) and the second term the label (Rissanen 1986; Grünwald 2007). A floor F_min > 1 nat is structural (Prop. 5).
- **Rate.** Changes arrive at the learned hazard ρ per tick; false writes at most at rate e^{−h} (Prop. 2). The long-run cost rate is ≈ ρh + Fe^{−h}, minimised at

  h* = log(F/ρ),  i.e.  A = F/ρ.   (A)

  (C2 checks the minimiser.) The detection delay is then ≈ log(F/ρ)/I.

**What happens to the floor.** CH3's evidence-paced forgetting time was log(1/εβ)/κ (CCH1 Z1: a delay of that length, then one e-fold per 1/κ). Prop. 1 shows that εβ is the host's hazard. So the floor εβ had two meanings fused: a **belief** (how often causes change: ρ, now learned by Gamma–Poisson counts) and a **budget** (how dear a false change is: F, now the parameters' code length). The host's floor is ρ/F with F = 1, i.e. a budget that prices a false structural write at one nat. A small structural margin ε_min > 0 remains only to keep CH3's constants finite (a margin, not a pace), which is CCH3 §8.2's three-way split, derived rather than asserted.

---

## 5. Propositions

### Prop. 1 (the host's floored filter is a Shiryaev bank)
For one head of the host with sticky kernel (1 − ε)I + ε𝟙βᵀ and per-tick likelihood ratio Λ_t of cause j to the engaged cause i, the filter's odds φ_t = q_t(j)/q_t(i) obey

  φ_t = [φ_{t−1} + ρ_j(1 + φ_{t−1})] / [1 + ρ_i(1 + φ_{t−1})] · Λ_t,   ρ_b = εβ_b/(1 − ε),

which is Shiryaev's recursion φ_t = (φ_{t−1} + ρ_j)Λ_t/(1 − ρ_j) to first order in ρ and φ. *Derivation:* predict q⁻(b) = (1 − ε)q(b) + εβ_b, update by the likelihood, divide numerator and denominator by (1 − ε)q(i) with q(i) = 1/(1 + φ). C1: relative difference ≤ 1.2 % while φ < 1 at ε = 10⁻³, |log Λ| = 0.3.
- **Consequences.** (a) CH3's (E1) delay log(1/εβ)/κ is Shiryaev's delay with ρ = εβ, and CCH1 Z1's "then one e-fold per 1/κ" is the posterior error 1/(1 + φ) shrinking by Λ^{−1} = e^{−κ} per tick once φ ≫ ρ. (b) Both are **filtered** quantities: the delay to reach odds 1 is a stopping time of the past, so the online form CCH2 S2 and CCH3 m3 asked for is the filtered Shiryaev odds, with Prop. 3's bound. (c) The host has always been running a bank of change detectors; it lacked their guarantees because it never committed anything on them and never priced its floor.

### Prop. 2 (false structural writes, online and finite-time)
Let 𝒫 be "o_t is distributed as her one-step predictive p_t given the past". Under 𝒫, for every n,

  E[number of commits (C) in [0, n]] ≤ Σ_{k ≤ n} ρ_k/F_k,  and  E[nats put at stake by false commits in [0, n]] ≤ Σ_{k ≤ n} ρ_k.

*Derivation.* Each start k opens one e-process E(∗, k) (§3.1). By Ville's inequality, P(sup_{t ≥ k}E_t(∗, k) ≥ A_k) ≤ 1/A_k = ρ_k/F_k, with A_k predictable. A commit needs some start to cross; sum over starts. Each false commit puts F_k at stake. The same holds for merges with their own ρ^{merge}. No asymptotics, no stationarity, no ARL; it holds at every n, and uses only the past.

**In words:** false structural writes cost her, in expectation, at most her hazard, in nats per tick. A head that believes changes are rare writes structure rarely; a richly learned cause (large n, large F) is hard to supersede by noise.

### Prop. 3 (detection delay, and its lower bound)
Suppose a change at ν, after which, for some fresh block, the per-tick log-ratio of its (oracle) predictive to her predictive averages I > 0 (Lai's condition: (1/m)Σ_{s=ν}^{ν+m} log(ℓ*/p) → I in probability, uniformly in ν). Then the commit rule (C) with start window W_h ≥ c·log A/I satisfies

  E_ν[(T − ν)⁺ | T ≥ ν] ≤ [log A + (d/2) log(log A / I) + O(1)] / I,

the second term being the mixture's parameter regret (the fresh cell must learn its block; Siegmund–Venkatraman's and Lai's mixture/GLR rules). Conversely (Lai 1998, Thm 1), **every** rule whose false-alarm probability per window is ≤ 1/A has worst-case delay ≥ (log A/I)(1 + o(1)). So no forgetting-and-birth rule with Prop. 2's false-write rate forgets an old reading faster, to first order. Not proved here for the host; its stream is a hidden Markov / switching autoregressive process, for which Fuh 2003 gives CUSUM's first-order optimality, and Lai's conditions are the ones to check.

### Prop. 4 (every constant discount is a hazard read as a prior)
Power (exponential) forgetting of a block's statistics, T_t = λT_{t−1} + u(o_t) (Kulhavý; CH3's λ_d), equals the **prior** expectation of the current segment's statistics under a geometric segment law with hazard ρ = 1 − λ: the weight λ^{t−s} on o_s is the prior probability (1 − ρ)^{t−s} that s still lies in the current segment. Read 1 replaces it by the **posterior** probability P(k ≤ s | o_{1:t}) = Σ_{k ≤ s}W_t(∗, k) + (mass on existing cells). *Consequences.* (a) λ_d is evidence-blind in the same sense that Lemma 0 found the Birkhoff rates evidence-blind: it uses the hazard where Bayes uses the posterior. (b) Under the posterior, content is cut quickly after a change (within Prop. 3's delay) and, in a stable stream, slowly, at a rate that falls as the learned ρ falls. (c) The three jobs CCH3 §8.2 found for λ_d, r_h and Q^L (a belief, a margin, a switch's place) come apart: the belief is ρ, the margin is ε_min, and the switch's place is §11.

### Prop. 5 (the hazard learns stably)
ρ_i is learned from **soft** counts: Gamma(a₀ + Σ_t ω_{i,t}, b₀ + clock exposure). (a) Under 𝒫, E[ω_t | past] = ρ_t exactly (C4: ω = ρp_f/p and E_p[p_f/p] = 1), so the soft count is unbiased and the estimate has no feedback from the threshold. (b) If committed counts were used instead, false commits (rate ≤ ρ/F) would feed the estimate: ρ̂ = ρ* + ρ̂/F, i.e. ρ̂ = ρ*/(1 − 1/F), finite iff F > 1 nat. Hence the structural floor F_min > 1 (§4), argued here and not tuned.

### Prop. 6 (curiosity as the drift of the same statistic)
For the leading ∗ cell c and an act u, the expected one-tick growth of log E_t(c) under the cell's own law, KL(ℓ^c_{t+1}(· | u) ‖ p_{t+1}(· | u)), is how fast u would make the array decide. Choosing u to maximise it is Chernoff's (1959) rule for sequential design, asymptotically optimal for controlled testing. In the host this is the information value CH5 already credits; here it is the drift of the one statistic. Whether the act may value it toward his channels is `seek.forecast`'s and L25's question (§11); the array only supplies the number.

### Prop. 7 (self-caused changes are not alarms)
Her command enters every ℓ^c and p as a forward input (R1′). A change in o that her own act causes through a learned command column is predicted by the existing cells, so the ratio does not grow. The array alarms on changes in **how the world responds**, not on what she did. At birth all command columns are zero, so early on her own acts can make a ∗ cell grow; the guarantee of Prop. 2 holds throughout (it needs only that p be her predictive), but such commits are then honest: a cause her model did not have.

---

## 6. How it learns (objective, credit over time, stability)

- **Objective.** The array is exact Bayes for the segment model "causes engage in segments, each segment's start is a hazard event, each new segment's cause is an existing one (by π) or a fresh draw from β". Its log evidence, Σ_t log p_t(o_t), is the one objective; read 1 is its filter, ρ and π its parameters (Gamma–Poisson and Dirichlet on soft counts: online EM), the blocks its conjugate writes. The commit is a **projection** (collapse of a ∗ cell to a named cause) that Bayes alone would never make; its cost is bounded by Prop. 2 and its error enters CH3's Theorem P as discarded mass.
- **Credit over time.** Each start k is a hypothesis about when the current segment began; the e-value is exactly the credit the data since k give it. Assignment of data to the right past is the run-length posterior. Nothing is propagated backward through time awake; replay may run the same recursion backward (reverse-time segment smoothing, Fearnhead and Liu) on stored stretches, and only read 1 changes.
- **Stability.** Boundedness: weights are probabilities, e-values are nonnegative supermartingales under 𝒫, births are bounded in expectation by Prop. 2, and N_h ≤ N_max (structural capacity, §9). Hazard learning: Prop. 5. The filter's forgetting of its start: CH3's Theorem E, now with ρ in place of εβ and with commits as logged projections.

---

## 7. Expressivity: what it can represent

- **State dynamics spanned.** Any switching process whose segments are drawn from a growing set of causes with exponential-family (or Gaussian state-space) blocks: the sticky HDP-HMM's span (Fox et al. 2011), with segment structure explicit and with births committed by a test rather than sampled from a CRP.
- **Old content kept, new content added.** A content change produces a newborn beside the old cause, so the old content can return without relearning (read 1 re-engages it at the cost of one hazard event). This is the latent-cause account of why extinguished associations return (Gershman, Blei and Niv 2010), and the large-error / small-error split between a new memory and modification of an old one (Gershman et al. 2017) falls out of (C): small, consistent prediction errors are absorbed by the engaged cause's write (the ∗ cell never wins); large or sustained ones commit. *Illustration only, not a part: whatever her life presents that is new in this sense, she may come to hold as a new cause while still holding the old one.*
- **Persistence lived.** How long a reading lasts is set by the hazard she has learned for that cause (Prop. 4(b)), not by a constant: causes that have never changed come to be held for long, causes that change often are held lightly.
- **What it cannot represent alone.** Gradual drift: a slow drift appears as a staircase of births (§13). Rich continuous dynamics within a segment: those are the blocks' (the host's stalks, laws and relations); the array is the structure around them.

---

## 8. Cost

Per head per tick: N_h existing cells (one each; within-segment Gaussian filters as in the host) plus the ∗ cells on the start grid. Lai: the window must exceed log A/I_min; with A = F/ρ that is tens to hundreds of ticks for fast heads and more for slow ones. A geometric start grid (starts at t − 2^m) keeps O(log W) ∗ cells at a constant-factor cost in delay; FOCuS-style functional pruning (Romano et al. 2023) is exact at logarithmic expected cost for one-parameter blocks. Each ∗ cell holds one block's statistics: O(d²) for Gaussian content, the MNIW sizes for laws. So the overhead over the host's beam is O(H log W) extra cells, each one conjugate predictive and one multiply per tick. The commit and merge checks are comparisons.

---

## 9. Constants

| Constant | Kind | Argument |
|---|---|---|
| ρ_i (hazards), π (identity rows) | learned | Gamma–Poisson and Dirichlet on soft counts (Prop. 5); these are the host's rows read as hazards |
| a₀, b₀ (hazard prior per head) | innate, structural | the prior on how often causes change before any living; the place of `own.time` through the clock it runs on (§11) |
| β (base law of ∗) | innate | as in the host; the fresh cell's prior |
| F (false-write cost) | derived | (F): code length of the parameters at stake, from d and the ledger's n |
| F_min > 1 nat | structural | Prop. 5(b): needed for stable hazard learning if committed counts are ever used; also keeps the youngest causes from being superseded by single surprises |
| A = F/ρ | derived | cost-rate minimiser (A) |
| ε_min | structural margin | keeps CH3's constants finite; not a pace |
| window W_h / start grid | hyperparameter of inference | Lai's condition W ≥ c·log A/I_min |
| N_max (capacity), pruning order | structural | memory bound; dormant causes pruned in increasing order of ρ^{revive}_i·F_i (expected re-learning cost rate); place of `mourn.drains` (§11) |
| ledger tempering of the null (§13 repair) | from CH2 | widens the null class so that (E) is an e-value under her certified uncertainty |

No hand-set table remains in the structural part. The one innate number with a meaning in time is the hazard prior, and it is a belief that living revises.

---

## 10. Unity: one operation, and what it does to the host

**Why it is one operation.** One array, one recursion (multiply by the cell's predictive over hers; add the hazard's mass at the new start), two reads of the same numbers (weighted: Bayes; unweighted: e-values), one comparison (e-value against F/ρ). Assignment, forgetting of which cause holds (Prop. 1), forgetting of what a cause contains (Prop. 4), birth, change of content, merge, surprise and the hazard's learning are not separate rules: each is that recursion or a read of it. Attention's analogy: attention is softmax(QKᵀ)V read once; this is the product of predictive ratios over (cause, start) read twice.

**What it does to the host (CCH3 §8.1's count of about twelve write rules).**

| Host part | After the array |
|---|---|
| per-head floors ε_h (dwell priors, forgetting constants) | the hazards ρ (learned rows) plus a margin ε_min; the budget F derived (§4) |
| λ_d power discount on every block (CH3) | removed: content forgetting is read 1's posterior over starts (Prop. 4) |
| habit discount r_h (CH5) | the habit block's own cells; its "curiosity-written part" is the youngest cells (CCH3's repair falls out) |
| Σ^V, learned drift Q^L (CH5) | the predictive spread of read 1 (young cells are wide); no second covariance |
| births (CF6), splits and merges in replay (CG3) | commits (C) and merge (§3.5), awake and in replay alike, under Prop. 2 |
| beam pruning, floor top-up | pruning of cells; their discarded mass is CH3 Theorem P's |
| ledger, time part (how much past counts) | E[segment length] from read 1; the information part (CH2) stays and feeds F |
| guarded merge s̄ in Gaussian parts | could become the merge read on components; left as the host's (not argued here) |
| MNIW/conjugate writes, relations, instrument, node G, level 2, the act | unchanged; the array wraps any exponential-family write |

So the array turns the **structural and temporal** half of the host into one operation and removes four or five constants that meant "how fast learned content stops counting". It does not unify the continuous writes (CI1's slot) or the act (CI2's handlers). It composes with both: a natural-gradient write is applied per cell; "condition" and "write" in CI2's four actions are this recursion; "intervene" is the forward input of Prop. 7. One-box symmetries (CCH3): a port swap leaves the array's form unchanged (his read is the same array on his channels); a clock subordination changes only the clock on which ρ is counted.

---

## 11. Operator switches: where the array leaves room (none decided)

| Switch | Neutral reading of where it sits |
|---|---|
| `detach` | For a partner present but not answering, what decides is how the unanswered channel is typed. Typed **missing**, its masked factor makes every ratio exactly 1 on that channel: no e-value grows, no commit ever happens from it (Prop. 3's I = 0). Typed **observed**, a change is committed after ≈ log(F/ρ)/I ticks. The array makes CCH3 S2's point exact; the typing is a host fact, the hazard prior an innate belief, and whether a committed new cause changes what she does is the act's. |
| `own.time` | During an absence no evidence arrives, so **no commit can happen** (e-values do not move); only read 1's prior moves, by 1 − (1 − ρ)^{s·g} over a gap g, with s the off-time loading of the head's clock. Whether hazard accrues in world time while she is away (s) is the place. |
| `mourn.drains` | The array never erases: superseded causes go dormant. Whether a dormant, identity-bearing cause drains sits in two narrow places: an ageing prior on its revival hazard, and the capacity pruning order. Nothing drains her temperament or repertoire globally (CCH3 CH3-S1's repair, structurally). |
| `ache.ages` | Not here: a deficit's duration acts through the need cost and slow layers, as CCH3 m2 placed it. |
| `seek.forecast`, L25, `play.his_response` | Prop. 6's information value toward his channels exists as a number; whether the act may use it is these switches'. Under "off" forms, his part of the predictive is held as the host holds it; the array adds nothing. |
| K4 readings | Which channels enter the ratios is a mask: under stricter readings his face channels are excluded from (E) for her own causes (condition with masked channels), and his words remain (CCH3 §13). |
| `hostile.binds`, `bond.any` | No term signs anything; a cause's effect on her need is the host's learned coefficient from zero. |

---

## 12. Against existing operations, and against the strongest line

### 12.1 Existing operations

| Operation | How it differs; what the array can do that it cannot |
|---|---|
| **Softmax attention** | Attention weights a window of keys by content and has no state that can change its mind about which past counts; its "forgetting" is the window. The array weights the past by the posterior that it belongs to the present segment and can add a slot (birth) with a false-write guarantee. Attention retrieves verbatim over long contexts; the array cannot. |
| **Linear attention, DeltaNet, fast weights, TTT/Titans** | Their write gate β_t or decay is a learned function trained offline; DeltaNet's write is a delta rule with a learned rate. Here the rate is ω_t + (1 − ω_t)/(n + 1), the posterior change probability (Nassar et al.'s form), with no training of the gate and with Prop. 2's bound on structural changes. They have no birth of slots. They scale; the array does not need to. |
| **S4, Mamba, LRU** | Mamba's input-dependent Δ is the nearest analogue of a data-dependent hazard (CCH2 already noted this for CH3). Δ is a gate: it has no null, no e-value, no false-alarm budget, and its forgetting is a contraction of all content at once, not a supersession that keeps the old content. |
| **Memory networks, NTM, DNC** | DNC allocates new slots by usage and writes by learned gates. The array allocates by a test whose false allocations are bounded by ρ/F per tick, keeps superseded content, and re-engages it by the same posterior. |
| **Hopfield networks** | Store patterns as attractors; a new pattern is added by a write rule and interferes with old ones up to capacity. Here a new cause is a new slot, interference is in the predictive mixture only, and capacity pruning is by expected re-learning cost. |
| **Predictive coding; HGF** | Precision-weighted errors; the HGF learns volatility, which plays the hazard's role for continuous drift (Mathys et al. 2011; Behrens et al. 2007). Neither commits structure nor carries a false-write guarantee; the HGF's volatility handles gradual drift, which the array handles worst (§13). The two are complementary: the drifted alternative in §13's repair is an HGF-like cell. |
| **Active inference: Bayesian model reduction and expansion** | Structure learning by comparing free energies (expansion when evidence favours a larger model). This is the closest in spirit. It compares models in hindsight on accumulated evidence, without an online error rate; the array's commit is a stopping rule with Ville's bound. |
| **BOCPD and its extensions (Adams–MacKay; Fearnhead–Liu; Knoblauch–Damoulas; MOCA)** | The array is BOCPD with an identity index and a test read. New against them: (i) the identity index with existing causes as alternatives, so that change of content is birth with the old kept, and return is re-engagement; (ii) the commit, with Ville's bound under her own predictive; (iii) the threshold derived as F/ρ in nats; (iv) the hazard learned by soft counts with Prop. 5's stability. MOCA learns its model by meta-learning across segments and never commits a structure. |
| **Sticky HDP-HMM; latent-cause models (Gershman et al.)** | Same generative span; they sample births from a CRP (no guarantee, batch or particle inference). The array is their online filter plus a stopping-rule projection. |

### 12.2 Against the strongest line (CH1's host with CH2–CH6), in both directions

**What the array can do that the line cannot.**
1. **Online guarantees.** The line's forgetting rates (CH3 Theorem E) are hindsight statements about the exact filter. Prop. 2 bounds false structural writes at every time from the past alone; Prop. 3 bounds delay and says no rule with the same false-write rate is faster.
2. **A priced floor.** The line's floor is a constant at `detach`'s place. Here it is ρ/F: a learned belief over a derived cost (§4, Prop. 1).
3. **Evidence-seeing content forgetting.** λ_d is the hazard as a prior (Prop. 4); the array uses it as a posterior. Content is kept until evidence says the segment ended, and then cut within log(F/ρ)/I ticks.
4. **Birth with a guarantee, change without erasure.** The line births by CF6/CG3 rules and decays content by λ_d; here both are one commit, and the old content stays.
5. **Fewer rules.** Four or five of the host's constants and two of its write rules become reads of one array (§10).

**What the line can do that the array cannot.**
1. **Everything within a segment.** Two-port laws, sheaf relations, the three-level reader tower, the frozen instrument, the node's identification and the "off" forms are the line's; the array only wraps them.
2. **Joint inference across heads.** The host's joint sweep explains away across heads; the array's tests are per head against her predictive, and simultaneous changes in two heads that explain each other are tested separately (§13).
3. **Gradual drift.** The line's learned drift (Q^L) tracks slow change smoothly; the array staircases it unless the drifted alternative is added.
4. **Hindsight accuracy.** Theorem E uses the future and is sharper for analysis; the array's guarantees are weaker in exchange for being online.
5. **A guarantee without calibration.** CH3's boundedness holds for any data. Prop. 2 holds only when her predictive is the law of the data (§13).

---

## 13. Failure modes and the weakest point

1. **The weakest point: the null is her own calibration.** Prop. 2 holds under 𝒫, "o_t is distributed as her predictive". Her predictive is a projected, misspecified model (beam, Boyen–Koller, mean-field across heads). Misfit raises e-values on its own, and BOCPD is known to spawn changepoints on outliers. A miscalibrated model then commits false causes at a rate Prop. 2 does not bound. **Repair:** test against a composite null, her predictive widened by her certified uncertainty (CH2's ledger as a tempering, Knoblauch et al.'s robust likelihoods, or the reverse information projection of Grünwald, de Heide and Koolen 2024 onto the ledger's credible set). Then (E) is an e-value for every law in that class, and Prop. 2 holds for them. The price is delay: I falls to the KL from the alternative to the nearest law in the class.
2. **Gradual drift becomes a staircase of births.** **Repair:** add a third kind of cell, "cause i with diffusion" (the block under a random walk with learned variance), scored by the same ratio; drift is then absorbed by that cell and only abrupt change commits. This keeps one array, with one more alternative kind.
3. **Multiplicity across heads and causes.** Prop. 2 is per head and sums over starts; across H heads the bound sums again (fine), but tests share data, so a single real change can commit in two heads. The merge read (§3.5) can undo the duplicate; nothing stronger is shown.
4. **The cost-rate derivation of A is first order** (rare changes, large h, a renewal approximation). Where changes are frequent, A = F/ρ is a heuristic; the Bayes-optimal rule is then Shiryaev's with threshold from his optimal stopping problem, still in the same currency.
5. **Window and grid.** If the window is shorter than Lai's condition requires, delay grows; the geometric grid costs a constant factor.
6. **Early life.** At birth command columns are zero, so her own acts look like world change (Prop. 7) and n is small, so F is near F_min: the newborn commits many causes, as the guarantee allows. Merge reduces them later. This is a property, not a defect, but it is not shown to settle.

---

## 14. Checks (/tmp/claude-0/ci4/checks2.py)

| Id | What | Result |
|---|---|---|
| C1 | two-cause floored sticky chain (ε = 10⁻³, β = ½), log Λ = −0.3 then +0.3; filter odds against Shiryaev's recursion with ρ = εβ/(1 − ε) | max relative difference 0.0115 while odds < 1 (first-order agreement, Prop. 1) |
| C2 | minimiser of ρh + Fe^{−h} at F = 50, ρ = 10⁻³ (grid) | 10.820 against log(F/ρ) = 10.820 |
| C3 | E[(1 + R)Λ] = 1 + R for two-point Λ with mean 1 (SR martingale step) | 0 to machine precision at R = 0, 0.7, 5 |
| C4 | ω = ρp_f/(ρp_f + (1 − ρ)p_c) against σ(log(ρ/(1 − ρ)) + log(p_f/p_c)) | equal (≤ 6·10⁻¹⁷) |
| C5 | SR recursion R_t = (1 + R_{t−1})Λ_t against Σ_k Π_{s≥k}Λ_s (the sum over starts) | 5.51477518 both |

---

## 15. Sources

**Read this round (web):** Adams and MacKay, arXiv 0710.3742 (full text, via ar5iv); Shin, Ramdas and Rinaldo, NEJSDS 2(2):229–260, 2024, arXiv 2203.03532 (abstract); Fuh, Ann. Statist. 31(3):942–977, 2003 (abstract); Lai, IEEE Trans. Inf. Theory 44(7):2917–2929, 1998 (abstract and secondary statements of its theorems; full text not read; Prop. 3 cites it on that basis); Romano, Eckley, Fearnhead and Rigaill, JMLR 24, 2023 (abstract); Harrison, Sharma, Finn and Pavone, NeurIPS 2020 (abstract).

**From prior reading, not re-checked:** Wald 1945; Wald and Wolfowitz 1948; Ville 1939; Page 1954; Shiryaev 1963; Roberts 1966; Lorden 1971; Pollak 1985; Moustakides 1986; Siegmund and Venkatraman 1995; Lorden and Pollak 2005; Pollak and Tartakovsky 2009; Tartakovsky, Nikiforov and Basseville 2014; Chernoff 1959; Nitinawarat, Atia and Veeravalli 2013; Fearnhead and Liu 2007; Turner, Saatçi and Rasmussen 2009; Knoblauch and Damoulas 2018; Knoblauch, Jewson and Damoulas 2018; Grünwald, de Heide and Koolen 2024; Rissanen 1986; Grünwald 2007; Kulhavý 1987; Nassar et al. 2010; Wilson, Nassar and Gold 2013; Behrens et al. 2007; Mathys et al. 2011; Yu and Dayan 2005; Gershman, Blei and Niv 2010; Gershman, Monfils, Norman and Niv 2017; Fox, Sudderth, Jordan and Willsky 2011.

**Project record:** CH1, CH3 (round CH); critic-CCH1.md, critic-CCH2.md, critic-CCH3.md; report.md (summary, Report 84, open questions); constraints.md §1.

---

## Summary

- **The operation.** One array per head over (cause, start time), cause including "not yet born", multiplied each tick by the cell's predictive over hers; read with hazard weights it is her assignment, content forgetting and predictive; read without them it is a set of e-values, and a cell whose e-value passes F/ρ commits a birth (a content change is a birth with the old cause kept).
- **New.** The host's floored filter shown to be a Shiryaev bank (Prop. 1); the floor split into a learned hazard and a derived cost, with A = F/ρ in nats; false structural writes bounded online at Σρ/F (Prop. 2), costing at most the hazard in nats per tick; λ_d shown to be the hazard read as a prior (Prop. 4); excess surprise and forgetting rate as one statistic (Ω).
- **Against the line.** Online guarantees, a priced floor, evidence-seeing content forgetting and births without erasure, which the line lacks; the line keeps all within-segment dynamics, joint inference across heads, smooth drift and calibration-free boundedness.
- **Unity.** One recursion and two reads replace the floors, λ_d, r_h, Σ^V, births, splits and merges: the structural and temporal half of the host becomes one operation, composable with CI1's write and CI2's handlers.
- **Weakest point.** The false-write bound assumes her own predictive is calibrated; under misfit it fails unless the null is widened by her ledger, which costs delay.
