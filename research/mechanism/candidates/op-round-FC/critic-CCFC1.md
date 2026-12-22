# CCFC1: depth and originality (round FC)

Critic CCFC1, round FC, 2026-12-22. I checked each central claim by hand. Each verdict is **true**, **true under a named condition**, or **false**. Algebra I redid is shown in short form. Where I only followed a designer's proof without redoing it, I say so.

## 1. Count

| Design | Equations | Assignments, honestly counted | Against FB1 (3 equations, 4 assignments) |
|---|---|---|---|
| FC1, the join in depth | 3 | 6 (m, a, c, ρ, z, read) | longer by 2 |
| FC2, how firmly | 3 | 4 (χ, Λ, c, read); Λ needs a 5 × 5 matrix exponential per pool | same |
| FC3, a course that can be renewed | 3 | 5 (6 if the map χ is counted) | longer by 1–2 |
| FC4, one law of lasting change | 3 | 8 (e, m, c, ρ, N, M, g, read) | longer by 4; 7 after repair 1 below |
| FC5, held by movement | 3 | 4 | same (adds the rectifier and the mark) |
| FC6, openness | 3 | 4 | same |

Every design is within three equations. Only FC4 is above seven assignments, and section 2 gives a repair that brings it to seven.

## 2. The designs

### FC1: the join in depth

**Strongest form.** FB1's movement, with eight numbers per direction that belong to the pair. These numbers are a running ratio of two sums, so they need no extra count. One certificate, computed by iteration on the trained weights, says which conditions hold for any clocks and any cutting of time. A two-person result says which pairs can rest and which must keep moving.

**The certificate (§3.1): true, under the condition that a stays in a bounded range.** I redid the sharpness example.
- With W = 10·I in a pool of five, the worst-case second difference is h = 20. The certificate needs p ≤ 10 − 20s − ln(4(1 − s)/s). The best s solves s(1 − s) = 1/20, so s = 0.0528 and p ≤ 4.67.
- The true symmetric place uses 10(1 − 1.25s) instead. It vanishes where s(1 − s) = 0.08, so s = 0.0877 and p = 5.18. Both numbers are right.
- I checked the step in the contraction that FC1 leaves implicit. Any set of quantities either contains the leader or does not. With s* ≤ ½, its share then obeys c(1 − c) ≤ s*(1 − s*) along the whole path. So G is the right matrix.
- The claim "for life, at the worst a" needs a to be bounded. But a = z₁:₈/z₉ is an average of the ratios ψ₁:₈/ψ₉, and that average is bounded only if ψ₉ is bounded away from zero.
- *Repair:* write ψ₁:₈ = ψ₉ ⊙ tanh(φ) times a learned scale. Then a is always an average of bounded values, and no assignment is added.

**The critics' cancellation law needs clocks in a fixed ratio (§3.2): true.** I redid the turn-taking map.
- After rescaling, one round is [[α, k], [0, 1]] followed by [[1, 0], [−k, α]]. The product has determinant α² and trace 2α − k².
- By the Schur–Cohn test, both roots lie inside the unit circle exactly when k < 1 + α. This gives β < (1 − κ)·coth((1 − κ)τ/2): 2.16 at τ = 1 and 1.10 at τ = 3, with the limit 2/τ near κ = 1.
- **Something the file does not say:** with *mutual* (same-sign) cross influence, the same map has trace 2α + k². It is stable exactly when β < 1 − κ, which is the fixed-speed threshold. So turn-taking turns only the **one-way, rotating** part into instability. This is the discrete twin of FC5's result that rotation moves holding between directions. Turns that stop one clock act like a rotation sampled at the wrong phase.
- The modes are marginal (one clock at zero), not stable. By continuity the result still holds for turns in which the stopped clock merely runs slowly.
- *Repair for the law:* bound the ratio of the clocks in [1/r, r]. Then look for one weighted KL that decreases in both corner modes, which is the standard common-Lyapunov question for switched systems. I have not solved it, and FC1's open question 3 is the right place for it.

