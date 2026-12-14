# CJ2: One edit test. Every structural move as a block mutation tested against the continuing structure; one statistic that is the R-BOCPD restart ratio, the MDL change statistic and an e-process at once; the least edit first, her own acts before the world

Designer CJ2, round CJ (deepening; full pace), 2026-12-14. Slot (00-brief.md, CJ2 row): *structure as one sequential test. CI4's array tested against the continuing causes' predictive (CCI1), with merges and splits in the same test; hazards learned by soft counts with CI3's drift barrier; the null widened by the ledger for misspecification; finite-time delay and false-commit bounds, with Alami et al. 2020 and MDL change statistics cited; her own acts never committing "world" causes (CCI3); retention by CI3's threshold.* Main thread: unity.

**Binding sources read.** 00-brief.md (round CJ); problem-core-operation.md; brief.md (Goal, Long-term goal, Principles); the summary, Report 85 and the open-questions list in report.md (`detach`, `own.time`, `mourn.drains`, the erasing-or-overlaying question); CI4 and CI3 in full; critic-CCI1.md (§1–2, §5, §6, §9–10), critic-CCI2.md (§1, §4, §5, §8–11), critic-CCI3.md (§1, §4, §5, §8–11, §14).

**Read in the original this round.**
- Alami, Maillard and Féraud, *Restarted Bayesian Online Change-point Detector achieves Optimal Detection Delay*, ICML 2020, PMLR 119:211–221 (full text, PDF): the forecaster form of BOCPD (§3.2, the loss l_{s,t} = −log Lp(x_t | x_{s:t−1}) of the Laplace predictor); the simple initial weight V_{r:s−1} = exp(−L̂_{r:s−1}) (§4.1); the restart rule Restart_{r:t} = 𝟙{∃s ∈ (r, t] : ϑ_{r,s,t} > ϑ_{r,r,t}} (their Eq. 5) with ϑ_{r,s,t} = η_{r,s,t}·V_{r:s−1}·exp(−L̂_{s:t}), so that log ϑ_{r,s,t} = log η_{r,s,t}𝟙{s ≠ r} − L̂_{r:s−1} − L̂_{s:t} (Eq. 10); Theorem 2 (no false alarm on [r, τ_c) with probability ≥ 1 − δ if η_{r,s,t} is below an explicit bound of order δ²/(n_{r:t} log n_{r:t})); Theorem 3 and Eq. 7–8 (finite-time delay with probability ≥ 1 − δ, with the pre-change count n_{r:τ_c−1} entering through C_{r,s,t,δ}); Remark 3 (minimum detectable gap Δ_min = √((−log η + f)/n_{r:τ_c−1}) + C); Eq. 9 (asymptotic delay (−log η)/(2|θ₂ − θ₁|²), order-optimal against Lai and Xing's lower bound up to Pinsker); Theorem 1 (that lower bound, reformulated from Lai and Xing 2010, Thm 3.1). Their analysis is for piecewise-Bernoulli streams with the hazard replaced by a tuned η.
- Fukushima and Yamanishi, *Detecting Hierarchical Changes in Latent Variable Models*, arXiv 2011.09465 (full text, §III-A and §IV): the MDL change statistic Φ_t (Definition III.1: per-sample difference between the code length of a window under one model and under two models split at t, model code lengths included); NML code length (Eq. 4); Theorem IV.1 (Type I error δ₁ ≤ exp(−2h(ε − (log C(M₀*) + L(M₀*))/2h)), Type II exponentially small in the Bhattacharyya-type divergence d(f_NML, f_{M₁*M₂*})); the threshold rule Eq. (10), ε ≥ (log C(M₀*) + L(M₀*) − log δ)/2h. They cite Yamanishi and Miyaguchi 2016 and Yamanishi and Fukushima (IEEE TIT 2018) as the origin of the statistic and of Theorem 3.1 that IV.1 extends.

**From prior reading, not re-checked this round:** Ville 1939; Wald 1945; Page 1954; Shiryaev 1963 (and his optimal-stopping threshold); Lorden 1971; Lai 1998; Lai and Xing 2010; Fuh 2003; Adams and MacKay 2007; Fearnhead and Liu 2007; Turner, Saatçi and Rasmussen 2009; Knoblauch and Damoulas 2018; Shin, Ramdas and Rinaldo 2024 (e-detectors); Grünwald, de Heide and Koolen 2024 (safe testing); Grünwald and van Ommen 2017 (η-generalised Bayes under misspecification); van Erven, Grünwald and de Rooij 2012 (the switch distribution and the catch-up phenomenon); Rissanen 1986 and Dawid 1984 (prequential code length as stochastic complexity); Herbster and Warmuth 1998 (Fixed Share); Rivoire and Leibler 2011; Xue and Leibler 2016; Hughes and Sudderth 2013 and Hughes, Fox and Sudderth 2015 (birth, merge and delete moves accepted by the variational objective); Smith, Schwartenbeck, Parr and Friston 2020 (Bayesian model expansion and reduction); Nagabandi et al. 2019 (MOLe) and Jerfel et al. 2019 (online task mixtures with expansion); Gershman, Blei and Niv 2010, Gershman et al. 2017 (latent causes); Nassar et al. 2010; Liese and Vajda 2006 and van Erven and Harremoës 2014 (Rényi divergence).

**No validation was run.** No simulation of behaviour, no scripted partner, no gate, no benchmark. Six checks of equations (C1–C6, §15) are in /tmp/claude-0/cj2/checks/checks.py.

**Independence.** I read no other round-CJ design.

---

## 0. The operation in one paragraph

Every structural move her state can make is **one kind of event: a block mutation that has been in force since some tick k.** A cause's block is split into typed coordinate groups (the host's typing: content, the columns on her own command, volatility). An *additive* edit e = (i, g) says "since k, a child of cause i holds: tied to i on the groups outside g, free on g with the innate base law"; resetting every group is CI4's fresh birth, resetting only her command columns is a change in what her own act does, resetting only volatility is drift. A *subtractive* edit (j ⇒ i) says "since k, j is i". Each (edit, start) pair is a cell of one array per head. One recursion multiplies every cell by its predictive; the array read with hazard weights is her Bayes posterior (assignment, forgetting, predictive), as in CI4. Read as a test, each cell is divided not by her whole predictive (CCI1 S1) but by the predictive of **the structure that continues without it and without any edit that precedes it**, where "precedes" means: changes fewer groups, or changes only what her own act does. The log of that ratio is, at once, Alami et al.'s restart statistic, the MDL change statistic in sequential form, and the log of an e-process; tempered by the ledger, it stays an e-process under every law her certified misfit allows. A cell commits when it passes log(ηF/ρ) plus the code length of the explanations it had to beat. Nothing is erased by an additive commit; a subtractive commit erases, and its price is the content it destroys. The hazards are Gamma posteriors on lagged soft counts, with CI3's drift barrier as their floor. Commit is the one step's family choice priced in nats, so the structural half of the operation adds one rule and no kind of state.

**The one-line form.** For head h, cell c = (e, k):

  W_t(c) ∝ W⁻_t(c)·ℓ^c_t(o_t),  S_t(c) = η Σ_{s=k}^{t} [ log ℓ^c_s(o_s) − log q^{≺e}_s(o_s) − D̄_s ],  commit c ⇔ S_t(c) ≥ log A_{e,k} = log(ηF_{e,k}/ρ_{e,k}) + ηL^{≺}_{e,k}.   (O)

