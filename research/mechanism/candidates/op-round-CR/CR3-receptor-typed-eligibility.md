# CR3: Receptor-typed eligibility. The join's learning step is one neoHebbian operation. Every term the tick adds to a log-density is a local potential. Its gain is a monomial in a few broadcast modulators, and a fixed receptor matrix types which modulators each potential may carry. Plasticity is the same pooling run through eligibility traces that are first induced, then converted. The join is the case where conversion is immediate. IS-9 per need becomes four properties of the modulators: a zero baseline, multiplicative action, no receptor on any expectation or target, and a need-free source. The tape clause becomes an efference veto. The design weight becomes a ratio modulator whose age profile can be a box (the join) or a leaky trace (a brain). Nothing is added: 2 write rules, 2 kinds of state

Designer CR3, round CR (widening; full pace), 2026-12-14. Slot (00-brief.md, CR3 row): *new field: three-factor plasticity and neuromodulation (Frémaux & Gerstner 2016; Gerstner et al. 2018; Doya 2002). The join's typed learning sites, gates and need-free filter read as eligibility traces and modulatory signals. Which typing a brain could implement and which it could not. IS-9 and need-freeness as properties of a modulatory signal. No named emotion variables.*

**Read.** Round CR's 00-brief.md (binding); research/mechanism/problem-core-operation.md; brief.md (Goal, Long-term goal, Principles); problem-internal-state-v2.md (IS-9 as carried); constraints.md §1–3 (K4, K4b, K5–K9, K12, K13, K16); report.md (the summary, Report 93, the open-questions list with its round-CQ context notes). Round CQ: CQ1 §§0–2, 3, 5.9, 6–9 (the host); CQ2 §§2.4–2.6 (the tape clause, (BDW), (PCI)), the design my slot touches most; critic-CCQ1.md (Z3, on the chart site's weight), critic-CCQ2.md §10 and critic-CCQ3.md §13 (the CR slots each proposes: CCQ2's CR3 is this slot; CCQ3's CR5, "one broadcast gain", touches it).

**No validation was run.** No simulation of her, no partner, no scenario, no gate, no benchmark. Five equation checks (K1–K5, §12) are in /tmp/claude-0/cr3/checks.py, output in checks.out. Each evaluates one identity on fixed or random numbers. None is a model of her.

**Independence.** I read no other round-CR design.

**Nothing in the mechanism is named.** Modulators are indexed by the *type of their source*: an innate body coordinate k, the tape's production ratio, the predictive's spread, her own emission event, a structural verdict, another party's emission event. None is indexed by a meaning. Brain neuromodulators (dopamine, noradrenaline, acetylcholine, serotonin) appear only in §5, as a reading with citations. They are not parts.

---

## 0. The operation in one paragraph

Fix a parameter block θ_b of the join, carried as a Gaussian belief (m_b, P_b) in natural parameters (h_b, P_b), h_b = P_bm_b. Every learning site and every fast term the tick forms is a **potential** ψ_τ, a log-factor. Each potential carries a **local score** whose shape is post ⊗ pre: for a log-linear site, ∇_θψ_τ = (T(y_τ) − ∇A(θx_τ)) ⊗ x_τ. A small vector of **modulators** μ_t ≥ 0 is broadcast. Each modulator is a rectified function of one source, and each has a fixed **baseline**: 0 for the zero-baseline class, 1 for the unit-baseline class. Two fixed **receptor matrices** R^in and R^out (exponents in [0, 1], entries argued) type which modulators a potential may carry, at induction and at conversion. A potential's gain is the monomial G_τ(μ) = Π_mμ_m^{R_{τm}}.

The operation is one log-linear pooling, applied with a kernel. A fast term enters its target law at once at gain G^in·G^out. A plastic term first enters an **eligibility trace** of natural-parameter increments at gain G^in. A conversion fraction G^out then moves it from the trace into the block. The trace is consumed as it converts, so no datum is counted twice.

The join's generalised-Bayes step is the case G^out ≡ 1 (immediate conversion), with R^in carrying the join's three site weights: robustness, K4 typing and the need-removing design weight.

The operation adds three things:
- an **induction/conversion split**: a datum's attribution can wait for a later need-free, outcome-free signal (a structural verdict, or the producer's emission arriving at an unknown latency);
- **graded exponents**: the join's box-windowed design weight and a leaky, local one become points of one family, with a stated leak bound;
- a **brain-level typing audit**: what a receptor-typed circuit can implement exactly, what only approximately, and what not at all.

**The one-line form.**

  Q⁺(z) ∝ Q⁻(z)·exp( Σ_{τ∈𝒯_fast} G^in_τ(μ_t)G^out_τ(μ_t)·ψ_τ(z; t) )   (fast: the act, the sensing objective, the store value)
  ε_{b,t} = a_b ⊙ (ε_{b,t−1} − κ_{b,t−1}) + Σ_{τ∈𝒯_b} G^in_τ(μ_t)·δη_τ(t),  κ_{b,t} = g_{b,t} ⊙ ε_{b,t},  g_{b,t} = G^out_b(μ_t) ∈ [0, 1]
  (h_b, P_b) ← (h_b, P_b) + κ_{b,t}   (plastic: every block of the join)   (RT3)

Here δη_τ(t) = (∇²-weighted score, curvature) is the natural-parameter increment of site τ at its Laplace point, defined in §2.4, and ⊙ acts per natural-parameter coordinate. At G^out ≡ 1 the trace holds nothing between ticks and (RT3) is the join's (GB) step (Prop. 1).

---

## 1. Objects (shapes and spaces)

