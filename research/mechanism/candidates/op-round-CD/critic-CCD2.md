# Critic CCD2 on round CD: originality against prior work, and expressivity

Critic CCD2, round CD, 2026-12-14. Angle (00-brief.md, CCD2 row): originality against prior work read in the original; what is genuinely new; expressivity against attention, SSMs, memories and each field's own standard operations.

Bound by problem-core-operation.md, this round's 00-brief.md, brief.md (Goal, Long-term goal, Principles), and the form of critic-CCC2.md. I worked independently of CCD1 and CCD3. Internal consistency (CCD1) and hand-coding (CCD3) are touched only where they change a novelty or expressivity verdict.

**No validation was run.** No simulation, scripted partner, gate or benchmark. I ran no code. The two identities I use (§7.1, §8.1) are one-line algebra and are written out where they are used. I downloaded nothing. Every source I read this round is listed in §9 as confirmed (abstract, record or summary page). Everything else is marked as prior reading.

---

## 1. Summary

| | CD1 factorial evidential filter | CD2 switching operator filter | CD3 ordered evidential filter | CD4 estimated transport | CD5 driven intensity filter | CD6 random clock |
|---|---|---|---|---|---|---|
| Fatal | 0 | 0 | 0 | 0 | 0 | 0 |
| Serious | 2 | 2 | 1 | 1 | 1 | 1 |
| Minor | 3 | 3 | 3 | 3 | 3 | 2 |
| Closest prior (this round) | Product Kanerva Machines (Marblestone, Wu and Wayne 2020); probabilistic attention (Movellan and Gabbur 2020; Gabbur et al. 2021); Slot SSMs (Jiang et al. 2024); IMM / Gaussian-sum banks; sensitivity-equation Fisher information (Gupta and Mehra 1974) | variable-structure IMM (Li and Bar-Shalom 1996); recursive multiple-model RLS for PWA systems (Breschi, Piga and Bemporad 2016); JMLS identification with conjugate priors (Svensson, Schön and Lindsten 2014; Balenzuela et al. 2020); MetaKoopman; gamma rate heterogeneity (Yang 1993–94) | Bayesian moment matching for HMM transitions (Omar and Poupart); HDP-HSMM; RED-SDS; Maes's activity/driving parametrisation of jump rates; Structured Event Memory (Franklin et al. 2020) | **Exact Flow Linear Attention** (Lei, Zhang and Poria, arXiv 2512.12602); Gated DeltaNet-2 (arXiv 2605.22791); Lie-SSMs (Jia, arXiv 2610.00329); TTT / test-time regression; Ollivier 2018 | **particle gradient flows of the EM free energy** (Kuntz, Lim and Johansen, AISTATS 2023); birth–death Langevin / HK flows of relative entropy; PHD and PMBM filters; tempered SMC | **gamma rate heterogeneity and relaxed-clock dating in phylogenetics** (Yang 1993–94; Thorne and Kishino 2002); Clayton's shared frailty; cure models; Lévy frailty (Gjessing, Aalen and Hjort 2003); Lawless–Crowder 2004 |
| Novelty that survives | an additive, content-addressed bank of filters with existence on frailty clocks, as one sequence state; the predictive beam; the act's need inhibition over joint assignments | online conjugate operator posteriors **inside** a content-addressed IMM bank with existence; canonical-spectrum tempering per law (CC4's N1, placed per item) | order as a **posterior** over a continuous-time, two-clock jump chain among online-recruited content-addressed causes, with ages that keep Lomax dwell; the destination-opportunity clock | a **posterior over a lived 1-form** with the variance of its holonomy; the parity split with content on the unsigned side (P1–P2); the invariant ball for every gap | the lag–evidence identity (carried from CC6, now on an intensity filter); births from the landscape's untracked resting mass | a **random time change of a learned state's generators with its law held as a posterior and updated online**; one shared latent per stretch, re-predicting units not yet met |

**Picks.** Most original: **CD6**. Boldest: **CD4**.

**Strongest operation(s).**
- **(a) The item-bank filter, joined:** CD1's additive bank, with CD3's chain as its assignment process and CD6 as its time law. CD2 is the same bank with operator-valued items. This is the deepest and most closed line.
- **(b) Estimated transport (CD4):** still the only line whose state composes transformations; its novelty is narrower than written (EFLA).

**Joins (§8).**
- CD3 ⊃ CD1's single-head assignment (rank-one rows); CD1 × CD3 is an online, content-addressed additive factorial HMM.
- CD2's sticky IMM mixing is a rank-one-plus-diagonal case of CD3's chain.
- CD2's operational clock is CD6 with no shared activity (CD6 Prop. 2a).
- CD5 and CD1 are the two halves of a Poisson multi-Bernoulli mixture (PMBM) filter on causes.
- CD5's well chain is CD3's chain with point-estimated rates; CD3 §4.5 says so from the other side.

---

## 2. CD1: the factorial evidential filter

### 2.1 Strongest form

Her state is a bank of items in H heads and two layers. Each item is a conjugate posterior over one cause's **additive contribution**, its latent, its excess variability, its key, and its existence on K_c gamma-frailty clocks. Items selected together carry a small dense cross-precision. One gated mixture density serves every use. Each tick:
- **predict:** AR(1) kernels whose stationary law is each item's frozen birth prior, with no learned step that raises any whitened precision (Prop. 2);
- **update:** one VB coordinate sweep over a truncated joint-assignment posterior (Expectation Truncation) and over the contributions (exact within components);
- **test:** an in-mixture likelihood-ratio ADF on each clock;
- **volatility:** the exact per-tick Fisher information accrued from forward sensitivities.

Reads are presentations with ω = 0: prediction, a self-read of his face on her own coordinates, and a horizon act. At its strongest, CD1 is the round's most complete filter. Every critic objection from round CC is answered in place, and the claims are re-centred on what CCC2 said survives.

### 2.2 Prior work, read this round

**Bayesian memories written online, factorised into parts.**
- The **Kanerva Machine** (Wu, Wayne, Graves and Lillicrap 2018; prior reading) holds memory as a matrix-normal posterior and writes by an exact Bayesian (Kalman-type) update.
- **Product Kanerva Machines** (Marblestone, Wu and Wayne, arXiv 2002.02385, confirmed abstract) split that memory into k smaller machines. An assignment network infers the weights that combine their readouts, and the write is a Bayesian update per component. The stated motivation is the one CD1 gives: components specialise and extract combinatorial features.
- CD1 cites neither. They are the closest **ML** neighbours of "a factorised, Bayesian, online-written memory read by inferred assignment". The rest of CD1's §6.1 table is classical filtering or sparse coding.

**The attention correspondence.**
- Movellan and Gabbur (arXiv 2010.15583, confirmed abstract) argue that transformers are MAP estimators for mixtures of Gaussians.
- Gabbur, Bilkhu and Movellan (NeurIPS 2021, arXiv 2106.15338, confirmed abstract) treat attention as a generative mixture over memory units, show dot-product attention as a special case of MAP inference, and **adapt keys online by Bayesian inference**.
- This bears on CC2's surviving claim that "the prior read equals multi-head attention exactly". The reading of attention as a Gaussian-mixture posterior, with online Bayesian key updates, is theirs.