ℓ^c is the cell's one-step predictive (her command a forward input); q^{≺e} the prequential predictive of the continuing structure mixed with the edits that precede e; D̄_s the ledger's certified misfit (a Rényi divergence, set from the previous window); η ∈ (0, 1] the test's temper; ρ the learned hazard of e; F the code length a false commit puts at stake; L^≺ the code length of the strongest explanation e had to beat. Every named object is a probability, a ratio of predictive densities, a code length or a count. Nothing names a situation.

---

## 1. Objections answered: the ledger

| Objection (critic) | Handling here | Where |
|---|---|---|
| CI4 S1 (CCI1; Y6): the null contains the alternative, so (E) is posterior over prior; commits stall (1641 ticks against 2); Prop. 3 false | **Repaired.** The null is q^{≺e}: the continuing cells (existing and dormant causes), mixed with preceding edits only. The array identity W = W̄·E′·Π(p̃/p) keeps one array (C4). Delay bound re-derived for this null, including how the continuing cells absorb the change | §3.3, Props 2–4 |
| CI4 S3 (CCI2): Prop. 2 bounded all commits under her model, not false ones | **Repaired.** The null excludes the alternative; Prop. 2 is a false-alarm bound in the e-detector sense | Prop. 2 |
| CI4 S1 (CCI2): R-BOCPD already has finite-time false-alarm and delay bounds | **Cited and used.** Prop. 1 shows CCI1's repair *is* Alami's restart ratio (and the MDL statistic); what remains new is narrowed (§9) | Prop. 1, §9 |
| CI4 S2 (CCI2): code-length thresholds are MDL change detection; cost-rate threshold is Shiryaev's | **Cited.** Yamanishi's log C(M₀) term moves inside the statistic as prequential regret; F keeps only what a false commit destroys; the cost-rate form is labelled as the first-order Shiryaev threshold | Prop. 7 |
| CI4 S1 (CCI3): unifies one half only | **Answered by the join.** Read 1 is the one step's condition on a categorical factor; commit is the step's family choice priced in nats: one rule, no state | §6 |
| CI4 S2 (CCI3): her own acts commit "world" causes early in life; misfit spawns births | **Repaired.** Command-only edits precede every world-touching edit; a self-caused change commits as a command edit; under a randomized command component a world commit from a self-caused change is no likelier than a false commit. Misfit: the ledger-widened null | Prop. 5, Prop. 2 |
| CI4 m3 (CCI1): merge is a second statistic | **Repaired.** Merge is the subtractive edit, a cell of the same array, the same ratio, the same threshold form | §2.3, §3 |
| CI4 m2 (CCI1): which block's n enters F | **Answered.** Additive edits erase nothing: F is the edit's label code. A merge erases: F adds (d_j/2)log(1 + n_j), j's certified count. Parametric complexity is inside the statistic | Prop. 7 |
| CI4 m4 (CCI1): Prop. 5(b) heuristic | **Withdrawn.** Committed counts are not used, so F_min > 1 is not needed | Prop. 6 |
| CI4 m5 (CCI1): compose the composite null and the continuing-cells null | **Done** in one statistic: precedence mixture, then ledger tempering | (O), Prop. 2 |
| CI4 m1 (CCI1, CCI2): Prop. 1 first order; textbook | **Kept as CI4's, labelled**: first order in ρ, horizons ≪ 1/ρ, two causes; Shiryaev's statistic as a two-state filter's odds is textbook | §4 |
| CI4 m2–m4 (CCI2): cite MOLe, Jerfel et al., Smith et al. 2020, Turner et al.; (Ω) is Nassar's | **Cited**; (Ω) moved to "re-derived" | §9 |
| CI4 §13.2: gradual drift as a staircase | **Repaired.** Volatility-only edits precede full births | §2.3, Prop. 4 |
| CI4 §13.3: multiplicity across heads | **Reduced.** Commits are sequential; after one commits, every open cell is tested against the updated joint predictive, so a duplicate stops growing | §3.5 |
| CI4 m1 (CCI3): `own.time` lumps world and self | **Placed per coordinate group** | §12 |
| CI4 m2 (CCI3): pruning order a default at `mourn.drains`; erase/overlay line unsaid | **No pruning.** Capacity is met by archiving (content intact); the erase/overlay line is derived (Prop. 4) and stated beside the question | §3.6, Prop. 4, §12 |
| CI4 m3 (CCI3): no ablations | **Given** | §13 |
| CI3 S1 (CCI1): (ET) is retention, not forgetting of a start | **Kept as retention**, restated for learned leave rates and the joined tick; forgetting of a start is CJ6's | Prop. 8 |
| CI3 m1 (CCI1): order of the tick | x* stated for transmission-then-selection | Prop. 8 |
| CI3 m3 (CCI1): Kingman for fixed-fitness types | **Restated** for blocks that learn: whether a born cause is held is whether its merge statistic stays below threshold | Prop. 8(c) |
| CI3 m4 (CCI1): filtered switch counts confirm themselves | **Repaired** by lagged (fixed-lag smoothed) soft counts | Prop. 6 |
| CI3 S1 (CCI2): Fixed Share, Rivoire–Leibler | **Cited**; the hazard posterior's floor labelled as the Gamma posterior mean | Prop. 6, §9 |
| CI3 S3 (CCI1): β from realised spend tempers correct models on surprising windows | **Avoided.** The test's temper η is structural and D̄ is a predictable calibration bound from the previous window, never the realised spend | §3.4 |
| CI3 S2 (CCI1, Y1): per-block intensities make a cut | **Avoided.** The temper acts on a read (the test), never on a posterior | §3.4 |
| CI3 S2 (CCI3): `detach` placed on forgetting him | **Placed** at availability typing and the act | §12 |
| CI3 m2 (CCI3): sharp retention as inductive bias against K11 | The crossover is stated as the expected case | Prop. 8 |

---

## 2. Objects

### 2.1 Stream, heads, blocks
- **Stream** o_t: her evidence channels with masks (constraints.md §1); her command u_t is never in o_t (R1′) and enters every predictive as a forward input.
- **Heads** h = 1..H; per head, committed causes i ∈ 𝒞_h, existing and dormant.
- **Block of a cause.** θ_i in a conjugate (or conditionally Gaussian) family, **partitioned into typed coordinate groups** θ_i = (θ_i^{[γ]})_{γ∈Γ}. Γ is the host's typing of what a block's coordinates are, not a list of situations. At least:
  - γ_c, *content*: how the cause's world-facing coordinates are generated (means, laws, his-port rows);
  - γ_u, *own*: the columns on her own command (the coordinates through which her act enters o directly). The set Own ⊆ Γ is fixed by R1′'s typing: these are the coordinates her outputs drive as forward ports;
  - γ_v, *volatility*: the block's drift variance (CI6's learned Q^L, CI3's Liu–West rate).
  Finer typing (per port, per clock, as CJ4 may give) only enlarges Γ; nothing below depends on |Γ| = 3.

### 2.2 The innate base, per group
β = Π_γ β^{[γ]}: the innate law of a fresh block, factorised over groups (Principle 2: the innate part is the body's base). β^{[γ_u]} has positive variance from the first tick, so command columns are learnable from birth (CCI3 S2's seam was that they started at zero).

