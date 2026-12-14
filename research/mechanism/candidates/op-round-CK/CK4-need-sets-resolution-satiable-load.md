# CK4: Need sets the resolution, never the belief; curiosity is one more satiable body coordinate. The tick's projection keeps what its two decisions (the forecast and the act) would most regret losing, conserving every coarse moment of the target; information load is an innate body coordinate under the present gate, so the weight on information is no longer a free constant

Designer CK4, round CK (deepening), 2026-12-14. Slot (00-brief.md, CK4 row): *need in selection, and a curiosity that satiates. One unit for the weight on information (CJ1's κ_I and CJ3's λ⁰ as one object); information load as an innate body coordinate under the present gate, so curiosity is exactly zero at satiation and does not grow with model size; need choosing what is projected, kept, pruned and replayed (a loss-calibrated projection, need-weighted refinement) without changing the target posterior; `ache.ages` given one place; L25 and `play.his_response` left open.*

**Binding sources read.** Round CK's 00-brief.md; problem-core-operation.md; brief.md (Goal, Principles 2, 5, 6, 10, and the expressive-structure paragraph: "what the agent needs and expects selects what it perceives, remembers and does"); constraints.md §1–3 with the 2026-12-01 annotations; problem-internal-state-v2.md (the IS-9 table: "the pull fades to exactly zero at satiation (P2 iv)"); the summary, Report 86 and the full open-questions list in report.md. Parents in full: CJ3-present-gated-adjoint-need.md and CJ1-one-projected-tick.md. All three critiques of round CJ: critic-CCJ1.md (§§1–3, 5, 9–11 in full), critic-CCJ2.md (§§1–2, 4 in full), critic-CCJ3.md (§§1–4, 8–13 in full). CJ6 §2 and §5.2 for the variance-only drift the join adopts.