**Banks of state filters as sequence layers.**
- Slot SSMs (Jiang et al., NeurIPS 2024, arXiv 2406.12272, confirmed abstract) keep a set of slots, each with its own SSM transition, interacting through self-attention. Slots are not competing hypotheses and have no posterior, but "many SSMs as one layer's state" is published.
- The Kalman VAE (Fraccaro et al. 2017; prior reading) **averages** K linear transitions by learned weights. That is the contrast CD1's Prop. 8(c) draws (merging against keeping separate).

**Exact Fisher information of a linear-Gaussian filter online.**
- Prop. 6(b) computes the per-tick information about v from forward sensitivities of the filter. That is the sensitivity-equation method of maximum-likelihood identification for state-space models (Gupta and Mehra, IEEE TAC 19(6), 1974, confirmed record), recursive prediction-error methods (Ljung and Söderström 1983; prior reading) and recursive MLE in HMMs (Cappé, Moulines and Rydén 2005, which CD1 cites).
- Prop. 6(a) and (c) correctly diagnose CC1's k² as a single-slice missing-information share, and the smoothed two-slice statistic as the score. Both are new as diagnoses of the line's earlier rule. Neither is new as statistics.

**Cross-precision among co-selected items** is a clustered projection: the Boyen–Koller algorithm with clusters larger than one, and structured mean field (Saul and Jordan 1996). Both are prior reading. CD1 cites Boyen–Koller only as the source of the defect.

**Designer-named leads, checked.**
- Särkkä and García-Fernández 2021 is the right citation for the scan (Prop. 10). Using DEER-style Picard or Newton iteration over frozen responsibilities is legitimate and correctly marked "expected, not shown".
- Segal and Weinstein 1989 is correctly cited for the score.
- Berzuini and Clayton 1994 is correctly placed (a shared hazard surface over several scales, not one frailty per clock).
- GKA and KLA (confirmed last round) are now cited and conceded.

### 2.3 What survives

1. **An additive, content-addressed bank of competing filters with existence per item on several frailty clocks, as one sequence-layer state.**
   - PKM factorises a Bayesian memory, but its components hold one matrix-normal each and have no existence, clocks, dormancy or joint-assignment posterior.
   - Probabilistic attention adapts keys online, but has no per-unit evidence clocks and no additive composition across heads.
   - Slot SSMs are not hypotheses.
   - IMM, Gaussian-sum and SLDS banks are Markov-indexed, not additive.
   - **The conjunction survives.** I found no neighbour with additivity, existence and content addressing together.
2. **The predictive beam as a proper density of the top-k gated model.** It survives, as CCC2 found.
3. **The act over joint assignments with the need's pairwise inhibition at a Laplace horizon** (Props. 13 and 11). Closed-form Lomax-survival Laplace transforms are textbook. Their use as a satiable horizon act over factor combinations is new.
4. **Prop. 2 ("certainty only earned" for every θ) with the C4 counterexample.** A per-item discount on a joint information matrix can create information. I did not find this stated anywhere in the discount-DLM literature. It is small, but new and useful: it constrains every gated linear layer whose per-coordinate gate acts on a non-diagonal precision, as CD1 notes for GLA.
5. **Prop. 7(d): the negative cross-clock covariance created by conditioning on an ending** (a collider). It survives as a statement about what the rewind drops, not as a modelling novelty.

**Narrowed:**
- claim 3 (exact volatility information): it is the classical sensitivity method; only its use as an information-matched IG accrual per item survives;
- claim 4 (persisting explaining away): it is clustered ADF / structured mean field; only its placement inside predict and through gaps survives;
- the self-read: it is simulation theory inside one density, which CD1 itself says.

### 2.4 Expressivity

- **Against attention:** it contains a mixture-posterior attention read and adds joint assignments, explaining away and existence. It still cannot recall an arbitrary token verbatim.
- **Against GKA, KLA and Mesa:** Prop. 8(a)–(c) are correct, but they are **generic** mixture-versus-Gaussian facts. They separate CD1 from one Kalman layer. They do not separate it from a Gaussian-sum or IMM bank, or from a mixture-of-experts head over Slot-SSM states. The separations that are specific to CD1 are:
  - (d), additivity (out of the hull);
  - existence (dormancy rather than mixing-matrix leakage).
- **Against SSM banks:** additive heads give Π_h(N_h + 1) joint states from Σ_h N_h items. No Markov-indexed bank has that compression.
- **Not represented:** order between causes (CD3); layer-1 multiplicative modulation; dynamics as the content of an item (CD2).

### 2.5 Objections and repairs

**S1 (serious): the closest ML neighbours of the bank are uncited** (Kanerva Machine, Product Kanerva Machines, probabilistic attention, Slot SSMs). The second also takes part of the "prior read = attention" claim inherited from CC2.

*Repair:*
- Add all four to §6.1.
- Restate claim 1 as the conjunction of additivity, per-item existence on frailty clocks, and a beam posterior over joint assignments.
- Restate CC2's attention claim narrowly. What is new is **multi-head** attention as the prior read of an **additive** joint model, where different heads explain different parts of one observation. Movellan–Gabbur's mixture has one assignment per query.

**S2 (serious): Prop. 8 separates CD1 only from one Gaussian filter, which is the weakest neighbour.**

*Repair:*
- Add Prop. 8′ against an N-model IMM / Gaussian-sum bank with learned keys, which is CD2's object.
- State the one thing additivity gives that no bank of N whole-observation models gives at polynomial size: a forecast for a combination never seen as a whole (CC2 Prop. 1).
- State the one thing existence gives that a Markov mixing matrix does not: an item tested and certified dormant keeps its statistics untouched by mixing. IMM's mixing step pulls every model's state toward the pooled estimate at every tick (CD2 §3.3 at σ = 0).

**m1: Prop. 6(b) is the sensitivity-equation method.** *Repair:* cite Gupta and Mehra (1974) and Ljung–Söderström. Claim the per-item, information-matched IG step and the k² diagnosis.

**m2: the cross-precision is clustered ADF / structured mean field.** *Repair:* cite Boyen–Koller with clusters and Saul–Jordan. Claim its persistence through predict (RΣR) and through gaps.

**m3: Prop. 10's Picard sweep count is unshown.** DEER and its quasi-Newton successors report counts for nonlinear RNNs, but not for a beam whose support changes. *Repair:* bound the sweeps by the number of beam-support changes in the window. That count is computable, and it says when the scan pays.

---

## 3. CD2: the switching operator filter

### 3.1 Strongest form

Each item is an MNIW posterior over **one law of change**: a bilinear, command-modulated operator on a lifted state. It also carries a key, frailty existence, a Gamma operational clock, a forgetting scale and an IMM conditional latent. The tick runs:
- **gate:** canonical-spectrum tempering of each law's evidence, Loewner-decreasing toward an innate prior (Prop. G);
- **latent predict:** lazy, as E[K̄^τ] over the random clock;
- **select:** sticky IMM mixing and responsibilities from key and transition likelihood;
- **test:** existence by the transition likelihood;
- **update:** an RLS/VB step on two-slice statistics.

Reads are subordinated functional calculus f_μ(K) = ∫K^τ μ(dτ), whose Gamma family contains powers and resolvents. The act is planning-as-inference inside each law and commits to one law's act. The outer loss is the prediction-error decomposition on raw targets.

At its strongest, CD2 is the first design in the line whose memory items are **dynamics**, with multistability in the carried latent (M1) that no single law has.

### 3.2 Prior work, read this round