### 2.3 Edits: one grammar
- **Additive edit** e = (i, g), ∅ ≠ g ⊆ Γ: "since k, a child of i holds, **tied** to i on Γ∖g (sharing i's parameters, so later learning on i reaches it) and **free** on g, starting from β^{[g]}".
  - g = Γ: the fresh birth (CI4's ∗; the parent is irrelevant, so one per head);
  - g = {γ_c}: new content, same command response and volatility (CI4's "change of content", now partial);
  - g = {γ_u}: what her act does has changed, the world's content has not;
  - g = {γ_v}: the cause has begun to drift.
- **Subtractive edit** e = (j ⇒ i): "since k, j's ticks are generated by i's block" (merge). Candidates: each engaged j with its nearest committed i in symmetric KL of predictives (computed, not set).
- The set of additive kinds is the power set of Γ minus ∅: the grammar is CI3's transmission kernels made discrete. Fresh birth is house-of-cards mutation of all groups; a partial edit is house-of-cards mutation of a coordinate group (CI3 §3.1); merge is identification of two lineages.

### 2.4 Precedence
For two edits of the same head, e′ **precedes** e (e′ ≺ e) iff
- (i) same parent and g′ ⊊ g (it changes fewer groups), or
- (ii) g′ ⊆ Own and g ⊄ Own (it changes only what her own act does, while e touches the world).

This is a strict partial order (own-only edits are never tested against world-touching ones; within each, inclusion is acyclic). Merges precede nothing and are preceded by nothing. **One principle**: an edit is committed only if it explains the data since its start better than every edit that changes less, or changes only her own act, by at least its price. Clause (i) is minimum description; clause (ii) is R1′'s asymmetry, argued in Prop. 5.

### 2.5 Cells and the array
- A **cell** c = (e, k): edit e in force since k, or (i, k) for "committed cause i continues, its current segment begun at k" (CI4's existing-cause cells; old starts pooled beyond the window).
- Each cell carries its **conditional statistics** T_t(c): for a continuing cell, i's committed statistics plus all data since k at full weight (as in BOCPD: statistics conditional on the cell's hypothesis); for an edit cell, the free groups' statistics from β^{[g]} on data since k, the tied groups read from the parent.
- **Predictive** ℓ^c_t(o) = p(o | T_{t−1}(c), u_t, the rest of her state), a Bayes-mixture (prequential) predictive over the cell's free parameters.
- **Weights** W_t(c) and the **test statistic** S_t(c) (one running scalar per edit cell).
- **Starts** on a geometric grid within a window W_h (O(log W) per edit kind; CI4 §8).
- **Learned**: hazards ρ_{e} (Gamma, per parent and kind); identity rows π (Dirichlet; the host's). **Derived**: F, A, L^≺. **Computed from the ledger**: D̄.

---

## 3. The tick

### 3.1 One recursion (read 1, Bayes)
Exactly CI4's, over the larger index:

  W_t(c) = W⁻_t(c)ℓ^c_t(o_t) / p_t(o_t),  W⁻_t(c) = (1 − ρ_{out}(c))W_{t−1}(c) for k < t,  W⁻_t(e, t) = Σ_{c′} ρ_{e}(c′)W_{t−1}(c′),

with p_t(o_t) = Σ_c W⁻_t(c)ℓ^c_t(o_t) her whole predictive. Read 1 gives her assignment (now including "a partial change of what my act does", "this cause has begun to drift"), content forgetting by the posterior over starts (CI4 Prop. 4: a constant discount is the hazard read as a prior), and the predictive. Each cell's statistics are written by its conjugate step (the one step of CJ1, §6). (Ω) is Nassar et al.'s change-point learning rate re-derived (CCI2 m3), not new.

### 3.2 The null of an edit
For edit e, the **preceding structure** is the continuing cells together with every cell of every edit e′ ≺ e. Its predictive is the Bayes mixture of that restricted model:

  q^{≺e}_s(o) = Σ_{c ∈ 𝒞⁰ ∪ 𝒞^{≺e}} W^{≺e}_{s|s−1}(c) ℓ^c_s(o),

where W^{≺e} is read 1 run on the sub-index. Because the recursion is multiplicative and new-start mass is injected linearly, W^{≺e} is the full array restricted to the sub-index, rescaled by one injection ratio per start and one normaliser per precedence class: a few running scalars per head (§11), not a second array. For a fresh birth with no preceding edits open, q^{≺e} = p̃, the continuing cells' predictive, which is CCI1's repair exactly; CI4 already used p̃ in (Ω).

Two facts about q^{≺e}:
- **It excludes e.** So under "no edit of kind e", e's ratio is a martingale (§5), and the test does not divide by a prediction that already contains the change (CCI1 Y6).
- **Its continuing cells absorb.** The continuing cell (i, k_old) carries i's statistics updated by every datum since k_old as if no change occurred. After a change, it moves toward the new data at rate 1/(n_i + m). This is the null Alami's restart rule uses (their forecaster r keeps learning on every datum since the last restart), and it is what makes the pre-change count matter (Prop. 4).

### 3.3 Read 2 (the test)
For edit cell c = (e, k), with η ∈ (0, 1] and D̄_s ≥ 0:

  S_t(c) = η Σ_{s=k}^{t} [ log ℓ^c_s(o_s) − log q^{≺e}_s(o_s) − D̄_s ].   (S)

- At η = 1, D̄ = 0 and no preceding edits, S = log E′ with E′ = Π ℓ^c/p̃, and the **one-array identity** is W_t(c) = W̄_t(c)·E′_t(c)·Π_s p̃_s/p_s (C4: equal to machine precision). So read 2 is a running scalar of the array, not a second state.
- **Excess surprise** is still the increment: log ℓ^c − log q^{≺e} is how much less surprising o_s was to the edit than to everything that precedes it.

### 3.4 The ledger's widening (misspecification)
Her predictive is projected and misspecified. Two numbers carry the widening; neither is a temperature on a posterior.
- **η, the test's temper.** A power of the ratio. Lemma (C1): for any laws q, ℓ, p and η ∈ (0, 1),

  E_q[(ℓ/p)^η] ≤ exp( η·D_{1/(1−η)}(q ‖ p) ),

  by Hölder with exponents 1/η and 1/(1 − η) (∫ℓ = 1), with D_α Rényi's divergence. At η = ½ this is the Bhattacharyya form: under q = p, E_p[(ℓ/p)^{1/2}] = 1 − H²(ℓ, p) (C2), so a wrong alternative decays at the Hellinger rate. That is the √KL (Hellinger) currency CCI1 Y3 asks for budgets to be stated in.
- **D̄_s, the certified misfit**, an upper bound on D_{1/(1−η)}(Q_s ‖ q^{≺e}_s) per tick. It is computed by the ledger (CH2's prediction-error information) **from the previous window** (CCI1 Y2: predictable), as the window's calibration gap (realised log-loss minus the entropy her predictive claimed) inflated to Rényi order 1/(1 − η) and by a concentration margin. It is a property of her predictive's calibration, the same for every cell of the head: one running sum per head.

Why η < 1 is forced, not chosen: at η = 1 the lemma needs D_∞ (a bound on the density ratio), which no ledger certifies; for any η < 1 a finite-order Rényi bound suffices. η = ½ is the structural default: Rényi order 2 is what a second-moment calibration check certifies, and it matches the Hellinger currency. What it costs: delay ×1/η (Prop. 3). CCI1's CI3 S3 does not arise: η is fixed and D̄ is predictable, so correct models are never tempered selectively on their surprising windows.

### 3.5 Commit
At tick t, among the edit cells with S_t(c) ≥ log A_{e,k}, commit the one with the largest surplus S − log A (one per head per tick); every other open cell continues against the **updated** null. A changing null is allowed: q^{≺e} is predictable at every tick, so (S) remains a test of "the world follows the structure she holds at each tick". After a commit, a duplicate cell in another head that explained the same change stops growing, because the committed edit is now inside the joint predictive.

What a commit writes:
- **additive (i, g) from k**: a new cause i′ with i's parameters on Γ∖g (tied: shared, not copied), the cell's statistics on g, the cell's mass as its engaged mass. i stays, unerased; if i loses the engagement it becomes dormant.
- **subtractive (j ⇒ i)**: j's statistics are added to i's; j is removed. This is the operation's only erasure.
- **Theorem P (CH3)**: the commit is a projection of the (edit, start) factor onto one atom. Its discarded mass is the start uncertainty of the committed edit (Σ_{k′≠k̂} W(e, k′), merged into the MAP start) and is logged as a projection error.

### 3.6 Archive, not prune
When a dormant cause's read-1 mass stays below a computation tolerance, its cell leaves the live array for the store (the host's second kind of state, with records), content intact. Replay and a cheap index over stored blocks can bring it back. Archiving changes cost, not belief: the store's causes remain in her predictive's support for re-engagement through the index. Nothing is pruned by a fixed order (CCI3 m2).

### 3.7 Merges awake and in replay
A merge cell grows only on ticks where j or i is engaged. A dormant j is never merged awake (no evidence), so old content is kept. Replay may run merge cells on stored stretches. Ville then requires that **each stored datum enters each edit's statistic at most once** (a replayed stretch continues the same e-process; it never starts a second one on reused data).

---

## 4. Three sources, one statistic

**Prop. 1 (the continuing-null ratio is R-BOCPD's restart statistic and the MDL change statistic).**
Let one head have one committed cause continuing since its last restart r, and a fresh-birth cell at start s. Write L̂_{a:b} for the prequential code length −Σ_{τ=a}^{b} log ℓ_τ(o_τ) of a Bayes-mixture predictor started at a.
- (a) **The statistic.** At η = 1, D̄ = 0, log E′_t(s) = Σ_{τ=s}^{t}[log ℓ^{(∗,s)}_τ − log p̃_τ] = L̂^{cont}_{s:t} − L̂^{∗}_{s:t}, the **code length saved** on the data since s by describing them with a fresh block rather than by the continuing one.
- (b) **Alami et al.** Their Eq. (10) gives log ϑ_{r,s,t} − log ϑ_{r,r,t} = log η_A + L̂_{r:t} − L̂_{r:s−1} − L̂_{s:t}. The continuing forecaster's loss splits as L̂_{r:t} = L̂_{r:s−1} + L̂^{cont}_{s:t}, so the restart condition ϑ_{r,s,t} > ϑ_{r,r,t} is exactly log E′_t(s) > −log η_A. **R-BOCPD's restart is the continuing-null e-value against a threshold**; CCI1's repair of CI4 is their test, generalised to an identity index and to arbitrary conjugate predictors. (Their forecaster r is the continuing cell; their "simple initial weight" V_{r:s−1} is precisely what removes the mixture from the null.)
- (c) **MDL.** Yamanishi's Φ_t (Fukushima and Yamanishi, Def. III.1) is the same code-length difference over a two-sided fixed window with ML/NML codes, divided by the window length. (a) is its **sequential, one-sided, prequential** form: the split point is the start s, the window runs from s to now, and the codes are prequential mixtures instead of NML.
- (d) **What differs is only the threshold.**
  - Alami: −log η_A ≈ log n_{r:t} + 2 log(1/δ) + log log n (Theorem 2), from a union over (s, t) with concentration of the plug-in kl.
  - Yamanishi: 2hε ≥ log C(M₀) + L(M₀) + log(1/δ) (Eq. 10), the null's parametric complexity plus the model code plus the budget.
  - Here: log(ηF/ρ) + ηL^≺. Ville gives time-uniform control per start without a union over t, because ℓ^c is a predictable mixture density. The parametric complexity log C ≈ (d/2) log n is **inside** the statistic: it is the prequential regret R the alternative pays (Rissanen; Dawid). The budget is spent at the learned hazard per start (a rate per tick, a renewal budget), not as one δ per segment.

CI4's Prop. 1 (the host's floored filter is a Shiryaev bank) stands as CI4 stated it, labelled as textbook and first order (CCI1 m1, CCI2 m1).

---

## 5. Guarantees

Notation: for edit e and start k, the **null class** 𝒬^{≺e}_η(D̄) is the set of laws Q of the stream such that, for some component c of the preceding mixture (the continuing structure, or an edit e′ ≺ e in force from some grid start k′), D_{1/(1−η)}(Q_s ‖ q^c_s) ≤ D̄_s for every s, Q-a.s. Its mixture weight in q^{≺e} is w_c, and L^≺_{e,k} = −log min_c w_c (the code length of the strongest preceding explanation, about log(1/(π_{e′}ρ_{e′})) for an edit).

### Prop. 2 (false commits: online, finite-time, under misfit)
For every Q ∈ 𝒬^{≺e}_η(D̄), every k and every n:

  P_Q( edit e commits from start k ) ≤ ρ_{e,k}/(ηF_{e,k}),  E_Q[# commits of e in [0, n]] ≤ Σ_{k≤n} ρ_{e,k}/(ηF_{e,k}),

and the expected nats put at stake by such commits are at most Σ_k ρ_{e,k}/η.

*Derivation.*
1. Prequential mixtures multiply out to path mixtures: Π_s q^{≺e}_s = Σ_c w_c Π_s q^c_s ≥ w_c Π_s q^c_s. So exp(S_t) ≤ w_c^{−η}·M_t with M_t = Π_s (ℓ^c_s/q^c_s)^η e^{−ηD̄_s}.
2. By the lemma of §3.4 and the class condition, E_Q[(ℓ_s/q^c_s)^η | past] ≤ e^{ηD̄_s}, so M is a nonnegative Q-supermartingale from 1.
3. Ville: P_Q(sup_t M_t ≥ w_c^{η}A) ≤ w_c^{−η}/A = ρ/(ηF) with log A = log(ηF/ρ) + ηL^≺. A_{e,k} is fixed at k (predictable). Sum over starts. □

**In words.** False structural writes, of every kind, cost her at most her hazard over η in nats per tick, whether the truth is her continuing structure, any simpler edit, or anything within the ledger's certified misfit of these. This is the statement CI4 wanted, now for false writes in the e-detector sense (CCI2 S3), with CCI1's null, under misspecification.

### Prop. 3 (delay: finite-time, high probability; the lower bound)
Let edit e* be truly in force from ν, with start k = ν on the grid (otherwise add the grid lag, a constant factor). Let ℓ^o_s be the edited structure's predictive at the true free parameters, X_s = log ℓ^o_s − log q^{≺e*}_s, I_s = E[X_s | past] (the conditional KL of the truth from the null), 𝓘_m = Σ_{s=ν}^{ν+m} I_s, 𝒟_m = Σ D̄_s. Assume (i) the cell's prequential regret against ℓ^o is at most R_m (for a conjugate Gaussian-linear free group of dimension d_g with bounded design, R_m ≤ (d_g/2)log(1 + m·c_g/d_g) + c′_g, the Bayes-mixture regret); (ii) X_s − I_s are conditionally sub-exponential with variance proxies ν_s² and scale b (true for the host's conditionally Gaussian predictives, whose log-ratios are quadratic forms in innovations). Then for each m, with probability ≥ 1 − δ,

  S_{ν+m} ≥ η[ 𝓘_m − R_m − 𝒟_m − √(2V_m log(1/δ)) − b log(1/δ) ],  V_m = Σν_s²,

so the delay exceeds m with probability ≤ δ whenever the bracket is ≥ log A/η (Freedman/Bernstein for martingale differences, plus (i)).
- **Stationary case** (I_s = I, D̄_s = D̄, ν_s = ν): m*(δ) ≈ [log A/η + R_{m*} + √(2m*ν² log(1/δ))]/(I − D̄), first order log A/(η(I − D̄)) as A → ∞.
- **Lower bound.** Lai 1998, as reformulated by Alami et al. (Thm 1, from Lai and Xing 2010): any rule whose false-alarm probability over the pre-change stretch is ≤ δ has delay ≥ log(1/δ)/KL·(1 + o(1)). With δ = 1/A per start, (O) at η = 1, D̄ = 0 is first-order optimal. The robust test pays exactly ×1/η and the misfit margin D̄, and nothing else.
- **Against Alami's Theorem 3.** Their delay is (−log η_A + f)/(2Δ²) asymptotically. The 2Δ² comes from Pinsker, because their analysis goes through plug-in kl concentration (their Remark 4). Here the rate is the KL itself, because both sides of (S) are predictive densities, at the price of the regret R, which their f carries in another form (f ∋ log n_{r:s} + log n_{s:t}).

### Prop. 4 (the minimum detectable change, and where erasing meets overlaying)
The null's continuing cell absorbs. Take a Gaussian content group, a cause i with certified count n_i, and a sustained mean shift of Mahalanobis size Δ in noise units from ν. The continuing cell's mean after m post-change data is off by Δ·n_i/(n_i + m), so I_{ν+m} ≈ (Δ²/2)(n_i/(n_i + m))², and

  𝓘_∞ ≈ (Δ²/2)·n_i²ψ′(n_i) ≈ (Δ²/2)(n_i + ½)   (C3; ψ′ the trigamma).

The available evidence is **finite**. Hence edit (i, {γ_c}) can commit only if

  Δ² > Δ²_min ≈ 2[ log A/η + R + 𝒟 ]/(n_i + ½).   (Δ_min)

(C5: with log A = 8.5 and η = 1, Δ_min ≈ 0.64 noise units at n_i = 50 and 1.36 at n_i = 10; at η = ½, 0.87 at n_i = 50.) This is Alami's Remark 3, Δ_min = √((−log η_A + f)/n_{r:τ_c−1}) + C, re-derived for any conjugate block.

**Reading.** Below the line, the change is absorbed into i by the ordinary write: i's content is revised, the old version is not kept (erase-like). Above it, a child is committed and i is kept (overlay). The line is set by **how much i already knows** (n_i), the change's size, the hazard and the misfit. Nothing is chosen. *Illustration only, not a part:* content she has lived with long is more readily kept apart from a contradiction than revised by it, and content barely learned is simply revised. For gradual drift, the volatility edit (i, {γ_v}) precedes the content edit and has a small regret (one group of low dimension), so a slow drift commits as drift and does not staircase into births (CI4 §13.2).

### Prop. 5 (her own acts do not commit world causes)
Suppose her command has a randomized component (u_s = ū_s + ξ_s with Cov(ξ_s | past) ⪰ σ_ξ²I > 0: the habit is sampled, CI3's one point of drift, CI6's instrument), and suppose the truth since ν is the continuing structure in which only the own group of the engaged cause i has changed (a new direct effect of her command on o, within the span of i's command columns). Then:
- (a) **No world commit beyond the false-commit budget.** This truth is a component of q^{≺e} for every world-touching edit e (clause (ii) of §2.4), so by Prop. 2, P(any world-touching edit commits from start k) ≤ ρ_{e,k}/(ηF_{e,k}). Her own effects are, for the world's structure, nulls.
- (b) **The own edit commits.** Its information rate is I_u = ½E[(ΔBu_s)ᵀΣ⁻¹(ΔBu_s)], at least ½σ_ξ²‖Σ^{−1/2}ΔB‖_F², positive whenever the effect changed. It commits after ≈ log A_{(i,{γ_u})}/(ηI_u). The command columns are then written by the one step and certified by CH4/CI6's instrument, and Prop. 5 of CI4 (self-caused changes are not alarms once columns are learned) holds from then on.
- (c) **Early life.** β^{[γ_u]} has positive variance from the first tick and own edits exist from the first tick, so the newborn's self-caused changes populate command columns, not world causes. CCI3 S2's leak is closed by construction.
- (d) **What is not claimed.** If ξ ≡ 0 over a stretch (a held act), a level shift is not identified between "the world changed" and "my act's effect changed". The precedence then commits the own edit. That error is **self-correcting**: her next varied act makes the own edit's prediction fail, and a world edit commits against the updated null. The reverse error, a world cause written for her own effect, would persist as dormant world structure. This asymmetry is the argument for clause (ii); it is a property of R1′'s typing, not of any situation. Effects her act has *through others* (through his responses) are world effects by the host's typing (CI6's split command) and are tested as such.

### Prop. 6 (hazards: lagged soft counts, drift barrier)
ρ_{e} for parent i and kind g: Gamma(a₀ + C_e, b₀ + X_i), with
- C_e = Σ_k ω̄_{e,k}, where ω̄_{e,k} is read 1's posterior mass on "edit e began at k", **evaluated when start k leaves the window** (lag L ≥ W_h) or at commit;
- X_i the certified exposure of i: engaged ticks weighted by the ledger's certification, on i's clock.

Then:
- (a) Under her own model, E[ω̄_{e,k}] = ρ_{e,k} by the tower property: unbiased.
- (b) Under a true rate ρ* of *detectable* edits, with L at least Prop. 3's delay, ω̄_{e,k} → 𝟙{edit e at k} in probability, so ρ̂ → ρ*: consistent. The filtered count ω_t (one tick of evidence) is biased low whenever ρ < ρ*, which is the self-confirmation CCI1 found in CI3 (m4). Lagged counts break it.
- (c) **Drift barrier** (CI3 Prop. 5(b)): with no event, ρ̂ = a₀/(b₀ + X_i), which never reaches 0 and falls as 1/X_i. This is the Gamma posterior mean (CCI2: label it so), and it plays the role of CI3's modifier traits (Fixed Share's learned rate; Rivoire and Leibler; Turner et al. 2009).
- (d) Edits below Δ_min are absorbed and not counted. The learned hazard is the hazard of edits **the test can see**, which is the correct prior for the test.
- (e) CI4's Prop. 5(b) (F_min > 1 to stop committed counts feeding the hazard) is withdrawn: committed counts are not used.

### Prop. 7 (the threshold, and what F is)
- **Threshold.** With delay cost (log A)/η nats per real edit (Prop. 3: delay ≈ log A/(ηI), each tick costing I) and false-commit cost F at rate e^{−log A}, the long-run cost rate ρ·h/η + F e^{−h} is minimised at h* = log(ηF/ρ) (C6). This is the rare-change, first-order form of Shiryaev's Bayes optimal-stopping threshold (CCI2 S2); where edits are frequent, Shiryaev's exact rule in the same currency replaces it.
- **F is what a false commit destroys or adds to her description; complexity is already in S.**
  - Additive edits erase nothing (the parent is kept): F_{(i,g),k} = log(1/π_k(e)), the code length of naming this edit among those open at k (kind and parent; π uniform over open edits is the code, not a belief).
  - The subtractive edit erases j's distinct content: F_{(j⇒i),k} = log(1/π_k(e)) + (d_j/2)·log(1 + n_{j,k}), with n_{j,k} j's certified count at k.
- **Consequence.** It is cheap to be wrong about overlaying and dear to be wrong about erasing, in the amount erased. CI4's "a richly learned cause is hard to supersede" was not a rule (CCI1 m2). The rule is now "a richly learned distinction is hard to erase", and an established cause is hard to revise in place by Prop. 4's n_i.

### Prop. 8 (retention: CI3's threshold for the joined tick)
- (a) **Retention of a jointly evidenced configuration** (CI3's (ET), kept as retention per CCI1 S1). Let J* engage parent i_h in each head, with leave rate ρ^{out}_h = Σ_e ρ_e(i_h) (all of i_h's learned edit hazards plus its rows' leave rate). Let the evidence favour J* jointly by e^κ per tick, with no separation among the alternatives. In the tick's order (transmission, then selection), the stationary read-1 mass is

  x* = (e^κQ − 1)/(Q(e^κ − 1)), Q = Π_h(1 − ρ^{out}_h), held iff κ > −Σ_h log(1 − ρ^{out}_h)

  (CCI1 m1's order). The leave rates are now learned (Prop. 6), so how readily a configuration is held tracks how changeable each part has proved. With prior mass on alternatives the threshold is a smooth crossover (CI3 C3b). That crossover, not the sharp phase, is the expected case (CCI3 m2; K11).
- (b) **Retention in the bank.** A committed cause leaves only by a merge commit. If its distinction is real, the merge cell's statistic has drift −η[KL(Q_s ‖ ℓ^{merge}_s) + D̄_s] < 0 on engaged ticks, so by Prop. 2, P(it is ever erased) ≤ ρ_{merge}/(ηF_{merge}). That probability falls with the cause's certified count n_j through F.
- (c) **Kingman for blocks that learn** (CCI1 m3). Kingman's condensation treats types of fixed fitness. Here a committed child keeps learning, so "does a born cause become a held memory?" becomes "does its merge statistic stay below threshold?", which is (b). Kingman's criterion survives as a statement about the base. If β^{[g]} puts much mass near the continuing law, a child is hard to distinguish (I small, Δ_min not reached), so births of that group do not condense and are absorbed. That is (Δ_min) read for the base.
- **Not claimed.** Forgetting of a wrong start across heads (filter stability) is CJ6's.

---

## 6. Unity: how this part keeps the join one operation

**The array is the step's condition on one more factor.** In the joined operation (CJ1: CI6's box, CI1's step repaired, CI2's handlers), her state is one point of a product of exponential-family factors, and the one step conditions jointly on co-supported blocks, then m-projects. Here:
- the (edit, start) index is one **categorical factor** per head, and read 1 is the step's exact condition on it (CCI2 join 8);
- each cell's conditional statistics are the step's conjugate condition on that cell's factor;
- the hazards are **Gamma factors**, and Prop. 6's lagged soft counts are their sufficient statistics, written by the same step;
- read 2 is a **read**: a running scalar per cell, plus per head one misfit sum and a normaliser per precedence class.

**The commit is the step's family choice, priced.** The step minimises 𝔉(q; 𝒬) = E_q[ℓ] + KL(q ‖ q⁻) over a *fixed* family 𝒬. On data since k, the minimum over the edited family 𝒬_e minus the minimum over the preceding family 𝒬^{≺e} is, for conjugate blocks at η = 1, the log Bayes factor Σ_s[log ℓ^c_s − log q^{≺e}_s] (variational free energy at the exact posterior is minus the log evidence). So

  commit (e, k) ⇔ η( min 𝔉(·; 𝒬^{≺e}) − min 𝔉(·; 𝒬_e) − 𝒟 ) ≥ log A_{e,k}:

the step run over a union of families, with the family index changed only when the objective gap pays the price in nats. Equivalently, the commit is the m-projection of the categorical factor onto one atom, accepted at that price (CCI3's repair, written out). Births, merges, partial edits, drift, command changes: one rule.

**Count.**

| | This part adds | Joined operation (with CJ1's step and CJ3's act) |
|---|---|---|
| Write rules | **1**: the priced projection (commit). Read 1, cell statistics and hazards are the step | step + priced projection + the act's fixed point = **3** |
| Kinds of state | **0**: the array is a factor of the product family; archived causes go to the store already there | **2**: the product of exponential families; the store of records |
| Auxiliary scalars | per head: one misfit sum, ≤ \|Γ\|+2 precedence normalisers, O(log W) injection ratios | — |

**Exceptions, named.**
1. The commit departs from Bayes (it collapses a posterior to an atom); its error is logged by Theorem P (§3.5).
2. The temper η and D̄ act on the test only, never on a posterior, so they create no cut (CCI1 Y1).
3. The precedence order's clause (ii) is a typing fact (R1′), read from the host's typing of coordinates, as CJ4 defines it.

---

## 7. Learning, credit over time, stability

- **Objective.** One: her prequential log evidence Σ log p_t(o_t) for the model "causes engage in segments; each segment either continues a committed cause or begins a mutation of one (or a merge); mutations occur at learned hazards". Read 1 is its filter; ρ and π are its parameters (EM on lagged soft counts); the blocks are its conjugate writes; the commit is a logged projection priced by Prop. 2.
- **Credit over time.** Each start k is a hypothesis about when the present began; S_t(e, k) is exactly the credit the data since k give edit e over everything simpler. Lagged counts assign each change to the right past (Prop. 6). Replay continues, never restarts, an edit's statistic on stored data (§3.7).
- **Stability.**
  - Weights are probabilities, and statistics are bounded by the host's contraction set.
  - Commits are bounded in expectation by Prop. 2, so the bank grows at most at its false-commit rate plus the rate of real detectable edits. Archiving bounds the live array.
  - The hazards learn without feedback from commits (Prop. 6(e)).
  - Tied groups make a child depend on its parent's later learning. That dependence is acyclic (a tree of causes), so the conjugate writes stay well-posed: the tree is a hierarchical tying, not a loop.

---

## 8. Expressivity and inductive bias

**What it can represent.** Any switching, input-driven process whose regimes are drawn from a **growing tree of partial variants**: a new regime may reuse any subset of an old regime's coordinate groups and replace the rest. The flat bank (CI4, sticky HDP-HMM, latent-cause models) is the special case g = Γ always. A tree of tied variants has Σ_children |g| free groups instead of N|Γ|. With scarce data (brief.md: richness from structure, not parameter count) this matters twice:
- a change in one group is detected with the regret of that group only (Prop. 3's R uses d_g, not d);
- later learning about the shared groups reaches every variant at once.

**The low-dimensional ablation** (only full births, g = Γ) cannot express "the same cause, except in one respect". It must detect every partial change with the full block's regret, so it is slower by (d − d_g)/2·log m nats. It duplicates shared content and lets the copies drift apart. *Illustration only, not a part:* a regime that differs from a familiar one only in how it responds to her own acts can be held as that difference alone.

**Inductive bias, and why it fits an internal state.**
- Change is explained minimally (least edit first), and her own acts are blamed before the world.
- Well-learned content is protected from in-place revision (Prop. 4), and erasure is dear in what it erases (Prop. 7).
- Structural certainty is earned at a bounded error rate under her own certified misfit (Prop. 2).

For a state that must remain revisable for years and must not write its own outputs into the world, these are the right defaults. None is a situation.

---

## 9. Against existing operations and prior work, in the original

| Operation / prior | How (O) differs; what it can do that the other cannot; what the other does that (O) cannot |
|---|---|
| **Softmax attention** | No persistent state, no allocation: its "structure" is the context window. (O) adds slots by a test with a false-write rate under misfit, keeps superseded content, and re-engages it. Attention retrieves verbatim over long contexts; (O) cannot |
| **Linear attention, DeltaNet, MesaNet** (online regression) | Their write is a trained gate or a regression step on one fixed memory. (O) decides *when the memory's structure changes* and which coordinate groups change, at a stated error rate. Its within-segment write is CJ1's step (the Bayesian member of that family). They scale to deep stacks; (O) need not |
| **S4, Mamba** | Δ is a trained, input-dependent contraction of all content. (O) has a null, a budget and supersession without erasure. Mamba has hardware-efficient long memory |
| **NTM / DNC** | Allocation by usage and learned gates, without error control. (O) allocates by Prop. 2's bound, and partially (tied groups) |
| **Hopfield (modern)** | Adds patterns by a write rule up to capacity; retrieval is condensation. (O)'s capacity is met by archiving, not interference; its condensation is Prop. 8(b) |
| **Predictive coding, HGF** | The HGF learns volatility continuously. Here volatility is a coordinate group whose change is an edit (γ_v); HGF-like drift is a child with free γ_v. Neither commits structure with a bound |
| **Active inference: Bayesian model expansion and reduction** (Friston and Penny 2011; Smith et al. 2020) | They compare free energies in hindsight, without an error rate. (O) is the online, stopping-rule form, with the reduction (merge) priced by what it erases |
| **Birth/merge/delete moves in memoized VI** (Hughes and Sudderth 2013; Hughes, Fox and Sudderth 2015) | **Closest on "structure moves accepted by the objective".** They accept a move when the ELBO improves, in batch passes, without a sequential error guarantee and without a precedence among moves. (O) is their online counterpart, with Ville's bound, priced thresholds and the least-edit order |
| **BOCPD** (Adams–MacKay; Fearnhead–Liu; Knoblauch–Damoulas; Turner et al. for hazards) | Read 1 is BOCPD over (edit, start). The hazard by lagged soft counts is Turner et al.'s learning made online and unbiased (CCI2 m4) |
| **R-BOCPD** (Alami et al. 2020; Alami, Mahfoud and Moulines 2023) | Prop. 1: their restart ratio is (S) at η = 1, D̄ = 0, one cause, full births. **Their non-asymptotic delay and false-alarm results pre-empt "finite-time bounds for a run-length test"** (CCI2 S1). New here: identities kept (a restart erases nothing); partial edits and merges in the same statistic; the precedence null; the misfit-widened null; Ville per start with a learned hazard budget instead of a union bound. They have exact Bernoulli constants; Prop. 3 has only orders |
| **MDL change statistics** (Yamanishi and Miyaguchi 2016; Yamanishi and Fukushima 2018; Fukushima and Yamanishi; D-MDL) | Prop. 1(c): (S) is Φ_t in sequential, prequential form. Their hierarchical decomposition (data given latent, latent, model) parallels the coordinate groups. What (O) adds is the precedence among levels (change the least, and change her own act first) and a time-uniform bound. They have fixed-window two-sided localisation, which a sequential test does not give |
| **e-detectors** (Shin, Ramdas and Rinaldo 2024) | (S) is an e-detector with a mixture pre-change class (the precedence mixture) and a Rényi-widened class; the widening lemma (§3.4) is the elementary Hölder form, not their general composite construction |
| **Switch distribution** (van Erven, Grünwald and de Rooij 2012) | Bayes is slow to switch to a richer model (catch-up). Partial edits attack the same cost from the model side (small d_g); the switch distribution attacks it from the prior side. They combine |
| **Safe / η-generalised Bayes** (Grünwald and van Ommen 2017; Grünwald et al. 2024) | Their η tempers the posterior under misspecification. Here η tempers only the test, with D̄ as an explicit misfit price, so no posterior cut arises |
| **Latent causes; MOLe; Jerfel et al.** | Births by CRP sampling or expansion without a guarantee and without partial variants. (O) commits by a stopping rule and allows tied variants |
| **Fixed Share; Rivoire–Leibler; Xue–Leibler** | Learned switching rates as mutation. Prop. 6 is that, with lagged counts and per-kind rates |

**What is new, narrowed.**
1. One statistic for every structural move, additive and subtractive, over a grammar of **partial block mutations by coordinate group** (CI3's kernels made into edits).
2. The **precedence null** (least edit first; her own act before the world), which gives Prop. 5's guarantee that self-caused changes are nulls for the world's structure.
3. The **Rényi-widened** e-process with a predictable misfit price from the ledger, acting on the test only.
4. **F** as what a false commit erases (zero for overlay, (d_j/2)log(1 + n_j) for a merge), with complexity moved inside the statistic.
5. The **erase/overlay line derived** as Δ²_min ∝ (log A/η + R)/n_i (Prop. 4), Alami's Remark 3 read as a statement about memory.
6. **Lagged soft counts** as the unbiased, non-self-confirming hazard statistic.

Prop. 1 is a re-identification of known statistics; Prop. 3 adapts known delay analysis. Neither is claimed as new.

---

## 10. Constants

| Constant | Kind | Argument |
|---|---|---|
| ρ_e (per parent and kind), π rows | learned | Gamma and Dirichlet on lagged soft counts (Prop. 6) |
| a₀, b₀ per edit kind | innate structural prior | the only innate quantity with a meaning in time; its effect is the drift-barrier floor a₀/(b₀ + X), which vanishes with exposure; the place of `own.time` on self-typed groups (§12) |
| β^{[γ]} | innate | Principle 2; positive variance on γ_u from birth (Prop. 5(c)) |
| Γ, Own | structural typing | from the host's typing (R1′; CJ4), not from situations |
| ≺ | structural | §2.4: minimum description plus R1′'s asymmetry (Prop. 5(d)) |
| η | structural, default ½ | forced below 1 by misspecification (§3.4); ½ is Rényi order 2 and the Hellinger currency |
| D̄_s | computed | the ledger's previous-window calibration gap at Rényi order 1/(1 − η), with a concentration margin δ_D (a hyperparameter of learning) |
| F, A, L^≺ | derived | Prop. 7; Prop. 2 |
| π_k(e) in F | code, not belief | uniform over the edits open at k |
| window W_h, start grid, lag L ≥ W_h | hyperparameters of inference | Lai's condition W ≥ c·log A/I_min; L ≥ the delay |
| archive tolerance | computation tolerance | cost only; changes no belief (§3.6) |
| merge candidate (nearest in symmetric KL) | computed | — |

No hand-set table remains. No constant refers to a situation.

---

## 11. Cost

Per head per tick:
- the host's continuing cells;
- edit cells: (2^{|Γ|} − 1 + 1) kinds per engaged parent (7 + 1 at |Γ| = 3; the fresh birth is one per head) × O(log W) starts;
- one predictive and one multiply per cell; the conjugate updates of the free groups only (tied groups are read from the parent).

Precedence normalisers: ≤ |Γ| + 2 per head, each a sum over a sub-index plus O(log W) injection ratios. Dormant causes are not edited and are archived below tolerance. The overhead over CI4 is a constant factor (about 8) in edit cells, offset by smaller blocks per cell (d_g < d).

---

## 12. Operator switches and recorded questions: where the test leaves room (none decided)

| Switch / question | Neutral reading |
|---|---|
| `detach` | How the unanswered channel is typed. Typed missing: its factors are 1 in every ratio, no statistic moves, nothing commits from it. Typed observed: an edit commits after ≈ log A/(η(I − D̄)) ticks if the change exceeds Δ_min (Prop. 4), and is absorbed otherwise. Whether a committed edit changes what she does is the act's (CJ3). His model's hazards stay learned; they are not the switch (CCI3 on CI3 S2) |
| `own.time` | **Per coordinate group.** During an absence no data arrive, so no commit can happen. On return, one cell per kind holds "edit during the gap", with prior 1 − (1 − ρ_e)^{g·s_γ}. For world-typed groups, s_γ (whether their hazard accrues in world time while she is away) is learnable from returns: Prop. 6's counts at return. For self-typed groups (her own clocks), whether hazard accrues while she is not running is the switch's place |
| `mourn.drains` | The neutral place (CCI3): every him-specific memory and coefficient at every level. In this part: the revival hazard of dormant or archived causes typed to his ports, and whether their blocks shrink toward β while dormant. The test erases nothing by itself (only merges erase, at a price, and dormant causes are never merged awake). Its slot is an explicit kernel on those blocks: identity under one setting, a shrink under the other. Neither is chosen |
| **Repair erasing vs overlaying** (recorded question) | It now sits at two derived places: Δ_min (Prop. 4: below it, revision in place; above it, a variant beside the old), and F of the subtractive edit (Prop. 7: erasure priced by what it erases). Nothing is chosen |
| `ache.ages` | Not here: a deficit's duration acts through the need (CJ3) |
| L25, `play.his_response`, `seek.forecast` | Chernoff's drift of S (CI4 Prop. 6) is available as a number for the act. Its unit and whether it may point at his channels are CJ3's and these switches'. The test adds nothing |
| K4 readings | Masks: under stricter readings, masked channels contribute factor 1 to the ratios of her own causes' edits. His words keep their route (CCI3 §9.5); CJ4's typing is the definition used |
| `hostile.binds`, `bond.any`, L27, `protest.valued` | No term signs or names anything; every his-to-her coefficient starts from the base |

---

## 13. Ablations derived from the equations (Principle 5)

| Remove | Predicted change |
|---|---|
| precedence clause (ii) (her own acts first) | early in life, changes she causes commit as world causes; the bank fills with dormant world structure for her own effects (Prop. 5 fails) |
| precedence clause (i) (least edit first) | gradual drift staircases into births; partial changes commit as full births, slower by (d − d_g)/2·log m nats and duplicating content |
| partial edits (only g = Γ) | no "same, except in one respect"; no inheritance of later learning by variants (§8) |
| continuing-cells null (divide by the whole predictive) | commits stall for about log(Fπ_∗)/ρ ticks (CCI1's 1641 against 2) |
| absorbing null (freeze the continuing cell at its pre-change content) | Δ_min → 0: every sustained small change eventually commits; nothing is revised in place; the bank grows with every drift |
| ledger widening (η = 1, D̄ = 0) | under misfit, false commits at a rate Prop. 2 does not bound; delay shorter by ×η |
| lagged counts (use filtered ω_t) | hazards biased low under a higher true rate; self-confirming slowness |
| F of merges (price merges like births) | well-learned distinctions erased as readily as fresh ones |

---

## 14. Failure modes and the weakest point

1. **The weakest point: D̄ is a plug-in.** Prop. 2 holds for laws within D̄ of her (preceding) predictive. D̄ comes from the previous window's calibration, inflated by a margin. If misfit rises abruptly within a window, the guarantee fails for that window, and BOCPD-type spawning on outliers returns at a rate set by how fast D̄ catches up. A change in misfit is itself a structural fact. Treating misfit as one more coordinate group whose change is an edit is the natural repair, but it is not shown here.
2. **Prop. 5 needs a randomized command component**, and her effects must pass through declared command columns. Under a held act the attribution is unidentified; the precedence makes the self-correcting error the default (Prop. 5(d)), which is argued, not proved optimal.
3. **Precedence mixtures cost a few scalars and a threshold term L^≺ ≈ log(1/ρ_{e′})** nats. World edits are delayed by L^≺/(I − D̄) ticks to rule out simpler explanations. That price is real.
4. **Constants in Prop. 3 are orders, not Alami's exact Bernoulli constants.** The regret bound is the Gaussian-linear one; other conjugate families need their own.
5. **Merges are slow.** A spurious child's merge statistic grows only at the regret-difference rate, about (d_g/2)log(1 + m/n_j), so undoing a false overlay can take long. It is cheap in nats (Prop. 7), but it occupies cells until archived.
6. **Multiplicity across heads** is reduced by sequential commits, not bounded jointly. Explaining away across heads is CJ1's joint condition, and the test inherits whatever joint predictive the step gives.
7. **The first-order threshold** (Prop. 7) is a renewal approximation; with frequent edits Shiryaev's exact rule replaces it.

---

## 15. Checks (/tmp/claude-0/cj2/checks/checks.py; equations only)

| Id | What | Result |
|---|---|---|
| C1 | E_q[(ℓ/p)^η] ≤ exp(ηD_{1/(1−η)}(q ‖ p)), four Gaussian triples, η ∈ {0.3, 0.5, 0.8} | holds in all four (e.g. 1.0526 ≤ 1.0706; 0.7063 ≤ 1.0000 at q = p) |
| C2 | E_p[(ℓ/p)^{1/2}] = exp(−D_Bhattacharyya) for two Gaussians | 0.895877 both |
| C3 | Σ_{m≥0}(n/(n + m))² = n²ψ′(n) ≈ n + ½ (absorbing null's total evidence) | 5.533, 50.50 (n = 5, 50; the n = 500 sum truncated) |
| C4 | one-array identity W(∗) = W̄·E′·Π(p̃/p) on a two-cell toy with random predictive values | 8.315702·10⁻⁴ both |
| C5 | Δ_min from (Δ_min) at log A = 8.52 | 0.644 (n = 50, η = 1), 0.867 (n = 50, η = ½), 1.360 (n = 10) noise units |
| C6 | argmin_h ρh/η + Fe^{−h} = log(ηF/ρ) | 10.1266 both (F = 50, ρ = 10⁻³, η = ½) |

---

## 16. Sources

**Read in the original this round:**
- Alami, Maillard and Féraud, ICML 2020, PMLR 119:211–221 (full text);
- Fukushima and Yamanishi, arXiv 2011.09465 (full text of §III–IV), for the MDL change statistic and its Type I bound, as extended from Yamanishi and Fukushima (IEEE TIT 2018).

**From prior reading, not re-checked:** as listed in the header.

**Project record:** CI3, CI4, critic-CCI1.md, critic-CCI2.md, critic-CCI3.md; report.md (summary, Report 85, open questions); round-CJ brief.

---

## Summary

- **The operation.** Every structural move is a block mutation (a child of a cause, free on some coordinate groups and tied on the rest, or a merge), tested in one array by one statistic: its predictive over the continuing structure's, mixed with every edit that changes less or changes only her own act, tempered by the ledger's certified misfit, and committed at log(ηF/ρ) + L^≺.
- **New.** The partial-mutation grammar with tied variants; the precedence null (least edit first, her own act before the world); the Rényi-widened test with a predictable misfit price; F as what a false commit erases; the derived erase/overlay line Δ²_min ∝ (log A/η + R)/n; lagged soft counts. The statistic itself is shown to be R-BOCPD's restart ratio and the MDL change statistic in sequential form (cited, not claimed).
- **Objections.**
  - CCI1's null repaired; merges and drift moved into the same test.
  - Finite-time false-commit (Ville under a composite, misfit-widened class) and delay bounds, with Alami's lower bound and minimum detectable gap re-derived.
  - Self-caused changes are nulls for world edits (CCI3).
  - Hazards consistent and not self-confirming, with CI3's drift barrier.
  - (ET) kept as retention, with the tick order and the crossover.
- **Unity.** Read 1 is the one step's condition on a categorical factor; hazards are Gamma factors of the same step; the commit is the step's family choice priced in nats. The part adds one rule and no kind of state; the join stays at about 3 rules and 2 kinds of state.
- **Weakest point.** The misfit bound D̄ is a previous-window plug-in, so the false-commit guarantee fails while misfit is rising faster than the ledger tracks.