**Primary sources checked this round.**
- **Lacoste-Julien, Huszár and Ghahramani, "Approximate inference for the loss-calibrated Bayesian", AISTATS 2011, PMLR 15:416–424** (read: pp. 416–418, the abstract, §1, §2 and the start of §3). The criterion they propose is to choose the approximation q so that the action it induces has low posterior risk under the true posterior: q_opt = argmin_q R_p(h_q) (their eq. 4), i.e. minimise the asymmetric discrepancy **d_L(p‖q) = R_p(h_q) − R_p(h_p)** (eq. 5). They note that KL(p‖q) is the special case of d_L for density estimation under log loss, and show (their Fig. 1) that a moment-matched Gaussian of a bimodal posterior can lead to the wrong decision when the loss is asymmetric, while some q that "does not model all aspects of the posterior" gives the Bayes decision. Their algorithm (loss-calibrated EM) works on a bound on the log posterior gain; I use only eqs. 4–5.
- **Schaul, Quan, Antonoglou and Silver, "Prioritized Experience Replay", ICLR 2016** (the repository note research/schaul-2016-prioritized-experience-replay.md, written from the arXiv v4 text, re-read this round): priority |δ| + ε, sampling P(i) = p_i^α/Σp_k^α, and the importance weight w_i = (1/N·1/P(i))^β, which "fully compensates for the non-uniform probabilities P(i) if β = 1", because "the unbiased nature of the updates is most important near convergence".
- **Mattar and Daw, "Prioritized memory access explains planning and hippocampal replay", Nat. Neurosci. 21:1609–1617, 2018** (the repository note research/mattar-daw-2018-prioritized-memory-access.md, written from the bioRxiv v4 text, re-read): the expected value of a backup factors exactly as EVB = Need × Gain; "a backup with no effect on behaviour has zero utility however often the state will be visited".
- Repository notes re-read for context: march-gluth-2025-hunger-attention.md (need changes which attribute's information is discounted, not only the value of options), friston-thornton-clark-2012-dark-room.md, oudeyer-kaplan-2007-intrinsic-motivation-typology.md (homeostatic vs heterostatic intrinsic motivations), schmidhuber-2010-formal-theory-creativity.md, todorov-2009-linearly-solvable-mdps.md.

**From prior reading, not re-checked (bibliographic records only):** Sims 2003 (rational inattention, J. Monetary Econ. 50:665–690); Russell and Wefald 1991 (*Do the Right Thing*, value of computation); Hay, Russell, Tolpin and Shimony 2012 (selecting computations); Lieder and Griffiths 2020 (resource-rational analysis, BBS); Moore and Atkeson 1993 (prioritized sweeping); Farahmand, Barreto and Nikovski 2017 (value-aware model learning); Grimm et al. 2020 (value equivalence); Houlsby et al. 2011 (BALD); Houthooft et al. 2016 (VIME); Sun, Gomez and Schmidhuber 2011 (planning to be surprised); Friston et al. 2015 (epistemic value); Feldman and Friston 2010 (attention as precision); Fearnhead and Clifford 2003 (optimal resampling); Boyen and Koller 1998; Cobb, Roberts and Gal 2018 and Kuśmierczyk et al. 2019 (loss-calibrated variational inference); Frazier, Powell and Dayanik 2008 (knowledge gradient); Kappen 2005; Todorov 2009; Cover and Thomas ch. 9 (capacity of a power-limited Gaussian channel); Huys and Dayan 2009 (read by CJ3 in text).

**No validation was run.** Six equation checks are in /tmp/claude-0/ck4/checks.py (§13). Each evaluates an identity or a bound numerically.

**Independence.** I read no other round-CK design.

---

## 0. The operation in one paragraph

My part is a part of the join, not a new host. The host is CJ1's projected tick: one Bayes step over fast causes, parameters and act, then one projection onto one carried family. It is written whole by CK1. I change three things inside it and add no write rule and no kind of state.

1. **The projection's resolution is chosen by the regret of the tick's own two decisions.** Each tick, the exact one-step target p_t (CJ1's joint Bayes step before projection) has to be carried in a budgeted family. Which hypotheses stay resolved and which are lumped, which items keep full covariance, which blocks are carried conditional on an index (CK1's enlargement), which stored stretches are refined first, and which raw stretches are kept: each of these is a choice of sub-family 𝒬_A. Every 𝒬_A contains the same coarse statistics, and the m-projection onto it **conserves them exactly**. The choice minimises
   𝒟_t(A) = KL(p_t ‖ Π_A p_t) + KL(p*[Π_A p_t] ‖ p*[p_t]),
   the regret of the forecast (log loss) plus the regret of the act (its own free energy). These are the two losses of the tick. Both are Lacoste-Julien et al.'s d_L, one for each of the tick's decisions.
   - The act's regret carries the present gates as factors, so at zero deficit the choice is exactly the need-free one.
   - The target posterior is never changed. Need moves no coarse mean, variance, configuration marginal or block moment. It decides only what is resolved beyond those.
2. **Information load is an innate body coordinate.** It is ℓ_t, the information one more tick of her lived world would still give her about her learned parameters (a conditional mutual information in nats per tick, averaged over her lived situations as recorded in her store's sites).
   - It has an innate set region and scale like every other coordinate, and CJ3's present gate and transport apply to it unchanged.
   - Curiosity is its transported cost: exactly zero when the load is in its set region, never larger than an innate sensor capacity C_o whatever the model's size, and never paid for avoiding information.
   - CJ1's κ_I and CJ3's λ⁰ become one state-dependent rate, κ_t = γ_E·c_E′(ℓ_t), which is zero at satiation and contains no free constant.
3. **The act is CJ3's, at CJ1's predictable centre.** It has no fixed point, and its curiosity has no need-free part.

**The one-line form** (inside CJ1's (O)):

  X_{t+1} = (Π_{A_t} ∘ normalise ∘ ⟦tick_SMI⟧_h)(X_t; o_{t+1}),  A_t = argmin_{A∈𝒜_B} 𝒟_t(A),   (O-CK4)
  𝒟_t(A) = KL(p_t ‖ Π_A p_t) + KL(p*[Π_A p_t] ‖ p*[p_t]),
  p*[q](u) ∝ π_hab(u | f_t)·exp(−Σ_{k∈𝒦∪{E}} γ_{t,k} Q_k[q](u) + v^dec_t[q](u; μ̄_t)),
  γ_{t,k} = 1 − e^{−c_k(b̂_{t,k})},  b̂_{t,E} := ℓ_t.

---

## 0.1 Objection ledger

### Serious objections against CJ3

| Critic, objection | Answer or repair | Where |
|---|---|---|
| **CCJ1 S1:** (A) centres the probing tilt at the act's own mean μ_{p*}, so it is a fixed point and the count is off by one | **Repaired.** The probing tilt is valued at CJ1's predictable centre μ̄_t = E_{π_hab(·\|f_t)}ψ(u), so the act is one Gibbs tilt computed from what was known before the step. The cost is CJ1 J3(c)'s rank-one over-valuation, which is zero at satiation (all γ = 0 ⇒ p* = π_hab). The count is restored (§6) | §3, Prop. A1 |
| **CCJ2 S1:** self-efficacy as −log E_π e^{−(𝒥−E𝒥)} is the free-energy gap of Todorov's linearly solvable control | **Cited and narrowed.** Todorov 2009 (desirability z = e^{−v}; the KL-to-passive cost) and Kappen 2005 are placed beside CJ3 Prop. 5(a). What survives is the LQ split into controllability and narrowing, its relation to Huys–Dayan's χ, and the fact that the same free energy's curvature is curiosity's metric. This design adds one use of the same identity: the act's regret under an approximate belief is KL(p*_q‖p*_p) (Prop. S1) | §3, §7 |
| **CCJ2 S2:** CJ3 keeps the fixed point; λ⁰ and κ_I are the same place; v^dec and CJ1's V^𝔊 agree only to second order | **Repaired in all three parts.** (i) Predictable centre, as above. (ii) λ⁰ ≡ κ_I, and both are **removed**: information load becomes the coordinate E, and the exchange rate becomes κ_t = γ_E c_E′(ℓ_t), which is derived, state-dependent and zero at satiation (Prop. L4). (iii) v^dec is written once, as the preposterior drop of ℱ = −log E_π e^{−𝒥}. CJ1's ½tr(𝔊ΔΣ) is its quadratic approximation (exact for tracking losses, an upper bound otherwise: CCJ1 m3 on CJ1), so no "weight 1" claim is needed | §2, §3 |
| **CCJ3 S1:** λ⁰ is escalated to the operator with no default; it is the same object as κ_I; a positive weight gives a non-satiable drive against Principle 6 | **Closed inside the operation (CCJ3's option (ii)).** Load is an innate satiable coordinate (§2). P2(iv) now covers curiosity literally: if every coordinate, E included, is in its set region, then p* = π_hab exactly (Prop. A1). No weight on information remains anywhere. The operator gets a context note only. L25 and `play.his_response` stay where they were: at the scope of the load (which parameter blocks count) and at `seek.forecast` (§11) | §2, §11 |
| **CCJ3 S2:** need-prioritised replay is refused, so memory is need-blind, although refinement order changes approximation error and not the target | **Adopted, and widened to every approximation of the tick.** Replay priority, the beam, merges, covariance rank, index-conditioning and store retention all follow one criterion, 𝒟_t (§4). Prop. S2 proves that no coarse moment of the target moves. Prop. S5 shows that refinement order leaves EP's target unchanged; where EP has several fixed points, that is named as the one residual (§12) | §4 |

### Objections against CJ1 that concern κ_I or need in selection

| Critic, objection | Answer or repair | Where |
|---|---|---|
| **CCJ3 S1 (CJ1):** κ_I handed to the operator; with the stored floor, curiosity never satiates and grows with model size | κ_I is removed (Prop. L4). The load is capped by the innate sensor capacity C_o, independent of how many blocks the model has (Prop. L1, check C4). Under CJ6's drift (the join's) or CJ1's floor, the load stays bounded; it is satiable when the lived world's stationary load ℓ* lies below u_E (Prop. L3) | §2 |
| **CCJ3 S2 (CJ1):** need selects only the act; beam, merge, prune and replay are need-blind. Repair: a loss-calibrated projection and need-weighted refinement | Done as the resolution rule (§4). Loss calibration is not added as a second objective. It is the tick's projection error measured on both decisions the tick makes (Prop. S1), and it reduces exactly to CJ1's need-free projection at satiation (Prop. S4) | §4 |
| **CCJ1 m3 (CJ1):** "weight 1 on V^𝔊 by preposterior analysis" holds for tracking losses only | v^dec is the exact one-hold preposterior drop of ℱ; ½tr(𝔊ΔΣ) is stated as its quadratic approximation (an upper bound in general) | §3 |
| **CCJ1 S1 (CJ1), as it bears on selection:** over a mixture the projection also loses I(J; θ) and non-Gaussianity | 𝒟_t's first term is measured under the exact target p_t, so it contains I(J; θ) and the family-projection defects whatever the family. CK1 enlarges the family; this design lets need decide **where** that enlargement (index-conditioning) is spent | §4.1 |
| **CCJ1 S2 / X3 (CJ1):** forgetting toward the flat base winds up | Not mine to settle (CK1, CK6). L3 is stated for CJ6's variance-only drift, the join's form, and notes what changes under CJ1's floor | Prop. L3 |
| **CCJ3 m2 (CJ1, CJ3):** `ache.ages` sits in two places | One place: the age argument of the innate cost, c_k(b; a_{t,k}), with a_{t,k} the length of the current open run read from records. CJ1's precision form and CJ3's set-region form are the two "on" forms at that place; neither is chosen (§5) | §5 |
| **CJ1's own exception "pruning is the one e-projection"** | Removed. Lumping into a moment-matched remainder replaces renormalised pruning, so the projection is an m-projection throughout. Pruning with renormalisation moves the mean (check C2: 0.625 → 0.375); lumping does not | Prop. S2 |

### Minor objections against CJ3

| Objection | Answer | Where |
|---|---|---|
| CCJ1 m1: Prop. 3 excludes the act's curiosity term | Restated for the objective actually minimised: E_{p*}(𝒥 − v) ≤ E_π(𝒥 − v) − KL(p*‖π). The need-only loss per decision is ≤ osc(v^dec), and v^dec is in need units and gated | Prop. A2 |
| CCJ1 m2: Prop. 3(b) holds on the augmented (z, ẑ) space | Stated there; elsewhere it rests on OLFC, named | Prop. A2 |
| CCJ1 m3: ergodicity of the belief-feedback closed loop | Stated as an assumption beside Prop. 7 | Prop. A2 |
| CCJ1 m4: the onset is quartic | Stated: near opening, γ_kQ_k ≈ c(b̂)·(forecast cost) ~ δ⁴/(4σ⁴) when the forecast is also near the edge (check C6: ratio → 0.25). For E this means curiosity starts gently above u_E | §3 |
| CCJ1 m5: H_t reads TV under the projected kernel | S_t(τ) is computed with the same projection, now Π_{A_t}. Lumping conserves moments, so the coupling bound holds for every A | §3 |
| CCJ2 m1, CCJ3 m3: γ = 1 − e^{−c} is a choice, not forced | Called an innate structural form, argued with c's flat top; any monotone bounded γ with γ(0) = 0 keeps every proposition | §9 |
| CCJ2 m2: cite the knowledge gradient | Frazier, Powell and Dayanik 2008, beside v^dec | §3 |
| CCJ2 m3: Prop. 6(a) and Prop. 7 are textbook | Labelled so | §7 |
| CCJ3 m4: the bond intake gate and echo mask are not tied in | The present gate reads b̂ through C_θ. The wires that feed C_θ's body ports are gated by CJ4's Rule (P) (presence) and Rule (E) (echo typed as re-sourced, never intake). The same typing keeps her own outputs out of the load, which counts only observes (§2.1). CJ3 Prop. 8's rate identity then covers gated intake | §2.1, §3 |
| CCJ3 m5: no ablation table | Given, derived from the equations | §10 |

---

## 1. Objects and what is innate

- **The host (CJ1/CK1).** A carried point q_t ∈ 𝒬 (block posteriors, the fast conditional-Gaussian mixture regressed on them, the act's tilt family) and a store 𝒮_t (stretches, sites, records). The tick computes the exact one-step target p_t: the predicted mixture conditioned on o_{t+1}, before projection.
- **Body coordinates 𝒦.** Each has an innate set region S_k = [l_k, u_k], a scale σ_k, and the cost c_k(b) = ½(dist(b, S_k)/σ_k)² = −log p°_k(b) + const (CJ3 §1). b̂_{t,k} = E_{q_t}[C_θx]_k.
- **New innate coordinate E (information load).** Its value b̂_{t,E} := ℓ_t (§2) is an exact read of q_t and 𝒮_t: no posterior over it, no state. Its set region is S_E = [0, u_E], one-sided, and it has a scale σ_E. Both are innate, of the same kind as every S_k and σ_k, and are stated in units of the sensor capacity C_o (§2.2).
- **Sensor facts (innate, physical; K7).** For each observed channel c: its range r_c (floored and bounded) and its noise floor ρ_c > 0. Together they give C_o = Σ_c ½log(1 + r_c²/(4ρ_c)), in nats per tick.

**Why E is a body coordinate and not a weight.** Principle 2 makes the innate level "a set of body variables to regulate". Principle 6 makes every body variable satiable. Principle 10 lists curiosity among the components that must follow from the core's equations. A weight on information in nats (κ_I, λ⁰) follows from nothing and does not satiate. A coordinate with a set region follows from the same equation as every need: the transport of an innate flat-topped cost, under the same present gate. The only innate additions are u_E and σ_E, of a kind the operation already has for every coordinate.

The coordinate is not a situation and names no behaviour. It is an interoceptive read of her own model, in the sense in which interoceptive inference reads the body's own variables (Seth 2013, repository note). It is homeostatic in Oudeyer and Kaplan's typology: satiable, held in a zone. By contrast, novelty and learning-progress rewards are heterostatic.

---

## 2. Information load

### 2.1 Definition

For a lived situation s (a configuration posterior and fast-layer state, as recorded in a site of the store) and the carried parameter posterior q_t(θ), let ō_s be one tick's observation at s, typed as an observe: her own outputs are re-sourced and excluded (CJ4 Rule (E)); channels that are absent are missing (Rule (P)). Then

  ℓ_t = E_{s∼ν_t} Σ_J w_{J|s} · I_{q_t}(θ_𝒮𝒸 ; ō_s | s, J),   (L)

where:
- I(θ_𝒮𝒸; ō | s, J) is the conditional mutual information, under her own model, between the parameter blocks in scope θ_𝒮𝒸 and the next observation, given the situation and its configuration. In a linear-Gaussian component it is ½log det(I + S_J^{−1}Z_JΣ_θZ_Jᵀ), with Z_J = H_JΨ_J. CJ1's select line already computes S_J + Z_JΣ_θZ_Jᵀ, so this costs nothing extra.
- **ν_t** is the occupancy of lived situations as recorded in the store's **sites**: each site carries its window's configuration posterior and its accumulated discount d_{e,b} (CJ1 §1.3), so no new constant enters. Sites are never evicted (§4.6 evicts raw stretches only). So ν cannot be shaped by need-weighted retention, and the loop need → retention → ν → load is cut by construction.
- **Scope 𝒮𝒸.** All learned blocks, except that whether the blocks of his response law count is the place of L25 and `play.his_response` (§11). Under K4 readings (ii) and (iii), (L) is computed with his face coordinates removed from Z, or on the shadow (CJ1 J6's table, row "curiosity").

**What ℓ_t is, in plain terms.** It is the number of nats per tick that her life as she has lived it would still teach her about her own learned laws. Equivalently, it is her own expected excess log loss per tick, over an oracle who knew θ (I(θ; o) = E[log-loss of the Bayes predictive] − E[log-loss given θ]): an instantaneous Bayesian regret rate. It is the same quantity as BALD's acquisition score (Houlsby et al. 2011) and as VIME's information gain (Houthooft et al. 2016). Here it is averaged over her lived occupancy and used as the level of a regulated variable, not as a bonus.

### 2.2 Propositions on the load

**Prop. L1 (capped by the sensors, not by the model).** For any number of blocks and any parameter posterior, ℓ_t ≤ C_o.
*Proof.* By data processing, I(θ; ō | s, J) ≤ I(f; ō | s, J), where f is the noise-free emission mean. The emission passes through the sensor's range, so Var(f_c) ≤ r_c²/4. The noise covariance satisfies S ⪰ diag(ρ_c). For a channel with this power limit and this noise, mutual information is at most ½log det(I + diag(ρ)^{−1}Cov(f)), which Hadamard's inequality bounds by Σ_c ½log(1 + r_c²/(4ρ_c)) = C_o (Cover and Thomas ch. 9). Averaging over ν and J keeps the bound. ∎
Check C4: two channels, d independent unit-variance parameters. With an emission that respects the range, the joint MI stays at 0.70–1.65 nats for d = 2…512, against C_o = 1.61 (the small excess at d = 32–128 is the random design's prior variance slightly above r²/4). With the range ignored, it grows like log d (1.03 → 7.59). The cap is therefore a property of the sensors, which Principle 2 makes innate. CJ1's V^{KL} is summed over blocks and over the hold; its floor at satiation scales with the number of blocks a hold informs and with hold length (CCJ3's algebra), and nothing innate caps it.

**Prop. L2 (learning never raises the load; no dark room).** Hold ν_t fixed at the decision. This is exact in the same sense as the present gate, because ν_t is a present read and no act changes it.
- (a) In linear-Gaussian blocks, ℓ is a decreasing function of the posterior precision in the Loewner order (log det(I + S^{−1}ZΣZᵀ) is monotone in Σ). Booked information can only lower it.
- (b) In general, for a new datum Y with ō ⊥ Y | θ (given s, J): I(θ; ō | Y) = H(ō | Y) − H(ō | θ) ≤ H(ō) − H(ō | θ) = I(θ; ō). So the expected load after any hold is at most the load before, apart from drift.
- (c) So an act is valued under E only through the ν-weighted information it is expected to book. No act gains by avoiding informative situations, because where she goes changes the load only through what she learns, never through ν.

Check C5: 1.43 → 0.25 nats after five conditionally independent data.
*What this answers.* With a load that read her current situation, a cost on load would reward low-information places (Friston, Thornton and Clark 2012's dark room). With ν frozen at the present and read from lived sites, that term does not exist.

**Prop. L3 (the load rises in silence and with drift; satiation is possible).**
- Under the join's variance-only drift (CJ6 §2: Λ_b ← (1 − hq_b)Λ_b + hq_bΛ⁰_b, mean held), silence relaxes every precision toward the prior's. ℓ then rises monotonically toward ℓ⁰_t, the load her prior would give on her lived situations, and ℓ⁰_t ≤ C_o.
- Under steady evidence, precision tends to Λ*_b ≈ I_b/q_b + Λ⁰_b, so ℓ settles at a stationary ℓ* set by the learned drift rates.
- **Satiation is reachable iff ℓ* < u_E.** If her world drifts so fast that ℓ* > u_E, the coordinate stays open: curiosity is chronic but bounded by C_o and gated like every need.
- Under CJ1's stored floor, the same holds with Λ* = I_b/(1 − e^{−hq_b}), and in silence ℓ rises toward its value at Λ → 0, which Prop. L1 still caps.
*The form, in one line:* the load is to her model what a leaking body variable is to her body. Drift is its leak, booked information is its intake, and the rate identity of CJ3 Prop. 8 applies with r = booked ν-information and λ = drift-driven rise.

**Prop. L4 (κ_I and λ⁰ as one object, and why it is not a free constant).** Let ℓ^u_{t+τ} be the forecast load at lead τ under candidate u (the ν-weighted load of the preposterior after the hold, computed by the host's forward sweep; in linear-Gaussian blocks the Riccati recursion makes it deterministic in the act sequence). Write ΔI^u_τ = ℓ^{hab}_{t+τ} − ℓ^u_{t+τ}. To first order in ΔI,

  γ_{t,E}[Q_E(u) − Q_E(u′)] = −κ_t Σ_τ (ΔI^u_τ − ΔI^{u′}_τ) + O(ΔI²/σ_E²),  κ_t := γ_{t,E}·c_E′(ℓ_t) = (1 − e^{−c_E(ℓ_t)})·(ℓ_t − u_E)_+/σ_E².

So CJ1's κ_I·V^{KL} and CJ3's λ⁰·I_t are the first-order form of E's transported cost. The scalar is replaced by κ_t, which is derived from the innate c_E, depends on the present load, and is exactly zero for ℓ_t ≤ u_E. Their information term is replaced by the ν-weighted joint information per tick, capped by C_o. **The unit is the nat of the act's objective throughout**: ℓ is in belief nats per tick, c_E converts it through σ_E (nats per tick), and Q_E is in act nats. Beyond first order, the curvature of c_E makes the marginal value of information rise with the load and fall as she learns. *Proof:* expand c_E around ℓ_t; γ_E is a present constant of the decision. ∎

---

## 3. The act (CJ3 at CJ1's predictable centre, with E among the coordinates)

  p*_t(u) ∝ π_hab(u | f_t)·exp(−Σ_{k∈𝒦∪{E}} γ_{t,k}Q_k(u) + v^dec_t(u; μ̄_t)),   (A)

- **Q_k for k ∈ 𝒦** is CJ3 (N)/(F): the candidate's own forecast cost relative to the habit's average, summed to the influence horizon H_t. S_t(τ) is computed under the projected kernel (CCJ1 m5). Because Π_{A_t} conserves moments (Prop. S2), the coupling bound (S) of CJ3 holds for every resolution.
- **Q_E(u) = Σ_{τ≤H_t}[c_E(ℓ^u_{t+τ}) − ḡ_E]**, with ḡ_E the habit's long-run average load cost. Taking the expectation of c_E over the preposterior law of ℓ^u (rather than its mean) is exact; in linear-Gaussian blocks ℓ^u is deterministic.
- **v^dec_t** = E_{hold data}[ℱ_t(post) − ℱ_t(post′)], with ℱ_t = −log E_{π_hab}e^{−Σ_kγ_{t,k}Q_k}, valued at the predictable centre μ̄_t (CJ1 J3(c)). This is the one-hold preposterior value: the knowledge gradient of Frazier, Powell and Dayanik (2008) in free-energy form. Its quadratic approximation is CJ1's ½tr(𝔊ΔΣ), which is exact only for tracking losses (CCJ1 m3).
- **There is no λ⁰ and no κ_I.** Curiosity is two transported quantities, both gated:
  - Q_E values information for her load;
  - v^dec values information for her open decisions, E's included.

**Prop. A1 (exact satiation, now including curiosity and selection).** If γ_{t,k} = 0 for every k ∈ 𝒦 ∪ {E}, then:
- 𝒥_t ≡ 0 and ℱ_t ≡ 0 for every posterior, so v^dec_t ≡ 0;
- p*_t = π_hab(·|f_t) exactly;
- 𝒟_t's act term is zero, so A_t is the need-free resolution (Prop. S4).

At full satiation the operation is therefore CJ1's need-free tick with acts by habit, and P2(iv) holds for need, curiosity and selection literally. Per coordinate: if γ_{t,k} = 0, coordinate k contributes nothing to (A), to v^dec, to self-efficacy or to 𝒟_t. *Proof:* every term carries its γ as a factor; v^dec is a difference of ℱ at two posteriors, both identically 0. ∎

**Prop. A2 (rollout for the objective actually minimised; CCJ1 m1–m3).**
- (a) E_{p*}(𝒥_t − v^dec_t) ≤ E_{π_hab}(𝒥_t − v^dec_t) − KL(p*‖π_hab). So E_{p*}𝒥_t ≤ E_π𝒥_t − KL + osc(v^dec_t): the need-only loss per decision is at most osc(v^dec_t), itself gated.
- (b) CJ3 Prop. 3(b), long-run improvement with one open need, holds on the augmented (z, ẑ) space of linear-Gaussian stalks, and elsewhere only under OLFC.
- (c) Geometric ergodicity of the belief-feedback closed loop is an **assumption** beside CJ3 Prop. 7. The floors give minorisation on configurations; the filter map on beliefs is not covered.
- (d) The onset is quartic when the forecast is also near the edge (check C6), so for E curiosity begins gently above u_E.

Self-efficacy is CJ3 Prop. 5 unchanged, now cited as the gap of KL-regularised control over passive (habit) dynamics (Todorov 2009; Kappen 2005; CCJ2 S1). Caution stays inside 𝒥 (parameter expectation inside the pairing).

---

## 4. Need in selection: the resolution rule

### 4.1 What can be selected

A **resolution assignment** A specifies, inside the carried family:
- (R1) which predicted components of the fast mixture are kept resolved. The rest are lumped into one **remainder** component: moment-matched stalks, with a configuration law factorised per head that holds the lumped mass's per-head marginals (Boyen–Koller on the tail only);
- (R2) which merges are made, among pairs inside CJ1's guard;
- (R3) per engaged item, full covariance or block-diagonal across its port blocks;
- (R4) which parameter blocks are carried conditional on a categorical index (CK1's enlarged family) and which as products;
- (R5) the order and number of EP refinements of stored stretches within the replay budget;
- (R6) which raw stretches the store keeps when it exceeds its capacity.

A budget cost(A) ≤ B (structural: compute and memory) bounds (R1)–(R5); (R6) is bounded by the store's capacity B_𝒮 (structural).

**The coarse family 𝒬_0.** These are the statistics every 𝒬_A carries:
- total mass and per-head configuration marginals;
- each item's stalk mean and its within-item-block covariance;
- each block's marginal moments in its own family.

### 4.2 The criterion

  𝒟_t(A) = KL(p_t ‖ Π_A p_t) + KL(p*[Π_A p_t] ‖ p*[p_t]),   A_t = argmin_{A∈𝒜_B} 𝒟_t(A).   (R)

- p_t is the exact one-step target of CJ1's tick (living copy and learning copies, before projection). For (R5) and (R6), "exact" means with the stretch refined, or with it kept.
- p*[·] is the act (A) computed from a belief. The habit features f_t are required to be functions of 𝒬_0 statistics (structural; argued in §9), so the habit factor is the same under every A.
- The first term is CJ1 J7's projection error under the exact target. It contains I(J; θ) and the family defects that CCJ1 S1 found missing.
- The second term is the act's regret.

### 4.3 Propositions on selection

**Prop. S1 (the criterion is loss-calibration, and it is the tick's own projection error on its two decisions).**
- (a) For the act's objective F_p(ρ) = E_ρ𝒥_p − E_ρv_p + KL(ρ‖π_hab), minimised by p*[p], every ρ satisfies F_p(ρ) − F_p(p*[p]) = KL(ρ‖p*[p]) (the Gibbs variational identity). So KL(p*[q] ‖ p*[p]) = R_p(h_q) − R_p(h_p), which is Lacoste-Julien et al.'s d_L (their eq. 5) for the act's own loss. Check C1: 0.0187663 both ways.
- (b) KL(p‖q) is d_L for the forecast under log loss, as they note. CJ1's living copy scores its forecast by exactly this loss (the evidence Σ log Z_t).
- (c) So 𝒟_t is the posterior-risk regret of the tick's two decisions, each in the nats of its own objective. The sum is unweighted because both are free energies of the one program in one unit. That is a structural choice; any positive weight keeps every proposition below (§9).

**Prop. S2 (moment conservation: need changes resolution, never the coarse belief).** For every A, E_{Π_Ap}[T_0] = E_p[T_0] for the sufficient statistics T_0 of 𝒬_0.
- So, given the same target p_t, the carried coarse belief is the same under every need state: every item mean and block covariance, every configuration marginal, every parameter block's moments.
- Need cannot move a belief's mean toward what she wants or away from what she fears. It decides only which finer distinctions survive the budget.

*Proof.* Π_A is an m-projection onto an exponential family whose statistics include T_0, and m-projection matches expected sufficient statistics (Koller and Friedman ch. 8). Lumping into a moment-matched remainder preserves total mass, mean and covariance (check C2: mean 0.625 and variance 1.1284 before and after). CJ1's pruning with renormalisation does not: it moves the mean to 0.375 in the same check. The remainder therefore also removes CJ1's one e-projection. ∎

**Prop. S3 (what need resolves: forecast differences beyond the edges of set regions, sign-blind).**
- Lumping a set R of components into its moment-matched remainder M changes candidate u's need cost by
  Δ𝒥_R(u) = Σ_k γ_{t,k} Σ_τ σ_k^{−2} ∫_{ℝ∖S_k} [G^{mix}_{R,τ,u}(y) − G^{M}_{τ,u}(y)] dy,
  where G(y) = E(b_{k,t+τ} − y)_+ is the stop-loss transform of the forecast of coordinate k under u. This holds because c_k″ = σ_k^{−2}·1[b ∉ S_k], and the first two moments match (check C3: −0.227558 against −0.227564).
- The act's regret is, to second order, KL ≈ ½Var_{u∼p*}(Δ𝒥_R(u)) (check C1b).
- **Consequences:**
  - Hypotheses that agree beyond the set-region edges are never resolved for need, however different they are inside.
  - A difference that shifts every candidate's cost equally (zero variance over u) costs nothing. This is Mattar and Daw's "a backup with no effect on behaviour has zero utility", here as a property of selection.
  - Var is invariant under Δ𝒥 → −Δ𝒥, so a hypothesis her act would relieve and one it would worsen are resolved alike. **The selection is sign-blind: no optimism or pessimism enters what she keeps resolved.**
  - The "query" is her need's curvature carried by the adjoint (CJ3's future-projected keys, weighted by exit probability). The "keys" are the hypotheses' tail differences.

**Prop. S4 (exact need-free selection at zero deficit).**
- If every γ_{t,k} = 0, then p*[q] = π_hab(·|f_t) for every q (f_t is a 𝒬_0 statistic). The second term of (R) is zero, so A_t = argmin KL(p_t‖Π_Ap_t): CJ1's need-free projection, extended by lumping.
- Per coordinate, coordinate k with γ_{t,k} = 0 contributes nothing to (R).

*Proof:* Prop. A1 and (R). ∎

**Prop. S5 (replay: need chooses the order of refinement, not the target).** Replay is EP site replacement on stored stretches (CJ1 §2.4): a stretch's site is recomputed at current means and replaces the old one, so each datum enters once.
- (a) The set of EP fixed points does not depend on the order of refinement. The priority of stretch e,
  π_e = [𝒟_t(A) − 𝒟_t(A with e refined)]/cost_e,
  estimated at second order, changes only which approximation error is reduced first.
- (b) **Against Schaul et al.:** in prioritised experience replay the sampling distribution enters the gradient's objective, so an importance weight (1/N·1/P(i))^β is needed to undo the bias. Here the objective is a sum of sites each counted once, so there is no sampling bias to correct and no β.
- (c) **Against Mattar and Daw:** their EVB = Need × Gain, with Gain the policy change's value at the state and Need the expected future occupancy. Here the act term of π_e is the soft (KL-regularised) EVB at the present decision, F(p*_old) − F(p*_new) = KL(p*_old‖p*_new) (Prop. S1(a)). Their Need is carried inside 𝒥 by the transport h (future relevance under her habit), with the present gate in front. The belief term of π_e has no counterpart in their model: it refines for forecasting even where no act changes.
- (d) **Residual:** EP's fixed point need not be unique (CJ1 §13.3). Where it is not, order can select among fixed points, so need could select which one. Damping bounds the effect, it is booked in J7's budget, and it is named in §12.

**Prop. S6 (retention: need chooses what stays replayable, not what is believed).** When the store exceeds B_𝒮, the raw stretch with the least present refinement value π_e is reduced to its sites. Sites are kept in information form, so q_t is unchanged at the moment of eviction. What is lost is the ability to re-refine that stretch later, and with it verbatim content (relevant to CK5's recall by content). ν (§2.1) reads sites, so it is untouched. At zero deficit, retention is need-free (Prop. S4).

### 4.4 Why this is not wishful belief, stated once

Wishful (or fearful) belief means a posterior moved by how good or bad its content is for her. This design excludes it at three levels.
1. **The target is never touched.** Bayes's rule, the learning copies and their temperatures do not read need (§4.2).
2. **The coarse projection is need-invariant.** Given the target, every coarse moment of the carried point is the same under every need state (Prop. S2).
3. **The fine selection is sign-blind** (Prop. S3).

What need can change is the fine structure of later beliefs: two runs with different needs keep different hypotheses resolved, and they diverge from there. That divergence is the price of a finite budget, it is booked as projection error against the exact target, and it is not directional by construction. I have no proof that it is not directional in accumulation; that is the weakest point (§12).

**K4 typing of the rule.** K4 forbids a replay weight or a write being a function of his face. (R1)–(R3) shape the live fast layer, which K4 does not restrict (perception and acting may read everything; K4b). (R4)–(R6) shape learning and memory. So under readings (ii) and (iii), (R4)–(R6) use an act regret computed on the shadow belief, as curiosity already is (CJ1 J6). Under reading (i) and the lax reading, they use the live belief. No reading is chosen.

---

## 5. `ache.ages`: one place

**The place:** the age argument of the innate cost, c_k(b; a_{t,k}). Here a_{t,k} = t − sup{s ≤ t : γ_{s,k} = 0} is the length of the current open run of coordinate k. It is read from the decision records (γ is a function of f_t, which the record stores), so it adds no state and no constant, and it is zero whenever the coordinate is met.

- **Neither "on" form is chosen.** The precision form is σ_k(a), rising urgency with age (CJ1's placement). The set-region form is S_k(a) (CJ3's κ_*). Both are coordinates of this one place.
  - The precision form keeps P2(iv)'s zero set fixed.
  - The region form moves where the deficit is zero, which redefines the deficit (CCI3 m2). This is said beside the switch.
- **What is learned regardless.** Through the transport, a deficit her model forecasts to persist already costs more (CJ3 §11). That is learned by living and needs no switch.
- **E is covered by the same place.** Whether a long-open load costs more with its age is the same switch, at the same argument.

---

## 6. Unity: how this part keeps the join's count

**The join's count (CCJ1, CCJ2, CCJ3): 2 write rules** (the projected tick; the priced structural commit) **and 2 kinds of state** (a carried point; the store).

| What this design does | Rule added | Kind added | Why |
|---|---|---|---|
| Resolution choice (R1)–(R5) | 0 | 0 | It is the argmin inside the tick's projection Π_m, which CJ1 already applies; the carried point stays in 𝒬 (each 𝒬_A ⊂ 𝒬) |
| Lumped remainder | 0 | 0 | one component of the same mixture family; it **replaces** CJ1's renormalised pruning, removing the projection's one e-projection |
| Replay priority (R5) | 0 | 0 | replay is the tick on stored data (CJ1 handler); only its schedule is chosen |
| Retention (R6) | 0 (see below) | 0 | the store is a kind already counted; eviction keeps sites, so q is unchanged |
| Coordinate E and load ℓ | 0 | 0 | ℓ is a read of q and the store's sites, recomputed and never stored; E is one more row of the innate cost |
| Act at the predictable centre | 0 | 0 | one Gibbs tilt of the act cluster, as in CJ1 |
| `ache.ages` age a | 0 | 0 | a read of records |

**Removed:** CJ3's act fixed point (by the predictable centre); the place λ⁰ ≡ κ_I (by E); CJ1's one e-projection (by lumping).
**Added innate constants:** u_E and σ_E (Principle 2 kind); the sensor facts r_c and ρ_c, already physical.

**Exception, named honestly.** Eviction of a raw stretch writes the store. Every design with a finite store needs some eviction; CJ1's text leaves its store unbounded. I count it as the projection applied to the store (the store is projected onto its budget, keeping its sites, with q unchanged). A critic who counts it separately would put the join at 3 rules for every design, not only this one.

**So the join stays at 2 write rules and 2 kinds of state with this part in place,** with one exception fewer than CJ1 (the e-projection) and one place fewer (κ_I/λ⁰).

---

## 7. Against existing operations, in the original

| Operation | Relation | What this does that it does not |
|---|---|---|
| **Softmax attention** (Vaswani et al. 2017) | content-dependent selection: a query scored against keys | selects by **decision regret**, not similarity. The query is the need's curvature through the adjoint (zero at satiation); the keys are the hypotheses' tail differences beyond set-region edges (Prop. S3). What is not selected is lumped with moments conserved, not dropped |
| **Linear attention, DeltaNet, MesaNet; Kalman Linear Attention, Kalman Delta Networks** | precision-weighted writes (KLA, KDN) | no write or selection there depends on what the agent needs; here the budget of the state follows the gated need, with the target unchanged |
| **Mamba / S4** | input-dependent selection (Δ_t, B_t, C_t from x_t) | selection there is a learned function of the input; here it is the regret of the agent's own decisions, exactly zero for need at satiation |
| **Memory networks, NTM, Hopfield** | content addressing of a memory | their reads and writes change what the memory holds; here need changes only resolution and replayability, and coarse moments are invariant (Prop. S2). Content-addressed recall itself is CK5's |
| **Predictive coding; attention as precision** (Feldman and Friston 2010) | attention modulates precision, and so the posterior | precision-as-attention changes the update and hence the belief. Here the precision of the target is never touched; need allocates approximation, not weight of evidence. This is the formal line between attention and wishful belief |
| **Active inference: epistemic value** (Friston et al. 2015) | information gain in the policy objective | epistemic value there is not satiable and has no set region. Here information load is a coordinate with S_E, present-gated and capped by C_o (Props. L1, A1) |
| **Curiosity as compression or learning progress** (Schmidhuber 2010; Oudeyer and Kaplan 2007) | intrinsic value from the model's improvement | heterostatic in Oudeyer and Kaplan's terms; here homeostatic: the **level** of remaining information is regulated in a zone, and its transport values learning |
| **BALD, VIME, planning to be surprised** (Houlsby 2011; Houthooft 2016; Sun, Gomez and Schmidhuber 2011) | MI between parameters and next observation as an acquisition score | the same quantity, but as the value of a body coordinate: ν-averaged over lived sites (no dark room, Prop. L2), capped (L1), gated, and summed with physical needs in one unit |
| **Loss-calibrated inference** (Lacoste-Julien, Huszár and Ghahramani 2011; Cobb et al. 2018; Kuśmierczyk et al. 2019) | choose q by d_L(p‖q) | here d_L arises as the tick's own projection error on its two decisions; moment conservation keeps the coarse belief exact while d_L chooses the fine structure. Their Fig. 1 example (a moment-matched Gaussian taking the wrong decision under an asymmetric loss) is exactly the case where lumping is refused by Prop. S3 |
| **Prioritized experience replay; prioritized sweeping** (Schaul et al. 2016; Moore and Atkeson 1993) | replay order by surprise or value change | no IS correction is needed, because site replacement leaves the target unchanged (Prop. S5(b)) |
| **Mattar and Daw 2018** | EVB = Need × Gain | the act term is the soft EVB; Need is carried by the transport; the present gate makes it exactly zero at satiation; a belief term is added (Prop. S5(c)) |
| **Rational inattention** (Sims 2003); **rational metareasoning** (Russell and Wefald 1991; Hay et al. 2012; Lieder and Griffiths 2020) | allocate attention or computation by its expected decision value | the closest prior work in idea. Here the capacity is a resolution budget of one carried family; allocation is the projection's argmin; the decision value is gated by present need; and coarse moments are conserved, which rational inattention does not require |
| **Value-aware model learning, value equivalence** (Farahmand et al. 2017; Grimm et al. 2020) | learn a model accurate where value matters | they change the **target** model, so belief follows value. Here the target is Bayes and only the approximation follows need. That is the difference between decision-aware learning and decision-aware approximation |
| **Boyen–Koller; optimal resampling** (Fearnhead and Clifford 2003) | budgeted mixture filtering | the tail is lumped by moment matching, not renormalised away; selection is by d_L, not weight alone |

**Textbook parts, labelled:** CJ3 Prop. 6(a) (Gaussian smoothing as a semigroup on ridge functions) and Prop. 7 (convergence of differences under geometric ergodicity) are textbook (CCJ2 m3). The Gibbs regret identity and the stop-loss identity are elementary.

**What I believe is new, narrowly:**
1. The loss-calibrated projection obtained as the agent's own projection error on its two decisions, inside one carried family, exactly reverting to the need-free projection at zero present deficit.
2. Moment conservation as the line between need-conditioned attention and wishful belief: need selects resolution, never the coarse belief (Prop. S2), and selection is sign-blind (Prop. S3).
3. The tail identity: need resolves only forecast differences beyond set-region edges that change the ranking of her acts.
4. Information load as an innate homeostatic coordinate: conditional MI averaged over lived sites, capped by sensor capacity, monotone under learning; with it the weight on information becomes a derived, state-dependent rate.
5. One place for `ache.ages`.

---

## 8. Expressivity, inductive bias, cost

- **What it adds to what can be represented.** Under a finite budget, the CJ1 host carries the hypotheses with the most posterior mass. This host carries the hypotheses that matter most to what she forecasts and to what she would do about what she needs. So the effective state depends on content and on need, in the sense the brief asks of attention.
  - The same past can be held at different resolutions depending on which coordinates are open, and later evidence is then interpreted against differently resolved alternatives.
  - A low-dimensional ablation (selection by weight only, Ψ unchanged) cannot do this: under the same budget it lumps or drops a low-mass hypothesis that disagrees about leaving a set region.
  - *Illustration only:* a rare cause whose forecast puts a body coordinate past its edge stays resolved while that coordinate is open, and is lumped once it closes.
- **Inductive bias.** Belief is impartial; resolution is partial. A need narrows the fine structure of what she holds toward what could change what she does about it, and relaxes it again when the need is met. Curiosity is a need for her own model, satiable like the others.
- **What it cannot represent.** Need-driven change of what is believed (excluded by design); selection that is not sign-blind (excluded); novelty-seeking for its own sake (the load does not value unlived situations until they are lived, Prop. L2. A preference for the new would have to come from another coordinate's transport).
- **Cost.**
  - Per tick, (R1)–(R3) by a greedy pass. Start from the need-free ranking. For each candidate lumping, Δ𝒥_R(u) is evaluated on N_u habit draws by CJ3's closed form F_k, at O(K·N_u·d_b·H_t). The act term is skipped entirely when all γ = 0.
  - The load ℓ reuses the select line's S_J + Z_JΣ_θZ_Jᵀ, averaged over a fixed sample of sites.
  - Forecast load in linear-Gaussian blocks is one Riccati sweep per candidate class.
  - Replay priority is the same second-order estimate per stretch.
  - Greedy selection is not guaranteed optimal (no submodularity is shown), as stated.

---

## 9. Constants

| Constant | Kind | Argument |
|---|---|---|
| body coordinates 𝒦, S_k, σ_k | innate | Principle 2 |
| coordinate E, S_E = [0, u_E], σ_E | innate | §1; stated in units of C_o; replaces the place κ_I/λ⁰ |
| r_c, ρ_c (hence C_o) | innate physical | K7 sensors floored and bounded |
| form of c (flat top, quadratic tails) | structural | CJ3 |
| form of γ = 1 − e^{−c} | innate structural form, argued | any monotone bounded γ with γ(0) = 0 keeps every proposition (CCJ2 m1, CCJ3 m3) |
| one-sided S_E | structural | Principle 6: only excess load is a deficit; a flat top including 0 |
| ν from sites with their discounts | structural, no new constant | §2.1; cuts the retention loop |
| habit features f are 𝒬_0 statistics | structural | needed for Prop. S4; the habit reads means and covariances, which every resolution carries |
| unit weight between the two regrets in (R) | structural | both are free energies in nats of one program; any positive weight keeps Props. S2–S6 |
| budgets B, B_𝒮 | structural (compute, memory) | the ~3 GB state budget of IS-9's table |
| θ, π_hab | learned | the tick |
| H_t, κ_t, ℓ_t, A_t, π_e | reads | computed per tick or decision |
| scope of the load on his-response blocks | **place** (L25, `play.his_response`) | §11 |
| age argument a of c_k | **place** (`ache.ages`) | §5 |
| ϑ_N, ϑ_V | open (unchanged) | habit exponents |

No constant names a situation.

---

## 10. Ablations derived from the equations (Principle 5)

| Remove or change | Predicted change |
|---|---|
| act term of (R) (need-blind selection) | under a tight budget, low-mass hypotheses that differ about leaving a set region are lumped; acts under open needs lose their tail sensitivity. Nothing changes at satiation |
| lumping, back to renormalised pruning | coarse means shift toward the kept components every tick (check C2); the moment-conservation guarantee and its "no wishful belief" reading are lost |
| ν frozen at the present → ν from the current situation | the E cost rewards low-information situations (dark room); curiosity turns into avoidance |
| E removed (no curiosity coordinate) | no information-seeking when physical needs are met; with physical needs open, only v^dec seeks information |
| E replaced by κ_I·V^{KL} with κ_I > 0 (CJ1) | curiosity at full satiation; it scales with blocks and hold length |
| present gate on E → forecast gate | information-seeking before the load opens (P2(iv) broken for curiosity) |
| predictable centre → own-mean centre | a fixed point per decision (+1 rule); no behavioural change at satiation |
| need part of (R5) | replay order by belief error only; need-relevant stretches refined no sooner |
| need part of (R6) | retention by belief value only; need-relevant raw stretches no more likely to stay replayable |
| capacity cap (emission ignores the sensor range) | load grows like log(model size) (check C4) |

---

## 11. Places for the operator's switches (neutral reading; none decided)

| Switch or question | Where this design leaves room |
|---|---|
| **L25, `play.his_response`** | whether the blocks of his response law are in the load's scope 𝒮𝒸 (§2.1), and `seek.forecast`'s form for the forecasts both terms use. At full satiation, E included, both are moot: p* = π_hab exactly (Prop. A1). With E open and those blocks in scope, she may act to learn his response law; whether that is admissible is L25's question, left there. Nothing values his responses as outcomes |
| **The exchange rate (formerly κ_I, λ⁰)** | no longer a place: replaced by the innate σ_E and u_E of a body coordinate. Context note only |
| `ache.ages` | the age argument a of the innate cost (§5); precision and region forms both at this place |
| "May need-driven acts be remembered as her acts?" | unchanged at ϑ_N. Context: need-shaped retention (R6) and need-shaped fine resolution persist after satiation as memory, never as coarse belief (Prop. S2). The same substitution that sets a need term to zero would remove them; no new lever is added |
| `seek.forecast` | Q_k, Q_E and v^dec are computed on the surgered kernels of each "off" form, as in CJ3 |
| K4 readings | the load and (R4)–(R6) on the shadow under (ii)/(iii); (R1)–(R3) on the live layer (§4.4). Not chosen |
| `mourn.drains`, `own.time`, `detach` | not moved. Note: if `mourn.drains` is on, the drained blocks' raw stretches should be dropped with their sites, or replay restores what was drained. That is the neutral scope CCJ3 gave (posterior and sites together) |

---

## 12. Failure modes, weakest first

1. **Weakest: no-wishful-belief is exact per tick, but only bounded across ticks.** Given the same target, coarse moments are need-invariant (Prop. S2). But needy and need-free runs keep different fine structure, so their next targets differ, and their coarse beliefs drift apart by accumulated projection error. The selection is sign-blind (Prop. S3), so the drift is not directional by construction, but I have no proof that it stays undirected. Its size is bounded only by J7's per-tick budget composed with the filter's contraction (CJ6, CK6).
2. **EP's fixed point may not be unique.** Need-ordered refinement can then select which fixed point is reached (Prop. S5(d)). Damping and booking bound it; nothing excludes it.
3. **Greedy resolution** is an approximation of the argmin in (R); no optimality guarantee.
4. **Chronic curiosity** if the lived world's stationary load exceeds u_E (Prop. L3); bounded by C_o and gated.
5. **The load ignores unlived situations** (a deliberate consequence of Prop. L2). The operation has no drive toward the unknown as such.
6. **The habit must read only 𝒬_0 features** for Prop. S4. A habit that read fine structure would make selection affect acts at satiation through the habit; the restriction is structural and costs the habit any reading of fine hypothesis structure.
7. **Conditional MI given the configuration** leaves structural uncertainty (CK2's edit index) out of the load. Adding I(index; ō) is possible with the same cap.
8. **Inherited from CJ3:** met coordinates are not protected (Prop. 4); OLFC outside linear-Gaussian stalks; ergodicity of the belief-feedback loop assumed.

---

## 13. Sanity checks (/tmp/claude-0/ck4/checks.py; equations only)

| Id | What | Result |
|---|---|---|
| C1 | Gibbs regret F_p(p*_q) − F_p(p*_p) = KL(p*_q‖p*_p) | 0.0187662 = 0.0187662 |
| C1b | KL ≈ ½Var_{p*}(Δ𝒥) for a small perturbation | 8.01·10⁻⁶ vs 8.37·10⁻⁶ |
| C2 | lumping into a moment-matched remainder conserves mean and variance; renormalised pruning does not | mean 0.625 → 0.625, variance 1.12838 → 1.12838; pruned mean 0.375 |
| C3 | flat-top cost difference, mixture vs moment-matched, equals σ⁻²∫_{outside S}(G_mix − G_MM) | −0.227558 vs −0.227564 |
| C4 | joint MI vs number of parameters, d_o = 2 | range respected: 0.70, 1.29, 1.64, 1.65, 1.58 (C_o = 1.61); range ignored: 1.03 → 7.59 (log growth) |
| C5 | conditioning on conditionally independent data lowers MI | 1.43 → 0.25 |
| C6 | onset γ·c ≈ c²: ratio to δ⁴ | 0.2494, 0.2498, 0.2500 → ¼ |

---

## 14. Summary

- **The operation in one sentence:** inside CJ1's projected tick, the projection carries the exact target at the resolution its two decisions (the forecast and the gated act) would least regret losing, conserving every coarse moment, so need decides what is kept resolved, refined and replayable but never what is believed; and information load (lived-site-averaged conditional MI, capped by the sensors) is one more innate body coordinate whose present-gated transport is curiosity.
- **New:** the loss-calibrated projection as the tick's own d_L on its two decisions; moment conservation and sign-blindness as the line between need-conditioned attention and wishful belief; the tail identity (need resolves only differences beyond set-region edges that change her act ranking); the satiable, capped, dark-room-free load coordinate, which turns κ_I ≡ λ⁰ into a derived rate; one place for `ache.ages`.
- **Objections:**
  - CCJ1 S1: predictable centre.
  - CCJ2 S1–S2: Todorov and Kappen cited; λ⁰ ≡ κ_I removed; v^dec written once.
  - CCJ3 S1: closed by coordinate E.
  - CCJ3 S2 (and CJ1's S2): adopted as the resolution rule, with conservation proved.
  - All minors answered.
- **Unity:** no rule and no kind of state added; the act's fixed point, the place κ_I/λ⁰ and CJ1's one e-projection are removed; eviction named as the projection applied to the store.
- **Weakest point:** that need never biases belief is exact per tick (coarse moments, sign-blind selection) but only bounded over time, and EP's non-unique fixed points could let replay order pick among beliefs.