**The designer's leads.**
- MetaKoopman (Selim, Bhat and Johansson, arXiv 2607.26345, confirmed abstract): one Koopman operator with an MNIW prior, updated in closed form from recent trajectory segments. It is **one** operator with no mixture, as CD2 says.
- Loya and Tallapragada (arXiv 2407.13940, confirmed abstract): one operator, with novel segments admitted to an archive when their Grassmannian distance exceeds a **threshold**. CD2's description is correct.
- rSLDS (Linderman et al. 2017): regimes are fit offline by Pólya-gamma Gibbs, with Dirichlet transition rows and **MNIW per mode** as the standard conjugate set-up. So "MNIW per regime" is the field's default. Online writing is what differs.

**What CD2 missed.**
- **Variable-structure IMM** (Li and Bar-Shalom, IEEE TAC 1996, confirmed record and secondary summaries): the model set itself changes over time ("model-set adaptation"), with models added and removed online. It is followed by expected-mode augmentation (Li, Jilkov and Ru 2005). This is the classical ancestor of "laws that are born, end and are re-selected" inside IMM. The models are designed or gridded, not estimated from lived transitions.
- **Recursive multiple-model least squares for PWA identification** (Breschi, Piga and Bemporad, Automatica 2016, confirmed record): K recursive least-squares models run in parallel, data are assigned to them online, and a discrimination step learns where each applies. This is the closest **online** ancestor of "several RLS-estimated laws competing on transitions, keyed by region". There is no posterior over the assignment, no existence and no forgetting by spectrum.
- **JMLS identification with conjugate priors:** Svensson, Schön and Lindsten (CDC 2014, EM; confirmed record) and Balenzuela et al. (arXiv 2004.08565, particle Gibbs with inverse-Wishart conjugacy; confirmed abstract). These are batch.

**The clock algebra.**
- (Λ-Γ) evaluates the Laplace transform of a Gamma at a complex eigenvalue: E_ρ[λ^τ] = (1 + Δ(s − iω)/β)^{−α}.
- At the matrix level this is E[exp(rQt)] = (I − Qt/β)^{−α} for a Gamma rate r. That is the **gamma model of rate heterogeneity among sites** in phylogenetics: Yang 1993/1994 (confirmed as the standard reference), with the continuous-gamma transition matrix and gamma distances (Jin and Nei 1990; prior reading).
- The identity is one line: ∫ e^{rA} Gamma(r; α, β) dr = (1 − A/β)^{−α}.

**Others.**
- The (Loss) Gaussian limit −½Σlog(1 − s²) is the Gelfand–Yaglom mutual information of jointly Gaussian vectors in canonical coordinates (prior reading), as CD2's J5 checks.
- Prop. A(d) is the similarity covariance of the holomorphic functional calculus, f(GKG⁻¹) = Gf(K)G⁻¹ (textbook).

### 3.3 What survives

1. **Conjugate operator posteriors written online inside a content-addressed IMM bank, with frailty existence and re-selection after dormancy.**
   - VS-IMM changes its model set but does not estimate models from data.
   - Breschi–Piga–Bemporad estimate models online but hold no posterior, existence or IMM latent.
   - JMLS identification is batch.
   - MetaKoopman is one operator.
   - The conjunction survives.
2. **Canonical-spectrum tempering per law** (CC4's N1, repaired by centring and placed per item). It survives against SIFt-RLS and the forgetting literature, as last round.
3. **Horizons and gaps as one subordination** of each law. It survives jointly with CD6; the discrete-clock identity is Bendikov–Saloff-Coste's (cited by CD6). In CD2 the new part is the **two-block operator** that lets a law end into the innate law within a horizon.
4. **M1 (isolated attractors in a carried latent from switching among estimated affine laws).** As an expressivity statement against one estimated operator on a fixed lift it is correct, and it is the cleanest separation CD2 gives. It is classical for switched systems, but new as a property of a **lived** memory.

**Narrowed:**
- claim 3 (the random clock per law): gamma rate heterogeneity applied to an operator;
- M2 (non-semigroup): true of every mixture or HMM predictive;
- Prop. A(d): textbook covariance.

### 3.4 Expressivity

- **Against attention:** each retrieved "value" is an iterable law, so one read reaches any horizon. It has no verbatim recall.
- **Against SSMs, GKA and KLA:**
  - per item, Ā is estimated from lived transitions;
  - across items, a switched affine system: multistable, with history-dependent spectra (M3).
- **Against CD1:** CD1's items hold contents and drift toward them. CD2's items hold laws, so one CD2 item can represent what CD1 needs a sequence of items for.
- **Against CD4:** no composition of transformations along a path, no areas and no holonomy. Commands enter bilinearly through ψ(a) ⊗ ū, which is a 0-form drive.
- **Not represented:** additivity across heads (heads are independent, not summed into one observation); order between laws beyond stickiness (CD3).

### 3.5 Objections and repairs

**S1 (serious): the classical online multiple-model lines are missing** (VS-IMM; Breschi–Piga–Bemporad; JMLS identification with MNIW). Without them, claim 1 reads as more new than it is.

*Repair:*
- Cite all three.
- Restate claim 1 as "conjugate online estimation of each model **inside** a VS-IMM-type bank whose model-set adaptation is an existence posterior on frailty clocks, not a designed rule".
- Derive one consequence that VS-IMM's designed augmentation cannot have. A candidate: a law re-selected after dormancy returns with its **own** evidence and spectrum, so its re-entry is scored by its matrix-t width (1 + x̂ᵀΛ⁻¹x̂). An augmented VS-IMM model starts from the designer's grid.

**S2 (serious): the operational clock and (Λ-Γ) are gamma rate heterogeneity.**
- By CD6's own Prop. 2(a), a per-item Gamma clock without sharing is indistinguishable from rate uncertainty. So "power law from clock uncertainty" is frailty again.
- What is new is that **one** posterior ties the mode decay, the evidence tempering E[γ²_k] and the existence clock of the same law.

*Repair:*
- Cite Yang (1993/1994) and the gamma-distance literature.
- Make the coupling the claim, and derive its consequence: one tail exponent α^ρ shared by mean decay and evidence loss, with mode-specific onsets.
- Or adopt CD6's shared activity, which is what adds content beyond frailty.

**m1: M2 (non-semigroup) is a property of any mixture predictive.** *Repair:* state it only against one linear-Gaussian filter, and lead with M1 and M5.

**m2: Prop. A(d) is the similarity covariance of the functional calculus.** *Repair:* present it as a property the design inherits. The genuinely derived part is that the **act** depends only on body rows, so gauge freedom of the non-body lift leaves behaviour unchanged.

**m3: (Loss)'s "logarithmic VAMP" is the Gaussian MI identity** (Gelfand–Yaglom; Bach–Jordan). *Repair:* cite it. Claim only "online, on raw targets, through carried estimates" (CC4's N4 as narrowed last round).

---

## 4. CD3: the ordered evidential filter

### 4.1 Strongest form

CC1's item bank, with the active cause following a **continuous-time jump process among items**. Her state holds a Gamma posterior per ordered pair on two clocks:
- world time;
- the **destination's opportunity** (time during which the present addresses j).

The forward message is the assignment. Each row is tested by an inclusive-KL moment projection of the move the two-slice posterior says she took, which is the identity on uninformative ticks. Ages keep Lomax dwell exactly over uninformative stretches.

