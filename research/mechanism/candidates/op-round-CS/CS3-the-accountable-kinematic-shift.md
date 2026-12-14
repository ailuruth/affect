# CS3: The accountable kinematic shift. What a signal literally says reaches her belief as a factor on the configurations of her fast layer (Pearl's virtual evidence, in Field's form) plus a shift inside each configuration, and every such factor is split once, by the generalised reflection principle, into a **drift** (what the stream of such signals does on average in this context, which no observation could do) and an **innovation** (a Bayes-plausible conditioning from the drifted belief). Each part is routed by its **draw set**: a part that no need-tilted draw of hers produced enters an exact living copy, at every order and inside the simplex, and her act reads it; a part that a need-tilted draw produced enters a first-order tangent of that copy, weighted once by its ratio, and only her living reads read it. The innovation earns strength by anticipating what follows (the predictive site); the drift keeps its prior reach and is demoted only by an e-process that the world refutes its direction. Regulation survives as the drift; IS-9 holds per need and per path in the act; nothing is added: 2 write rules, 2 kinds of state

Designer CS3, round CS (deepening; full pace), 2026-12-14. Slot (00-brief.md, CS3 row): *deepens CR5. Reinterpretation that regulates. The kinematic tangent at second order; IS-9 per need in the act; strength demoted only when a reinterpretation misleads, so its regulating role survives; when a stream of shifts is a garbling and when it is drift; credit to the round-CQ repair it builds on.*

**Read (binding).** Round CS's 00-brief.md; problem-core-operation.md; brief.md (Goal, Long-term goal, Principles 1–10); problem-internal-state-v2.md (the IS-9 constraints carried); constraints.md §1–3 (K4, K4b, K9, K10, K12, K13); report.md (the summary after round CR, Report 94, the open-questions list with its context notes). Round CR: CR6 (the host) §§0–2, 5–6, 9; CR5 in full (the design this slot deepens); critic-CCR1.md (§§2, 7, 9–11), critic-CCR2.md (§§1, 6, 10), critic-CCR3.md (§§1, 6–10, 12–14), including each critic's CS slots.

**Primary sources checked this session.**
- Grünwald, P. D., *The e-posterior*, Phil. Trans. R. Soc. A 381(2247), 2023, doi 10.1098/rsta.2022.0146 (record and abstract; arXiv 2301.01335): an e-value-based analogue of a posterior whose risk bounds stay valid under a poor prior and become loose rather than wrong.
- Waudby-Smith, I. and Ramdas, A., *Estimating means of bounded random variables by betting*, JRSS-B 86(1), 2024 (record and abstract; arXiv 2010.09686): time-uniform confidence sequences for bounded means from composite nonnegative martingales built by betting and mixtures.
- Uusberg, A., Taxer, J. L., Yih, J., Uusberg, H. and Gross, J. J., *Reappraising reappraisal*, Emotion Review 11(4):267–282, 2019, doi 10.1177/1754073919862617 (record): reappraisal decomposed along appraisal theory's components.

**Prior reading, not re-checked.** As listed and checked in CR5 (Jeffrey 1965; Field 1978; Diaconis and Zabell 1982; Wagner 2002; Bradley 2005; Huttegger 2024, Theorems 1–3; Jacobs 2019; Pearl 1988; Chan and Darwiche 2005; Williams 1980; Kamenica and Gentzkow 2011). Ville 1939 (the maximal inequality for nonnegative supermartingales); Shafer and Vovk 2019 and Shafer 2021 (testing by betting); Doob's decomposition; von Neumann 1951 (rejection sampling); Rao–Blackwell; Precup, Sutton and Singh 2000 (per-decision importance sampling); Birkhoff 1957, Atar and Zeitouni 1997 (Hilbert's metric for filters); Gross 1998; Gross and John 2003 (habitual reappraisal as an individual difference).

**No validation was run.** No her, no partner, no gate, no benchmark. Nine identity checks (S1–S7, S5b, §10) in /tmp/claude-0/cs3/check.py, output in check.out: closed forms against exact enumeration on fixed random numbers. None models her.

**Independence.** I read no other round-CS design.

---

## 0. The operation in one paragraph