**The bounds for two opposed people (§3.3): true.**
- x₀, x_c and θ check: 0.958, 0.707 and 0.533 at κ = 2; 0.995, 0.816 and 1.303 at κ = 3. The bracket θ/(2 − x₀) to θ/x₀ checks: 0.511 to 0.557, and 1.297 to 1.310.
- The "gone" argument is sound. For κ > 1, a positive right-hand side forces the helped person above x₀. The opposed person would need κy − artanh y > θ, which never happens.
- The endless round follows from Poincaré–Bendixson at fixed positive speeds. With turn-taking clocks (§3.2) it is not proved.
- "The lean protects" is a correct reading. It is FC1's best original point.

**Other objections.**
- *z is a sum without forgetting.* In a life, a's rate of change falls like one over the time together, so after a year an evening teaches nothing. This is CCFB3's objection to FB4, and it is not answered here. *Repair:* keep evidence per kind of moment, as FC4's matrix N does, but only for the eight pair numbers. The cost is a small matrix, not an assignment.
- *Main doubt, stated by FC1 itself:* strength may not be paid over slowness. The certificate then reports "no two sets of leaders pass". That is an honest exit.

**Ruling: in.** It is the most correct file of the round.

### FC2: how firmly

**Strongest form.** FC2 changes the movement: memory passes through a transition table, written by the moment, before the telling is added. With zero self-columns this is an exact input-output HMM filter. With a particular self-column it has FB1's resting places. The design separates *telling* (evidence) from *changing* (transition).

**Contains the fading best guess: true, under three conditions.**
- The update c ← normalise(c·e^{ΛΔt} ⊙ e^{EξΔt}) is the forward filter.
- Condition (i): the emission is log-linear in the state.
- Condition (ii): each pool is a separate hidden variable. Once pools read one another, the design is a factored (Boyen–Koller-type) approximation, not the joint filter of 5⁴ states. "Exact for any number of quantities" holds per pool only.
- Condition (iii): the windows are conditionally independent. FC2 itself notes that overlapping 0.8 s windows break this.

**Contains all of FB1's resting places: true in silence, or with E = 0.**
- The rates λ_ki ∝ exp(½(m_i − m_k) + s_ki), with s symmetric, satisfy detailed balance at c ∝ e^m. So c = softmax(Wc + b) are exactly the rests.
- I redid the two-quantity flow: dy/dt = −4λ cosh(y/2) sinh((y − wz)/2). At w = 0 this is −2λ sinh y, with the threshold at w = 2. Both are correct.
- Stability, FB1's certificate and FB1's region that no step leaves are **not** inherited. FC2 says so.

**"A best forecast in a hidden stretch is never paid for strength": true for an exact belief; not true as a claim about this objective.**
- *Stronger than stated.* The belief of any Markov latent, finite or continuous, moves by a linear operator. Even under steady telling, the normalised map p ↦ pMD has a unique positive rest by Perron–Frobenius when the chain is irreducible. So an exact filter is never multistable, with or without evidence.
- *Where it fails.* The objective scores horizons up to 30 s, and the state has 20 shares per person, not the belief. FC2's own §3.4 shows that a person made of many mutually supporting parts has escape times that grow like e^{0.33n}. Over a 30 s horizon, the best compressed state then *is* a strong one.
- So the headline holds in the limit of exact beliefs, and §3.4 is not an exception to it but the normal case for a small state.
- *Repair:* restate the headline as "an exact belief never holds by strength; a compressed one holds by strength exactly where the hidden condition is metastable over the forecast horizon."

**Other objections.**
- *His behaviour is never evidence about her.* A best forecaster would weigh his reactions as telling, because he reacts to her face. Excluding this as form makes the hidden row worse than a filter.
- *Repair:* add v^{r̄}ΔtE′ξ^{r̄} to the hidden row's telling, with E′ learned. η_scene takes away what the shared prompt explains. This adds no assignment.
- *§5, firm because she hears herself:* true only if E and D describe the same generative law. Nothing in training ties them. *Repair:* name it as a condition, or score the next-moment read with E's own likelihood.

**Ruling: in.** It is the boldest design of the round (section 3).

### FC3: a course that can be renewed