Order is then a posterior cycle affinity. The posterior-mean log-rates decompose into barrier, depth and divergence-free drive, which is CC6's landscape read off the chain. CC1's hazards, return rate and opportunity clock become marginals of the chain (§4.1).

At its strongest, CD3 turns "what tends to follow what" into evidence-weighted state with credibility. It is the first design in the line where order costs evidence.

### 4.2 Prior work, read this round

**The designer's leads.**
- HDP-HSMM (Johnson and Willsky, JMLR 14, 2013) and RED-SDS (Ansari et al., NeurIPS 2021) are correctly placed as sampled or amortised duration models.
- rSLDS is correctly placed.
- Weiss (1975) is correct as cited (scalar Gaussian ARMA is time-reversible). CD3 states the vector case honestly.
- Lee and Seo (2022) is correctly used as the reason a discrete non-reversible layer is needed.

**What CD3 missed.**
- **Online Bayesian learning of HMM transition matrices by moment matching** (Omar and Poupart; Waterloo technical report CS-2013-19 and thesis; confirmed summaries). Dirichlet transition rows are updated online by projecting the exact posterior (a mixture over the hidden move) back to Dirichlets by moments, in constant time per observation. This is exactly the structure of CD3's (C1)–(C2), in discrete time and with Dirichlet rows. CD3's version moves it to continuous time, with Gamma rates on two clocks and ages.
- **The barrier, depth and drive decomposition of log-rates** is the standard parametrisation of Markov jump rates in nonequilibrium statistical mechanics. Maes and coworkers write k(x, y) = a(x, y) e^{s(x, y)/2} with symmetric activity a and antisymmetric driving s (arXiv 2005.10503 and 1904.10485, confirmed). Local detailed balance splits s into a potential difference plus nonconservative work. Schnakenberg's cycle affinities complete it. CD3 cites Schnakenberg, HodgeRank and the Helmholtz–Hodge stochastic-process reading, but not this parametrisation, which is the direct ancestor.
- **Structured Event Memory** (Franklin, Norman, Ranganath, Zacks and Gershman, Psych. Rev. 127, 2020, confirmed abstract) is the closest **cognitive** model: latent event types recruited online, each with its own learned dynamics. As far as the secondary sources show, the prior over the next event is a sticky CRP: persistence, not learned order. That **strengthens** CD3's order claim against its nearest cognitive neighbour, and it should be cited.
- Active inference's Dirichlet B-matrix learning is named by CD3 as the point-estimate discrete-time cousin. That is correct.

### 4.3 What survives

1. **Order as a posterior over a continuous-time, two-clock jump chain among online-recruited, content-addressed causes,** with ages that keep power-law dwell (Prop. 1(b), J1). Omar–Poupart has the discrete-time Dirichlet ADF. HDP-HSMM and RED-SDS have durations, but sampled or amortised and from a chosen family. SEM has online causes without learned order. The conjunction survives.
2. **The destination-opportunity clock:** exposure to a move accrues only while the destination is addressed, so the generator is input-selected with Gamma–Poisson conjugacy kept. I found it nowhere. This is the cleanest single new idea in CD3.
3. **CC1 as the rank-one, instantly mixing limit, with its hazards as chain marginals (§4.1(b)).** A good structural derivation, and new to this line.
4. **The MLE chain's stationary law equals lived occupation (§4.5, J4).** This is a known property of jump-process MLE (flux balance), but its use is new: CC6's separate depth rule becomes unnecessary, and the self-fulfilling deepening cannot occur.

**Narrowed:** claim 3 (the Hodge reading) is standard in stochastic thermodynamics. What survives is its use as a **learned prior-mean map (K) over item contents**, giving first-absence rates a source in content geometry.

### 4.4 Expressivity