**Where the join stands (credit first).** Her fast layer is a conditional-Gaussian mixture: configuration weights w_J and, per configuration, N(m_J, P_J). CQ4 carried what is literally said as a tangent inside each configuration (the Adams part). **The log-weight tangent** δℓ, propagated by the derivative of the normalised Bayes step (an isometry of Hilbert's metric) and of the IMM mixing (a Birkhoff contraction), read by no base, gate or site, **is round CQ's critics' repair**: critic-CCQ2.md §5 (CQ4-S1(a)) and critic-CCQ3.md check X4. CR6 carries it as δlw_J, fed only through the Adams→Jeffrey coupling. CR5 added the **direct Field-form injection** on configuration weights, Prop. G (superconditioning; a stream is a garbling iff Bayes-plausible) and the betting site. CR6 is CR5's row λ^J = 0 (CCR1 m3). CR5's Field factor **is Pearl's virtual evidence** (Chan and Darwiche 2005; CCR2 R3, m1): "Jeffrey part" names the target (configuration weights), not Jeffrey's state-based rule.

**What this design does with it.** Three changes, each forced by an objection, and one operation results.

1. **Split every factor once into drift and innovation (the generalised reflection principle as a decomposition).** For a recalled signal σ with mixture-calibrated factor r_σ,J = β_σ,J / E_{w⁰}β_σ and arrival law 𝔓_σ (how such signals arrive in this context, read need-free):

  r̄_σ,J = E_{f∼𝔓_σ}[r_J(f)],  D_σ,J = r̄_σ,J − 1 (drift),  M̃_σ,J = r_σ,J / r̄_σ,J − 1 (innovation),  r_σ = (1 + D_σ)(1 + M̃_σ).   (DS)

   E_𝔓[M̃_J] = 0 for every J, so the innovation is exactly a conditioning on a virtual event from the drifted belief w^D = w ∘ r̄ (Prop. D; Huttegger Th. 2). The drift is the part no observation could produce on average.

2. **Route each part by its draw set, not by its producer.** Each part of each signal has a dependency set of production draws: 𝔇^D(σ) for the drift (the draws that decided *whether and when* such a signal arose) and 𝔇(σ) ⊇ 𝔇^D(σ) for the innovation (also the draws that chose *what* was said). A part whose set is empty (another party's signal; the drift and content of Claude's need-free calibrated drafts at a call no act of hers triggered) enters an **exact living copy** p^∅ multiplicatively, at every order and inside the simplex. A part whose set is not empty enters a **first-order tangent κ of p^∅**, weighted by its ratio once. Her act reads p^∅. Her living reads read p^∅ ⊕ κ. This contains CR6's act-source clause (it is the clause with "other party" replaced by "empty draw set", which is what Prop. Tri actually uses) and CCR3's m2.

3. **Hold each part to the accountability that fits its shape.** The innovation is information-shaped (a garbling), so it earns strength only by anticipating what follows: CR5's betting site, restricted to it. The drift is not information-shaped by construction, so the predictive site would charge it for existing. It acts at the prior mean of the same spike-and-slab prior and is **demoted only by an e-process for "its direction is refuted by what follows"** (Prop. R): regulation survives unless it misleads.

**What follows.**
- **Regulates, in behaviour, per path, need-free.** The drift of Claude's need-free reading at calls triggered by the world reaches her act through p^∅ (Prop. Tri★). What need chose that she say never reaches her act except through the world (Prop. Tri, unchanged).
- **Second order and beyond, exactly where it can be.** Empty-draw-set parts are carried exactly (every order, simplex-exact, commutative). Cross terms between them and her own tangent are exact. Her own words' self-interactions beyond first order cannot be carried exactly by any fixed-size recursive state once signals are recalled again (Prop. O). That is the honest frontier, with a reported admission row that crosses it at a stated cost (Prop. A).
- **Garbling against drift, as a read with a confidence sequence over her life** (§4.6).

**Count:** 0 write rules and 0 kinds of state added. p^∅ is a fast copy of p's kind, κ a component of it (the linearised copy), the strengths and e-process products are blocks of 𝒬⁺, the compensators are reads. **2 write rules, 2 kinds of state; 8 exceptions folded, 14 apart** (§8).

---

## 0.1 Objection ledger: every objection raised against CR5

| Critic, objection | Disposition | Where |
|---|---|---|
| **CCR1 S1, CCR3 S2** (serious): per-need IS-9 fails in the act; the act reads her own ratio-weighted injections while another need is open (E6: 0.675 against 0.470; Y3: 0.3775 against 0.2227 per path) | **Repaired exactly.** The act reads p^∅ only, whose inputs have empty draw sets (ratio identically 1), plus p⁰'s features and present γ. This is CR6's act-source clause generalised from "other party" to "empty draw set". The (ΛW) residual is gone; Theorem E″ is exact on every route | §3.4, Theorem E″, Prop. Tri★ |
| **CCR2 S2** (serious): CR5 contradicts CR6 on what the act may read | **Settled for CR6.** The reference never lets a ratio-weighted part reach the act | §3.4 |
| **CCR2 S1** (serious): the log-weight tangent and its Hilbert-metric stability are the round-CQ critics' repair, uncredited | **Credited** (§0, §1). What is new here is stated narrowly in §6 | §0, §1, §6 |
| **CCR3 S1** (serious): λ^J is accountable only to prediction and acts at its posterior median, so a regulating reinterpretation acts at 0 for life | **Repaired, sharpened.** The predictive site charges any reinterpretation that does not anticipate evidence a Jensen variance cost of ½λ²Var X per tick (Prop. R(c)). The Doob split puts all non-informational content of a stream in the drift (Prop. D(c)). The drift acts at the prior mean (1 − π₀)/2 and is demoted only by the e-process W⁻ (Ville: it survives a life with probability ≥ 1 − 1/a unless the world refutes it). CR5's position is the reported row "drift on the predictive site" | §3.6, Prop. R |
| CCR1 m1: the betting site needs 1 + λX > 0 | Predictable cap λ ≤ (1 − ε)/X̄_t on every betting site; W⁻ uses ν_k ≤ (1 − ε)/X̄_t | §3.6 |
| CCR1 m2: order-free only within a tick | Restated: factors are formed at p⁰ and multiply (Field), so the order of injection within a tick never matters. Across ticks, the state depends on order only through the base's dynamics between injection times | Prop. C′ |
| CCR1 m3: CR6 is the λ^J = 0 row | Stated (§0) | §0 |
| CCR2 m1: the Field form is Pearl's virtual evidence | Stated (§0, §6) | §0 |
| CCR2 m2, CCR3 m2: first order with a clip; large reappraisals leave the simplex | **Repaired for every empty-draw-set part:** p^∅ is exact and the product factor (DS) is positive on [0, 1]² (S5b). For her own tangent, ranged reads keep A1's clip, and Prop. O says why that is the limit | §3.3, Prop. O |
| CCR3 m1: what comes to mind is out of reach | Reported row (G∅): recall gates read p^∅ for empty-draw-set shifts only; costs commutativity for those signals, keeps every need bound | §7 |
| CCR1 slot: the drift read d_t from her record; literal proposals of splits to the commit; identification of λ^J against λ^A | §4.6 (drift read with a betting confidence sequence); §7 (proposals row); Prop. I | |
| CCR3 slot: Prop. Tri in Jeffrey coordinates; Claude's need-free drafts as empty-draw-set signals | Prop. Tri★; §3.2 | |
| CCR2 slot: which reappraisal findings the tangents can and cannot express | §5.1 | |

---

## 1. What this builds on, and the one idea added

| From | What is taken | Credit |
|---|---|---|
| CQ4 | the Adams tangent τ = (δm_J, δP_J), literal beliefs at p⁰, once-per-draw ratios, (Lλ²) | CQ4 |
| CCQ2 §5 (CQ4-S1(a)), CCQ3 X4 | the log-weight tangent, propagated by the normalised Bayes step's derivative (isometry of Hilbert's metric) and the mixing derivative (Birkhoff contraction) | round CQ's critics |
| CR6 | the host; δlw_J; the act-source clause; Prop. Tri; Lemma Z (bounded thinning estimators); the calibrated need-free drafts on Claude's wire | CR6 |
| CR5 | Field-form injection on configuration weights; Prop. K (Jeffrey ⊕ Adams complete and orthogonal); Prop. G (superconditioning); the betting site with martingale payoff | CR5 |
| Pearl 1988; Chan and Darwiche 2005 | the factor is virtual evidence | |

**The one idea added.** The generalised reflection principle (Huttegger Th. 2) is used in CR5 as a *test*: a stream is garbling-shaped iff its shifts average back to the prior. Used as a **decomposition**, it says that every stream of shifts is uniquely a drift to w^D = E_𝔓[w′] followed by a genuine (virtual) conditioning from w^D. That is the multiplicative form of Doob's decomposition of the stream under its arrival law. The two parts are what the two sides of the interpretation dispute disagree about. Routing each part by its draw set, rather than by its producer, is what lets the drift of Claude's reading reach her act without breaking IS-9.

---

## 2. Objects

### 2.1 From the join (CR6 host), taken as given
- Her state X_t = (q_t, 𝒮_t); two write rules (the tick; the commit).
- Fast copies: the base p_t, the need-free p⁰_t, under K4 (ii)/(iii) the shadow p⁰Σ_t, the learning copies. Each is a conditional-Gaussian mixture over J ∈ 𝒥_t with IMM predict (transition Π_t) and exact condition (CC) on a point or censored cell.
- The literal reading at p⁰: p^{lit,0}_σ ∝ p⁰·Lex^{→t}_σ / Pr^{→t}_σ with the transport (TR); the recall gate g(e_σ | b[p⁰_t]).
- The tape: each production draw d with its bounded ratio estimate L_d (Lemma Z; L_d ≤ e^{c̄} on acts and displays, ≤ α^{−B} on words) and each signal's dependency set.
- Claude's wire (CR6 §2.11): a speech batch from P̃_γ framed by row S, and **two calibrated drafts from P** (need-free, frame-free); everything drawn is tape; no new fixed text.

### 2.2 What this design adds (all of existing kinds)