**Strongest form.** The record is an ordinary pool on a slower clock, and its learned target lets it fill, turn back or stand. A per-pool length λ, moving only in its own time, turns stays into power laws, and a cut changes nothing.

**"A condition broken early returns by itself, and a spent one does not": true, under three conditions.**
- The zones follow from y = tanh(Jy − θ), which has folds at ±θ_c.
- I checked the example. With θ = −1 + 2q and θ_c = 0.533, the zone that returns by itself is q < 0.233 and the spent zone is q > 0.767. The fresh zone is 0.261/1.472 = 18 % of own time. The longest gap is ln(4.4/1.01) = 1.47. The formula for z_top checks.
- Condition (i): pools of two.
- Condition (ii): the record is slow against the condition (an adiabatic argument).
- Condition (iii): the record does not cross a zone while the condition is away. If its clock runs and its target is in the fresh zone, a spent condition comes back too. FC3 says so.

**Lengths: true.** d(e^λ)/dτ = v, the stay is e^{λ₀}(e^{vu*} − 1)/v, and the trace (1 + vτe^{−λ₀})^{−1/v} all check.

**Other objections.**
- *The read sees h and the record.* The read can then do the ending itself, which is FC3's own "simpler solution 2". *Repair:* drop h from the read, as FC1 and FC2 do, and keep the record visible.
- *U and λ can trade.* Both set ρ = Δt·e^{−λ}[Uχ]₊, so a slow U and a long λ give the same speed. λ is identified only through its slow memory (ζ). *Repair:* start ζ small but positive, as FC3 says, and drop λ if a trained ζ goes to zero.
- *"Living lengthens a course"* holds only while the course's own clock runs. In a real absence it depends on `own.time`, which this file does not decide.

**Ruling: in.**

### FC4: one law of lasting change

**Strongest form.** Each person keeps a lasting table, written by recursive least squares with evidence N kept per kind of moment. The table's columns are the portrait and the partner's influence. Its value is what the held state and the table failed to explain.

**The exact split of the correction (§3.2): true for ρ > 0, and only for the part B can show.**
- The split is line (2) solved for Be: [m] = ([log c_t] − [log c_{t−1}])/(1 − e^{−ρ}) + [log c_{t−1}], minus [Wc] and [UMκ]. I redid this.
- It is an identity, so it holds for any W and any step. Its content is interpretive: change plus support, minus what is already accounted for.
- It covers the 16-dimensional centred range of B. The other directions of e are written into the table but are not readings of her change.
- The RLS sum M_tN_t = M_{t−1}N_{t−1} + g·yκᵀ checks.
- The new-kind result (§3.5) checks: N⁻¹ → (I − κ₁κ₁ᵀ/|κ₁|²)/n₀, giving 1.8 in the example.

**What survives of the three uses: true as tabled.**
- The portrait survives as an exact weighted mean.
- Influence survives as a regression of her *look* on his *row*. It reaches her row only through U, so it is influence as seen through V.
- The memory of change survives in half. The moment that tipped her is lost, as FC4 says.
- One more loss the file does not name: y = ξ − Vc depends on the state, and the state depends on M. So "order does not matter" holds for given y and κ, not for given recordings.

**Other objections.**
1. *Eight assignments.* *Repair:* keep the two sums, Σ = MN and N, as one block, [Σ; N] ← [Σ; N] + g[y; κ]κᵀ, with g written inline and M = ΣN⁻¹ used where needed. That makes seven.
2. *N only grows.* Every kind already lived becomes ever stiffer. This is a law about people, and FC4 lists it. *Repair:* none within the count. Say it plainly.
3. *A stable pair of state and table* is only shown to be necessary. This is open.

**Ruling: in.**

### FC5: held by movement

**Strongest form.** FC5 changes no line of FB1. It proves that a one-way part can hold a rest exactly when the average strength is below the limit, under any cutting of time. It gives a test that tells holding by movement from holding by strength (a push that moves the state the wrong way), and the shape of stays for five ways of ending.