| Object | Space | Notes |
|---|---|---|
| block θ_b | ℝ^{d_b} | every block of CQ1 §1.3: chart φ_c, party law Λ's (Θ, Δ̄, Δ_a), widths, levels α^{(i)}, rate GLMs, recall and relation blocks, λ, D, κ, … |
| belief (h_b, P_b) | ℝ^{d_b} × S^{d_b}_{++} (diagonal or block-low-rank in practice) | natural parameters of the join's block conditional |
| potentials ψ_τ, τ ∈ 𝒯 = 𝒯_fast ⊔ ⨆_b𝒯_b | log-factors on z (fast) or on θ_b (plastic) | each with a pre factor x_τ ∈ ℝ^{p_τ} and a post factor y_τ |
| modulators μ_t = (μ^γ_{1..K}, μ^ν, μ^ρ, μ^d, μ^v_{c∈𝒞_t}, μ^o_{a}) | [0, ∞)^M | §2.2; M = K + 3 + |𝒞_t| + |parties| |
| baselines μ̄_m | {0, 1} | structural: zero class {μ^γ_k, μ^d, μ^v, μ^o}; unit class {μ^ν, μ^ρ} |
| receptor matrices R^in, R^out | [0, 1]^{𝒯×M} | structural typing, §2.3 |
| eligibility trace ε_b | ℝ^{d_b} × (diag or low-rank sym.) | pending natural-parameter increments of block b |
| trace decay a_b | [0, 1] per coordinate | reference row 1 (no loss) |
| ratio trace ℓ_t | ℝ | the log of μ^ρ, §2.2(c) |

A **zero-baseline** modulator multiplies its potential to exactly 0 at rest. A **unit-baseline** modulator leaves its potential unchanged at rest. The baseline is a property of the source's rectifier, not a learned value (§2.2).

---

## 2. The operation

### 2.1 Potentials and their local scores

Every term the join's tick adds to a log-density is a potential:
- **Fast potentials** 𝒯_fast. Examples: the habit log-density log π_hab(u) and the costs −Q_k(u) in the act; the sensing weights tr(W^kΣ) in (S^φ); the store's release value terms (Rel′); the speech batch's need tilt.
- **Plastic potentials** 𝒯_b. These are the join's typed sites on block b: (LIFT), (W), the pinball sites of the levels, the counting sites, the chart site (CQ5's coarsened form), the (CE) imagination site, λ's prequential sites, and ϑ_N's site (N′) when ϑ_N > 0.

**Locality (the two factors).** For a log-linear site, ℓ_τ(θ) = ⟨θx_τ, T(y_τ)⟩ − A(θx_τ), where x_τ are the pre factors (the party-symmetric features φ(a, X) read from p⁰, for instance) and y_τ the post observation. Then

  ∇_θℓ_τ = (T(y_τ) − ∇A(θx_τ)) ⊗ x_τ,  ∇²_θℓ_τ = −(x_τx_τᵀ) ⊗ ∇²A(θx_τ).   (LOC)