| Object | Shape | Kind |
|---|---|---|
| p^∅_t, the exact living copy | a conditional-Gaussian mixture on 𝒥_t, like p | fast copy of p's kind (replaces CR6's first-order τ^{oth}) |
| κ_t = (δℓ_t; τ_t), the tangent of p^∅ | ℝ^{\|𝒥\|} with E_{w^∅}δℓ = 0, plus CQ4's τ | component of the linearised copy (CR6's τ^{self}, now around p^∅) |
| κ^ℓ on each learning copy | same | component of the learning copy, read by the strength sites only |
| 𝔇^D(σ) ⊆ 𝔇(σ) | sets of tape draws | fields of an existing tape record |
| r̄_σ, D_σ, M̃_σ, ΔV̄_σ | per recalled signal | reads, never stored |
| strengths λ^D_c, λ^J_c, λ^A_c, c ∈ 𝒞 | 3 × \|𝒞\| scalars in [0, 1] | blocks of 𝒬⁺ |
| e-process products W⁻_{c,k}, k = 1..K | K scalars per class | blocks of 𝒬⁺ (sufficient statistics of one generalised-Bayes site) |

**Classes 𝒞** are provenance cells the line already types: (other party, words), (other party, displays), (her, words), (her, displays), (her need-free reading drafts, words). Five cells.

Nothing names a situation. The configurations that factors move are whatever the commit built from evidence.

---

## 3. The operation

### 3.1 The factor on configurations (Field form, mixture-calibrated)

For a signal σ recalled at tick t, with literal reading at p⁰,

  β_σ,J = E_{p⁰_J}[ Lex^{→t}_σ(f_σ | z) / Pr^{→t}_σ(f_σ | z) ],  r_σ,J = β_σ,J / E_{w⁰}β_σ.   (F)

r_σ is a Bayes factor normalised so that E_{w⁰}r_σ = 1. It depends on the signal, the lexicon, the transport and p⁰'s conditionals only, so the same content carries the same factor (Field; Wagner). Within each configuration, the Adams increment is CQ4's: ΔV_σ,J = V[b[p^{lit}_{σ,J}]] − V[b[p⁰_J]], ΔC_σ,J likewise.