**Claim 1: true, under the condition that the analysis is local, the speeds are common and R may be large.**
- *Only if:* K has zero trace. *If:* every matrix is orthogonally similar to one with a constant diagonal, A_S = τI + L + Lᵀ, and K = L − Lᵀ leaves τI + 2L with all eigenvalues τ.
- Conditions: the result is linear; the pools involved share one speed; the push is re-chosen so that c* stays a rest; and R = C^{−½}KC^{−½} can be large near pure states.
- I checked the five-quantity example. The strengths are 1.08, 0.8, 0.9 and 0.9, with mean 0.92. The one-way strength is q = 0.14, and q² = 0.0196 lies between 0.016 and 0.136. The return rate is a double root at 0.94, so 0.06ρ. All of this is right.
- This is Crauel, Damm and Ilchmann's stabilisation by rotation, applied at a rest. The constant-diagonal step is the "hollowisation" of Damm and Faßbender. FC5 cites the first and not the second.

**Claim 2 (any cutting): true.** Every step is a polynomial in M, and the norm argument holds. This is a small but useful extension.

**Claim 3 (wrong way): true.** b = (C⁻¹ − W)δ gives b·δ = δᵀ(C⁻¹ − S)δ.

**The five ways of ending: true, under a named condition for each.**
- "Jostled out" is exponential only in the small-noise (Kramers) limit.
- The t⁻² tail of the vanished place needs a non-zero density of deficits near zero. The mean residual life ∫(t/x)²dx = t checks.
- The roots of the rotation, 1 and (r − w)/(r + w), check, and so does the correlation of successive stays.
- The main lesson is right and important: the fit inside a recording does not decide what is said about hours.

**Objections.**
- *Claim 2 for unequal speeds* is open, and FC1's §3.2 shows that it really fails. *Repair:* cite it, and state claim 2 only for a common clock.
- *The pools of three and the thin window of about one per cent* warn that basins may be tiny. This is FC5's open question 1.

**Ruling: in.** It is analysis rather than a design, but the round's deepest analysis.

### FC6: openness

**Strongest form.** A three-way factored product, (Lᵀc^r) ⊙ (Qᵀc^{r̄}), lets what he holds change how strong she is, not only where she is pushed. The holding law survives with one lent term, no energy with constant weights can exist, and a condition that only two can have is certified for any cutting.

**The surviving law of holding (§3.1): true, under the condition of fixed positive speeds in a fixed ratio and steady input.**
- The bilinear expansion is exact. The difference (l·c)(q·c̄) − (l·c*)(q·c̄*) equals (l·e)(q·c̄) + (l·c*)(q·ē), with no remainder. So the lent term H(c̄) is right.
- The cross term involves A at the *resting* values, so "opposition drops out" means opposition at rest.
- FC1's §3.2 applies in full. With the speeds of the two rows taking turns, the law is gone.
- *Repair:* add the clause about clock ratios.

**Only two can hold (§3.3): true, under the condition that both lend with b > 0, in pools of two, with no constant part.**
- I redid the threshold. The minimum of artanh z/z² is at z ≈ 0.797, where it is about 1.715.
- The quadrant exclusion is right.
- *What is really new is narrower than the text says.* Constant cross influence can also make a joint condition that neither holds alone (J + a > 1). But in pools of two, a stable even split then forces every strength below 1, the energy is convex, and there is one rest. So constant influence cannot give "faint fades, clear lasts" jointly in pools of two, and openness can. That, and the any-cutting region, is FC6's addition.

**No energy (§3.4): true for constant weights per pool.** The mixed third derivative is non-zero from her force and zero from his.

**Other objections.**
- *Speeds read only one's own features.* "His company slows her" is then form. FC2's rates read both rows, so the two designs disagree here. *Repair:* none needed. Name it as the price of a hidden row that must be selective by strength.
- *Turn-taking will take L first,* which FC6 says itself.

**Ruling: in.**

### What each can represent that others cannot

All six say this honestly: **a large enough gated or multiplicative recurrent network can represent everything here.** What each adds is structure that can be read, and a few capacities that the *named* families lack:

| | Attention | State-space models (linear, or input-selected) | Memory networks | Earlier designs |
|---|---|---|---|---|
| FC1 | has no state of its own; would recompute from stored moments | one rest at steady input; FC1 has several, with gains that belong to the pair and a certificate | no slots | CCFB3's join, with a law that survives the clock |
| FC2 | none | diagonal ones cannot follow chains of permutations; FC2 has a dense positive table, input-chosen, per pool (Merrill and others; PD-SSM) | none | first design that separates evidence from transition |
| FC3 | none | no hysteresis zones; no length that moves only in its own time | none | FB3 with renewal; record as a pool |
| FC4 | linear attention with an RLS correction | none keeps evidence per kind of moment | the nearest; no addressing | one table for portrait and influence |
| FC5 | none | can swing back to rest, but cannot hold an undecided state beside decided ones | none | none beyond FB1, except what is proved |
| FC6 | cross-attention with her state as query is openness without persistence | with input-selected rates his course can set how much of her past is kept, but not how many places she has | none | partner-controlled bifurcation |

**Closest known relatives, found by search.**
- **FC2** is Bengio and Frasconi's input-output HMM, here as a gradient-trained filter (as in Belief Net, Chen and others 2026). Its dense, input-chosen transitions place it with PD-SSM (Terzić and others 2025) and Merrill and others on following state.
- **FC4's update** is MesaNet's (von Oswald and others 2025): recursive least squares, which beats DeltaNet's delta rule. Its learned prior M⁰, N⁰ is ALPaCA's idea.
- **FC5's claim 1** is stabilisation by rotation (Crauel, Damm and Ilchmann 2005), and its construction is hollowisation (Damm and Faßbender 2019).
- **FC1's §3.3** is the mean-field non-reciprocal Ising model (Avni and others), whose "swap" phase is FC1's endless round. Its §3.2 is the switched-systems fact that stable modes can switch into instability. Here the modes are only marginal, and only the rotating part is affected (my addition above).
- **FC6's product** is the factored three-way tensor of multiplicative RNNs (Sutskever and others 2011) and of second-order RNNs. The search found no treatment of bistability lent by a second agent's state. Opinion dynamics with susceptibility that depends on one's state (Amelkin, Bullo and Singh) is the nearest relative, with forms set by hand.
- **FC3** is closest to Tallec and Ollivier (time warping, gates) and to Fusi's cascade models.

## 3. Most promising and boldest

- **Most promising: FC1.** Every central claim checks. Its pair numbers are the best-paid part of any design under the objective of hiding one person. Its certificate gives the others a common way to read holding from trained weights. And it found the one real limit on the critics' law.
- **Boldest: FC2.** It is the only design that leaves FB1's movement, and it does so for a reason that can be proved. Its negative theorem, strengthened above, explains *why* strength should appear at all: only as compression of a metastable condition over the forecast horizon. That changes how every other design's W should be read.

## 4. The join I find best

FB1's movement, with FC1's pair numbers placed *inside* FC6's product, and a key that also carries the moment's acts. Because shares sum to one, a column of L that is constant within each pool reads a constant (FC6's observation). So the same term holds the plain input push, constant influence between people, openness, and a push from an act that depends on what was held (FC2's §3.6). For each person r, with r̄ the other:

$$
\textbf{(1)}\quad k^r=\big(1,\ [\omega^r{=}\text{seen}]\,\xi^r,\ c^{\bar r}\big),\qquad m^r=b_{\omega^r}+W\,c^r+P\big((L^{\top}c^r)\odot a^r\odot(Q^{\top}k^r)\big)
$$

$$
\textbf{(2)}\quad c^r\leftarrow\mathrm{softmax}\big(e^{-\rho^r}\log c^r+(1-e^{-\rho^r})\,m^r\big),\quad \rho^r=\Delta t\,\big[u_{\omega^r}+U\chi(\xi^r)\big]_+,\quad z^r\leftarrow z^r+v\,\Delta t\,\psi\big(x,c^r,c^{\bar r}\big)
$$

$$
\textbf{(3)}\quad p\big(Y^r\big)=D\big(c^r,\ \eta^r\big),\qquad a^r=z^r_{1:K}/z^r_{K+1}
$$

**Seven assignments:** k, m, c, ρ, z, a, read. The objective is CCFB2's, mostly with one person hidden. The read is not told h. ψ₁:K = ψ_{K+1} ⊙ tanh(φ) keeps a bounded (my repair to FC1).