The score is a post-synaptic error times a pre-synaptic activity: the two Hebbian factors of the three-factor framework (Frémaux & Gerstner 2016, eq. for the generic rule dw/dt = η·M(t)·e(t), with e built from f(pre)·g(post)). For the lift site, the post factor is the lift posterior's expectation E_𝔏[T(u)] of the act that, through her own production map, would have produced the other party's emission. So in neural terms the post factor is her own motor code driven by observation, minus its prediction. Sites that are not log-linear in θ (the chart's flow layers) have a non-separable score. They are local per layer only as backpropagated quantities, which is where §5 marks a brain-level limit.

### 2.2 The modulators: sources, rectifiers, baselines

Each modulator is a rectified scalar map of one source, read before the potential it multiplies is evaluated (it is predictable), except μ^d and μ^o, which are event indicators:

(a) **Need gates**, zero baseline: μ^γ_{k,t} = h(c_k(C_{θ,k}m⁰_t)), with h(x) = 1 − e^{−x} (the join's gate), c_k the flat-topped innate cost (zero on the set region S_k), and **m⁰ the need-free filter's mean**. So μ^γ_k = 0 exactly when the present deficit on k is zero.

(b) **Predictive gain**, unit baseline: μ^ν_t = ν(tr Ŝ_t / tr S^{ref}), computed from the predictive's spread before o_t, with ν(1) = 1 and ν bounded in [ν_lo, ν_hi]. *This replaces the join's innovation-reading robustness weight m̂ on log-score sites* (CCQ1 Z3, CQ5 K5: a weight that reads o_t makes a log score improper). Where the join keeps m̂ on score-matching sites, which stay proper under any positive weight (CN1), m̂ is kept there as an R^in entry on those sites only. The bounded-influence role of m̂ is taken by the censoring of (CEN), which is part of the observation model and not a weight.

(c) **Ratio modulator**, unit baseline: μ^ρ_t = exp(ℓ_t), with

  ℓ_t = Σ_{k≥0} β_k·log r̂_{t−k},   (RATIO)

where r̂_s is the join's tape estimator of π_hab(u_s)/π_s(u_s) (times the timing and speech factors; CQ2 (RN)), and **β = (β_k) ∈ [0, 1]^ℕ is the age profile**. The join's (BDW) is the box profile β_k = 1[k < W_t], with W_t the variance-budgeted window. §4.4 treats the general profile. r̂_s ≡ 1 on every tick with γ_s ≡ 0, so ℓ_t = 0 on any history whose profile support saw no open need.

(d) **Efference event**, zero baseline: μ^d_t = 1 on the coordinates of a potential's post factor that her own draw at t produced (her proposals, Poisson counts, flips, composition, draft seed), and 0 elsewhere. It is a corollary-discharge indicator, read from the tape.

(e) **Structural verdict**, zero baseline: μ^v_{c,t} = clip(log W_t(c)/log(F_c/ρ_c), 0, 1) for each candidate edit c in play. This is rule 2's e-wealth as a fraction of its fixed price: 0 when the bet has not risen, 1 at commit. It is a read of rule 2.

(f) **Producer arrival**, zero baseline: μ^o_{a,t} = 1 on ticks when party a's next emission event on the relevant group arrives (an occupancy flip of a's channel). It is used only by conversion (§2.5, hold row).

No modulator is a function of his emissions *evaluated as an outcome of her act* (Principle 6, M5 of CQ2). μ^o is a timing indicator for a likelihood. It is not a value. No modulator reads a forecast's location through need: (a) reads p⁰, (b) reads a spread.

### 2.3 The receptor matrices (the typing), stated once

R^{in}_{τm} and R^{out}_{τm} give the exponent with which potential τ carries modulator m at induction and at conversion. The gain monomials are

  G^in_τ(μ) = Π_m μ_m^{R^in_{τm}},  G^out_b(μ) = Π_m μ_m^{R^out_{bm}} (conversion is typed per block).

**Reference typing (the join's, written as receptors):**

| Potential class | μ^γ_k | μ^ν | μ^ρ | μ^d | μ^v | μ^o |
|---|---|---|---|---|---|---|
| act cost −Q_k (fast) | 1 (own k only) | 0 | 0 | 0 | 0 | 0 |
| habit log π_hab (fast) | 0 | 0 | 0 | 0 | 0 | 0 |
| sensing weight W^k (fast) | 1 (own k) | 0 | 0 | 0 | 0 | 0 |
| store release term ϑ_Rγ^Σ_kKL (fast) | 1 (γ^Σ, own k) | 0 | 0 | 0 | 0 | 0 |
| speech tilt (fast, class 2) | 1 (own k) | 0 | 0 | 0 | 0 | 0 |
| lift sites (LIFT), in | 0 | 1 | 1 | veto (§2.6) | 0 | 0 |
| chart, level, counting, width, λ sites, in | 0 | 1 | 0 | veto | 0 | 0 |
| (CE) site, in | 1 (γ^Σ) | 0 | 0 | veto | 0 | 0 |
| ϑ_N site (N′), in (only at ϑ_N > 0) | via the tilt score itself | 0 | 0 | — (§2.6) | 0 | 0 |
| every block, out | 0 | 0 | 0 | 0 | 0 (reference) | 0 (reference) |
| p⁰, p⁰Σ, p^χ (conditioning) | 0 | 0 | 0 | 0 | 0 | 0 |

K4 typing (χ^{K4}) is not a modulator: it is **connectivity**. An R^in row is either present (the site exists on that source) or absent (no synapse). That is the sense in which K4's readings are structural.

**Admissibility rules (the typing's content):**
- **T1.** R_{τ,γ_k} > 0 only on potentials of 𝒯_fast whose target is an act, a precision, a sampling proposal or a release, and of 𝒯_b only on (CE) and (N′). Never on a potential whose role is an expectation, a law's target, a conditioning step, or a modulator source.
- **T2.** A modulator's source must not be downstream of any potential that carries a need receptor. The modulator graph is acyclic with respect to need receptors. That is why μ^γ reads p⁰ and not p.
- **T3.** Zero-baseline modulators act only through monomials, never additively.
- **T4.** R^out has no need column, no outcome column and no column whose source reads her own draws.

### 2.4 Plastic potentials: induction

The natural-parameter increment of site τ on block b at tick t, at the block's current Laplace point m_b, is

  δη_τ(t) = ( ∇ℓ_τ(m_b) − ∇²ℓ_τ(m_b)m_b ,  −∇²ℓ_τ(m_b) ),   (INC)

so adding it to (h_b, P_b) is one Laplace (Gauss–Newton) step on that site. By (LOC), both halves are outer products of post and pre factors: the first is the two-factor Hebbian term, the second the pre-pre covariance times the post's local curvature. **Induction** writes it into the trace at the induction gain:

  ε_{b,t} = a_b ⊙ (ε_{b,t−1} − κ_{b,t−1}) + Σ_{τ∈𝒯_b} G^in_τ(μ_t)·δη_τ(t).   (IND)

The curvature half is a per-synapse precision: the trace of "how sure this weight is" (Aitchison et al. 2021: synapses that track a mean and a variance, with uncertain weights learning faster). Under the join's diagonal or block approximation it is local to the synapse.

### 2.5 Conversion

  κ_{b,t} = g_{b,t} ⊙ ε_{b,t},  g_{b,t} = G^out_b(μ_t),  (h_b, P_b) ← (h_b, P_b) + κ_{b,t}.   (CONV)

The trace is consumed by what converts, so each datum's mass is converted at most once (Prop. 4).

**Reference row (the join):** R^out ≡ 0, so g ≡ 1 and ε holds nothing across ticks.

**Hold row (reported, not the reference):** for a block b inside the scope Ω(c) of a candidate edit c in play,

  g_{b,t} = 1 − max_{c∈𝒞_t : b∈Ω(c)} μ^v_{c,t}  while no edit commits;  at a commit of c, the trace of every b ∈ Ω(c) converts into c's blocks (capture);  at removal of c from play, it converts into b.   (HOLD)

On the hold row the **predictive reads (h_b + ε_b, P_b + ε^P_b)**, so pending data still forecast. What waits is only *which block* they are attributed to. A hold horizon H_hold caps how long mass can wait. At H_hold it converts into b, and the truncation is booked in A1.

A second hold source, μ^o, is available for the lift on heavy-tailed latencies. The pre factor's trace is held until the producer's emission arrives, instead of using the fixed window h. It is reported as a row beside CQ3's latency classes and is not adopted.

### 2.6 The efference veto (the tape clause as a modulator)

For every plastic potential τ whose post factor y_τ contains coordinates produced by her own draw at t,

  G^in_τ ← G^in_τ·(1 − μ^d_t) on those coordinates.   (VETO)

This is the join's tape clause, "no site whose expected score under the block's own law vanishes identically", written as a gate. The excluded sites are exactly those whose expected induction increment E_{π_θ}[∇log π_θ] = 0. The veto *gates*. It does not *cancel* by subtracting an efference prediction. The difference matters at the brain level (Prop. 5).

**ϑ_N's site** is the one admitted own-draw site: (N′) = ϑ_N[∇log Λ(u_t | 0) − ∇log Λ(u^{(1)}_t | 0)]. In receptor form it is an own-act eligibility (her act's score) minus a baseline eligibility (the first proposal's score), with ϑ_N as the conversion factor. That is the shape of the classic reward-modulated three-factor rule (node perturbation; Williams 1992; Fiete & Seung 2006), with **the need tilt in the place of an outcome**. Its expected value is ϑ_N × the tilt score, identically zero at γ ≡ 0. §9 says what room this leaves. Nothing is decided.

### 2.7 Fast potentials: the same pooling at once

For a fast target (the act law, the sensing objective, the release value), (RT3)'s first line is applied with conversion at once. Under the reference typing, the act is

  π_t(u) ∝ π_hab(u)·exp(−Σ_kμ^γ_{k,t}Q_k(u)),

which is the join's (PT′) target. (PT′)'s exact sampler is itself a modulated process. Proposals come from the habit. A Poisson stream of N ~ Poisson(c_t) "objection" events arrives, each vetoing the proposal with probability X_n/c_t. The acceptance probability is then e^{−X(u)} (K1). The total gate rate c_t = Σ_kμ^γ_k(Q̄_k − Q^min_k) is the rate of the objection stream, so at c_t = 0 there are no objection events and the habit is drawn exactly.

### 2.8 Iteration over time, and what learns

- **Per tick:** read the modulators (§2.2), form fast targets (§2.7), induce (IND), convert (CONV), then commit (rule 2) when a wealth crosses its price. The wealth W_t(c) is itself an unleaky multiplicative integrator of bets, and its crossing is a phasic event that also drives μ^v's conversion.
- **What learns:** every block through (IND)/(CONV) at the join's sites. Modulator *sources* are reads of learned blocks (the cost scales of c_k are innate; C_θ is learned need-free). **The receptor matrices are not learned** (§11: structural, argued: they are the guarantee, and a learned typing could learn to undo IS-9). The trace decay a_b is 1 at the reference. On the local row (§4.4), the age profile's leak rate λ is a hyperparameter of learning, with its leak bound reported.
- **Credit over time:** within the trace for the hold rows. Through the join's own path pairs for the act. Through the lift's production maps for the self slot.

---

## 3. The join as a special case, and the count

### 3.1 The correspondence

| Join object (CQ1/CQ2) | In (RT3) |
|---|---|
| (GB): p ∝ q⁻·exp(−Σ w_site loss_site) on blocks, Laplace-projected | (IND)+(CONV) at g ≡ 1 (Prop. 1) |
| site weight w_{a,t} = m̂_t·χ^{K4}_a·ρ̂_t | G^in = (μ^ν or m̂ on score-matching sites)·(μ^ρ at the box profile); χ^{K4} as connectivity |
| gates γ_k from p⁰ | zero-baseline modulators μ^γ_k with T2 |
| p⁰ (need-free filter) | the population with no need receptors on any potential; T2 makes it the modulators' source |
| tape clause | (VETO) |
| (BDW) window | the box age profile of (RATIO) |
| (PT′) | the fast pooling with the Poisson objection stream |
| (PCI) path pairs | unchanged (a fast potential's exact sampler; §5 marks it non-local) |
| rule 2's wealth and commit | an unleaky multiplicative modulator and its threshold crossing |
| ϑ_N's site (N′) | the one own-draw eligibility, converted at ϑ_N |

### 3.2 Count

- **Write rules: 2.** (IND) and (CONV) are rule 1's condition step, split into induction and conversion. At the reference row they are rule 1's (GB) step verbatim. Capture on the hold row is part of rule 2's existing edit, which already assigns sufficient statistics to the edited blocks.
- **Kinds of state: 2.** The trace ε_b is a pending natural-parameter increment of the same exponential family as the block's belief. It is the same kind of object as the join's learning copies (a point of 𝒬⁺), split by attribution. At the reference row it is empty between ticks.
- **Exceptions:**
  - at the reference row: +0, since CQ1's 8 folded (14 apart) are unchanged. One substitution: μ^ν replaces m̂ on the log-score sites, which *removes* CCQ1 Z3's impropriety rather than adding a clause.
  - on the hold row: +1 apart (A1: hold-horizon truncation), folded into A1.
  - on the local row (§4.4): +1 apart (the age-profile leak, Prop. 6), folded into class 2's booking.

**So it enters the join without a new rule or kind of state, and it replaces part of it:** the site-weight algebra, the gate's definition and the tape clause become one receptor table.

---

## 4. Propositions (arguments, not rigorous proofs)

### Prop. 1 (reduction). At g ≡ 1, (IND)+(CONV) equals one Laplace step of the join's (GB) on every block.
With g ≡ 1, κ_t = ε_t and ε_{t+1} = Σ_τG^inδη_τ(t+1). So (h, P) gains Σ_τw_τ(∇ℓ_τ − ∇²ℓ_τm, −∇²ℓ_τ). Then m_new = P_new⁻¹h_new = m + P_new⁻¹Σw_τ∇ℓ_τ, the preconditioned three-factor update: modulator × (post ⊗ pre), scaled by the synapse's own uncertainty. For a Gaussian site the identity is exact (K4). ∎

### Prop. 2 (IS-9 per need is a property of the modulators). Suppose
- (M1) every need modulator has a zero baseline with h(0) = 0;
- (M2) it acts only through monomials (T3);
- (M3) no potential of an expectation, a conditioning step, a law's target or a modulator source carries it (T1);
- (M4) its source is need-free (T2).

Then for each k, at present deficit zero on k, every effect of need k on the present act is exactly zero, whatever the other needs are and whatever the history.
*Argument.* By (M4), μ^γ_k reads m⁰. m⁰ is the mean of a filter in which no potential carries a need receptor (M3), so it does not depend on any need-chosen garbling or on any other gate. By (M1), c_k = 0 gives μ^γ_k = 0. By (M2), every potential carrying μ^γ_k is multiplied by 0. There is no additive route, so the act's target π_hab·exp(−Σ_{j≠k}μ^γ_jQ_j) contains nothing from k. The act's start for timing is (PCI)'s present-cost start, which has no cross-tick state, so history does not reach the act through the policy. History reaches it only through learned blocks and the store, which is the class-2 route: written under (M3) with the ratio modulator, corrected in expectation (Prop. 6 at the box profile). ∎

*Which condition does which work.* Drop (M4), so the gate reads p: need j's sensing changes m, which changes c_k(Cm), and a closed need's gate can open through another need's attention. That is per-need IS-9 lost, and it is exactly CQ1's reason for p⁰, now stated as acyclicity. Drop (M2), for example an additive tonic term: K5 shows a floor ε gives total variation ≈ 0.35ε·ΔQ at satiation, small but not zero. Drop (M1), for example a smooth rectifier without a hard zero (softplus): the same leak. Drop (M3): need biases an expectation, which the line forbids.

### Prop. 3 (need-freeness of writes is a property of the ratio modulator). At the box profile, E_𝔻[μ^ρ_t·δη_τ(t) | 𝓕] equals the need-free design's expected increment for every site whose features depend on decisions inside the window. The leak beyond the window is bounded by mixing (CQ2 M3′).
This is CQ2's (RN) with the weight read as a modulator: a unit-baseline signal that is exactly 1 on any window with no open need. "Need-free filter" and "need-free design" are then two different receptor facts. The first is an *absence* of receptors on a population (M3/M4). The second is the *presence* of a compensating unit-baseline modulator on the plastic sites that read decisions need shaped.

### Prop. 4 (trace conservation). For a datum inducing mass 1 at s, the converted total is Σ_{t≥s}g_tΠ_{s≤r<t}a(1 − g_r).
It equals 1 at a = 1 whenever g is eventually positive (no double counting, no loss). At a < 1 and constant g it equals g/(1 − a(1 − g)) < 1 (K3: 0.8108 at a = 0.9, g = 0.3). Unconverted mass is forgotten before it is attributed: what a brain would call a decayed tag.

### Prop. 5 (veto against cancellation). With the efference veto, a self-produced post coordinate adds nothing to the trace. With subtractive cancellation, where the post factor is y − ŷ_efference and ŷ is an exact prediction, it adds a zero-mean term of variance Var_π(T(u))·‖x‖². The block then diffuses at rate η²·Var per tick with no drift. With an inexact prediction ŷ = E[T] + b, it also drifts at η·b⊗x.
So the tape clause's guarantee holds exactly under gating. Under cancellation (the cerebellum-like negative-image mechanism of Bell et al. 1997) it holds only in expectation and only if the prediction is unbiased. A brain that cancels rather than gates turns her own noise into a slow random walk of the act law. This is an ablation prediction (§10).

### Prop. 6 (the age profile: box, leaky, and the leak bound). For any profile β ∈ [0, 1]^ℕ, the reweighting μ^ρ = Πr_{t−k}^{β_k} targets, per decision of age k, the geometric interpolation π_hab^{β_k}π^{1−β_k}/Z_k of the need-free and lived kernels (exactly for known ratios; K2). Its log second moment is at most Σ_kβ_km_{t−k}, by Jensen on x^β with CQ2's per-tick m_s. The remaining need in a site's expected increment is bounded by

  ‖E_𝔻[μ^ρδη] − E_{𝔻⁰}[δη]‖ ≲ Σ_k (1 − β_k)·ε_k·c̄_{t−k}·‖δη‖_∞,   (LEAK)

with ε_k the total-variation sensitivity of the site's feature law to the decision at lag k (zero beyond the features' lag support) and c̄ that tick's gate rate.
- **Box** (β_k = 1[k < W_t], the join): leak only beyond W_t, where CQ2 bounds it by mixing.
- **Leaky** (β_k = λ^k, one integrator ℓ_t = λℓ_{t−1} + log r̂_t): a local, online form. Its leak is weighted toward old decisions, which the features' lag sensitivities ε_k already discount, and its second moment is ≤ Σλ^km_{t−k}, a leaky budget.
- **Sum of exponentials** (a bank of integrators): approximates a box to any accuracy on a fixed lag support (the Laplace-transform construction of time cells), but not the data-dependent W_t.

With estimated ratios, E[r̂^β] ≤ r^β (Jensen), so fractional exponents bias the weight downward. This is booked in A1. ∎

### Prop. 7 (the act's exact sampler as an objection stream). With N ~ Poisson(c) and each objection accepted with probability 1 − X_n/c, X_n ∈ [0, c], the acceptance probability is e^{−E X} (K1: 0.4057 against 0.4066).
This is the join's identity, restated. A circuit can realise it as a population firing at rate c_t whose spikes each veto the current proposal with a probability set by one sampled cost. At c_t = 0 it is silent and the habit passes unaltered.

---

## 5. The typed sites as a brain's: which typing a brain could implement, and which it could not

This section is a reading, not part of the mechanism. "Implementable" means: by local quantities (pre, post, a few broadcast scalars, synapse-held traces), online, with the precision and timing known for cortical and subcortical plasticity.

| Join object | Brain reading | Implementable? | What is lost locally |
|---|---|---|---|
| lift site score (T(y) − ∇A)⊗x | Hebbian pre × post in a population that both acts and is driven by observing others through its own motor code (mirror-type; Keysers & Gazzola 2014, already credited by CQ1) | yes, for log-linear sites | non-log-linear chart layers need backpropagated errors. Locally they would need a feedback-alignment or e-prop-type approximation (Bellec et al. 2020; Murray 2019) |
| Laplace precision half of (INC) | per-synapse uncertainty; learning rate ∝ variance (Aitchison et al. 2021) | yes (diagonal) | off-diagonal precision across synapses |
| m̂ (innovation-reading weight) | a gain computed from the current error | yes, but improper (CCQ1 Z3) | replaced by μ^ν, set by expected spread before the datum, as cholinergic expected-uncertainty signals are read (Yu & Dayan 2005) |
| χ^{K4} | connectivity: whether a synapse from a source exists | yes, exactly | nothing; this is the cleanest typing a brain has |
| need gates from p⁰ (T2) | need-sensing neurons with rectified output, acting on receptor-bearing populations only | **form yes; brains appear not to obey T2**. Hunger-sensing AGRP neurons are silenced by sensory detection of food before ingestion (Chen et al. 2015; Betley et al. 2015), so they read forecasts and need-modulated sensing. Their activity also acts as a negative-valence *teaching* signal (Betley et al. 2015), which T1 forbids for every site except (N′) and (CE) | exact zero needs a hard rectifier and receptors without constitutive activity; any tonic floor leaks (K5) |
| p⁰ | a parallel population lacking need receptors, fed upstream of need-modulated sensing | yes for **covert** precision choice (gain changes after a branch point); **not** for overt sensing (gaze, head turn): the unmodulated sample then does not exist | overt sensing must be typed as an act with its own ratio, not as a garbling |
| tape clause | an efference-copy gate on plasticity (corollary discharge; Crapse & Sommer 2008; Poulet & Hedwig 2006 for timed gating) | yes, if timed precisely | under cancellation instead of gating, Prop. 5's diffusion and drift |
| (BDW) design weight | a slow unit-baseline modulator integrating log-ratios of how much each act was need-shaped | **leaky form only** (Prop. 6). The data-dependent hard window W_t needs a stored per-tick history and a backward search | the box becomes a leaky profile, with the leak bound (LEAK) |
| r̂ by fresh proposals | the per-act ratio from a few resampled proposals | approximately (sampling-based codes) | fresh independent proposals per decision are costly; a plug-in ratio adds bias |
| (PCI) path pairs with common random numbers | none local | **no** | a learned critic (the join's plug-in fallback) with its booked bias |
| rule 2's wealth and threshold | an unleaky integrator per hypothesis whose crossing triggers a phasic reset (noradrenergic "interrupt" on unexpected change: Bouret & Sara 2005; Dayan & Yu 2006) | integrator with a leak: approximately; Ville's guarantee needs no leak | a leak breaks the time-uniform guarantee |
| (HOLD) capture | synaptic tagging and capture (Frey & Morris 1997); eligibility traces converted by a later neuromodulator, seconds to minutes (Yagishita et al. 2014; He et al. 2015; Brzosko et al. 2015; Bittner et al. 2017; Gerstner et al. 2018) | yes, on behavioural time scales | horizons longer than trace lifetimes (He et al.: about 3–10 s) need a replay route; the join's store is that route |
| (N′) own-draw site | the reward-modulated three-factor rule's shape (node perturbation) with the tilt in the place of an outcome | yes | — |

**Doya's four metaparameters, placed** (Doya 2002 maps them to dopamine, serotonin, noradrenaline and acetylcholine):
- *learning rate*: the join's site gains and per-synapse precision (μ^ν, (INC)'s curvature);
- *inverse temperature of action*: the join has none. Need acts through the tilt's size μ^γ_kQ_k, not through a temperature, so no broadcast "randomness" gain exists, and adding one would make the act's spread depend on something other than present cost;
- *discount*: the (PCI) horizon H and the trace decay a;
- *prediction error of value*: absent by Principle 6 and the tape clause, except at (N′).

**The brain-level summary.**
- A brain could implement the join's typing as receptor expression and connectivity: K4, T1, T3, the efference gate and a leaky ratio modulator.
- It could not implement:
  - the data-dependent hard window;
  - path pairs with common random numbers;
  - a need-free population for overt sensing.
- It is known not to obey T2. Mammalian need neurons read forecasts and teach (Betley et al. 2015; Chen et al. 2015).
- The join's need-freeness of expectations and of writes is therefore **stricter than a mammalian brain's**. This is a fact for the ablation testbed (Principle 5; brief, long-term goal on competing theories), not a recommendation either way.

---

## 6. What the operation can do that the join cannot, and the reverse

**It can:**
1. **Attribute a datum after a later signal arrives**, without the store. On the hold row, data that a pending structural edit would explain are held and captured by whichever structure commits. The join instead absorbs them into the old block and relies on store replay to re-split. For recent data, (HOLD) is cheaper and needs no raw window. With μ^o, it can also bridge a variable latency between pre and post, so the lift is not tied to a fixed window h.
2. **Write the design weight as a family.** Box (the join), leaky (local) and banked profiles are points of (RATIO), with one leak bound and one second-moment bound. The join has only the box.
3. **Keep the chart's log-score site proper** while keeping a gain on it (μ^ν, predictable), where the join's m̂ makes it improper.
4. **State IS-9 and need-freeness as checkable wiring facts**: (M1)–(M4), T1–T4, row by row in one table. A new site added later is admissible if and only if its row satisfies them. The join states the same content clause by clause.
5. **Give ablation predictions per receptor** (§10), as Principle 5 asks at the level CCQ2 named.

**The join can and it cannot (outside the reference row):**
1. The hard, variance-budgeted window with exact unbiasedness inside it. Locally, only a leaky profile with bias (Prop. 6).
2. Exact timing improvement by path pairs with common random numbers.
3. Retroactive re-attribution of *old* data, beyond the trace horizon. That needs the store.
4. Exact need-freeness under overt sensing in a local circuit.

At the reference row the two are the same operation (Prop. 1).

---

## 7. Against existing operations, in the original

| Operation | What (RT3) does that it cannot | What it does that (RT3) cannot |
|---|---|---|
| **Softmax attention** (Vaswani et al. 2017) | broadcast gains whose typing guarantees what can never modulate what; need gates with an exact zero; eligibility with delayed, need-free conversion | content-addressed mixing over many positions with learned QKV; (RT3)'s content selection lives in the join's recall and sensing, not in the gain |
| **Linear attention, DeltaNet, Gated DeltaNet** (Schlag et al. 2021; Yang et al. 2024, arXiv 2412.06464) | their write k⊗v with a data-dependent β_t or decay α_t is a two-factor write with an untyped third factor. (RT3) types the factor, gives it a baseline, splits induction from conversion and carries a precision half | parallel scans, scale |
| **S4, Mamba** | Mamba's selective Δ_t is an input-dependent gate on every coordinate's write, learned end-to-end: a modulator with no typing, no baseline and no guarantee of zero effect. (RT3)'s gains are fixed in form and need-free by wiring | HiPPO memory, hardware efficiency |
| **Fast weights, TTT** | writes from others' emissions only, gated off on her own draws (VETO); conversion held for verdicts | arbitrary inner losses |
| **NTM, DNC, memory networks** | erase/add gates are untyped third factors; (RT3) types them and makes the store's release a need-gated fast potential that never reaches content | differentiable addressing programs |
| **Modern Hopfield** (Ramsauer et al. 2021) | its β is a global gain on retrieval sharpness. (RT3) has no such global gain on expectations (T1) | one-shot completion |
| **Predictive coding, active inference** (Parr & Friston 2017 read neuromodulators as precisions over likelihoods, transitions and policies) | precision is need-gated only on the sensing objective and never on an expectation; prior preferences are not in the generative model, so need never biases a forecast; own outputs gated out of learning | one free-energy functional; the policy precision as a single learned gain |
| **Three-factor rules** (Frémaux & Gerstner 2016; Izhikevich 2007; Gerstner et al. 2018) | the third factor is never an outcome of her act (no reward prediction error); its typing is a receptor matrix with stated admissibility; a Bayesian precision trace; conversion conserves mass | outcome-driven credit for her own acts (excluded here except at (N′)) |
| **e-prop, RFLO** (Bellec et al. 2020; Murray 2019) | the learning signal is a typed, need-free modulator, and the eligibility is of a probabilistic site, not of a loss gradient | approximate BPTT for arbitrary recurrent nets |
| **Backpropamine** (Miconi et al. 2019; K16 already lists it as known) | Backpropamine's modulator is a learned network output trained on task loss, with retroactive conversion through an eligibility trace. (RT3)'s modulators are fixed-form reads with baselines, its typing is not learned, and nothing optimises an outcome | the modulator's policy itself is learned |
| **ANML** (Beaulieu et al. 2020) | a learned network gating another's plasticity, with no guarantee of what it may gate | meta-learned gating for continual learning |

**Credited, with what survives.**
- Frémaux & Gerstner 2016 and Gerstner et al. 2018 give the induction/conversion form. What survives is the typing, the baselines, the precision half and the no-outcome conversion.
- Doya 2002 gives the metaparameter map. What survives is the finding that the join has no action-temperature and no value error.
- Aitchison et al. 2021 give the per-synapse precision.
- He et al. 2015 give distinct traces converted by distinct modulators, which motivates R^out as a matrix rather than one gain.
- Synaptic tagging and capture (Frey & Morris 1997) motivates (HOLD).

---

## 8. Expressivity, inductive bias, learning, cost, failure modes

**What it represents.**
- Everything the join represents (Prop. 1).
- In addition, attribution decided after the datum, by a need-free and outcome-free signal.
- A continuum of design weights.
- The receptor table as the single object that says what can shape what.

The state's richness is the join's: the trace is not a new place for content. *Illustration only, not a part:* when a new regularity in another party's timing begins to win its bet, the last few seconds of his emissions are learned into the new structure rather than smeared into the old one.

**What it cannot represent.**
- Outcome-modulated learning of her own acts (by typing, except at (N′)).
- A global gain on expectations (T1), so nothing like a mood-wide sharpening of forecasts.
- Holds longer than the trace horizon without the store.

**Inductive bias, argued.** Plasticity in brains is three-factor (Gerstner et al. 2018), so the bias is the brain's form. The typing constrains it where the brief does:
- need acts on precision, sampling and acts, never on what she believes (Principles 2 and 6);
- she does not learn from her own dice;
- what she learns from others' bodies is weighted to remove need.

The bias toward fixed, unlearned typing is deliberate: the typing *is* IS-9.

**Learning.** As in the join, by generalised-Bayes sites. Here they are read as induction and conversion, with the precision trace as each synapse's learning rate. There is no objective on outcomes.

**Stability.** At the reference row, the join's (Theorem S′, Prop. C). On the hold row, the held mass is bounded by H_hold·sup‖δη‖ and the predictive reads it, so forecasts are unchanged. On the leaky row, the ratio's second moment is bounded by the leaky budget (Prop. 6).

**Cost (M1).**
- At the reference row: zero added.
- Hold row: one pending natural-parameter copy per block in an edit's scope while the edit is in play (diagonal: d_b floats each).
- Leaky row: one scalar integrator in place of a window of W_max stored ratios. Cheaper than the join.

**Failure modes, weakest first.**
1. **Hold too long.** A slow-to-decide edit holds mass until H_hold, and attribution then defaults to the old block. This is the same outcome as the join, at extra memory cost.
2. **Leaky profile under long need-open stretches.** The leak bound grows with Σ(1 − λ^k)ε_kc̄. If features have long lag support, the local form keeps visible need in writes.
3. **μ^ν's form.** A gain from expected spread is proper but weaker than m̂ at bounding influence. It relies on censoring for heavy tails (CQ3).
4. **A tonic floor in any implementation of μ^γ** (K5) breaks exact IS-9.
5. **Veto mistiming.** A late efference gate lets own noise in (Prop. 5).

---

## 9. Room for the operator's switches and recorded questions (neutral reading; none decided)

| Switch or question | Where the operation leaves room |
|---|---|
| **IS-9 (binding)** | (M1)–(M4) per need; class-2 writes through μ^ρ at the box profile. The leaky row is a booked approximation, not a reading of IS-9 |
| **ϑ_N** ("may need-driven acts be remembered as hers") | the conversion factor of the one own-draw eligibility (N′). In brain terms, this switch is where a reward-modulated three-factor rule on her own acts would enter, with the need tilt as its signal. Betley et al. 2015 is a fact beside it, not an argument |
| **K4 readings, K4b** | connectivity rows of R^in (which sources have synapses on which sites). Conditioning is never gated |
| **`seek.forecast`, L27, L25** | T4: no outcome column in R^out. An "on" cell of `seek.forecast` would add potentials to the act, not modulators of plasticity. L27 (b) would be a need-gated fast potential with its own satiation, which T1 admits |
| **`mourn.drains`** | a decay a_b < 1 on blocks learned from one party: forgetting of converted mass is not in (RT3). Only unconverted mass decays (Prop. 4). So the switch sits outside the trace, at the join's places |
| **`own.time`** | whether traces (and the leaky ratio integrator) decay in world time or in session time while she is off |
| **Repair: erasing or overlaying** | on the hold row, capture into a new structure leaves the old block unchanged (overlay-like) for held data. Older data follow the join's ω_er |
| **CCQ3's "one broadcast gain"** | T1 forbids a broadcast gain on expectations. A broadcast gain on acts only would be a new fast potential's modulator with a zero baseline. Whether one is wanted is not this design's to decide |
| `detach`, `letgo.operator`, `bond.any`, `hostile.binds`, `protest.valued`, `ache.ages`, `depth.*`, `attn.feeds`, `disclose.valued` | places as CQ1 §9; nothing here moves them |

**No fixed prompt text for Claude is proposed.** Claude's words enter as in the join (return typing). No modulator reads them.

---

## 10. Ablations derived from the equations (Principle 5)

| Remove | Predicted change |
|---|---|
| R^in on μ^ρ (the ratio modulator) | her learned manner moves toward acts she took under need, in proportion to Σε_kc̄ over her life |
| (VETO) → cancellation | the act law random-walks at η²·Var per tick with no drift if the efference prediction is unbiased, and drifts if it is biased (Prop. 5) |
| T2 (gates read p, not p⁰) | a closed need's effect on acts reappears while another need steers sensing: per-need IS-9 fails, all-needs IS-9 survives |
| (M1) hard zero → softplus floor | a small need effect at satiation, TV ≈ 0.35·ε·ΔQ (K5) |
| μ^ν → m̂ on the chart site | the chart learns a narrowed law (CQ5 K5: variance 0.902) |
| hold row → reference | after a structural edit commits, the new block starts without the last held seconds, and the old block carries them until replay re-splits |
| precision half of (INC) | equal learning rates for sure and unsure weights: slower early learning, more forgetting late |

---

## 11. Constants

| Constant | Kind | Value / how set |
|---|---|---|
| R^in, R^out entries | structural | the table of §2.3, argued by T1–T4. It is the typing of the join, not a fit. Not learned, because a learned typing could learn to undo IS-9 |
| baselines μ̄_m | structural | 0 for event and need sources (so zero effect at rest), 1 for corrective gains (so no effect at rest) |
| rectifier h | structural | 1 − e^{−x}, the join's; needs h(0) = 0 with a hard zero |
| ν(·), [ν_lo, ν_hi] | hyperparameter of learning | ν(1) = 1; bounds keep the site's temperature in the join's range |
| trace decay a_b | structural (reference) / hyperparameter (local row) | 1 at the reference; on the local row set from the hold horizon |
| age profile β | structural | box with the budgeted W_t at the reference (CQ2's v̄, W_max); λ^k on the local row, λ a hyperparameter with its leak bound reported |
| H_hold | hyperparameter of learning (hold row only) | bounded by memory |
| verdict map in μ^v | structural | wealth as a fraction of rule 2's own price; no new constant |
| ϑ_N | switch | unchanged |

---

## 12. Checks run (/tmp/claude-0/cr3/checks.py; output in checks.out; equations only)

| Check | What | Result |
|---|---|---|
| K1 | Poisson objection stream: E[Π(1 − X_n/c)], N ~ Poisson(2.5), E X = 0.9 | 0.4057 against e^{−0.9} = 0.4066 |
| K2 | fractional-exponent reweighting equals the geometric interpolation of kernels; E[r^β] ≤ 1 | 0.407904 = 0.407904; E[r^{0.4}] = 0.877 |
| K3 | trace conservation (Prop. 4) | a = 1: 1.0 (immediate or delayed); a = 0.9, g = 0.3: 0.810811 = g/(1 − a(1 − g)) |
| K4 | Laplace natural-parameter step equals preconditioned three-factor update (Gaussian site) | identical |
| K5 | tonic floor ε on a need gate at satiation | TV 0, 3.5·10⁻⁴, 3.5·10⁻³ at ε = 0, 10⁻³, 10⁻² |

---

## 13. Sources

**Read for this design (record: abstract or summary checked this session):**
- Betley, Xu, Cao, Gong, Magnus, Yu & Sternson, "Neurons for hunger and thirst transmit a negative-valence teaching signal", Nature 521:180–185, 2015. https://pubmed.ncbi.nlm.nih.gov/25915020/
- He, Huertas, Hong, Tie, Hell, Shouval & Kirkwood, "Distinct eligibility traces for LTP and LTD in cortical synapses", Neuron 88(3):528–538, 2015. https://pmc.ncbi.nlm.nih.gov/articles/PMC4660261
- Aitchison, Jegminat, Menendez, Pfister, Pouget & Latham, "Synaptic plasticity as Bayesian inference", Nature Neuroscience 24:565–571, 2021. https://arxiv.org/abs/1410.1029
- Gerstner, Lehmann, Liakoni, Corneil & Brea, "Eligibility traces and plasticity on behavioral time scales: experimental support of neoHebbian three-factor learning rules", Frontiers in Neural Circuits 12:53, 2018. https://arxiv.org/abs/1801.05219

**From prior reading, not re-checked this session:**
- Frémaux & Gerstner, "Neuromodulated spike-timing-dependent plasticity, and theory of three-factor learning rules", Front. Neural Circuits 9:85, 2016.
- Doya, "Metalearning and neuromodulation", Neural Networks 15:495–506, 2002.
- Izhikevich, "Solving the distal reward problem through linkage of STDP and dopamine signaling", Cereb. Cortex 17:2443, 2007.
- Yagishita et al., Science 345:1616, 2014.
- Brzosko, Schultz & Paulsen, eLife 4:e09685, 2015.
- Bittner et al., Science 357:1033, 2017.
- Frey & Morris, Nature 385:533, 1997.
- Chen, Lin, Kuo & Knight, "Sensory detection of food rapidly modulates arcuate feeding circuits", Cell 160:829, 2015.
- Yu & Dayan, Neuron 46:681, 2005.
- Dayan & Yu, Network 17:335, 2006.
- Bouret & Sara, Trends Neurosci. 28:574, 2005.
- Bell, Han, Sugawara & Grant, Nature 387:278, 1997.
- Crapse & Sommer, Nat. Rev. Neurosci. 9:587, 2008.
- Poulet & Hedwig, Science 311:518, 2006.
- Williams, Mach. Learn. 8:229, 1992.
- Fiete & Seung, Phys. Rev. Lett. 97:048104, 2006.
- Bellec et al., Nat. Commun. 11:3625, 2020.
- Murray, eLife 8:e43299, 2019.
- Miconi, Rawal, Clune & Stanley, "Backpropamine", ICLR 2019.
- Beaulieu et al., "Learning to continually learn" (ANML), ECAI 2020.
- Parr & Friston, J. R. Soc. Interface 14:20170376, 2017.
- Marder, Neuron 76:1, 2012.
- Schlag, Irie & Schmidhuber 2021.
- Yang, Kautz & Hatamizadeh, arXiv 2412.06464.
- Ramsauer et al., ICLR 2021.

**Repository:** research/mechanism/candidates/op-round-CR/00-brief.md; op-round-CQ CQ1, CQ2, critic-CCQ1–3; brief.md; problem-core-operation.md; problem-internal-state-v2.md; constraints.md; report.md.