- **Against attention:** the prior over which content comes next is a predicted message, not a mass-proportional or similarity prior.
- **Against SSMs and Kalman layers:** dwell-then-jump with a non-reversible succession. A linear-Gaussian layer carries asymmetry only as a continuous phase.
- **Against CD2:** the chain is richer than CD2's sticky mixing (§8.2). CD3's items hold contents, not laws.
- **Limits:**
  - first-order Markov between items (no second-order succession without upper items);
  - one head (additive composition is CD1's);
  - the remainder's destination law is mass-proportional, not content-specific (F3).

### 4.5 Objections and repairs

**S1 (serious): (C1)–(C2) is Bayesian moment matching for HMM transitions in continuous time, and the closest online ancestor is uncited.**

*Repair:*
- Cite Omar and Poupart (and Opper's ADF for online learning; prior reading).
- Restate claim 1's novelty as continuous time, two clocks with destination opportunity, ages, and content-addressed recruitment.
- Derive what continuous time and ages add over the discrete-time Dirichlet ADF. Under the discrete version, an uninformative stretch of n ticks multiplies the stay probability by a fixed per-tick factor: geometric dwell, which J1 already shows (1.6·10⁻⁶ against 0.0178). That is a clean separation; state it against Omar–Poupart.

**m1: the barrier/depth/drive decomposition is Maes's activity–driving parametrisation plus local detailed balance.** *Repair:* cite it, and claim only (K) as a learned prior and the reading of CC6.

**m2: SEM (Franklin et al. 2020) is the nearest cognitive neighbour.** *Repair:* cite it, and state the difference (learned non-reversible order with credibility against a sticky CRP).

**m3: "entropy production" and "affinity" read-outs inherit the near-duplicate-item inflation of F4.** *Repair:* define them on the coarse chain of item clusters, or weight by posterior precision as F4 suggests. Make that the default read-out feature, not an option.

---

## 5. CD4: estimated transport

### 5.1 Strongest form

Her state is a block-triangular matrix G (key frame, value frame, content). Each stretch of experience acts on it by right multiplication with R_k J_k:
- **R_k:** a rotation in SO(n_k) × SO(n_v), driven by the odd parts of the path (increments, Lévy areas);
- **J_k:** the exact exponential of an unsigned write-and-erase, driven by warped time and Finsler length.

The connection has a slow half and a **lived half**. The lived half is a matrix-normal posterior over Lie-algebra corrections, regressed on place ⊗ stretch features. It is written by a Kronecker-factored Kalman step (Ollivier's EKF = natural gradient) and forgotten along the canonical spectrum of its own regression.

Four propositions carry the design:
- P1 is a no-go: signed content and causal forgetting cannot coexist in a monoid. This forces content onto the unsigned side.
- P2: retrace restores frames, never content.
- P3: an invariant ball for every tick length and gap.
- P7: the lived holonomy carries a computable variance.

At its strongest, CD4 is a sequence state that composes transformations along lived experience and knows how sure it is of the law of composition.

### 5.2 Prior work, read this round

**Exact Flow Linear Attention** (Lei, Zhang and Poria, arXiv 2512.12602, Dec 2025, confirmed abstract; NeurIPS 2026 poster):
- the delta-rule update is an explicit Euler discretisation of a continuous-time linear system;
- EFLA replaces it with the **exact closed-form flow**, using the rank-one structure so that "both the matrix exponential and the input integral collapse to a simple update";
- a Gated-DeltaNet variant is included.

This is CD4's (2.4) and novelty claim 3 ("the delta rule appears as the exact integral of write-and-erase") for the rank-one case.

**Gated DeltaNet-2** (arXiv 2605.22791, seen in search; abstract-level) decouples the coordinates that erase from those that write. That is CD4's P versus C split at the level of the first-order layer.

**Lie-algebraic recurrences.**
- Lie-SSMs (Jia, arXiv 2610.00329, confirmed abstract; v6 Nov 2026) put recurrent updates on Lie-algebra tangent spaces via the matrix exponential, with SO(3) and SU(2) heads, semidirect cascades for S₅, and a commutator saddle in training. They are trained by gradient, as far as the abstract shows. **Nothing is written online and there is no posterior.**
- Together with the holonomy cluster CCC2 listed, this confirms that compact-group transport layers are now a crowded area. The **lived, posterior** half is not.

**Lived half, checked.**
- RFWP (Irie et al. 2021), Ollivier (2018), Ritter–Botev–Barber (2018) and test-time regression (Wang, Shi and Fox, JMLR 2026) are correctly cited and correctly used.
- Kronecker-factored EKF training of network weights has an older engineering ancestor: decoupled EKF (Puskorius and Feldkamp 1991; prior reading). It is a minor citation gap.
- **Epistemic tangents (2.11)** are first-order (delta-method) propagation of parameter uncertainty through the state, which is the forward-sensitivity computation of §2.2 applied to Θ. Classical as a technique, new as a read of a sequence state.

**Chevyrev and Lyons (2016)** (confirmed by the designer). Expected unitary developments characterise the law of the signature when **all** finite-dimensional unitary representations are allowed. P5's conclusion, "compact developments lose no characterising power", does not hold for one fixed SO(n_k).

### 5.3 What survives

1. **A posterior over a lived 1-form**, written by a Kalman step, forgotten by its regression's canonical spectrum, with **lived holonomy and its variance** (P7) and local earned hardening (P10).
   - Against RFWP, TTT, Titans, test-time regression, Lie-SSMs, the holonomy cluster and EFLA, nothing has a lived connection with a posterior.
   - This is the design's core, and it survives intact.
2. **The parity split with content on the unsigned side, justified by P1, and the exact retrace statement P2.** P1's algebra is one line. Its use as the reason the reversible part must hold only frames is new and repairs CC5 S1.
3. **P3, the invariant ball for every tick length and gap,** given the erase floor. EFLA gives the exact flow but, as far as its abstract shows, no gap-uniform bound and no floor argument. P3 and K6's √k growth survive.
4. **P11, separating fluid content from settling law.** A clean statement of what second-order memory with evidence adds.

**Does not survive as new:** claim 3, the exact write-and-erase factor (EFLA).

### 5.4 Expressivity

- **The strongest state-tracking expressivity of the round** (non-solvable groups through SO(n), n ≥ 3), with the readout caps CD4 states.
- **Against attention:** it composes rather than averages. It has no verbatim recall.
- **Against SSMs:** it contains DeltaNet, Gated DeltaNet, Mamba-2, S4D and RoPE in P5's table, now exactly (EFLA independently gives the rank-one exactness).
- **Against CD1–CD3:** unimodal in content (F5). It cannot hold two incompatible readings as competing hypotheses. Only the law is uncertain. This is the main expressivity gap and the main join (§8.5).

### 5.5 Objections and repairs

**S1 (serious): novelty claim 3 is pre-empted by EFLA (arXiv 2512.12602), and the erase/write decoupling by Gated DeltaNet-2.**

*Repair:*
- Cite both and drop claim 3.
- Keep what EFLA lacks: the placement of the exact factor in the **unsigned** half of a parabolic algebra whose odd half is compact; the gap-uniform invariant ball P3; and the lived posterior.
- State in one line whether EFLA's flow is the P → rank-one, C → rank-one, δ_min → 0 corner of (2.4). It appears to be.

**m1: P5's Chevyrev–Lyons argument overstates what a fixed SO(n_k) keeps.** *Repair:*
- Either restate as "the family of compact developments over all n is characterising, so the excluded signed growth is not needed for path separation in the width limit";
- or cite the finite-dimensional results (Lou, Li and Ni's unitary path characteristic function; prior reading) and state what a fixed n_k separates.

**m2: Lie-SSMs (arXiv 2610.00329) join the holonomy cluster.** *Repair:* cite them. Claim only the lived posterior half and the parity split against them.

**m3: epistemic tangents are delta-method propagation, and the Kronecker EKF has a decoupled-EKF ancestor.** *Repair:* cite both as techniques. Claim the read (V^epi), used to price thinly tested plans.

---

## 6. CD5: the driven intensity filter

### 6.1 Strongest form

Her state is an unnormalised intensity of causes on a learned space, moving on a plastic, factorial, metastable landscape. Each arrival applies a PHD-type intensity factor Γ:
- a learned share κ is applied at once and **accumulates** (selection);
- the rest is held as a potential, for the item's own sensor validity, that transport must traverse.

Births come from the landscape's untracked resting mass. One functional Φ of (state, landscape) is descended by the fast WFR flow, by the log-mean reaction and by the landscape's contrastive plasticity. It is a joint Lyapunov function in silence, without the drive.

At κ = 1 the operation **is** a PHD filter, and with one cause and one well it is a Kalman filter (C5). Needs act only on a discarded copy and through an unsigned gain.

At its strongest, CD5 is CC6's most original idea (lag as unabsorbed work) placed inside an honest filter, with CC3's births given Bayes semantics.

### 6.2 Prior work, read this round

**Φ and the joint Lyapunov function.**
- Without h and W, Φ(μ, M) = ∫μ(E + log(μ/λ) − 1) + λ∫e^{−E} = ∫ μ log(μ/π) − ∫μ + ∫π with π = λe^{−E}. This is the **generalised (Csiszár) relative entropy** of μ to π_M (one-line algebra).
- The Wasserstein–Fisher–Rao / Hellinger–Kantorovich gradient flow of relative entropy to an unnormalised target is birth–death Langevin (Lu, Lu and Nolen 2019) in the HK geometry (Liero, Mielke and Savaré). These are cited by CD5 for the flow.
- **Joint** descent of one free energy in (distribution, parameters) is the Neal–Hinton view of EM. It is realised as coupled gradient flows, Wasserstein in the particles and Euclidean in the parameters, by **Kuntz, Lim and Johansen** (AISTATS 2023, arXiv 2204.12965, confirmed abstract), with momentum variants (Lim et al., ICML 2024).
- That is the closest prior for "fast state and landscape descend one functional". CD5 does not cite it.
- Φ's continuum of silent rest points (Φ = 0 for every M at μ = π_M) is KL(π_M‖π_M) = 0. It is correct, but it is immediate once Φ is seen as a relative entropy.

**The κ split.**
- Partial Bayes followed by transport is the structure of tempered SMC with MCMC moves (Neal 2001; Del Moral, Doucet and Jasra 2006) and of hybrid particle flows (Li and Coates 2017). All are prior reading.
- What differs, as CCC2 said of CC6, is that here the unabsorbed share is **memory**, withdrawn when its validity ends. That survives.

**PHD.**
- Streit, García-Fernández–Vo, Mahler and Singh–Vo–Baddeley–Zuyev are confirmed by the designer and correctly used.
- Measurement-driven ("adaptive") birth intensities for PHD filters (Ristic, Clark and Vo 2012; prior reading) are the filtering ancestor of "births where the state does not explain an item". CD5's birth prior is not the measurements but its own landscape's untracked resting mass, which is new.
- **The Poisson multi-Bernoulli mixture (PMBM)** conjugate prior (Williams 2015; García-Fernández, Williams, Granström and Svensson 2018; prior reading) splits causes into an undetected Poisson part and detected Bernoulli components. CD5's F1 repair ("labelled multi-Bernoulli components for the heaviest causes") is that structure. It is the join with CD1 (§8.4).

**The designer's leads.**
- Mielke's log-mean gradient structure is correctly used.
- Halder–Georgiou and the feedback particle filter are now cited (CCC2 CC3-S1 answered).

### 6.3 What survives

1. **The lag–evidence identity** (§3.2): the selection share becomes lasting evidence, and the held share becomes transport work whose absorbed part lasts and whose unabsorbed part is lag. All of it decays at the learned relaxation spectrum. It survives against WFR, tempered SMC and particle flows, which use the split for sampling efficiency.
2. **Births from her own untracked resting mass**, with no double counting at rest (ϖ = 0 at μ = π^free). PHD adaptive births use measurements; here the landscape is both motion model and birth prior.
3. **A need that never writes** (Prop. W), including the unsigned salience gain. A clean, checkable property.
4. **Product landscapes with derived consequences:** conjunctions are forgotten at least as fast as their shorter-lived part, and tail exponents add. Kronecker-sum spectra are textbook. The consequences for a memory are new.

**Narrowed:** claim 2 (one functional, joint descent). It is a relative-entropy free energy with joint gradient flows as in Kuntz–Lim–Johansen. What survives is the **reaction** term in that joint flow (an unnormalised state with log-mean Onsager reaction), driven by arrivals.

### 6.4 Expressivity

- It holds **amount** (an expected count of causes) with Bayes semantics, and **parts and hypotheses at once**. No normalised design in the round does both.
- **Against attention:** each item's factor is a softmax over held causes plus a derived null key (an attention sink with a posterior meaning).
- **Against SSMs:** contains the continuous–discrete Kalman filter (C5).
- **Against CD1 and CD3:** the Poisson closure loses correlations between causes (F1), which CD1's cross-precision keeps. Order is first-order between wells, as in CD3, but point-estimated (P3) rather than a posterior.
- **The full non-reversible system has no Lyapunov function,** stated honestly. Order and stability are in tension here, as in CC6.

### 6.5 Objections and repairs

**S1 (serious): Φ is a relative entropy, and the joint particle–parameter descent of a free energy is published (Kuntz, Lim and Johansen 2023). Claim 2 is presented as new where it is known.**

*Repair:*
- Write Φ as KL_gen(μ‖π_W[μ]) plus the interaction, and cite Neal–Hinton and Kuntz–Lim–Johansen.
- Claim only what they lack: the reaction channel (an unnormalised state with log-mean Onsager reaction, so mass is part of the joint descent), arrival-driven jumps of Φ as work, and the silent continuum's role in consolidation.
- Derive the one property that follows from the reaction and not from KL descent alone. A candidate: in silence, held mass inside wells is a slow manifold of the joint flow (γ exponentially small there), so **amount** persists on Kramers time scales while **shape** relaxes on OU scales.

**m1: the κ split's structure is tempered SMC plus moves.** *Repair:* cite it. Keep the lag–evidence identity as the claim (CCC2's verdict on CC6 stands).

**m2: births have a PHD ancestor in measurement-driven birth intensities.** *Repair:* cite Ristic–Clark–Vo. Claim the landscape's untracked resting mass as the birth prior.

**m3: the drive's rates (P3) are point-estimated by Fisher scoring.** CD3 holds the same rates as Gamma posteriors with Lomax dwell. *Repair:* adopt CD3's posterior rates on the well chain. CD5 §3.7 already names that interface.

---

## 7. CD6: the random clock

### 7.1 Strongest form

One operation acts on any stretch of world time, from a tick to a day, and on any host whose parts ("units") carry dissipative generators. Each unit runs its own semigroup for a **random operational time** T_j = S(Λ_j), where:
- S is a subordinator with a learned complete-Bernstein shape ψ̄ (drift, bursts, reset);
- Λ_j = Σ_k R_jk A_jk is the unit's exposure: its own rates R_jk (zero-inflated GIG posteriors held as state) times a **shared Gamma activity** Γ_k(g) of the stretch on each clock axis.

Predict is the Laplace transform of the exposure posterior at ψ̄ of the generator (Bochner–Phillips), with exact second moments. Update is Bayes on the rates and on the shared activity, from the host's own innovations (EP with one latent per open stretch). Units that spanned a stretch but are not yet scored are re-predicted at first contact (Prop. 5).

Three propositions carry it:
- **Prop. 3 (Tauberian):** the long-gap tail is the posterior's index at zero rate;
- **Prop. 4 (horizon):** minute-scale data fix only the count and one weight below 1/E, never the shape. So the long-absence behaviour is three named innate quantities per axis;
- **§5:** CC1's clocks, CC4's clock and resolvent reads, and CC6's Kramers rates are cases.

At its strongest, CD6 is a theory of elapsed time for a learned state, with the line between what data teach and what must be innate made exact.

### 7.2 Prior work, read this round

**The designer's leads.**
- Gjessing, Aalen and Hjort (Adv. Appl. Probab. 35, 2003): I read the abstract on the publisher page. Frailty is a weighted Lévy process per individual, with population hazard and survival formulas, quasi-stationarity under compound-Poisson frailty, and power-variance-function examples. **The abstract mentions no frailty shared across individuals.** CD6's §15 item 6 caveat can be narrowed accordingly; I did not read the full text either.
- Lawless and Crowder (2004): confirmed by the designer as a record, and correctly described (a gamma process with a unit-specific random scale).
- Bendikov and Saloff-Coste (2012) for discrete subordination, Ben Arous and Černý (2007) for the trap-model limit, and Schilling–Song–Vondraček for complete Bernstein functions are correctly used.

**What CD6 missed: phylogenetics has both halves of the construction.**
1. **Gamma rate heterogeneity.** Per site, the transition matrix is E[e^{rQt}] with r ~ Gamma, which gives (I − Qt/α)^{−α} (Yang 1993/1994, confirmed as the standard reference; the formula is the one-line identity of §3.2). That is CD6's (RC5) mean factor for a Gamma rate and ψ̄(s) = s: the Laplace transform of a rate law evaluated at a generator. Mixed with an invariant fraction (the "+I" models), it gives CD6's zero-inflated atom.
2. **Shared times, unit-specific rates, identifiability only through sharing.** In multilocus Bayesian divergence-time estimation (Thorne and Kishino, Syst. Biol. 51, 2002, confirmed abstract; relaxed clocks in general, prior reading):
   - divergence times are shared by every locus;
   - rates vary by locus and branch;
   - the rate–time split is identified only through the sharing and the priors.
   That is CD6's Prop. 2. A known caveat in that literature (confirmed in search) bears directly on Prop. 4: with many loci, the **rate prior dominates the time posterior**, and a misspecified rate prior gives confidently wrong times.

**Survival analysis has the rest.**
- **Clayton's (1978) shared frailty:** one member's event changes the posterior of the shared frailty and therefore the others' predicted survival. That is Prop. 5's "explaining by time", with the cluster being a stretch of time instead of a family. CD6 cites Clayton for identifiability but not for this mechanism.
- **Cure models** (Boag 1949; Berkson and Gage 1952; Maller and Zhou 1996; prior reading): the non-susceptible fraction (CD6's atom π) is identifiable only with sufficient follow-up. That is Prop. 4's horizon statement in its classical form. CD6 cites Aalen's non-susceptible fraction, the same idea, but not the identifiability result.

**In machine learning and neuroscience,** I found no sequence model or memory whose elapsed-time law is a posterior held in the state and shared across units. Time-aware RNNs, Mamba's Δ, the HGF's volatility-as-clock and Laplace-transform memory are correctly placed by CD6 as deterministic or per-stream.

### 7.3 What survives

1. **A random time change of a learned state's generators, whose law is a posterior in the state and is updated online from the state's own innovations.** Phylogenetics and survival analysis apply the same algebra to observed sequences or lifetimes, offline. Its use as the time law of an internal state, on arbitrary host generators (content, phase, existence, landscape), is new.
2. **One latent per stretch of time, shared by every unit that spanned it, updated at first contact and propagated to units not yet scored.** The mechanism is shared-frailty and relaxed-clock inference. Its online form in a sequence state is new: a stretch of absence is the cluster, and the state's own units are its members.
3. **Prop. 4 as a design statement:** naming exactly which innate quantities carry the first long absences (index α₀, atom π₀ and σ_k(c_off) per axis). The identifiability fact is classical (cure models; prior dominance in dating). **Placing the operator's switches on three named quantities** is new and is this round's most useful contribution to the switch problem.
4. **The Lévy triplet as the common form of CC1's four time mechanisms** (hazard, volatility, reversion as FD on the volatility clock, reset as gate), and **Kramers rates with a barrier posterior generating the trap exponent** (§5.3). The second turns CCC2's "transmitted, not generated" into "generated by uncertainty about one barrier". Both are new readings with a check (C8).

**Narrowed:** the per-unit kernel algebra (gamma rate heterogeneity); Prop. 5 (Clayton's mechanism on a new cluster); the Tauberian tail (Karamata, as CD6 says).

### 7.4 Expressivity

- **Against SSMs:** a fixed-Δ or selective-Δ SSM decays exponentially across any gap. RC decays as the Laplace transform of what is known about the rates, which may be a plateau, a power law or a stretched exponential, and it re-opens untested units when tested ones are surprised.
- **Against attention with recency biases** (ALiBi, Forgetting Transformer): keys can age by their own posteriors, and all age together at first contact.
- **It is a layer, not a state:** it adds nothing to what a host can represent at a fixed time. Its expressivity is entirely in **how time between ticks is represented**. That is where every earlier design was weakest.

### 7.5 Objections and repairs

**S1 (serious): the two central constructions are the gamma-rate model and the relaxed molecular clock, and the shared-latent mechanism is Clayton's. None is cited for what it is.**

*Repair:*
- Cite Yang (1993/1994), Thorne–Kishino (2002) and Clayton (1978) as the direct ancestors of (RC5), Prop. 2 and Prop. 5.
- Restate claims 1–2 as their **online** form in a learned sequence state, on host generators.
- Import their known failure mode into F1. Prior dominance of the time posterior under many units is the mirror of CD6's confounding of change with time. With many units per gap, a misspecified rate hyperprior gives a confident wrong Γ(g).
- So the per-unit loading σ that CD6 offers as a bearing should be the **default**: a learned per-unit loading of each unit's surprise on the shared clock, initialised small.

**m1: Prop. 4 is the classical identifiability result for cure fractions and frailty tails beyond follow-up.** *Repair:* cite cure models (Maller–Zhou). Keep the design use: three named quantities per axis at the switches.

**m2: §15 item 6's caveat on Gjessing–Aalen–Hjort can be tightened.** By its abstract, it has no shared component across individuals. *Repair:* say so. Claim 2 then stands against it.

---

## 8. Joins and special cases

### 8.1 CD1 × CD3: an online, content-addressed additive factorial HMM

- CD3 is one head whose assignment follows a learned chain.
- CD1 is many additive heads whose assignments are drawn afresh each tick.
- CD3 §4.1(a) shows that CC1's assignment (and so each CD1 head's gate) is the chain with rank-one, instantly mixing rows.
- The join gives each CD1 head its own CD3 chain, or a coupled one, as in CD5's β^{b←b′}. The result is an additive factorial HMM (Kolter and Jaakkola 2012) with online-recruited, content-addressed states, existence as chain marginals, and order as a posterior per factor.
- Its novelty is CD1's §2.3 plus CD3's §4.3. Neither parent's novelty is lost.

### 8.2 CD2 and CD3: sticky IMM is a degenerate chain

CD2's transition is P(J_t = j | J_{t−1} = i) = σδ_ij + (1 − σ)π_j: diagonal plus a rank-one row shared across sources. That is CD3's chain with every row's listed destinations empty, a remainder at the base measure, and a self-rate set by σ. CD2 says "CD3 generalises the lower-left block". The join is **operator-valued items with posterior order**: a switching LDS whose regimes and transition rates are both conjugate posteriors written online.

### 8.3 CD6 as the time law of CD1, CD2, CD3 and CD5

- **CD2's operational clock** ρ_j is CD6 with K_c = 1, ψ̄(s) = s and no shared activity. By CD6 Prop. 2(a) it equals rate uncertainty per law.
- **CD3's row-clock chain** (Gap) is a deterministic time change per row (c_i(Δ)), matched to the Lomax first-exit law. Under CD6 the rows would be units with Gamma rate posteriors, and the shared activity would correlate all rows' exits in one gap.
- **CD1's (P2)** is CD6's second-moment rule for one scalar unit (CD6 §5.1), and its clocks are CD6's drift case.
- **CD5's Kramers rates** are CD6 units, and a Gamma barrier posterior generates the trap exponent (CD6 §5.3, C8).

### 8.4 CD1 and CD5: the two halves of a PMBM filter on causes

In multi-object filtering, the PMBM conjugate prior splits the posterior into:
- a Poisson intensity of **undetected** objects;
- a multi-Bernoulli mixture of **detected** objects, each with an existence probability.

CD5 is the Poisson half, with a plastic landscape as its motion model and birth prior. CD1 is the multi-Bernoulli-mixture half: items with existence and a beam over joint assignments as the mixture over hypotheses. CD5's own F1 repair names this. The join puts:
- untested or unheld content in CD5's intensity on the landscape;
- tested causes in CD1's items;
- "first detection" as the move from the first to the second (CD5's born mass becomes a CD1 item).

### 8.5 CD4 and the banks: items whose latents are transports

CD4's F5 (unimodal content) and CD2's lack of path composition meet in one object: items whose latent is a CD4 state, selected by key and tested for existence. It is expensive (each item carries a G and an 𝓜), and it is not a deepening slot for CE. I record it as the place where the two lines would meet.

### 8.6 Shared structure across the round

- **"Certainty only earned"** is now a theorem in five designs (CD1 Prop. 2, CD2 Prop. G, CD3 §6, CD5 Prop. W in its own sense, CD6 Prop. 1(c)), each with the innate stationary law as the stated exception. The discount-DLM principle is old. The per-design proofs, and CD1's C4 counterexample, are this line's.
- **Lomax from frailty** is now the shared tail mechanism in CD1, CD2, CD3 and CD6. CD5 alone transmits rather than generates, unless it adopts §6.5 m3 or CD6.

---

## 9. Sources

**Confirmed this round (abstract, record or summary page):**
- Marblestone, Wu and Wayne, Product Kanerva Machines, arXiv 2002.02385.
- Movellan and Gabbur, Probabilistic Transformers, arXiv 2010.15583; Gabbur, Bilkhu and Movellan, Probabilistic Attention for Interactive Segmentation, NeurIPS 2021, arXiv 2106.15338.
- Jiang et al., Slot State Space Models, NeurIPS 2024, arXiv 2406.12272.
- Gupta and Mehra, IEEE TAC 19(6):774–783, 1974 (record).
- Selim, Bhat and Johansson, MetaKoopman, arXiv 2607.26345.
- Loya and Tallapragada, arXiv 2407.13940.
- Li and Bar-Shalom, Multiple-model estimation with variable structure, IEEE TAC 1996 (record and secondary summaries).
- Breschi, Piga and Bemporad, Automatica 2016 (record).
- Svensson, Schön and Lindsten, CDC 2014, arXiv 1409.7287 (record); Balenzuela et al., arXiv 2004.08565.
- Yang 1993/1994 gamma rates among sites (secondary summaries); Thorne and Kishino, Syst. Biol. 51(5):689–702, 2002 (abstract).
- Omar and Poupart, online Bayesian moment matching for HMMs (Waterloo CS-2013-19 and thesis; summaries).
- Maes and coworkers: activity–driving parametrisation (arXiv 2005.10503, 1904.10485).
- Franklin, Norman, Ranganath, Zacks and Gershman, Structured Event Memory, Psych. Rev. 127, 2020.
- Lei, Zhang and Poria, Exact Flow Linear Attention, arXiv 2512.12602; Gated DeltaNet-2, arXiv 2605.22791 (search result, abstract level).
- Jia, Non-commutative Lie-algebraic state-space models, arXiv 2610.00329.
- Kuntz, Lim and Johansen, AISTATS 2023, arXiv 2204.12965; Lim et al., arXiv 2312.07335.
- Gjessing, Aalen and Hjort, Adv. Appl. Probab. 35, 2003 (publisher abstract).

**From prior reading, not re-checked:** Wu, Wayne, Graves and Lillicrap 2018 (Kanerva Machine); Fraccaro et al. 2017 (KVAE); Ljung and Söderström 1983; Boyen and Koller 1998; Saul and Jordan 1996; Jin and Nei 1990; Gelfand and Yaglom 1957; Puskorius and Feldkamp 1991; Lou, Li and Ni (unitary path characteristic function); Neal and Hinton 1998; Neal 2001; Del Moral, Doucet and Jasra 2006; Li and Coates 2017; Ristic, Clark and Vo 2012; Williams 2015; García-Fernández, Williams, Granström and Svensson 2018; Clayton 1978; Boag 1949; Berkson and Gage 1952; Maller and Zhou 1996; Opper 1998; Kolter and Jaakkola 2012. The designers' own confirmed sources are taken as they report them, and the round-CC confirmations as CCC2 recorded them.

---

## 10. Picks, strongest line, slots for round CE

**Most original: CD6.** Its parts are classical, in phylogenetics and survival analysis, and §7.5 asks that they be cited as such. But nothing in sequence modelling or in this line treats elapsed time as a posterior quantity shared by everything that lived through it, inferred from the state's own surprises, and propagated to what has not yet been tested. Its Prop. 4 turns the shared "first long absence" weakness of every design into three named quantities per axis.

**Boldest: CD4.** It changes what the state is (a group element), what experience is (a path acting by transport) and what living writes (a posterior over the law of composition). It also gives a no-go (P1) that forced its own structure. EFLA takes one claim. The core survives every neighbour I found, including the 2026 Lie-SSM and holonomy work.

**Strongest operations.**
- **(a) The item-bank filter, joined (CD1 × CD3, with CD6 as its time law; CD2 as the operator-valued variant).** It is the deepest, most closed and most cited line. Its novelty is a conjunction: additivity, existence, content addressing, posterior order and a shared random clock. Each part has a classical ancestor; the conjunction has none that I found.
- **(b) Estimated transport (CD4),** for composition and state tracking. It remains unimodal.

**Slots for round CE (5 proposed; a deepening round):**

| Slot | Kind | Content |
|---|---|---|
| CE1 | deepen (a) | **The ordered factorial filter (CD1 × CD3).** Each additive head's assignment follows a CD3 chain, with the destination-opportunity clock, ages and existence as chain marginals. Must derive: what per-head order adds to an additive FHMM (Kolter–Jaakkola) and to a coupled one; Prop. 8′ against an N-model IMM bank (§2.5 S2); the discrete-time-ADF separation against Omar–Poupart (§4.5 S1). Must cite PKM, probabilistic attention and Slot SSMs |
| CE2 | deepen (a) | **Operator-valued items with posterior order (CD2 × CD3).** Laws as MNIW items whose switching is CD3's chain, not sticky IMM. Must derive what an online VS-IMM bank with estimated laws and learned non-reversible switching represents that rSLDS (offline) and Breschi–Piga–Bemporad (no posterior) cannot. Must state M1 with its switching rates and the clock coupling of §3.5 S2 |
| CE3 | deepen | **The random clock as the line's time law, hosted.** CD6 on CE1's units, with the shared activity per stretch, the per-unit loading (default, §7.5 S1), and the alive/ended branches. Must cite the phylogenetic and shared-frailty ancestors. Must derive the cost and the confound bound of F1 with loadings, and give the three innate quantities per axis for each unit type at the switches |
| CE4 | deepen (b) | **Estimated transport, re-centred.** CD4 with EFLA cited and claim 3 dropped. Must state P5 at finite width; derive the epistemic read's use in the act; give the minimal multimodal extension (a small bank of lived connections competing by likelihood, or two-hypothesis content in B) and its cost |
| CE5 | deepen | **A Poisson–multi-Bernoulli state of causes (CD5 × CD1).** Undetected causes as CD5's intensity on a plastic landscape (lag–evidence identity kept); detected causes as CD1 items; detection as the move between them. Must cite PMBM and Kuntz–Lim–Johansen; derive the reaction channel's slow manifold (§6.5 S1); put CD3's rate posteriors on the well chain |

I leave the sixth slot empty. No design in this round opened a new field that earned a slot on originality. Round CF widens again.

---

## 11. For the operator

- **No operator switch is decided** in this file.
- **I have no candidate operator question that is genuinely theirs** from the originality angle. CD6 makes the switch sites precise: per clock axis, the hyperprior's index and atom below the data horizon, and the exposure on her own off-intervals. That is information for the operator, not a question.
- **Facts the operator should know:**
  - **The exact-exponential delta rule** that CD4 presents as its own was published in Dec 2025 (Exact Flow Linear Attention, arXiv 2512.12602). CD4's lived posterior connection is untouched.
  - **The reading of attention as a Gaussian-mixture posterior with online Bayesian key updates** is published (Movellan and Gabbur 2020; Gabbur et al. 2021). It narrows the line's long-standing "prior read = attention" claim to its multi-head, additive form.
  - **CD2's and CD6's clock algebra is classical in phylogenetics** (gamma rate heterogeneity; relaxed molecular clocks with shared times). Its use as the time law of an internal state is not.
- **Repository hygiene.** I wrote nothing but this file. I downloaded nothing, ran no code, created nothing under /tmp/claude-0/ccd2/, and committed nothing.