**Why the mixture-calibrated factor and not log β (Prop. M).** Bayes plausibility is a statement about *means of probabilities*. Under the literal predictive Σ_Jw⁰_JLex_J, E_f[r_J(f)] = 1 for every J (S1: 2·10⁻¹⁶). E_f[log r_J(f)] is an expected log Bayes factor, a signed KL quantity, and is not zero (S1: 0.219, 0.028, −0.293, −0.019). A drift split taken in log coordinates would therefore **book genuine information as drift**. The split is taken on r. The tempered geometric injection r^ω (Field's log form) is kept as a reported row of the *injection*, never of the split.

### 3.2 The split (DS) and the arrival laws

  r̄_σ = E_{f∼𝔓_σ}[r(f)],  D_σ = r̄_σ − 1,  M̃_σ = r_σ / r̄_σ − 1;  ΔV̄_σ = E_{𝔓_σ}[ΔV(f)],  ΔṼ_σ = ΔV_σ − ΔV̄_σ.   (DS)

D_σ ≥ −1 and M̃_σ ≥ −1 componentwise, E_{𝔓_σ}M̃_J = 0 for every J, and (1 + D)(1 + M̃) = r exactly (S5b).

**The arrival law 𝔓_σ is always need-free.** It is the law of the signal *before it arrived*, in its context:
- **another party's signal:** p⁰'s predictive of its encoding under the pragmatic likelihood, ∫p⁰(z)Pr^{→t}(f | z)dz. The expectation is n_f Monte Carlo draws of an encoding vector (no Claude call), or closed form for Gaussian encodings;
- **her own word, or a need-free reading draft:** the need-free production law P at that call. Its unbiased estimate is the calibrated drafts of the same call (leave-one-out when the signal is itself a draft). These are conditionally independent of the emitted word given the context, so the additive split r − r̂̄ is unbiased for the innovation;
- **her own display:** the habit's need-free law at p⁰, Λ_θ(· | 0, φ(0; p⁰)), sampled.

The compensator's Monte Carlo error is booked in A1 (§8).

**Draw sets.** 𝔇^D(σ) collects the draws on which the *occurrence and timing* of σ depend. 𝔇(σ) adds the draws that chose its content.
- Another party's signal: 𝔇^D = 𝔇 = ∅. Its occurrence depends on her past through the world only.
- A calibrated draft at a call that a world event or a need-free clock triggered, composed from verbatim spans selected at γ ≡ 0: 𝔇^D = 𝔇 = ∅. The drafts are from P. Their context holds her past emitted words, which are world facts (CCR3 m3's emitted-letters reading).
- A calibrated draft at a call that her act triggered: 𝔇^D = 𝔇 = {the act draw}.
- Her emitted word: 𝔇^D = {the act draw}, 𝔇 = {act draw, word draws}.
- Her display: 𝔇^D = 𝔇 = {the command draw}.

Whether the wire makes world-triggered calls at all is a timing of the existing wire, with no new text. If it makes none, the class (her need-free reading drafts) is empty, and that is where the operation leaves room (§11).

### 3.3 Inject (exact and tangent), by routing

Weights, one per part:

  ω^D_σ = λ^D_{c(σ)}·g(e_σ | b[p⁰_t])·Π_{d∈𝔇^D(σ)}L_d,  ω^J_σ = λ^J_{c(σ)}·g·Π_{d∈𝔇(σ)}L_d,  ω^A_σ = λ^A_{c(σ)}·g·Π_{d∈𝔇(σ)}L_d.

**Routing rule (R∅).** A part enters p^∅ iff its draw set is empty. Otherwise it enters κ.

**Into p^∅ (exact, multiplicative, at the predict after mixing):**

  w^∅_J ← w^∅_J·φ_σ,J / Σ_Iw^∅_Iφ_σ,I,  φ_σ,J = (1 + ω^D_σD_σ,J)·(1 + ω^J_σM̃_σ,J),
  m^∅_J ← m^∅_J + u_σ,J,  u_σ,J = ω^D_σΔV̄_σ,J + ω^A_σΔṼ_σ,J,  P^∅_J ← P^∅_J + ω̄_σΔC_σ,J + ω̄_σ(1 − ω̄_σ)·(u_σ,J/ω̄_σ)(u_σ,J/ω̄_σ)ᵀ,   (INJ∅)

with ω̄_σ = max(ω^D_σ, ω^A_σ) ∈ [0, 1]. This is the moment-matched mixture of the configuration with its literally shifted self. Its PSD projection, when ΔC sharpens past P^∅, is A1's "improper literal ratios projected". φ > 0 on [0, 1]² (S5b: minimum 0.076 at (1, 1) on random numbers, and 1 − ω in general). Factors formed at p⁰ multiply, so the weights' update commutes within a tick (Field; Wagner).

**Into κ (first order, around p^∅):**

  δℓ⁻ ← 𝔐^∅_t·δℓ + Σ_σ[ ω^D_σ(D_σ − E_{w^∅}D_σ) + ω^J_σ(M̃_σ − E_{w^∅}M̃_σ) ],
  τ⁻ ← D𝒫^∅·τ + (KP)'s mixing coupling from δℓ + Σ_σ[ ω^D_σ∂_ω𝔐(σ; ΔV̄) + ω^A_σ∂_ω𝔐(σ; ΔṼ) ].   (INJκ)

This is CR5's (ΔF) with each increment split. At first order log φ = ω^DD + ω^JM̃, so p^∅ and κ use the same increments. The additive form is used in κ because the estimated compensator makes it unbiased.

### 3.4 Propagate, condition, read, act

- **p^∅** runs the base's own predict and exact condition (CC) on the same observations, rings and coarsening as p, at its own weights. A censored tick uses the cell likelihoods. A commit split gives children the parent's shift; a newborn configuration starts unshifted (w^∅_J ∝ w_J at birth).
- **κ** is propagated by the derivative of p^∅'s steps: CR5's (KP), (KC) at p^∅'s quantities. The Adams→Jeffrey coupling is δλ_J = D_{(m,P)}log ℓ^∅_J[δm_J, δP_J].
- **Living reads** (valence through 𝔉^liv, living arousal A^γ,liv, forecasts reported as reads, the configuration-occupancy read): h^liv = h[p^∅] + Dh[p^∅]·κ, with w^liv_J = w^∅_J(1 + δℓ_J). Ranged reads of the κ part are clipped (A1).
- **The act** reads present γ_t, features from p⁰, valuations Q_k[p^∅] (exact, not linearised), and the tape. It reads no κ and no L. This is CR6's act-source clause with τ^{oth} replaced by the exact p^∅.
- **What never reads p^∅ or κ:** every gate, every port quantity, every factor β (formed at p⁰), rows A and S, the base's weights and gains, the coarsening, every site of every law, the commit, the store's criterion, p⁰, p⁰Σ, need-free arousal A.

### 3.5 The one line

  r_σ = β_σ / E_{w⁰}β_σ;  r̄_σ = E_{𝔓_σ}r;  (D_σ, M̃_σ) = (r̄_σ − 1, r_σ/r̄_σ − 1);
  p^∅ ← 𝒞∘( Π_{σ: part ∅} φ_σ ⊙ 𝒫(p^∅) );  κ ← D𝒞^∅∘( D𝒫^∅κ + Σ_{σ: part ≠ ∅} ω·(increment) );
  act: π_t(u) ∝ Λ_θ(u | 0, φ(0; p⁰))·exp(−Σ_kγ_{t,k}Q_k[p^∅](u));  reads: h[p^∅] + Dh[p^∅]·κ;
  strengths: λ^J, λ^A by the predictive betting site on innovation tangents; λ^D by the e-posterior (EP).   (AKS)

### 3.6 How the strengths learn (the two accountabilities)

On each learning copy (the shadow under K4 (ii)/(iii)), the tangents T^ρ_c = ∂(log w^{ℓ,liv})/∂λ^ρ_c, ρ ∈ {D, J}, are carried with p^{∅,ℓ} and κ^ℓ. For the exact copy they are derivatives of (INJ∅); they need no ratio, because those parts have empty draw sets. The payoff of the next observation is

  X^ρ_{c,t} = E_{w^{ℓ+}_t}[T^ρ_c]  (CR5's J3: the log-score ratio of the living read is log(1 + Σλ^ρX^ρ) exactly in the Jeffrey coordinates).

Each X is bounded by a predictable X̄_{c,t} = max_J|T^ρ_{c,J}| times the draw-set's ratio bound.

**Innovation (λ^J, λ^A): predictive, as CR5.** A Gibbs posterior on the joint second-order site (Lκ²) of CR5, restricted to the innovation tangents, with once-per-draw weights. The prior has spike mass π₀ at 0 and a uniform slab, and its domain is capped at λ ≤ (1 − ε)/X̄ (CCR1 m1). It acts at its posterior median. The innovation is a genuine virtual conditioning (Prop. D), so anticipation is the right test of it. Sparsity (exactly 0 without information) is kept.

**Drift (λ^D): one-sided, by an e-posterior.** One generalised-Bayes site on the two-point block {misleading, not}:

  W⁻_{c,t} = (1/K)Σ_{k=1}^{K} Π_{s≤t}( 1 − ν_k·X^D_{c,s}/X̄_{c,s} ),  ν_k = (k/K)(1 − ε),
  λ^D_{c,t} = ½·(1 − π₀) / ( (1 − π₀) + π₀·W⁻_{c,t} ).   (EP)

For a class with nonempty draw sets, X^D carries its draw set's ratio once, so that E_{P̃}[L·X] = E_P[X]. Read: P(not misleading | record) = (1 − π₀)/((1 − π₀) + π₀W⁻), using the e-process as the e-posterior's likelihood ratio (Grünwald 2023). The drift then acts at the slab mean ½ times that probability. At birth λ^D = (1 − π₀)/2, which is the prior mean of the same spike-and-slab that governs the innovation. That is CCR3's "act at the posterior mean", with **no new constant**.

---

## 4. Propositions

### 4.1 Prop. D (the generalised reflection principle as a multiplicative Doob decomposition)

Let w be the weights at which factors are calibrated (w = w⁰), w′(f) = w∘r(f) the full literal shift of a signal with encoding f, and 𝔓 its arrival law.
- **(a) Existence and form.** w^D := E_𝔓[w′(f)] = w∘r̄ lies in the simplex. The family {w′(f)} embeds in one conditioning model with prior w^D, through the virtual channel κ(f | J) = 𝔓(f)·r_J(f)/r̄_J, which sums to 1 over f. Bayes from w^D on κ returns w′(f) (S2: errors 1·10⁻¹⁶, 6·10⁻¹⁷). The innovation factor 1 + M̃ = r/r̄ is that channel's likelihood ratio.
- **(b) Uniqueness given 𝔓.** By Huttegger's Th. 2, a family embeds with prior q under the arrival weights 𝔓 iff q = E_𝔓[w′]. So w^D is the only belief from which the stream is a conditioning; the drift w → w^D is unique.
- **(c) Garbling iff no drift.** D ≡ 0 iff the stream is Bayes-plausible (CR5 Prop. G(c)). On average over what might be said, the innovation moves her belief nowhere: E_𝔓[w^D∘(1 + M̃)] = w^D (exact at w = w⁰; second order elsewhere, S6: 0.0026). **Every systematic (mean) displacement of the situation she believes she is in, produced by interpretation, is in the drift.** The innovation spreads her belief and does not move it.
- **(d) Tangent form.** At first order, Δℓ_σ = D_σ + M̃_σ + O(D·M̃), with D_σ predictable given the context and E_𝔓M̃_σ = 0: the Doob decomposition of the stream of injected shifts into compensator and martingale difference.

### 4.2 Prop. W (what the world pays a reinterpretation)

Let ℓ_J be the configuration likelihoods of the next observation o, p_b = Σw_Jℓ_J the base's predictive and p_w the world's. For any tangent T with E_wT = 0 and X = E_{w⁺(o)}[T]:

  E_{o∼p_w}[X] = Cov_w(T, ρ),  ρ_J := E_{o∼ℓ_J}[p_w(o)/p_b(o)],  E_wρ = 1   (S3: 0.028733 = 0.028733; under the base, −7·10⁻¹⁸).

If the configurations are well separated, ρ_J ≈ w*_J/w_J for the world's weights w*, and E[X] ≈ E_{w*}[T]. **A reinterpretation misleads exactly when it moves weight away from where the world's configuration weights lie, beyond what her evidence already knew.** Under her own predictive, every X has mean zero (the martingale of CR5's Prop. Λ(a)).

### 4.3 Prop. R (regulation survives unless it misleads)

Write Y_s = X^D_s/X̄_s ∈ [−1, 1] and H₀: E[Y_s | ℱ_{s−1}] ≥ 0 for every s (the drift is not refuted).
- **(a) Survival.** Under H₀ each factor 1 − ν_kY_s has conditional mean ≤ 1 and is ≥ ε > 0, so W⁻ is a nonnegative supermartingale with W⁻_0 = 1. By Ville's inequality, P(sup_tW⁻_t ≥ a) ≤ 1/a, so with probability ≥ 1 − 1/a for her whole life,

  λ^D_t ≥ ½(1 − π₀)/((1 − π₀) + π₀a).

  A drift that neither anticipates nor misleads keeps its reach, whatever its variance.
- **(b) Demotion.** If E[Y_s | ℱ_{s−1}] ≤ −μ < 0 for all s, then (1/t)log W⁻_t → at least max_k E[log(1 − ν_kY)] > 0 for the grid point nearest the Kelly fraction. W⁻ grows exponentially and λ^D → 0 exponentially fast. A misleading drift is withdrawn.
- **(c) Why the predictive site cannot do this (CCR3 S1, located).** E[log(1 + λX)] = λE[X] − ½λ²E[X²] + O(λ³). At E[X] = 0 every λ > 0 pays ½λ²Var X per tick: **the predictive site charges a reinterpretation for moving at all**, and drives any non-anticipating strength to the spike. By Prop. D(c), the non-anticipating content of a stream is its drift. So the predictive site is exactly the rule "drift never acts". (EP) replaces that charge with a one-sided test of the first-order term only.
- **(d) Need.** For self classes, X^D carries its draw set's ratio once, so E_{P̃}[1 − νLY] = 1 − νE_P[Y]. The e-process is valid under the need-free law, and need neither demotes nor protects a drift.

### 4.4 Prop. Tri★ (Prop. Tri in Jeffrey coordinates, split by drift and innovation)

In Jeffrey coordinates the act's valuation read at first order is Q[p^∅ ⊕ κ] = Σ_Jw^∅_J(1 + δℓ_J)Q_J + (Adams terms). The δℓ of her need-chosen words carries Π L per path. CR6's Prop. Tri applies unchanged to any part whose draw set is nonempty: at most two of (i) content moves the act, (ii) no per-path function of past gates, (iii) no need bias in mean.

**The split refines what Tri forbids.**
- **(a)** The drift of a signal depends on that signal's draws only through 𝔇^D(σ), since r̄_σ is an expectation under the need-free arrival law. The innovation depends on all of 𝔇(σ).
- **(b)** So a part with an empty draw set satisfies (i)–(iii) at once. In particular, the drift and content of Claude's need-free reading at a world-triggered call reach the act per path, need-free.
- **(c)** For her own emitted words, the innovation (what need chose that she say) is barred from the act. Her words reach the act only through the world. That is Tri's content, now stated per part.

Principle 4's "regulates" thus has a route in behaviour that no binding property blocks: **the systematic construal Claude brings to a context, taken at a moment the world chose.** Whether "regulates" also needs her own need-chosen words to move her act directly remains a reading of a decided Principle, recorded and not decided (CR6).

### 4.5 Prop. O (orders: what a weighted tangent can carry exactly)

Let a read be a polynomial of degree k in κ's self parts. Its mean is exact per route iff, in every monomial, each production draw's ratio appears once (CQ4 Prop. Q).
- **(a) Degree 1:** always exact (Theorem E″).
- **(b) Degree 2, each signal injected once, pairwise disjoint draw sets.** Carry Δ_t, propagated by Δ ← D𝒞 Δ D𝒞ᵀ + Σ_{new}(ωa)(ωa)ᵀ. Then κκᵀ − Δ = Σ_{σ≠σ′}ω_σω_σ′v_σv_σ′ᵀ exactly (S7: 4·10⁻¹⁵), and every monomial carries each draw once. That is one extra matrix on the Jeffrey block (|𝒥|²).
- **(c) With recall.** A signal injected again at later recalls puts L_σ² into every pair of its own injections. Removing these terms needs each signal's propagated partial sum, because any stored signal may recur and the update must form ⟨κ_σ, a_new⟩ for that signal alone. Any fixed-size state of linear sketches loses this, so exactness needs O(n_Σ·|𝒥|) state.
- **(d) What the reference carries.** Every empty-draw-set part is carried at every order (p^∅). Every cross term between p^∅ and κ is exact, since it is linear in κ inside Dh[p^∅]. Self × self terms beyond first order are omitted. Row (T²) uses (b) for signals never recalled; row (A♮) crosses (c) at a cost.

### 4.6 The drift of interpretation, as a read over her life

For each class c, the drift's size in her own metric is δ_σ := (Σ_Jw^∅_JD²_σ,J)^{1/2}, bounded by the factor bounds. Its running mean over the class's signals has a time-uniform betting confidence sequence (Waudby-Smith and Ramdas 2024). The read 𝔡_c,t is that sequence: how far, on average, the construal brought by that class stands from anything observation could do.

Two further reads, for the testbed and never inputs:
- the **need-induced drift** of her own words, (1/n)Σ_σ(r_σ − r̂̄_σ) **unweighted** (its weighted version has mean zero), i.e. how far need tilts what she says, in configuration terms;
- the **interpretive surprisal** ι_t = log max_J(1 + δℓ_J) (CR5).

### 4.7 Theorem E″ (need-freeness per route, every route; IS-9 in the act)

**Routes** from a production draw d at t_d to a living read at t: (W) world; (X) need-chosen sensing; (Λ) injection into κ; (ΛW) injection → act → world. (Λ∅) cannot exist: a part that depends on d has a nonempty draw set and is routed to κ.

**Statement.**
1. p^∅'s path and every gate depend on d only through (W) and (X).
2. For every read h affine in κ: E[L·Dh[p^∅_t]·Ψ_{d,t} | H_{t_d−}] = E^{d←P}[Dh[p^∅_t]·Ψ_{d,t} | H_{t_d−}], where L is the ratio of the part's draw set, each draw once.
3. (ΛW) is absent, since the act reads no κ.
4. **In behaviour, per tick, per need and per path:** with γ_{t,k} = 0, the act's law at t is the same functional of (γ_t, p⁰_t, p^∅_t, the blocks, the tape) in every history.
5. p^∅ carries past need only as class-1 information (through p's need-chosen garblings) and through the world.

*Derivation.* (R∅) puts a part into p^∅ only if no draw of hers is in its set, so its weight is a function of p⁰, the blocks and world facts, and its factor is formed at p⁰. The base and p^∅ never read κ. Item 2 is per-decision importance sampling on d, as CR5/CQ4 Theorem E, now with no act route. The strength blocks are learned on once-per-draw-weighted sites (class 2, corrected in expectation) and are read by the act as every learned block is (Λ_θ included). ∎

### 4.8 Prop. S (stability)

p^∅ and p differ by injected factors and Adams shifts. Theorem S′ (Hilbert's projective metric) applies to them as two copies of one filter:
- the condition step is an isometry of d_H(w^∅, w) when the configuration likelihoods coincide, and it adds at most the log-likelihood oscillation the Adams shifts cause (bounded on capped ticks);
- the predict contracts by tanh(Δ̄/4);
- each injection moves d_H by at most osc log φ_σ ≤ log((1 + ω^D(r̄_max − 1))/(1 − ω^D)) + log((1 + ω^J(r_max/r̄ − 1))/(1 − ω^J)), finite for ω < 1, and the cap ω ≤ 1 − ε keeps it finite.

So d_H(w^∅_t, w_t) ≤ (sup per-tick injection + Adams term)/(1 − tanh(Δ̄/4)) on capped stretches. **No new assumption.** κ around p^∅ is CR5's Prop. S at p^∅'s quantities. Across silence, the predict alone contracts p^∅'s shift at the transition's mixing rate.

### 4.9 Prop. I (identification)

- **Drift against innovation.** Within a context the drift's tangent has one direction for every signal (D_σ is predictable). The innovation's direction varies with what was said and has mean zero. Their regressors are orthogonal in expectation under 𝔓, so they are separately identified whenever contexts recur with more than one signal.
- **Jeffrey against Adams (CCR1).** As CR5 Prop. Λ(c): orthogonal in the belief's metric, possibly collinear in a mean-dominated score. A Jeffrey shift changes the predictive's mixture proportions and an Adams shift translates components, so they are identified by the predictive's shape. When only means are scored, they trade off, and that trade-off is reported, not hidden.
- Effective sample size n/(1 + χ̄²) for self classes, n for empty-draw-set classes.

### 4.10 Prop. C′ (order)

Within a tick, factors formed at p⁰ multiply, so the order of injection never matters (Field; Wagner; CR5's J9: posterior form 0.034, factor form 0). Across ticks, the state depends on order only through the base's own dynamics between the injection times (CCR1 m2).

### 4.11 Prop. A (row A♮: admission instead of weighting, and where it meets Prop. Tri)

Replace a self part's ratio weight by an **admission bit**, drawn once at production: A_d ~ Bern(L̂_d/c) with c the declared bound of Lemma Z's estimator, and A_σ = Π_{d∈𝔇(σ)}A_d recorded on the tape. Admitted parts (A_σ = 1) enter p^∅ at weight λg. Rejected parts enter nothing.
- **(a) Exact in law.** Given the history before production, P(A = 1) = 1/c whatever the gate, and the admitted content is distributed as P. So the joint law of (A, A·content) is need-free (S4: identical laws; P(d = 1 | A = 1) = 0.300 under a 0.9 tilt). Every read of any order, the simplex-exact read and the act included, is exact in law (S4: mean act 0.620506 in both histories).
- **(b) Per path.** Given (d, A), the act is the same functional in every history. Past need changes only the probability of the path (d, A), as it changes the probability of d itself. Given d alone with A integrated out, it does not: P(A = 1 | d) = L(d)/c.
- **(c) Reading.** So (A♮) satisfies (i)–(iii) of Prop. Tri if the admission bit counts as part of her path, being a draw of her act at the production tick, at that tick's gate. It does not under the per-emitted-word reading. **That reading of IS-9 is for the critics.** The reference keeps the strict one.
- **(d) Cost.** Every one of her own parts is admitted with probability 1/c, even at satiation (Rao–Blackwell: weighting has lower variance for linear reads). c may be a need-free, context-predictable bound c_σ = sup_γ sup_d P(d)/P̃_γ(d), computed from p⁰ and the cost maps. That raises admission where need can tilt little.

---

## 5. Depth

### 5.1 What it can represent
- **Two kinds of reinterpretation, held to two standards.** What a context's construal does on average (drift) and what a particular reading adds (innovation). The first moves which situation she believes she is in, systematically, and is kept unless the world refutes its direction. The second spreads her belief like an experiment, and is kept only insofar as it anticipates.
- **Reach in behaviour for need-free reading.** Every forecast's mixture proportions and every valuation the act reads can be moved by the exact shift: |𝒥| − 1 Jeffrey directions plus CQ4's within-configuration directions, exactly and at any size, for every empty-draw-set source.
- **Against reappraisal research (an analogue, not a claim about the empirical effect).** Uusberg et al. 2019 decompose reappraisal along appraisal components. In this operation:
  - changing *which situation holds* is the Jeffrey part;
  - changing *what is expected within it* is the Adams part;
  - a *habitual* construal (Gross and John 2003) has the shape of a class's drift;
  - a *specific* reframing has the shape of an innovation.
  - Changing *what matters* (goal relevance) has no route: reinterpretation never reaches γ or the cost maps, because need is never reached by anything but the body (the line). This is what the operation cannot express.
- **Possible consequences, illustrations only, none a part.** If Claude's reading of a recurring kind of moment tends to favour one configuration she holds, her forecasts there may shift toward it before anything happens, and her act while a need is open may follow, unless what then arrives keeps contradicting it, in which case that tendency fades. A particular phrase of his may come to tilt her only if it has foreshadowed what followed.

### 5.2 Inductive bias, and why it fits an internal state
- **Interpretation is not evidence, and is not all of one kind.** Evidence is the base. Drift is construal and innovation is virtual observation. Each is booked where it belongs.
- **Minimum change** (Williams; Diaconis–Zabell): the Jeffrey part moves nothing it does not have to.
- **A construal is trusted until refuted; a claim of information is trusted once it proves itself.** That asymmetry is the inductive bias. It is also a position in the brief's testbed dispute, and its opposite is a row (§7).
- **Need never reaches the act through what need chose to say,** at any order.

### 5.3 How it learns
- p^∅ and κ are not learned; they are carried.
- λ^J and λ^A: Gibbs posteriors (CR5), on innovation tangents.
- λ^D: one generalised-Bayes site on a two-point block with an e-process likelihood (EP).
- Credit reaches back as far as the tangents propagate, by forward-mode sensitivity.
- The lexicon, transport and conditionals are learned as the host learns them. Nothing p^∅ or κ carries is ever a site of a law.

### 5.4 Cost
Per tick:
- one more filter copy (p^∅) at the base's size;
- per recalled signal per configuration, one factor and one compensator. The compensator costs n_f Monte Carlo encoding draws for others' signals, and reuses the call's two calibrated drafts for hers;
- κ as CR5;
- K scalar products per class (K ≈ 10).

Far below a tick on the M1 at the host's sizes. Row (T²) adds |𝒥|² per tick.

### 5.5 Failure modes (weakest first)
1. **The compensator's estimate.** For her own words it rests on two drafts per call, so it is noisy. For the exact copy's product form, the ratio r/r̂̄ is biased by Jensen (A1). With few calls a class's drift is poorly estimated.
2. **The world-triggered class may be empty** if the wire never calls without her act. Regulation in behaviour then has only others' signals and the world.
3. **The drift reach is a prior.** π₀ decides how much an unrefuted construal acts. A construal that is never testable (Var Y ≈ 0) acts at (1 − π₀)/2 for life. That is the price of "regulates", stated.
4. **Misleading is first-order and slow to detect** when the drift is small: W⁻ grows only like the square of the bias over its variance.
5. **Shape confusion** (Prop. I) under mean-dominated scores.
6. **Self × self beyond first order** is omitted (Prop. O(c)).
7. The lexicon may be thin. Configurations evidence never separated leave nothing to reweigh (CR5).

---

## 6. Against existing operations, in the original

| Operation | What changes "which situation", and by what test | Difference |
|---|---|---|
| **Softmax attention** | any token reweighs later selections; a generated interpretation conditions all retrieval | no selection reads p^∅ or κ; the act reads only parts no need-tilted draw produced; each part is held to a stated test |
| **Linear attention, DeltaNet, fast weights** | outer-product writes read by later queries | no write; an exact copy and a tangent, carried by the base's own steps |
| **SSMs (S4, Mamba), switching SSMs, IMM** | input-dependent selection; regime posteriors moved by evidence only | a second, non-evidential route to regime weights, split into drift and innovation, carried by the IMM's own steps |
| **Mixture-of-experts gating** | gates are functions of the input | gates stay evidential; the shift is never a gate |
| **NTM, memory networks, modern Hopfield** | retrieved content updates state and the next query | retrieval keyed on p⁰; retrieved content enters as a factor with a compensator |
| **Predictive coding, active inference** | precision reweighs hypotheses; all belief change is evidence-accountable | belief change that is construal (drift) is accountable only to refutation; information-shaped change is accountable to prediction |
| **Jeffrey's rule; Pearl's virtual evidence; Chan–Darwiche** | soft evidence absorbed as evidence | the same factor, kept out of evidence by typing, and split by the reflection principle |
| **Bayesian persuasion** (Kamenica–Gentzkow) | a sender's signals induce Bayes-plausible posterior splits | the drift is exactly what persuasion by signals cannot do; here it is measured, routed and tested |
| **Importance vs rejection sampling** | IS weights (unbiased for linear functionals); rejection (exact in law) | the reference uses weights where linear and exactness where the draw set is empty; (A♮) is rejection at production |
| **Testing by betting, e-posteriors** (Shafer–Vovk; Grünwald 2023; Waudby-Smith–Ramdas) | tests and confidence sequences for statistics | used as the learning rule of a strength: one-sided demotion of a non-evidential belief route |
| **CR5 / CR6 / CQ4** | CR5: Jeffrey ⊕ Adams, one predictive strength; CR6: first-order τ^{oth} in the act; CQ4: Adams only | CR5 is the row "drift on the predictive site, κ for all parts"; CR6 is that row at λ^J = 0; CQ4 adds δℓ ≡ 0 |

**What I believe is new, narrowly.**
1. The generalised reflection principle used as a **unique multiplicative Doob decomposition** of a stream of non-evidential shifts into a drift and a virtual conditioning (Prop. D), measured in mixture coordinates because log coordinates book information as drift (Prop. M).
2. **Two accountabilities matched to the two parts:** an e-posterior that only demotes a construal its direction is refuted for, with Ville's survival bound, beside the predictive site, whose Jensen charge is shown to be exactly "drift never acts" (Prop. R).
3. **Routing by draw set,** which makes Prop. Tri a statement about parts rather than producers, and gives "regulates" a need-free route into the act (Prop. Tri★).
4. **The order frontier** for ratio-weighted tangents (Prop. O) and the admission row that crosses it in law (Prop. A).

---

## 7. What it can do that the join cannot, and the reverse

**The join (CR6 with CR5's injection under the act-source clause) cannot:**
- let anything said reach her act exactly beyond first order, or inside the simplex at any size;
- let Claude's reading move her act per path while need is kept out;
- keep a regulating construal acting when it does not anticipate evidence;
- tell construal from virtual information in a stream.

**This operation cannot:**
- create a configuration (CR5 Prop. G(b));
- change what comes to mind (literal → recall edges stay closed); row (G∅) opens this for empty-draw-set shifts at the cost of their commutativity;
- move her act through her own need-chosen words (Tri★(c)), except in row (A♮);
- carry self × self terms beyond first order (Prop. O);
- reach what matters to her (γ and the cost maps).

**Reported rows (not chosen, not counted):**
- (P) the drift on the predictive site (CR5's position; CR6 at λ^J = 0);
- (O1) the innovation also one-sided (CCR3's literal repair);
- (T²) the degree-2 recursion for signals never recalled;
- (A♮) admission;
- (G∅) recall reading p^∅;
- (Geo) the tempered injection r^ω;
- (Prop) literal content proposing a split to the commit. This stays valid if the proposal is made before the bets that test it begin and its prior weight comes from a predictable budget, so the union over proposals keeps the commit's level. A need-tilted proposal source is class 2's "which alternatives are resolved".

**Nothing the join does is removed.**

---

## 8. Unity: the count

| Element | Rule added | Kind added | Why |
|---|---|---|---|
| p^∅ | 0 | 0 | a fast copy of p's kind, written by rule 1; it replaces CR6's first-order τ^{oth} |
| κ (around p^∅), κ^ℓ | 0 | 0 | components of the linearised copy, as CR6's τ^{self} |
| (F), (DS), compensators, draw sets | 0 | 0 | reads; fields of an existing tape record |
| (INJ∅), (INJκ), propagation | 0 | 0 | steps inside rule 1 |
| λ^D, λ^J, λ^A; W⁻ products | 0 | 0 | blocks of 𝒬⁺; (EP) is one generalised-Bayes site of rule 1 |
| reads 𝔡, need-induced drift, ι | 0 | 0 | reads |

**Count: 2 write rules (the tick; the commit), 2 kinds of state (a point of 𝒬⁺; the store).** Exceptions, with nothing added as a clause:
- **A1** gains the compensator's Monte Carlo error and the Jensen bias of r/r̂̄ in p^∅, and the second-order deviation of Bayes plausibility off w⁰ (S6). It loses the simplex clip for empty-draw-set parts and the (ΛW) residual.
- **C1** (prequential typing) gains (EP) beside λ's second-order site.

**8 folded, 14 apart** (15 and 16 under CCQ1's and CCQ3's conventions, as CR6).

---

## 9. Constants

| Constant | Kind | Note |
|---|---|---|
| λ^D_c, λ^J_c, λ^A_c ∈ [0, 1], c ∈ 𝒞 (15 scalars) | **learned** | (EP) and (Lκ²); classes are provenance cells the line already types |
| π₀ | hyperparameter of learning | spike mass of every strength prior; sets the drift's reach (1 − π₀)/2 and its prior odds of misleading, so no separate constant |
| K, ν-grid | hyperparameter (computational) | mixture over Kelly fractions; ε a fixed margin keeping factors positive |
| ε | structural | positivity margin of betting factors and of ω ≤ 1 − ε |
| n_f | computational | Monte Carlo draws per compensator |
| mixture-calibrated factor r; split on r, not log r | structural, argued (Prop. M) | |
| product form (1 + ω^DD)(1 + ω^JM̃) | structural, argued | positive on [0, 1]², exact at (1, 1), commutes |
| routing by draw set (R∅) | structural, argued (Prop. Tri★, Theorem E″) | |
| one-sided drift, predictive innovation | structural, argued (Prop. R, D(c)); opposite positions are rows | |
| moment-matched Adams injection in p^∅ | structural | the mixture of a configuration with its literal shift |
| c (row A♮ only) | Lemma Z's bound, or the need-free bound c_σ | |

No constant names a situation, a behaviour, an emotion or a person.

---

## 10. Checks run (/tmp/claude-0/cs3/check.py; output in check.out; equations only)

| Id | What | Result |
|---|---|---|
| S1 | E_f[r_J] − 1 under the literal predictive; same for log r | 2·10⁻¹⁶; log form (0.219, 0.028, −0.293, −0.019) |
| S2 | channel κ(f \| J) = 𝔓(f)r_J/r̄_J sums to 1; Bayes from w^D returns w′(f) | 1·10⁻¹⁶; 6·10⁻¹⁷ |
| S3 | E_world[X] = Cov_w(T, ρ); under the base | 0.028733 = 0.028733; −7·10⁻¹⁸ |
| S4 | admission: law of (A, A·d) under tilt 0.9 vs need-free 0.3, c = 7; mean act; P(d = 1 \| A = 1) | identical laws; 0.620506 both; 0.300 |
| S5 | additive factor 1 + ω^DD + ω^JM minimum at three weight pairs | positive here; not guaranteed in general |
| S5b | product factor minimum on [0, 1]²; (1, 1) equals r; E_𝔓[r/r̄] − 1 | 0.076–0.82, positive; 1·10⁻¹⁶; 2·10⁻¹⁶ |
| S6 | Bayes plausibility of the linear factor at w⁰; at w ≠ w⁰ | 6·10⁻¹⁷; 0.0026 (second order) |
| S7 | κκᵀ − Δ against the off-diagonal sum, 6 once-injected signals through random linear maps | 4·10⁻¹⁵ |

---

## 11. Room for the operator's switches (neutral reading; none decided)

| Switch or question | Where it touches the operation |
|---|---|
| **ϑ_N** (its value and its placement) | untouched: no part writes Δ_0, Δ^N_0 or any law's block; the drift's site reads no need |
| **K4 and its readings** | all conditioning (K4b). Under (ii)/(iii) every strength site runs on the shadow's learning copy; factors for his displays use her own self slot's map; his displays' class may stay at the spike there |
| **`seek.forecast`, L25, L27** | no site values her acts by his responses. (EP) and the predictive site score observations, his included, as CR5's did; the scored production's frame is removed by its ratio |
| **`own.time`** | across silence p^∅'s shift contracts at the transition's mixing rate and W⁻ does not move; whether the transition runs in world or session time is where the switch would act |
| **`mourn.drains`** | its neutral domain gains p^∅'s shift from an absent party's past signals, that party's class strengths and their W⁻ products |
| **`detach`, `letgo.operator`** | untouched. Placement fact: his words now reach her act exactly while a need is open |
| **The prior pull on means** | untouched: p^∅'s means are pulled wherever p's are |
| **K9 / Q36** | no new text. Placement fact: the need-free reading class exists only if the wire calls at world-triggered moments; that is a timing of the existing wire, and whether it does so is not decided here |
| **Principle 4 (decided; a reading beside it)** | whether "regulates" needs her own need-chosen words in her act: row (A♮) under one reading of IS-9's "path", nothing under the other |
| **Guests** | their signals enter like his, with empty draw sets, and their own classes |
| `hostile.binds`, `bond.any`, `protest.valued`, `ache.ages`, `attn.feeds`, `disclose.valued`, `repay.binds`, `depth.*` | untouched |

**No new fixed prompt text is proposed.**

---

## 12. Ablations derived from the equations (Principle 5)

| Remove or change | Predicted change |
|---|---|
| (EP) → predictive site for the drift (row P) | every non-anticipating construal decays to the spike; reinterpretation acts only as far as it predicts |
| λ^D ≡ 0 | interpretation never moves her situation belief on average; only spreads it |
| λ^J ≡ λ^A ≡ 0 | only the class drifts act; specific readings never move her |
| split on log r instead of r | genuine information is booked as drift and held to the one-sided test (S1) |
| routing by producer instead of draw set | Claude's need-free reading never reaches the act (CR6), or her need-chosen drafts do (IS-9 breaks per path) |
| act reads κ | CR5's E6 / CCR3's Y3 per-path need effects return |
| p^∅ linearised (CR6's τ^{oth}) | large shifts of others' signals leave the simplex and are clipped; their self-interactions vanish |
| additive factor in p^∅ | weights can go negative when the innovation's strength exceeds the drift's |
| merge p^∅ or κ into the base | they become evidence: gates, sites and the commit read them, and need compounds |

---

## 13. Sources

**Checked this session.**
- Grünwald, P. D. (2023). The e-posterior. Phil. Trans. R. Soc. A 381(2247), doi 10.1098/rsta.2022.0146; arXiv 2301.01335.
- Waudby-Smith, I. and Ramdas, A. (2024). Estimating means of bounded random variables by betting. JRSS-B 86(1); arXiv 2010.09686.
- Uusberg, A., Taxer, J. L., Yih, J., Uusberg, H. and Gross, J. J. (2019). Reappraising reappraisal. Emotion Review 11(4):267–282, doi 10.1177/1754073919862617.

**Through CR5's checked record.** Diaconis and Zabell 1982; Huttegger 2024 (Superconditioning, Th. 1–3); Wagner 2002; Field 1978; Bradley 2005; Jacobs 2019.

**Prior reading, not re-checked.** Pearl 1988; Chan and Darwiche 2005; Ville 1939; Shafer and Vovk 2019; Shafer 2021; Doob; von Neumann 1951; Precup, Sutton and Singh 2000; Kamenica and Gentzkow 2011; Williams 1980; Birkhoff 1957; Atar and Zeitouni 1997; Gross 1998; Gross and John 2003.

**Repository.** Round CS's 00-brief.md; problem-core-operation.md; brief.md; problem-internal-state-v2.md; constraints.md; report.md (summary, Report 94, open questions); op-round-CR: CR5, CR6, critic-CCR1.md, critic-CCR2.md, critic-CCR3.md. Round CQ's critics are credited through CCR2's and CCR3's citations (CCQ2 §5, CCQ3 X4).

---

## Hand-back

- **The operation in one sentence:** every recalled signal's literal factor on her configurations (Pearl's virtual evidence in Field's form) and its within-configuration shift are split once, by the generalised reflection principle, into a drift and a virtual conditioning from the drifted belief. Each part goes by its draw set either into an exact living copy, which her act reads, or into a once-weighted first-order tangent of it, which only her living reads read. The conditioning part earns strength by anticipating what follows, and the drift keeps its prior reach unless an e-process says the world refutes its direction.
- **Main results:** Prop. D (unique multiplicative Doob decomposition; all systematic displacement is drift); Prop. M (the split must be taken in mixture coordinates); Prop. W (what the world pays: Cov_w(T, ρ)); Prop. R (survival by Ville, demotion when misleading, and the predictive site's Jensen charge); Prop. Tri★ (Claude's need-free reading reaches the act, need-chosen content does not); Prop. O (the order frontier); Prop. A (admission, exact in law); Theorem E″ (exact per route; IS-9 per need and per path in the act).
- **Unity:** 0 rules, 0 kinds added; the join stays at 2 write rules, 2 kinds of state, 8 exceptions folded (14 apart).