**Which movement, and why.** FB1's. The certificate (FC1), the zones (FC3), the average-strength law (FC5) and the lent-strength law (FC6) all live in it. FC2's own result says that strength is the right compressed answer where a condition is metastable over the horizon, and a 20-share state is a compression. FC2's one ability that FB1 lacked, an act whose effect depends on what was held, is recovered by putting ξ into the key of the product.

**What is lost.**
- FC2's exact best guess, its ceiling (−2λ sinh y fades clear leads faster than FB1's linear fade), and evidence kept apart from change.
- FC3's length and its power-law trace.
- FC4's lasting table with evidence per kind of moment.
- The clean law of holding whenever the clocks take turns (FC1 §3.2). Only the certificate is left there.

## 5. Round FD, which widens

These fields are not in the Origin or Parent columns from EA onwards. Each idea is about operations only.

1. **Open quantum systems (density matrices, Lindblad and completely positive maps).** The idea: a pool's state as a small positive semidefinite matrix rather than a vector of shares, updated by a learned completely positive map. *The gap:* every design forbids "being in two minds for good, by strength" and keeps one speed per pool. Off-diagonal coherences give a lasting state between two quantities that is not a mixture, and that decays at its own rate.
2. **Switched and hybrid systems (dwell time, common Lyapunov functions).** The idea: a law of holding for clocks whose ratio stays within limits, or whose turns last at least a dwell time. *The gap:* FC1's open question 3. The present law fails as soon as people take turns, which is always.
3. **Optimal transport and proximal steps (JKO, mirror descent).** The idea: line (2) is a KL-proximal step. Written as a proximal step of an energy *with rotation*, the result might not depend on how time is cut. *The gap:* the last row of FB1's §3.5, FC3's cutting caveat, and FC5's open question for unequal speeds.
4. **Critical transitions in ecology and climate (early-warning signals, flickering).** The idea: a state that carries its own second moment, so that variance and slowing are read before a place vanishes. *The gap:* FC5 shows that the five ways of ending look alike inside a recording. Their fluctuations before the ending differ.
5. **Conversation analysis and the grounding of common ground (Clark and Brennan).** The idea: a third, joint row that is written only when both people show the same thing, and is read by both. *The gap:* FC6's "condition only two can have" exists now only as two rows that enable each other, never as a shared object.
6. **Max-plus (tropical) linear systems for timing.** The idea: stays and rhythms as max-plus eigenvalues of a learned matrix of delays. *The gap:* FC5's correlated rotation and FC3's courses describe timing only indirectly, through rates.

Needs are not designed here.

## 6. What I read and did not read

- **Read in full:** the common instructions; the FC brief; problem-core-operation.md; Report 153; FB1; all six FC designs. From candidates.md I read the Origin and Parent columns for rounds EA–FB.
- **Read in part:** brief.md (Goal, Principles and the first part of the foundations section); CCFB3's join (its section 4 only).
- **Not read:** FB3, FB4, FB5 and FB6, except as the FC designs report them; the CCFB1 and CCFB2 critiques, beyond what the designs and Report 153 quote; earlier reports.
- **Not checked by hand:** FC1's contraction step (iii) beyond the set-share bound; FC3's §3.4 margin claim; FC5's pools of three (y₁ ≈ 0.48 and 0.60); FC5's certification of "1 leads"; FC4's necessary determinant condition; FC2's §3.4 barrier of 0.327 and its pay estimate per change.
- **Web:** search summaries only, no paper read in full: Bengio and Frasconi 1994; Belief Net (Chen and others, PMLR 2026); MesaNet (arXiv 2506.05233); Crauel, Damm and Ilchmann (IfM preprint M 05/18); Damm and Faßbender (arXiv 1910.08813); Avni and others (arXiv 2311.05471, 2409.07481); work on stability of switched linear systems (arXiv 2109.04201, 0905.0650); multiplicative and second-order RNNs (arXiv 1907.00455, 2406.05045); PD-SSM (arXiv 2509.22284).

No code, experiments or simulations were written or run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
