# CQ3: Censored multi-process conditioning. Every exact copy of the join conditions on each channel group's observation as a point inside a calibrated cap, or beyond it as a ray cell (direction and "at least this far"). It does so under one switching family whose configurations include learned noise classes: scale classes on the sensor noise or on the transition noise. Those classes are Harrison and Stevens's multi-process model, born and removed by the commit and weighted per tick by exact Bayes. The cap comes from a level kept in credit units, one counter per group, so any predictable step path gives two guarantees on every sequence: an open stretch shorter than ⌈1/α*⌉ ticks, for every grid member and for the aggregate, and a censored count per window of at most α*·length + 1 + 1/γ_min. The partition is chosen only from statistics that every copy observes (sequential coarsening at random), so each copy's belief is the exact posterior on its own filtration. The one exception is the living copy at a finite intake budget, where the belief is exact on a partial likelihood. One extreme moment can leave a lasting mark through only four doors: one credit, one bounded bet, the store, and a committed transition class. Each has a bound. Durations run through the same operation, which gives the timing race hyperexponential latency classes drawn exactly inside its path pairs. 2 write rules, 2 kinds of state, 8 exceptions folded

Designer CQ3, round CQ (deepening; full pace), 2026-12-14. Slot (00-brief.md, CQ3 row): *tails as a multi-process model; deepens CP2. Censored conditioning written as a multi-process (switching-noise) model in the line of Harrison–Stevens, with the ring index observed by every copy; open stretches bounded per member, not only in aggregate; sequential coarsening at random stated and credited; heavy-tailed latencies for the timing race; what one extreme moment can and cannot do to her, as a bound.*

**Read.** Round CQ's 00-brief.md (binding); problem-core-operation.md; brief.md (Goal, Long-term goal, Principles); problem-internal-state-v2.md (IS-9 as carried); constraints.md §1–3 with the 2026-12-01 annotations (K4 and K4b replaced; K7; K9; K13); report.md (the summary after round CP, Report 92, and the open-questions list with the round CL–CP context notes); round CP: CP1 (the host) §§0–3, 5.1–5.3 and 6; CP2 in full; CP5 §§1, 2.6–2.7; critic-CCP1.md §§1–2 (Y1–Y12), 4, 9, 11; critic-CCP2.md §§1, 3, 8–10; critic-CCP3.md §§1, 3, 9–14.

**Primary sources.**
- *Checked this session (bibliographic record or abstract):* Harrison and Stevens, "Bayesian forecasting", JRSS-B 38(3):205–228, 1976 (multi-process models: uncertainty about the model itself, handled as a set of DLMs for the likely process states); Gordon and Smith, "Modeling and monitoring biomedical time series", JASA 85:328–337, 1990 (multi-process DLMs for discontinuous change: steady, outlier, level and slope classes with distinct error variances; posterior class probabilities); Jacobsen and Keiding, "Coarsening at random in general sample spaces and random censoring in continuous time", Ann. Statist. 23(3):774–786, 1995 (Heitjan–Rubin's CAR extended to general sample spaces and to continuous-time censoring); Le Gland and Oudjane, "Stability and uniform approximation of nonlinear filters using the Hilbert metric …", Ann. Appl. Probab. 14(1):144–187, 2004 (filter stability against initial condition and model error in Hilbert's projective metric under mixing); d'Acremont and Bossaerts, "Neural mechanisms behind identification of leptokurtic noise and adaptive behavioral response", Cerebral Cortex 26(4):1818–1830, 2016 (people tracking a target under leptokurtic noise first over-react to outliers and then learn not to, while outliers that are permanent shifts are followed; anterior insula separates the two kinds); Freund, Schapire, Singer and Warmuth, "Using and combining predictors that specialize", STOC 1997 (multiplicative weights with experts that may abstain).
- *Carried from CP2's checked list, not re-checked:* Gibbs and Candès 2021 (ACI: α_{t+1} = α_t + γ(α − err_t); Lemma 4.1; Prop. 4.1); Allik et al. 2016 (Tobit Kalman filter); Lewis, MacEachern and Lee 2021 (restricted-likelihood Bayes); Miller and Dunson 2019 (coarsened posteriors); Heitjan and Rubin 1991 (coarse data, CAR); O'Hagan and Pericchi 2012; Fox 1972; Feldmann and Whitt 1998 (hyperexponential fits to long tails); Andrew et al. 2021 (adaptive clipping).
- *From prior reading, not re-checked:* Rubin, "Inference and missing data", Biometrika 63 (1976) (ignorability); Gill, van der Laan and Robins, "Coarsening at random: characterizations, conjectures and counter-examples" (Proc. First Seattle Symposium in Biostatistics, 1997); Cox, "Partial likelihood", Biometrika 62 (1975); West and Harrison, *Bayesian Forecasting and Dynamic Models* (2nd ed. 1997), ch. 11–12 (monitoring by sequential Bayes factors; intervention; multi-process models of class I and II); Smith and West, "Monitoring renal transplants", Biometrics 39 (1983); Ackerson and Fu, IEEE TAC 15 (1970) (switching-environment filtering); Blom and Bar-Shalom, IEEE TAC 33 (1988) (IMM); Tsay, J. Forecasting 7 (1988) (outliers, level shifts and variance changes); Adams and MacKay 2007 (Bayesian online change-point detection); Birkhoff 1957 and Bushell 1973 (Hilbert's metric and positive maps); Atar and Zeitouni 1997 (TV against Hilbert distance); Gibbs and Candès, JMLR 2024 (DtACI); Angelopoulos, Candès and Tibshirani 2023 (conformal PID); Yu and Dayan, Neuron 46 (2005) (expected against unexpected uncertainty); Nassar, Wilson, Heasly and Gold, J. Neurosci. 30 (2010) (a change-point-aware delta rule in human belief updating); Huber 1964; Masreliez and Martin 1977; Ville 1939.

**No validation was run.** I simulated no part of her and used no partner, gate or benchmark. Four short checks of equations are in /tmp/claude-0/cq3/checks.py, with output in checks.out (§14). Q1 runs the credit-form level's recursion under an adversarial bit rule with three step paths. Q2 compares truncated-χ moments by quadrature. Q3 tests two Hilbert-metric identities on fixed vectors. Q4 evaluates one truncated-normal mean. None of them is a model of her.

**Independence.** I read no other round-CQ design.

---

## 0. The operation in one paragraph

Fix one channel group g of dimension d (nothing named). Every exact copy h ∈ {p, p⁰, p⁰Σ} of the join carries a conditional-Gaussian mixture over **extended configurations (J, k)**. J is the join's existing configuration index (IMM roots, occupancy chains). k ∈ 𝒦_g = {0} ∪ 𝒦_g^{com} is a **noise class**: k = 0 is the base model, and each committed class k carries a sensor scale λ^o_k ∈ (0, 1] and a transition scale λ^w_k ∈ (0, 1] on the blocks that drive g. A class switches by a learned kernel T_g(k | k′); identical rows give Harrison and Stevens's class II, i.i.d. per tick. Per tick:

  **predict** P⁻_{J,k} = A_J P_{J} A_Jᵀ + (λ^w_k)⁻¹ Q_{J,g} ⊕ Q_{J,¬g},  S_{J,k} = C_J P⁻_{J,k} C_Jᵀ + (λ^o_k)⁻¹ R_J,  ŷ_{J} = C_J A_J m_J;
  **chart and credit** (ȳ_t, S̄_t, F̄_t) = moments and radial survival of p⁰'s predictive mixture Σ_{J,k} w̃⁰_{J,k} 𝒩(ŷ⁰_J, S⁰_{J,k});  α_t = γ_t u_t;
  **coarsen** r = ‖S̄_t^{−½}(o − ȳ_t)‖, û = S̄_t^{−½}(o − ȳ_t)/r;  𝒦_t(o) = {o} if r < ϱ̃_t,  {ȳ + sS̄^{½}û : s ≥ ϱ̃_t} otherwise;  ι_t = ring of r among the rings ρ^{(i)}_t inside ϱ̃_t;
  **condition** q⁺_t(x, J, k) ∝ [Σ_{k′} T_g(k | k′) q⁻_t(x, J, k′)] · P(o_t ∈ 𝒦_t(o_t), ι_t | x, J, k),   (CMP)
  **collapse** by the join's one moment-conserving projection (over k′ at once under class II; per (J, k) under a Markov T, IMM);
  **credit** u_{t+1} = u_t + α* − err_t,  err_t = 1{r_t ≥ ρ_t},  ρ_t = F̄_t⁻¹(γ_t u_t),  ϱ̃_t = F̄_t⁻¹(γ_t u_t · γ_t/(γ_t + α*) · e^{−δ_t})   (∞ when u_t ≤ 0).   (CR)

The rest of the operation is learned. γ_t is any predictable step on the grid Γ, and the reference row learns it by sleeping-expert weights. T_g and (λ^o_k, λ^w_k) are blocks written by rule 1. A class is born or removed only by rule 2, on finite cells (ring index, persistence bin), at a fixed price. Durations go through the same step with d = 1, using the normal score of the latency predictive as the chart (§4).

**What it does, one line each.**
- **Censoring and the typed tails are one step.** Before any class is committed, (CMP) is CP2's censored conditioning. After a commit, it is a Harrison–Stevens multi-process filter conditioned exactly on the same self-chosen coarsening. The cap stays as a model-free outer layer at every stage. CCP2-S1 is credited and turned into the form of the operation.
- **The level is a counter in credit units.** The open-stretch bound and the window bound therefore hold for every grid member and for the aggregate, on every sequence and for every predictable step path (Prop. 2; CCP1-S1 repaired, with the bound tighter than the all-members-open repair). Every member's ring lies inside the cap, so no indicator a guarantee depends on is ever unobserved (CCP1-m3).
- **Lemma M is sequential coarsening at random** (credited: Rubin; Heitjan–Rubin; Jacobsen–Keiding; Gill–van der Laan–Robins). It is stated in the two senses CCP1 separated. The living copy at B_in < ∞ is exact on Cox's partial likelihood (CCP1-m2).
- **Stability is stated in Hilbert's projective metric** (Prop. 3). An i.i.d. class index adds nothing to the contraction coefficient: the class weights forget their past exactly at every tick.
- **What one moment can do is a bound with four doors** (Prop. 4). The ceiling on how far one moment can move the latent is learned. It rises only through committed transition classes, each of which needs evidence spread over many ticks (Prop. 5).

**Count (§8): 2 write rules, 2 kinds of state, 8 exceptions folded; 13 with every clause apart, as in CP1; 14 if the long-run intake booking of censored ticks is counted apart.** The design removes CP1's calibration draw J′ and CP2's Rao–Blackwell indicator from every guarantee. It adds no rule and no kind.

---

## 0.1 Objection ledger: every objection the three CP critics raised against CP2

| Critic, item | Objection | Answer here | Where |
|---|---|---|---|
| **CCP1-S1** (serious) | Prop. 3(c)'s open-stretch bound and Prop. 4's window count hold for one ACI recursion. The cap used the DtACI aggregate α^c = Σϖ_iα^{(i)}, which an adversary can hold open for 199 998 of 200 000 ticks | The cap is read from **one credit counter per group**, u_{t+1} = u_t + α* − err_t, with α_t = γ_tu_t. The step path is free (any predictable γ_t ∈ [γ_min, γ_max], learned over the grid). Every member's counterfactual level γ_iu_t is open exactly when u_t ≤ 0. Bounds: open stretch ≤ ⌈(1 − α*)/α*⌉ ticks for every member and for the aggregate; censored count in any window ≤ α*·length + 1 + 1/γ_min. Q1: longest open run 19 under fixed, random and alternating step paths. CCP1's all-members-open rule is kept as a reported row with its |Γ|-fold window bound | §2.2, Prop. 2, Q1 |
| **CCP2-S1** (serious) | Source-typed tails are Harrison–Stevens multi-process DLMs; the persistence cell is West–Harrison monitoring | **Credited and adopted as the form.** The noise classes are HS classes inside the join's configuration index. The class posterior is exact Bayes per tick (HS's own operation, now on the coarsened observation). Class births and removals are commits on finite cells. The persistence cell is shown to be the coarsest non-trivial maximal-invariant cell of HS's retrospective class statistic (Prop. 7). What survives as new is narrowed in §9.3 | §§2.1, 3.3, Prop. 7, §9 |
| **CCP2-S2** (serious) | Lemma M is ignorability of adaptive designs and sequential CAR | **Credited** (Rubin 1976; Heitjan–Rubin 1991; Jacobsen–Keiding 1995; Gill–van der Laan–Robins 1997). Kept as new only: the finding that a posterior-draw PIT (CO4, CP1's J′) breaks it, and the ring index as the statistic that restores it | Lemma SCAR |
| CCP1-m1 | Without rings the stepwise martingale stays; only the filtration sense fails | Stated in both senses: (a) stepwise, for any predictable partition; (b) on the copy's own filtration, when everything that chose the partition is observed. The ablation row is reworded | Lemma SCAR, Prop. 1, §13 |
| CCP1-m2 | At B_in < ∞ the living copy fails Lemma M, because the chart is built from y⁰, which p does not observe | p's belief is the exact posterior of a **partial likelihood** (Cox 1975): it conditions on the cells it observes and does not use the information carried by the choice of cell. Its score is a martingale and its first moments are exact in sense (a). A reported row lets p also condition on y⁰ on censored groups only | §2.5, Prop. 1(c) |
| CCP1-m3 | The Rao–Blackwell indicator for grid levels beyond the cap makes those members' coverage model-dependent | Members are counterfactual gains γ_i on one counter. A member whose ring would lie beyond the cap **sleeps** on that tick, which is a predictable decision (Freund et al. 1997). No guarantee reads a sleeping member. The model expectation survives only inside the step's own learning site, where it affects efficiency and no bound | §3.1 |
| CCP1-m4; CCP3-m2 | The CL5 line: is the level-chosen garbling an exception of its own? | Counted apart as in CP1's clause C3 (the chart mean and the level), folded into C1. 8 folded, 13 apart | §8 |
| CCP1-m5 | "Almost the Kalman map" holds only for S_J ≈ S̄ | Family stated as {I − G(I − V)C : V = v_{J,k} bbᵀS_{J,k}⁻¹, 0 ≤ v_{J,k}a_{J,k} ≤ 1} by Brascamp–Lieb. Under a wide class a_{J,k} is small and v_{J,k}a_{J,k} → its χ value | Prop. 3(a) |
| CCP1-m6 | Doeblin summability must be in Hilbert's metric | Theorem S″ in the Hilbert metric, with the product-kernel diameter Δ(T_J ⊗ T_g) = Δ(T_J) + Δ(T_g); class II gives Δ(T_g) = 0 | Prop. 3 |
| CCP1-m7 | Prop. 2(d) on a ray cell in d ≥ 2 has probability zero | Stated in density form: KL ≤ log sup_x p(û, ⊤ \| x)/p(û, ⊤) | Prop. 4(b) |
| CCP2-m1 | Before a commit the mean map beyond the cap is a Huber clip to O(1/ϱ) | Stated: ŝ_d(ϱ) = ϱ + 1/ϱ + O(ϱ⁻³). The difference from Masreliez–Martin before a commit is in the weights and covariances. After a commit the map depends on the class (ŝ_{J,k}), which no fixed ψ gives. **CP2's own expansion ϱ + (d − 1)/ϱ was wrong for d ≥ 2** (Q2: d = 8 gives 4.97 against 6.20 from that formula) | Prop. 4(b), Q2 |
| CCP2-m2, m3 | Credit the KL-of-conditioning bound and the telescoping. Say that Lemma M is the condition under which restricted-likelihood exactness carries over sequentially | Both done | §9.2 |
| CCP3-m1 | Single-trial affective learning: can one momentary event found a lasting expectation? | A theory-table row, sided: bounded by the cap before any transition class is committed in that group, and by a **learned** ceiling (the widest committed transition class's expected excess) after. The read that tests it is named | Props. 4–5, §10 |
| CCP2 slot note | The latency form joined to CP5's path thinning | Durations as class II on hyperexponential branches. A pending call's class is drawn inside each (PTH) path pair from its posterior given elapsed time. B is unchanged, and the horizon cell has exact mass | §4 |
| CCP2 slot note | U2(b), non-radial shape | Per-coordinate and learned-split rows are kept. Classes may also be **directional** (scale on one learned need-free direction), born by the same commit | §2.6 |
| CCP1 Y9 | Isotropic scale classes must stay out of CP3's gauge set | Stated as a typing line | §7 |

---

## 1. Objects

### 1.1 Where it acts
The join (CP1 host) has **exact copies**: the living filter p, the carried need-free filter p⁰ and, under K4 (ii)/(iii), the shadow need-free filter p⁰Σ. It also has **learning copies**: generalised-Bayes sites at the predictable bounded-influence weight m̂. (CMP) is the one condition step of every exact copy. (CR) is a component of the fast state written by rule 1. The class blocks are written by rule 1, and class births and removals by rule 2. The learning copies, the store, the act, the speech handler and the port are unchanged. They see this design only through what the exact copies hand them: gates, forecasts and configuration weights.

### 1.2 Shapes (per group g, per tick)
- o_g ∈ ℝ^d, in CP3's chart coordinates when that chart is in place.
- Extended configurations (J, k), with k ∈ 𝒦_g. The class set starts as {0}.
- Class blocks: θ^{cls}_g = (λ^o_k, λ^w_k, e_k)_{k∈𝒦_g^{com}} and T_g ∈ Δ^{|𝒦_g|×|𝒦_g|}. Here e_k ∈ {isotropic} ∪ 𝕊^{d−1} is the class's direction: isotropic by default, or one learned need-free direction (§2.6).
- Chart: (ȳ_t, S̄_t) from p⁰'s predictive mixture over (J, k). F̄_t is the survival of r under that mixture: a mixture of generalised χ laws.
- Credit u_{g,t} ∈ (−1, 1/γ_min + α*]; step γ_t ∈ Γ = {γ_1 < … < γ_{|Γ|}} or its hull; grid weights ϖ_t; tape dither δ_t ~ 𝒰[−δ̄, δ̄].
- Rings: ρ^{(i)}_t = F̄_t⁻¹(γ_i u_t) for the **awake** members i ∈ 𝒜_t := {i : γ_i ≥ γ_t·f_t}, f_t = γ_t/(γ_t + α*)·e^{−δ_t}. The ring index ι_t ∈ {0, …, |𝒜_t|, ⊤}, with ⊤ meaning censored.
- Under K4 (ii)/(iii): a second credit u^Σ, a second chart and a second set of class blocks from p⁰Σ (§6).

### 1.3 Typing
- **One partition per group per tick, need-free and configuration-free.** It is built from p⁰'s predictive. Every conditioning copy uses the same partition. The shadow uses its own.
- **Everything that chooses the next partition is in every copy's observation:** the ring index, the cells, the tape dither and p⁰'s predictive. The chart is a function of p⁰'s past observations, and those are in p⁰'s and the learning copies' filtrations, and in p's at B_in = ∞. §2.5 covers p at B_in < ∞.
- **The credit is a block written from ring indices only.** It is conditioning state (§6). Need never writes it.
- **Classes are hypotheses, censoring is not.** A class is a claim about the world's law, so it exists only by commit and leaves only by commit. Censoring is a predictable garbling of the observation and makes no claim.
- **Tape.** δ_t, every class draw in path pairs (§4) and the grid's sampling draw (if sampled) are exogenous inputs, never targets. CP1's J′ is withdrawn.

---

## 2. The operation

### 2.1 The family: noise classes as configurations
The predict of (J, k) is CP1's predict with the class's scales applied. The transition scale acts only on the transition-noise blocks that drive g (Q_{J,g}), and the sensor scale only on g's sensor noise. A **directional** class with direction e scales only the component along e:

  R_{J,k} = R_J + ((λ^o_k)⁻¹ − 1)·(e_kᵀR_J⁻¹e_k)⁻¹·e_ke_kᵀ  (sensor; isotropic: (λ^o_k)⁻¹R_J),   (CL)

and likewise for Q along a latent direction. Each extended configuration is Gaussian, so the family stays conditional-Gaussian. Harrison and Stevens's four classes (steady, outlier, level change, slope change) are special cases: one sensor class and transition classes on the level and slope blocks. Here, which classes exist, their scales and their directions are learned, and nothing about them is named.

**Class switching.** Class II (rows of T_g equal to π_g) is the structural reference: an extreme is a property of one tick's noise. A Markov T_g (bursts of a class) is a learned generalisation reached by commit (§3.3). Under class II the class is collapsed in every tick (GPB1 over k), so the carried point keeps only per-J moments and the class posterior is a read. Under a Markov T_g the per-(J, k) moments are carried (IMM).

### 2.2 The credit, the cap and the rings
The level is kept as a credit counter:

  u_{t+1} = u_t + α* − err_t,  err_t = 1{ι_t ≥ ι(ρ_t)},  α_t := γ_tu_t,  ρ_t = F̄_t⁻¹(α_t),   (CR)

with F̄⁻¹(a) = ∞ for a ≤ 0 and 0 for a ≥ 1. The cap is

  ϱ̃_t = F̄_t⁻¹(α_t·f_t),  f_t = γ_t/(γ_t + α*)·e^{−δ_t} < 1,  so ϱ̃_t > ρ_t,   (CAP)

and its predictive tail probability is exp(−(ε_t + ζ_t + δ_t)), with ε_t = −log α_t and ζ_t = log(1 + α*/γ_t). This is the nats budget of CP2: the rarity her calibration memory can certify. **The level's own threshold lies strictly inside the cap**, so err_t is observed on every tick, censored or not (a censored tick is an exceedance).

*Why credit units.* With a fixed step, (CR) is exactly Gibbs and Candès's ACI (α_{t+1} = α_t + γ(α* − err_t)). With a step that changes, ACI in level units loses its telescoping (the bound picks up a factor γ_max/γ_min). In credit units it keeps it whatever the step path, because u counts exceedances against the nominal rate and γ_t only maps the count to a threshold. The step sets how far the threshold moves per credit, never how the credit is counted.

**Members.** Grid member i reads the same counter at its own gain: α^{(i)}_t = γ_iu_t. Its ring is formed when it lies inside the cap, i.e. when the member is awake (§1.2). Every awake member's indicator is a function of ι_t. A sleeping member's ring would lie beyond the cap; it sits that tick out, and that is decided before o_t arrives.

**Reported row (CCP1's repair).** Members as separate ACI recursions u^{(i)}, with the cap open only when every member is ≤ 0 and read from the smallest positive member level. Its bounds are in Prop. 2(e).

### 2.3 The condition step of an exact copy
**Uncensored tick** (ι_t < ⊤), at B_in = ∞: the Kalman step per (J, k) on the point, with the weight line

  w⁺_{J,k} ∝ w̃⁻_{J,k}·𝒩(o_t; ŷ_J, S_{J,k}),  w̃⁻_{J,k} = Σ_{k′}T_g(k | k′)w⁻_{J,k′}.

The ring index is implied by the point and adds nothing.

**Censored tick.** Write b = S̄^{½}û and δ_{J} = ŷ_J − ȳ. Per (J, k) the exponent along the ray s ↦ ȳ + sb is −½a_{J,k}(s − μ_{J,k})² − ½c_{J,k}, with a = bᵀS_{J,k}⁻¹b, aμ = bᵀS_{J,k}⁻¹δ_J and c = δ_JᵀS_{J,k}⁻¹δ_J − aμ² (CP2 (L); re-derived by CCP1). The cell likelihood, its moments and the weight line are

  L_{J,k} = |S̄|^{½}(2π)^{−d/2}|S_{J,k}|^{−½}e^{−½c_{J,k}}M^{J,k}_{d−1},  M_n := ∫_{ϱ̃}^∞ sⁿe^{−½a(s−μ)²}ds  (three-term recursion, CP2),
  m⁺_{J,k} = m⁻_{J,k} + G_{J,k}(ȳ + ŝ_{J,k}b − ŷ_J),  ŝ_{J,k} = M_d/M_{d−1},
  P⁺_{J,k} = (I − G_{J,k}C_J)P⁻_{J,k} + v_{J,k}G_{J,k}bbᵀG_{J,k}ᵀ,  v_{J,k} = M_{d+1}/M_{d−1} − ŝ²_{J,k},
  w⁺_{J,k} ∝ w̃⁻_{J,k}·L_{J,k},  G_{J,k} = P⁻_{J,k}C_JᵀS_{J,k}⁻¹,   (C⊤ₖ)

followed by the join's moment-conserving collapse. **What a class does to one far observation, exactly.** A sensor class (λ^o_k ≪ 1) has a large S_{J,k} and a gain G_{J,k} → 0 on g's latent: the datum is set aside. A transition class (λ^w_k ≪ 1) has a large P⁻_{J,k} and a gain G_{J,k}C_J → I on the driven blocks: the latent moves to ȳ + ŝ_{J,k}b. In both, ŝ_{J,k} depends on the class's spread along the ray and on the cap, **not on the datum's radius** (Q4: centred, d = 1, ϱ̃ = 2.84; class spreads 1, 3, 10, 30 give ŝ = 3.1, 4.4, 9.9, 25.8). The weights between classes move by the exact cell-likelihood ratio. This is Harrison and Stevens's discrimination between an outlier and a change, conditioned on the cell rather than the point.

**HS's retrospective statistic.** After the next tick, P(k_{t−1} = k | cells up to t) is computed by one step of GPB2 (|𝒦_g|² pairs). It is a read: the class posterior "with hindsight" that tells, one tick late, whether the latent stayed where the transition class put it. It writes nothing. Its finite coarsening is the persistence cell of the commit (Prop. 7).

### 2.4 Projection
Under class II the collapse over k is part of the same projection that collapses J's line mixture (A1). The pair (mean, covariance) per J is conserved to second order and the mixture mean exactly (Prop. 1).

### 2.5 The living copy at B_in < ∞
When the intake budget binds, p conditions on the need-chosen garbling y_t and p⁰ on the need-free garbling y⁰_t (CO6 §2.2). On a censored group neither copy runs the sensor program; both condition on the cell. On uncensored groups each copy conditions on (its sensor output, ι_t), and ι_t truncates o to a shell (CP2 §2.5; moment form, A1). The partition at t is a function of y⁰_{1:t−1}, which p does not observe. So:

- **Reference row (partial likelihood).** p conditions on (y_t, cell_t, ι_t) as a design fixed before o_t and ignores what the *choice* of design says about the latent. This is exact Bayes on the partial likelihood Π_t P(y_t, cell_t, ι_t | x, partition_t) (Cox 1975). It is the full likelihood with the factor P(partition_t | x, past) left out. The step is unbiased in sense (a) of Lemma SCAR, its score is a martingale, and its loss is efficiency only: p sets aside the information in which cell p⁰'s past made her use. The share of that information is the mutual information between the partition and the latent given p's observations. That share is a read, and zero at B_in = ∞.
- **Reported row.** On censored groups p also conditions on y⁰_t's coarse statistic (the cell is already common, so this adds the ring history only), which makes sense (b) exact for p as well. The intake budget is then charged for it (CP1's long-run booking).

### 2.6 Partition and class rows (structural, reported; none preferred because it is cheaper)
- **Radial** (reference): rays beyond one cap; equivariant under O(d) in the chart.
- **Per-coordinate** (Tobit): each chart coordinate is censored on its own; equivariant under sign flips and permutations; repairs wide groups.
- **Split-skew**: two caps on the half-spaces of a learned need-free split, exchanged under reflection.
- **Directional classes** (U2(b)): a class whose scale acts along one learned direction e_k, (CL). It is born by the same commit with e_k as part of the plug-in, estimated from p⁰'s censored directions (the principal axis of committed exceedance directions). A world whose extremes concentrate on one axis is then represented without a skew edit, and both signs along e_k are treated equally.

---

## 3. How parameters and state change with experience

### 3.1 The step γ_t (rule 1; learned)
Every guarantee in Prop. 2 holds for **any** predictable γ_t ∈ [γ_min, γ_max]. The step is therefore a pure efficiency choice and is learned. Reference row: exponential weights over the grid members (DtACI's form), with members **asleep** on ticks where their ring lies beyond the cap (Freund et al. 1997, specialists). Each awake member's loss is the pinball loss ρ_{α*}(π_t − γ_iu_t) of the predictive PIT π_t = F̄_t(r_t). On uncensored ticks π_t is observed. On a censored tick π_t ≤ F̄_t(ϱ̃_t) is known as a bound, and every awake member's indicator is 1. The loss there is taken at its conditional expectation under p⁰ (the only model-dependent term left). Then γ_t = Σ_iϖ_{i,t}γ_i over awake members. A sleeping member's weight is frozen while it sleeps (the specialists' rule), so no selection bias enters through sleep: whether a member sleeps is predictable.

### 3.2 Class blocks (rule 1; learned)
- **T_g**: Dirichlet rows. The site is the expected class-transition count under the learning copy's class posterior at weight m̂. Under class II it is a single Dirichlet on π_g, with a learned concentration (the class's rate).
- **(λ^o_k, λ^w_k)**: Gamma sites on the class-scaled squared standardized residuals, sensor or state, weighted by the class posterior at m̂. Initial values come from the birth plug-in (§3.3).
- **e_k** (directional classes): a von Mises–Fisher site on the class-weighted residual directions at m̂.

The learning copies condition on raw o at m̂, so one extreme's pull on any class block is bounded by the redescending weight (CO6), and the class blocks cannot be learned from one moment.

### 3.3 Births and removals (rule 2; the commit)
A **birth** is a structural edit c = (source ∈ {sensor, transition}, scale plug-in, direction or isotropic, switching row: class II or Markov). Its plug-in comes from the excess block θ^G (CP2 §3.2): a GPD excess with ξ > 0 on the radial surprise is a t tail with ν = 2/ξ (CCP1 re-derived). The class's starting scale is one Gamma(ν/2, ν/2) quadrature node, and further nodes are further births.
- **Cells.** Ω(c) = (ι_t, π_t's excess bin when censored, the persistence bin s_t on the tick after an exceedance). s_t is the bin of ⟨v_{t−1}, û_t⟩ ∈ [−1, 1], where v_{t−1} is the last exceedance direction transported into the current chart (v = S̄_t^{−½}S̄_{t−1}^{½}û_{t−1}, normalised). The reference binning is the sign (three cells: no exceedance, same half, opposite half).
- **Nulls.** These are exact under the current model's predictive of the coarse statistic: the ring law is exact by construction, and the persistence bin's null is the current model's predictive mass of the half-shells beyond the threshold given the last cell. Bets are bounded, and their product crosses the fixed price F_c/ρ_c (CN1's (T″); Ville).
- **Typing by evidence.** A sensor class raises the excess cell's probability and leaves the persistence bin at its null. A transition class raises both. Rule 2 commits whichever typed birth crosses its price first (CJ2's precedence), as in CP2.
- **Removal.** Every committed class carries the hypothesis of its removal at the same price (CP1 §3). A class the world no longer uses can leave, and the chart and credit are then recomputed.
- **Markov switching.** Turning class II into a Markov T_g is a further edit on the same cells at lag 1: a burst of a class predicts the next tick's class.

### 3.4 What is fixed and what is learned (summary; full table §12)
Learned: γ_t (through ϖ), u (a counter), T_g, λ^o_k, λ^w_k, e_k, θ^G, which classes exist. Hyperparameters of learning: α*, Γ, the commit prices. Structural: δ̄, the row choices, the sign binning of the persistence cell, class II as the starting switching row, the quadrature range K.

---

## 4. Durations: heavy-tailed latencies in the timing race

**The object.** A duration block b, one of her pipelines' launch→ready latencies or another party's perception–production stage block (CP5 §1; stages are not shared), has a phase-type law fitted to its record. Under this operation it becomes a class II multi-process law over **rate classes**:

  D | k ~ PH(α_b, (ν_k)⁻¹·Q_b),  k ~ π^lat_b per launch,  ν_0 = 1,  ν_k > 1 committed,   (LAT)

that is, class k slows every stage by ν_k. A finite mixture over k is a hyperexponential-of-phase-types law with a decreasing hazard in its tail (Feldmann and Whitt 1998), and the classes are born from the largest time scale down by the same commit (§3.3) on the duration's cells.

**The same step.** The chart is h(D) = Φ⁻¹(F^lat_t(D)), the normal score under the need-free predictive mixture over k (d = 1, û = sign h). The credit u^lat and the rings work as in §2.2.
- *While pending:* the observation "not ready by s" is a finite cell. The class posterior conditions on it exactly: P(k | D > s) ∝ π^lat_k S_k(s), with S_k the class's phase-type survival. The readiness hazard is h(s) = Σ_k P(k | D > s)h_k(s).
- *On completion inside the cap:* the point enters per class, and the class weights move by the exact density ratio.
- *Beyond the cap* (upper or lower): right- or left-censored at the cap's duration, conditioned exactly per class.

**Joined to CP5's path thinning (PTH).** CP5 values a flip by path pairs over a finite horizon H with the plant's stages advancing at their world rates. With (LAT), each path draw of a pending stage first draws its class from P(k | D > s) and then the remaining phases. Both are exact draws on the tape. Three consequences:
- (i) **(PTH)'s bound B = H(c̄ + κ̄) is unchanged.** The horizon is finite and the costs are bounded, so a heavy tail costs (PTH) nothing in its dominating rate.
- (ii) **The mass beyond H is the projection's terminal cell, with its exact probability Σ_k P(k | D > s)S_k(s + H)/S_k(s).** CO5's mis-valuation beyond the last stage is removed, not the horizon.
- (iii) **IS-9 is untouched.** At γ ≡ 0 the cost is zero whatever the latency law, and (PTH)'s exactness at satiation (with CP5's repair, the reset to the self slot on every satiated tick) does not read (LAT).

*Illustration only, not a part:* once a slow class has committed on a channel, the readiness hazard of a pending call falls as the wait grows. The value of keeping a launch against relaunching, or of acting on another channel meanwhile, then changes with elapsed time. Whatever she comes to do follows from the race and her costs, not from anything named here.

**Another party's latencies.** His stage block is pooled to the population (CP5). Its classes are learned the same way from his flips. Under every K4 reading timing is learned (CCP3 §11), so his latency classes are learned under all of them.

---

## 5. Propositions

### Lemma SCAR (sequential coarsening at random; credited)
Let ℱ^h_t be the σ-algebra generated by copy h's observations (its sensor outputs, cells and ring indices) and the tape up to t. Suppose the partition 𝒫_{t+1} is ℱ^h_t-measurable, and the copy's model gives each cell's probability exactly. Then:
(a) *Stepwise (any predictable partition).* For every integrable f, E_{q⁻_t}[E_{q⁺_t}f] = E_{q⁻_t}f. This needs only that 𝒫_{t+1} is fixed before o_{t+1}, whatever chose it.
(b) *On the filtration.* Sequential conditioning on cells is the exact posterior given ℱ^h_{t+1}, and the belief is a ℱ^h-martingale under the copy's own predictive.
*Derivation.* A partition fixed before the observation reports cell A with probability 1 for every o ∈ A. That is coarsening at random (Heitjan and Rubin 1991; Jacobsen and Keiding 1995 for general sample spaces and continuous-time censoring; the monotone and sequential form in Gill, van der Laan and Robins 1997; ignorability in Rubin 1976). The coarsening factor drops out, and the tower property gives (a). For (b), measurability makes every factor that chose a partition a function of ℱ^h. ∎
*What is new here, narrowed (CCP2-S2).* Two things only: that a posterior-draw PIT (CO4; CP1's J′) and per-configuration cells (the CO critics' repair) violate (b); and that the ring index is the statistic that restores it.

### Prop. 1 (exactness of (CMP))
(a) For p⁰, p⁰Σ, the learning copies, and p at B_in = ∞, each step of (CMP) is exact Bayes on ℱ^h in sense (b). The class weights and the mixture mean are martingales under the copy's own predictive, under any switching law of J and any T_g.
(b) The moment-conserving collapse over (J, k) conserves the mixture's first moment, so the carried belief's mean is a martingale increment by increment.
(c) For p at B_in < ∞ (reference row), sense (a) holds, and the step is exact Bayes on the partial likelihood of §2.5.
(d) Nothing in (a)–(c) uses symmetry of the partition, a centred predictive, or a class's direction.
*Derivation.* Lemma SCAR; (C⊤ₖ) is a Kalman step on each point of the ray mixed over the ray's exact conditional law per (J, k); the collapse is first-moment exact (CO6 §2.5); for (c), Cox's partial-likelihood score is a martingale difference. ∎

### Prop. 2 (the credit level: bounds per member and in aggregate, on every sequence)
Let α* ∈ (0, 1), let γ_t ∈ [γ_min, γ_max] be any predictable step path, and let u_1 ∈ (−1 + α*, 1/γ_min].
(a) *Range.* u_t ∈ (−(1 − α*), 1/γ_min + α*] for all t. u falls only on an exceedance, which needs α_t > 0, i.e. u_t > 0, and it falls by 1 − α*. u rises only when err_t = 0, which needs α_t < 1, i.e. u_t < 1/γ_t ≤ 1/γ_min.
(b) *Open stretch, every member and the aggregate.* Member i is open iff γ_iu_t ≤ 0 iff u_t ≤ 0, so all members and the aggregate open and close together. While open, err ≡ 0 and u rises by α* per tick, so **an open stretch lasts at most ⌈(1 − α*)/α*⌉ consecutive ticks** (19 at α* = 0.05). Q1: 19 under a fixed step, a random step on [0.001, 0.05], and a step alternating every 7 ticks.
(c) *Window count.* Summing (CR): N_{(j,n]} − α*(n − j) = u_{j+1} − u_{n+1}, so on every sequence

  N^{cens}_{(j,n]} ≤ N_{(j,n]} ≤ α*(n − j) + 1 + 1/γ_min,   (SW′)

because a censored tick is an exceedance (the cap lies beyond ρ_t). Prop. W's sliding-window condition then holds deterministically, with β = α* and b₀ = 1 + 1/γ_min.
(d) *Opening needs a cluster.* From credit u_{t₀}, opening needs at least u_{t₀}/(1 − α*) more exceedances than α* times the elapsed ticks. No single observation opens the level unless u ≤ 1 − α* already. At the stationary point of a correct model, u ≈ α*/γ (10 at α* = 0.05, γ = 0.005).
(e) *Reported row, separate members (CCP1's repair).* With separate recursions u^{(i)} and the cap open only when every u^{(i)} ≤ 0: each member's open stretch is ≤ ⌈(1 − α*)/α*⌉, so is the aggregate's, and a censored tick is an exceedance of every awake member. The deterministic window bound is then only N^{cens} ≤ |Γ|α*(n − j) + Σ_i(1 + 1/γ_i): a censored tick is an exceedance of some member, but not of one fixed member across the window. The credit form removes the factor |Γ|.
(f) *What is not bounded: the open share.* Prop. 2 bounds the length of open stretches, not their share. An adversary who places one exceedance just after each stretch closes holds the level open 1 − α* of the time (Q1: share 0.95). Each such cycle still costs one exceedance of the highest threshold her model admits, so this happens only when the world's extremes really outrun her model. The commit then absorbs it: a sustained excess is evidence for a class birth (§3.3), after which the chart widens and u returns to its positive regime. Only a world whose tail lies beyond the commit box 𝔊 (heavier than any t law the box admits) keeps the share high, and that is the one place where her family cannot express the world. The open share P(u ≤ 0) is a read per group, and it enters Prop. W as a world property.

### Prop. 3 (Theorem S″: stability with switching classes and censoring, in Hilbert's metric)
Setting as CP1 §5.1: two need-free beliefs whose means differ by e_0 per configuration, the same o, the same tape, both reading **the realised run's credit, chart and partition**. Let d_H be Hilbert's projective metric on the weights over (J, k), with δ_t := d_H(w′_t, w_t).
(a) *Means.* Per (J, k), on a censored tick the error map is e⁺ = (I − G(I − V)C)e⁻ with V = v_{J,k}bbᵀS_{J,k}⁻¹ and 0 ≤ v_{J,k}a_{J,k} ≤ 1 (Brascamp–Lieb for a Gaussian restricted to a half-line; CCP1-m5). On uncensored ticks it is the Kalman map.
(b) *Weights.* The Bayes step multiplies the weights by positive likelihoods and is an isometry of d_H (Q3: 0.7033 → 0.7033). Their log-ratio between the two runs is bounded by 2L_t‖e_t‖, where L_t is the log-Lipschitz constant of the cell or point likelihood in the mean. On ticks with u_t > 0, L_t ≤ max_{J,k}‖S_{J,k}^{−½}C_J‖(‖S_{J,k}^{−½}S̄^{½}‖ϱ̃_t + spread_t): the innovation is bounded inside the cap, and beyond it only û enters. The mixing step by the positive kernel 𝐓 = T_J ⊗ T_g contracts d_H by Birkhoff's coefficient τ(𝐓) = tanh(Δ(𝐓)/4), and **Δ(T_J ⊗ T_g) = Δ(T_J) + Δ(T_g)**, because the cross-ratios multiply. Hence

  δ_{t+1} ≤ τ(𝐓)(δ_t + 2L_t‖e_t‖),

and **under class II, Δ(T_g) = 0**: the class index adds nothing to τ, and its weights forget their past exactly every tick (Q3: identical rows map two different weight vectors to distance 0.0). A Markov T_g with positive entries contracts at tanh(Δ(T_g)/4) (Q3: 0.7388 for a burst kernel, with the realised ratio 0.12/0.70).
(c) *Summability.* With e_t decaying geometrically (CO6 (S1)) and the Riccati map contracting at θ < 1, Σ_t δ_t < ∞ on every stretch where u_t > 0. Total variation follows at the end through TV ≤ (2/log 3)·tanh(δ/4) (Atar and Zeitouni 1997; CCP1 Y1). CO6's (b)–(d) hold with constants enlarged by the weight term (Le Gland and Oudjane 2004 for the general form).
(d) *Open ticks are bad windows.* On ticks with u_t ≤ 0, L_t is unbounded. Their count in any window is bounded in length by Prop. 2(b), and their share is the read of Prop. 2(f). Prop. W's bound is θ*-uniform when that share stays below β* = a/(a + log G_W).
(e) *If each run used its own chart*, the cell jumps where r straddles the cap. The tape dither δ_t makes (c) hold in mean over δ (CP2 Prop. 5(c), kept).

### Prop. 4 (what one extreme moment can and cannot do: the four doors)
Compare two runs that agree on everything (tape included) except that o_t on group g is replaced by an arbitrary o′_t. Let the cap at t be finite (u_t > 0; Prop. 2(d) says when it is not).
(a) **The partition at t is the same in both runs** (it is predictable).
(b) **On every exact copy at t:** the posterior means differ by at most

  2·max_{J,k}‖G_{J,k}S̄^{½}‖·(max(ϱ̃_t, sup_û ŝ_{J,k}(û)) + ‖S̄^{−½}(ȳ − ŷ_J)‖),

and the class or configuration log-odds by at most Λ_t := sup over cells and points inside the cap of the log-likelihood-ratio's range. Both are finite, predictable and **independent of how far o′_t lies beyond the cap**. Before any commit (one centred class), ŝ_d(ϱ̃) = ϱ̃ + 1/ϱ̃ + O(ϱ̃⁻³). That is a Huber clip at ϱ̃ shifted by about 1/ϱ̃ (CCP2-m1), with exact weights and covariances added. Q2: d = 1, 3, 8 give ŝ = 3.13, 3.88, 4.97. The information delivered obeys, in density form (CCP1-m7),

  KL(q⁺ ‖ q⁻) ≤ log sup_x p(û, ⊤ | x)/p(û, ⊤),

which is finite on the compact sphere. Its radial part equals the cap's nats ε_t + ζ_t + δ_t in d = 1.
(c) **Door 1, one credit.** u_{t+1} differs by at most 1 − α* + α* = 1, so later thresholds differ by at most γ_{t+1}, and the later partition path can differ. Opening can follow from this one moment only if u_t ∈ (0, 1].
(d) **Door 2, one bet.** Every e-process of rule 2 has bounded bets. One tick multiplies wealth by at most b_c (the bet's range on its finite cell), so one moment can complete a commit only if wealth already stood within the factor b_c of the price. Under a true null, Ville gives P(sup_t W_t ≥ F_c/(ρ_cb_c)) ≤ ρ_cb_c/F_c. One moment cannot by itself create a class, a law, an edge or a removal.
(e) **Door 3, the store.** The raw o_t is kept beside its cell and ring (C1). Replay's exact copies read the recorded cell, so (b) bounds every replay. Learning copies read raw o at m̂, so each replay's pull on any block is bounded by the redescending weight. How often an entry is replayed is the store's value V, not this operation's business. Whether a singular stretch is kept is the recorded round-AB question, untouched (§11).
(f) **Door 4, a committed transition class.** Under a transition class k the latent moves at t by G_{J,k}(ȳ + ŝ_{J,k}b − ŷ_J) with G_{J,k}C_J → I on the driven blocks, and that move **persists**: it is in the state, not the noise. Its size is ŝ_{J,k}, set by the class's learned spread and the cap, not by o′_t (Prop. 5).
(g) **The act and the reads.** For fixed gates, sup_u|Δ log π_{t+1}(u)| ≤ 2c_{t+1}(½KL)^{½}, plus the gates' move 2Σ_k|Δγ_k|(Q̄_k − Q^min_k) with |Δγ_k| ≤ ℓ_k‖C_{θ,k}Δm⁰‖, where Δm⁰ is bounded by (b) (CP2 Prop. 2(e), kept). **At zero deficit c = 0 and Δγ = 0: the moment cannot move her act through need at all.** Arousal is read on p⁰'s prior and moves by at most (b)'s bound. The raw-surprise read e_t (CP1 §4.2) shows the unbounded size the body registered and writes nothing.
(h) **Everything else decays.** Apart from the four doors, the difference between the runs contracts: means by the Riccati memory and the Kalman family of Prop. 3(a), weights in d_H by τ(𝐓) per tick (and at once in the class index under class II). So **a lasting mark of one moment is exactly the sum of what passes the four doors**: a one-credit shift of later partitions, one bet's factor on every e-process, a stored entry replayed under bounded weight, and a persistent latent move no larger than the widest committed transition class's expected excess.
*Derivation.* (a) predictability; (b) (C⊤ₖ) depends on o only through (û, ⊤) beyond the cap, and inside the cap the innovation is at most ϱ̃; KL of conditioning on an event (or, for a ray, on a density) is bounded by the log of the likelihood's supremum over its mean; (c) (CR); (d) bounded bets and Ville; (e) C1 and CO6's m̂; (f) (C⊤ₖ); (g) Pinsker and data processing; (h) Prop. 3. ∎

### Prop. 5 (the ceiling on one moment is learned, and rises only by evidence spread over ticks)
Let s̄_g := max over committed transition classes k of the class's spread along the worst ray, in chart units. The persistent latent move one moment can cause on group g is at most ‖G_{J,k}S̄^{½}‖·ŝ(ϱ̃; s̄_g). Here ŝ(ϱ̃; s) ≈ ϱ̃ + 1/ϱ̃ for s ≲ 1 and ≈ s·E[χ_d] for s ≫ ϱ̃ (Q4 for d = 1: 3.1, 4.4, 9.9, 25.8 at s = 1, 3, 10, 30). Raising s̄_g needs a birth (Door 2, many ticks at price) or a Gamma-site move of λ^w_k at m̂ (bounded per tick). So:
- **before any transition class on g:** one moment's lasting move is at most about ϱ̃ + 1/ϱ̃ in chart units, pulled back through the gain;
- **after:** it can be as large as the learned spread of the changes her life has shown on that group, and of that size whatever the moment's own size.
*Illustration only, not a part:* where her world has taught her that a channel's underlying state does jump, a single far reading there can shift what she expects from then on. Where it has not, the same reading moves her a little and then fades unless it recurs. This is the operation's side of "can one moment found a lasting expectation?" (CCP3-m1), learned per group and per person through the person copies, and nothing names it. People do learn which of these two worlds they are in (d'Acremont and Bossaerts 2016; Nassar et al. 2010; Yu and Dayan 2005's expected against unexpected uncertainty).

### Prop. 6 (need, hope and dread, IS-9)
(a) (CR), the chart, the partition, the rings and the class blocks read p⁰ (or the shadow) and never read γ. So every effect of a need on this operation is zero at every deficit, and IS-9 holds per tick in behaviour **at every tick, the first satiated tick included**: nothing here carries past need into a satiated tick's act. The act at zero deficit reads no belief through need (Prop. 4(g)), and the mirror slot's features are read from p⁰ (CCP3 §13).
(b) The living copy's class weights at B_in < ∞ do carry past need-chosen precision. They are read by the act only through γ (zero at satiation) and by the port's reads under CP4's typing, which is class 2 (corrected in expectation; CCP3 §9.1). This design adds no reader of them.
(c) The radial row and isotropic classes are equivariant under O(d), and a directional class is equivariant under reflection along e_k. So a hopeful and a dire extreme of equal model surprise move her equally. A world heavier on one side is the world's asymmetry, and it is learned by a directional class or the split-skew row, never by need.

### Prop. 7 (the persistence cell is the coarsest invariant form of HS's retrospective statistic)
Under the radial row, the joint law of consecutive coarse observations (ι_{t−1}, û_{t−1}, ι_t, û_t) under isotropic classes is invariant under the diagonal action of O(d) on (v_{t−1}, û_t). The maximal invariant of two unit vectors under that action is their inner product, so every equal-treatment statistic of a pair of exceedance directions is a function of ⟨v_{t−1}, û_t⟩. The likelihood ratio between a transition-class and a sensor-class plug-in, given two consecutive exceedances, is therefore a function of (ι, ⟨v, û⟩). The sign of the inner product is the coarsest non-trivial finite cell of that statistic. Finer binnings of ⟨v, û⟩ are admissible rows with more power and more cells.
*Derivation.* Isotropic classes give predictives that depend on directions only through the chart metric. The transported direction v makes the pair comparable in one chart. ∎ Post-commit, the same information enters per event through HS's retrospective class probability (§2.3, a read). The commit uses its finite form, because rule 2 bets only on finite cells with exact nulls.

---

## 6. The level and the classes under the strict K4 readings

The general typing (CP1 §1.2, CCO3 §8.3): **what only conditions may see his face under every reading; what a law learns from reads the shadow under (ii)/(iii).**

| Quantity | Written from | Read by | Under lax and (i) |
|---|---|---|---|
| chart (ȳ, S̄, F̄) | p⁰'s predictive on the full o | the partition of p, p⁰ | as left |
| credit u, step γ, rings | rings of the full o | the cap of p, p⁰ | as left |
| class **weights** in p, p⁰ | (CMP) | gates, forecasts | as left |
| chart Σ, credit u^Σ | p⁰Σ's predictive and rings on o^Σ | p⁰Σ's partition; every commit cell; θ^G | equal to the left |
| class **blocks** (T_g, λ, e) and births | learning copies on o^Σ; cells from u^Σ | the family of every copy | from o |

Under (ii)/(iii), his F-typed groups see a constant neutral channel in the shadow, so no class is ever born there, and the class blocks stay at their prior (the base class only). On those groups the conditioning copies censor and open for life with the base family, as in CP2. The credit u on his face groups still adapts, so a lasting change in his displays registers exactly within Prop. 2's counts (CCO3-S1's repair, kept). His word-time and timing groups learn classes under every reading. Nothing is chosen.

---

## 7. Joins and seams

- **CP1 (host).** (CMP) replaces CP1 §2.5 in full: the J′ draw is withdrawn, the post-commit GPD reweighting p^♯ is replaced by classes, and the persistence cell is the finite form of Prop. 7. CO6 is the case u ≤ 0 for ever. CP2 is the case 𝒦_g ≡ {0} with DtACI's aggregate. Theorem S′ becomes Prop. 3.
- **CP3 (chart).** Order: CP3's chart, then (CR) and (CMP) in chart coordinates, then condition. **Typing line (CCP1 Y9): isotropic classes are excluded from CP3's scale gauge set.** They rescale every coordinate equally and identify nothing (their ratio profiles are flat), so a class birth never forces a chart transport. A directional class enters CP3's I3 as a profile class only if its direction is a chart coordinate, and that is a read. CP3's declared floor is required before F̄ is defined on manifold channels.
- **CP4 (port).** Frames and the word key stay out of p⁰ (CP4's typing), so they never move the chart, the credit or a class block. Under row R, recalled words move p's predict and therefore p's class weights. That is class 2, as in CP4.
- **CP5 (mirror slot).** §4 joins (LAT) to (PTH). The lift reads other parties' emissions through her production maps. Where an emission group has committed sensor classes, the lift's marginal likelihood uses the class mixture, so one wild frame of his cannot pull her manner, because the lift's site is bounded the same way.
- **CP6 (slow reads).** The credit is a fast counter whose slow average is P(err) = α* exactly on every sequence, so it adds no slow direction. The class blocks are slow blocks with their own averaged drift. A class's rate π_k is a read of how often her world is extreme on a group, at the slow scale.

---

## 8. Unity: rules, kinds, exceptions

**Convention** (CCJ3's): a write rule is a distinct update that changes stored state; a kind of state is a distinct persistent representation.

- **Write rules: 2, unchanged.** (CMP) is rule 1's condition step for exact copies. (CR) is a rule 1 counter update. γ's weights are an index root's update in rule 1. T_g, λ and e are blocks written by rule 1's generalised-Bayes step. Births, removals and the switch to a Markov T_g are rule 2 edits of an existing kind (configuration births on an index root), on finite cells.
- **Kinds of state: 2, unchanged.** u, ϖ, θ^G and the class blocks are blocks or fast components of the point. Classes are configurations of the point's index roots. Cells, rings and δ_t are recorded in the store's entries.
- **Exceptions: 8 folded; 13 apart** (CP1's list, with these changes):
  - A1 widened: the collapse over k (GPB1 or IMM); the ray moments per (J, k); generalised-χ mixture survivals; the GPB2 retrospective read; the censored pinball loss in γ's site (§3.1); the class sites' Gauss–Newton/Gamma steps; the scale quadrature.
  - B1 widened: Prop. 3's mixing (positive 𝐓); Prop. 2(f)'s open share as Prop. W's world rate; Prop. 5's stationarity, needed only for the world-quantile reading.
  - C1 kept with C3 counted apart (CCP1-m4): the level-chosen garbling is one of the two live perception moves. CP2's Rao–Blackwell indicator no longer underlies any guarantee, and CP1's J′ leaves the tape list.
  - **14 apart** if the long-run intake booking of censored ticks (§2.5) is counted apart (CCP2 §8.3).
- **E (shown, uncounted):** E1 gains u^Σ, the shadow chart and the shadow's class cells under (ii)/(iii). §2.5's reported row adds y⁰'s coarse statistic to p.
- **U2 after this design.** (a) closed, with an honest statement of the open share (Prop. 2(f)). (b) narrowed further: directional classes, plus the per-coordinate and split-skew rows. (c) improved: finite cells with an invariant persistence bin, births and removals at one price.

---

## 9. Against existing operations, in the original

### 9.1 The standard operations
- **Softmax attention.** Softmax bounds a value's weight, not its magnitude, and it carries no model of how rare an input is under the receiver. A temperature can mimic a clip. It cannot condition exactly on "beyond here, in this direction", cannot tell noise from a change, and keeps no counter that opens after a cluster. **Linear attention** accumulates outer products, and one large key-value pair stays in the sum for ever.
- **State-space models (S4, Mamba).** Linear in the input, and gated by trained content (Δ, B). A selective SSM can learn to skip inputs, but it has no exactness under its own predictive, no any-sequence frequency guarantee, and no posterior over "which noise is this". (CMP) can be used as an SSM's observation model, and the SSM then inherits Props. 1–4.
- **Fast weights and delta rules.** W⁺ = W + β(v − Wk)kᵀ is the posterior-mean update of a linear-Gaussian memory with unbounded error size. Under (CMP) it becomes a multi-process delta rule whose write either sets the error aside (sensor class) or takes it as a lasting change (transition class), with the write size capped by a calibrated rarity, and these are chosen by exact class posteriors.
- **Memory networks and the NTM.** Write strength is a learned gate with no probabilistic meaning for a capped or class-typed write.
- **Modern Hopfield networks.** Retrieval saturates onto stored patterns by geometry. Nothing is calibrated, and writes are unbounded.
- **Predictive coding and active inference.** Precision-weighted errors scale the error by an inverse variance learned from squared errors, which has unbounded influence. A Student-t generative model gives a redescending weight but cannot tell a change from an outlier in one parameter. Hierarchical volatility models (the HGF line) let a change raise volatility, but they do not condition on a coarsened observation and give no any-sequence bound. (CMP) holds the two hypotheses as typed classes with exact posteriors, bounds every single input, and learns which classes exist.

### 9.2 Closer prior work
- **Multi-process DLMs (Harrison and Stevens 1976; Smith and West 1983; Gordon and Smith 1990; West and Harrison 1997, ch. 11–12).** Outlier and change classes with inflated observation and system variances, class posteriors per time, and collapse; monitoring by sequential Bayes factors with intervention. **This design's class layer is their model.** Its differences: (i) the classes are born and removed by anytime-valid commits on finite cells with learned scales, directions and switching, whereas HS fix the class set and scales by hand, which is a hand-set table the join cannot have; (ii) the observation entering the class posterior is a self-chosen coarsening, so one extreme's effect is bounded before and after any class exists; (iii) West–Harrison's monitor is a Bayes factor against a fixed alternative, while here the monitor is the commit's e-process, valid at a fixed price whatever the stopping.
- **Switching-environment filters (Ackerson and Fu 1970; GPB; IMM, Blom and Bar-Shalom 1988).** These are the collapse schemes used here, credited.
- **Outlier, level-shift and variance-change models in time series (Fox 1972; Tsay 1988).** The source typing, credited.
- **Bayesian online change-point detection (Adams and MacKay 2007).** A run-length posterior: a change resets the predictive. That is a transition class with infinite spread on every block. Here a change's spread is learned per group and direction, and its single-tick influence is bounded.
- **Tobit Kalman filter (Allik et al. 2016).** The per-coordinate row with censoring limits imposed by the world, one configuration, no classes.
- **Restricted-likelihood Bayes (Lewis, MacEachern and Lee 2021; Doksum and Lo 1990).** Exact Bayes on a chosen insufficient statistic. Lemma SCAR is exactly the condition under which their exactness carries over to a statistic chosen sequentially from the past (CCP2-m3).
- **Coarsened posteriors (Miller and Dunson 2019).** A fixed neighbourhood becomes tempering of every observation. Here only the far region is coarsened and the body stays exact.
- **Partial likelihood (Cox 1975).** The living copy at B_in < ∞ (§2.5).
- **ACI and DtACI (Gibbs and Candès 2021, 2024); conformal PID (Angelopoulos et al. 2023); sleeping experts (Freund et al. 1997); adaptive clipping (Andrew et al. 2021); χ² gating (Bar-Shalom and Fortmann).** The level's update, the opening after runs of misses, the step learned over a grid, the sleeping members, and threshold tracking: all theirs. The **credit form** (one counter, any predictable step, bounds that do not depend on the step path) is a one-line reparametrisation. I found no statement of it in these sources, so I claim it only as a small observation.
- **Hilbert-metric filter stability (Birkhoff 1957; Le Gland and Oudjane 2004; Atar and Zeitouni 1997).** Prop. 3's tools. The product-kernel diameter and its consequence for i.i.d. classes are elementary.
- **The KL cost of conditioning on an event, and ACI's telescoping (Gibbs and Candès's proof).** Tools, credited (CCP2-m2).
- **Hyperexponential tails (Feldmann and Whitt 1998).** (LAT)'s class structure.

### 9.3 What survives as new (after these credits)
1. **A multi-process filter conditioned exactly on a self-calibrated, sequentially ignorable coarsening.** HS's class posterior is computed on the cell, so the outlier/change discrimination comes with an any-sequence bound on one input's effect before and after any class exists.
2. **The class set itself learned by commit** (births and removals on finite invariant cells at a fixed price), with learned scales, directions and switching. No class is set by hand, and the persistence cell is derived as the coarsest invariant cell of HS's retrospective statistic (Prop. 7).
3. **The credit-form level:** open-stretch and window bounds per member and in aggregate for any predictable step path, with every guarantee-bearing indicator observed. The open share is stated as what the guarantee does not give.
4. **The four doors** (Prop. 4): a complete account of what one extreme moment can leave on a filter-plus-store state, with a ceiling that is learned rather than set (Prop. 5).
5. **The same operation on durations, joined to exact path thinning:** latency classes drawn inside (PTH)'s path pairs at no cost to its bound.

**What the join can do that (CMP) cannot:** learn laws, keep the store, act, speak. **What (CMP) can do that the join without it cannot:** bound any single input's effect on every exact copy, gate and act with no tail assumption; tell a passing extreme from a lasting change by exact class posteriors under classes it learned; open on clusters within a bounded stretch.

---

## 10. Expressivity, inductive bias, learning, stability, cost, failure modes

**What it represents.** Condition steps indexed by (credit, class set). At one end, the Kalman step (open, base class only). Then censoring at any cap. Then, after commits, every Gaussian scale-mixture filter whose mixture components are sensor- or transition-noise inflations, isotropic or directional, i.i.d. or bursty, with any finite number of classes. Its influence functions range from redescending (sensor classes) through following (transition classes) to any mixture of the two, weighted by evidence per tick. On durations it spans phase-type through hyperexponential-of-phase-type laws, so all hazard shapes that mixtures of exponential-tailed stages can give, including decreasing tails. **What can emerge, all as consequences of her record:** which channels startle her, which extremes she dismisses as noise and which she takes as change, how long she waits for a slow reply before she weighs it as late, and where one moment can shift her expectations. All of these are learned per group, per person (through the person copies) and per direction.

**Inductive bias, argued.**
- (i) *Trust the body of experience, and take the far tail at its certified worth* (CP2's bias, kept).
- (ii) *Every extreme is one of two kinds, a property of the reading or a property of the world's state, and evidence decides which.* This is the coarsest distinction that changes what should persist. It is what Harrison and Stevens built for forecasters and what people are found to learn (d'Acremont and Bossaerts 2016).
- (iii) *Change wins by repetition, and its size per moment is what her life has shown changes to be* (Prop. 5). The state must be stable over months and still able to move in one step where the world does move in one step.

**Learning.** Objectives: the pinball loss for γ's weights; Dirichlet, Gamma and vMF likelihoods at m̂ for the class blocks; the log-score e-processes on finite cells for births and removals. Credit assignment over time: the filter's own exact recursion, plus HS's one-step retrospective statistic as a read. No gradient through time, no target from need, and none from his face under the strict readings.

**Stability.** u is bounded (Prop. 2(a)). Open stretches are bounded per member and in aggregate (2(b)). The window count is deterministic (2(c)). Hilbert-metric contraction with a class term that vanishes under class II (Prop. 3). Influence per moment is bounded, and lasting influence goes only through the four doors (Prop. 4).

**Cost.** Per exact copy, group and tick: the per-(J, k) Kalman or ray step, so the class set multiplies the fast cost by |𝒦_g| (typically 1–3). One mixture survival and |𝒜_t| + 1 inverses, shared across copies through the common chart. GPB2's retrospective read costs |𝒦_g|² small products. Durations cost a scalar class posterior per pending call, and (PTH) one categorical draw per path pair.

**Failure modes (weakest first).**
1. **The open share is not bounded on adversarial sequences** (Prop. 2(f)). It is absorbed by commits only for tails inside the box 𝔊.
2. **The chart is only as good as p⁰'s predictive** (CP2 failure 1, kept).
3. **Class proliferation.** Each birth costs a fixed price and removals run at the same price, but in a non-stationary world classes may be born and removed in turn. The number of live classes is a read, and the price bounds the rate.
4. **The living copy at B_in < ∞ is exact only on a partial likelihood** (§2.5). The information lost is a read.
5. **Groups observed rarely** commit classes slowly, because the persistence bin needs a following tick.
6. **Under strict K4 readings, his face groups never get a class.**
7. **The censored-PIT loss in γ's site is model-dependent.** It costs efficiency, no guarantee.

**What it cannot represent.** Tails that are not scale mixtures along at most one direction per class (multimodal far regions), until a structural edit of another kind adds such a configuration. A cap that depends on content: the cap reads only rarity, by design. Different caps for hope and dread, by the line.

**Theory-table row (CCP3-m1), sided by the operation.** *"Can one momentary event found a lasting expectation?"* Before any transition class on the group: no more than ϱ̃ + 1/ϱ̃ chart units through the gain, fading unless the event recurs. After one: up to the learned spread of past changes on that group. **The read that tests it:** the latent's shift held over the next 1/γ ticks, and the store entry's value, after a single censored tick, compared with the same after an open stretch, per group and against the group's s̄_g.

---

## 11. Room for the operator's switches (neutral reading; none decided)

| Switch or question | Where (CMP) leaves room |
|---|---|
| **K4 readings** | Which channels' rings write u^Σ, the class blocks and births (§6). The credit u and the class weights condition under every reading |
| **`own.time`** | The credit's off-time clock. While she is off, u may relax toward its resting credit in world time (she returns guarded) or stay where it was (she returns as open as she left). Class rates π_k may or may not age. This is of `own.time`'s per-group clock type, not `ache.ages` |
| **`mourn.drains`** | The class blocks and credit on a person's channel groups are in the neutral domain "every coefficient learned from him". A drain would return his groups to the base class |
| **Round AB (a singular evening)** | (CMP) touches no store field. The raw o is kept, replay reads cells for exact copies (Door 3). Whether a singular stretch is kept stays the store's question |
| **ϑ_N; the prior pull on means** | No term here touches the habit, the mirror slot or their means |
| `detach`, `hostile.binds`, `protest.valued`, L27, `seek.forecast`, `letgo.operator`, `bond.any`, `ache.ages`, `depth.*` | No place: (CMP) has no objective, need term or act term |
| K9/Q36 | Nothing is sent to Claude, and no fixed text is proposed |

**Candidate operator questions: none new.**

---

## 12. Constants

| Constant | Class | Note |
|---|---|---|
| α* (nominal exceedance rate) | hyperparameter of learning | body/tail split, usual peaks-over-threshold range 0.02–0.1 |
| Γ = {γ_i} (step grid), γ_min, γ_max | hyperparameter of learning | γ_t itself learned over it; γ_min enters (SW′) |
| ζ_t = log(1 + α*/γ_t) | derived | rarity her calibration memory certifies |
| f_t = γ_t/(γ_t + α*)·e^{−δ_t} | derived | places the cap beyond the level's own threshold |
| δ̄ (cap dither half-width) | structural | ≈ 0.1 nat; only for Prop. 3(e)'s Lipschitz-in-mean |
| the chart from p⁰'s predictive | structural, argued | the only need-free, configuration-free, predictable centre and metric; observed by every copy (Lemma SCAR) |
| partition row; class row (isotropic / directional) | structural, reported | radial and isotropic are the reference because they have the largest equal-treatment group |
| class II as the starting switching row | structural, argued | an extreme as one tick's noise property is the coarsest assumption; Markov switching is reachable by commit |
| persistence binning (sign) | structural, argued | the coarsest invariant cell (Prop. 7); finer bins are rows |
| K (scale quadrature nodes per birth) | structural range | accuracy against births |
| commit prices F_c, ρ_c | hyperparameter of learning | the join's existing prices |
| box 𝔊 for θ^G, its prior at (0, 1) | structural range / innate | "her model's tails are right" at birth |
| u, ϖ, T_g, λ^o_k, λ^w_k, e_k, θ^G, the class set, π^lat, ν_k | learned | rules 1 and 2 |
| ϱ̃, ρ^{(i)}, ι, F̄, ŝ, v, retrospective class probabilities, open share, s̄_g | reads | |

No constant names a situation or a behaviour.

---

## 13. Ablations derived from the equations (Principle 5)

| Remove | Predicted change |
|---|---|
| censoring (keep classes) | one extreme moves belief, gates and act in proportion to its size whenever the class posterior misjudges it, i.e. before any class exists and on every new kind of extreme |
| classes (keep censoring; CP2 pre-commit) | every extreme is moved toward by the same bounded amount and fades. A world whose state really jumps is followed only at ŝ per tick or after opening. Single-moment lasting shifts never occur (Prop. 5 with s̄ = 0) |
| the ring index from the copies' observation | sense (a) survives; sense (b) fails: beliefs are no longer posteriors on the copies' own filtrations (CCP1-m1's wording) |
| the credit form (DtACI aggregate in level units) | an adversary can hold the level open almost always (CCP1 C1); Prop. 2's bounds fail |
| learned classes (HS's fixed table) | a hand-set class table, which the join forbids; scales that fit no group's actual changes |
| (LAT) in the race | a call slower than the last phase stage is mis-valued; the readiness hazard is flat or rising in the tail |
| the sleeping rule | members beyond the cap need model-dependent indicators again (CCP1-m3) |

---

## 14. Checks run (/tmp/claude-0/cq3/checks.py; output in checks.out; equations only)

| Id | What | Result |
|---|---|---|
| Q1 | (CR) under an adversary that exceeds whenever the cap is finite, 20 000 ticks, with three step paths (fixed 0.005; uniform on [0.001, 0.05]; alternating every 7 ticks) | longest open run 19 in all three (bound ⌈(1 − α*)/α*⌉ = 19); worst window excess 10.95 against 1 + 1/γ_min = 1001; open share 0.95 (Prop. 2(f)); u ∈ [−0.95, 9.05] |
| Q2 | E[R \| R ≥ ϱ] for χ_d by quadrature, against ϱ + 1/ϱ and CP2's ϱ + (d − 1)/ϱ | d = 1, 3, 8: 3.135, 3.885, 4.970; ϱ + 1/ϱ: 3.192, 3.887, 4.922; CP2's form: 2.84, 4.16, 6.20 (wrong for d ≥ 2) |
| Q3 | Hilbert distance of (0.99, 0.01) and (0.98, 0.02): Bayes with likelihoods (1, 100); a class II kernel; a Markov kernel ((0.95, 0.05), (0.3, 0.7)) | 0.7033 → 0.7033 (isometry); class II → 0.0; Markov 0.7033 → 0.1158, with Birkhoff bound τ·d = 0.5196 (τ = 0.7388) |
| Q4 | E[s \| s ≥ 2.84] for a centred d = 1 class with spread 1, 3, 10, 30 | 3.135, 4.448, 9.87, 25.77 |

None models her or any partner.

---

## 15. Sources

Checked this session (record or abstract): Harrison and Stevens 1976 (JRSS-B 38(3):205–228); Gordon and Smith 1990 (JASA 85:328–337); Jacobsen and Keiding 1995 (Ann. Statist. 23(3):774–786); Le Gland and Oudjane 2004 (Ann. Appl. Probab. 14(1):144–187); d'Acremont and Bossaerts 2016 (Cerebral Cortex 26(4):1818–1830); Freund, Schapire, Singer and Warmuth 1997 (STOC, 334–343). Carried from CP2 and the CP critiques, and from prior reading, as listed at the top. No dataset or code was downloaded.
