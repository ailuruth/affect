# CD3: The ordered evidential filter (OEF). Order between causes as a posterior over a non-reciprocal jump chain among content-addressed item filters

Designer CD3, round CD (core operation; deepening slot), 2026-12-14. Parents: CC1 (the evidential variational filter) and CC6 (the driven landscape). Slot (00-brief.md, CD3 row): *a learned non-reciprocal chain between items as the filter's transitions, so what tends to follow what is part of the state; fit it from the transitions experience made her take; derive its relation to CC6's coarse chain, to CC4's coarse operator on item indicators and to the reversibility theorem (Lee and Seo 2022); time scales from learned barriers or hazards, not set.*

**Binding sources read.** 00-brief.md of round CD; problem-core-operation.md; brief.md (Goal, Long-term goal, Principles); problem-internal-state-v2.md; constraints.md §1–3; round CC: CC1 and CC6 in full, CC4 §0–2, and all three critiques (critic-CCC1, critic-CCC2, critic-CCC3), whose objections against CC1 and CC6 are answered one by one in §6.

**No validation was run.** No simulation of behaviour, scripted partner, gate or benchmark. The only computations are seven identity checks, J1–J7 (§13), in /tmp/claude-0/cd3/checks.py. I worked independently of the other CD designers.

---

## 0. The operation in one paragraph

Her state is a bank of items, as in CC1: each item is a conjugate posterior over the parameters of one cause (content, a latent, drift volatilities). What is new is the layer *between* items. In CC1 the item that explains a tick was drawn afresh each tick, in proportion to the items' masses, so the state knew which causes exist but not **which tends to follow which**. Here the active cause J_t follows a **continuous-time jump process among the items**, and her state holds a **posterior over that process's rates**. Every ordered pair (i, j) has a Gamma posterior on two rates: one per unit of world time, one per unit of j's *opportunity* (time during which the present context addresses j). One tick is one filter step of one generative model:
- **predict**: carry the message over "which cause is active" through the posterior-predictive chain (each source row on its own power-law clock), and carry each item's content and latent through its own transition;
- **update**: the forward message is the assignment (it replaces CC1's mass prior); items are updated by exact Bayes in natural parameters, as in CC1;
- **test**: project each row of rates by an exact inclusive-KL (moment) step on the two-slice posterior of the move the tick made her take. The projection is the identity whenever the tick carries no information about the move.

Order is then part of the state, as a posterior: whether A tends to be followed by B more than B by A is the posterior of a cycle affinity, which is zero exactly for a reversible chain. Time scales are posteriors of hazards (dwell power laws come from rate uncertainty, not from a chosen family); their prior means come from a learned barrier–depth–drive form, which is CC6's landscape seen at the level of the chain.

---

## 1. Objects and shapes (one head; heads are independent copies, their additive composition is CD1's slot)

**Signals.** As CC1 §1: the joint space R^D = 𝒦 ⊕ 𝓛 ⊕ 𝒱 (key d_k; latent d_ℓ; raw typed content d_v ≈ 280 with her face and voice 𝒱_y, his face and voice 𝒱_p, both transcripts, timing, her body 𝒱_b). Availability masks carry typing, missing channels and the own-voice echo. Context c_t = [x_t, ρ_{t−1}]; write key k_t = φ_K(c_{t−1}, x_t), read query q_t = φ_Q(c_t), each norm-augmented with the derived augmentation coordinate (CCB1 m3). A presentation P = (o, π, A, Π, ω): ω = 1 for evidence, ω = 0 for a query.

**Items j = 1..N (N ≈ 1024), plus the innate item j = 0.** Item j holds, as CC1 with the repairs of §6:

| block | family | stored |
|---|---|---|
| content, each c ∈ 𝒦 ∪ 𝒱 | Normal–Gamma | η_jc = (κ, κμ̄, κμ̄² + 2b, 2a) |
| latent z_j ∈ R^{d_ℓ} | Gaussian, precision diagonal + rank r_L | (Λ_j, h_j) |
| volatilities v^w_j, v^o_j (drift per unit of world / own-opportunity time, in own-spread units) | IG × IG | (a^w, b^w, a^o, b^o)_j |
| item age τ_j | — | world and opportunity time since the item's last update (lazy predict) |

The innate item 0 has content η_0 (the innate field) and is never written. Free items sit at η_0 and are recruited through the chain (§2).

There is **no existence Bernoulli, no hazard pair per item and no mass m_j.** These were CC1's way of saying which causes can produce the present. They are now marginals of the chain (§4.1).

**The chain: rates between items (the new state).** For each source i ∈ {0..N}:
- an explicit list 𝒩_i of up to k_nb ≈ 16 destinations; for j ∈ 𝒩_i, two independent Gamma posteriors:
  κ^w_ij ~ Gamma(a^w_ij, b^w_i) (world clock; the exposure b^w_i is the source's, shared across destinations),
  κ^o_ij ~ Gamma(a^o_ij, b^o_ij) (opportunity clock; the exposure is pair-specific, see (C2));
- a **remainder** rate κ^⊥_i ~ Gamma(a^⊥_i, b^w_i) for moves to any destination outside 𝒩_i, landing on j with probability β_j = (ν̃_j)/Σ_k ν̃_k, where ν̃_j = 1 + Σ_i a_ij (the column count; the "1" is the innate pseudo-entry, and item 0 carries the innate base weight n_0). This is the hierarchical (HDP-type) base measure: CC1's mass-proportional assignment survives as the chain's default destination law;
- an **age** e_i ≥ 0: the projected time the mass now in i has spent in its current sojourn without the row being tested (§3.4).

Per pair: three scalars (a^w, a^o, b^o). Per row: b^w, a^⊥, e and the list. Rates are rates, so every time scale of the chain is a posterior.

**The message.** α_t ∈ Δ^{N+1}: the posterior probability of each cause being active at t. With it, the one-step two-slice posterior ξ_t(i, j) = q(J_{t−1} = i, J_t = j | data to t), formed only on the support (sparse).

**The generator.** For i ≠ j, the instantaneous rate of i → j is

  γ_ij(t) = κ^w_ij + κ^o_ij ϖ_j(t)  (j ∈ 𝒩_i);  γ_ij(t) = κ^⊥_i β_j  (j ∉ 𝒩_i),   (G)

with the opportunity weight ϖ_j(t) = exp(−½ Σ_{c∈𝒦} π_c λ̄_jc (k_c − μ̄_jc)²) ∈ (0, 1], CC1's key likelihood ratio, now read as **the destination's addressability**: a move to j can be taken per unit of time during which the present addresses j.

---

## 2. The generative model the filter inverts

One model; the operation is exact or assumed-density Bayes for it, with learned parts in the transition only.

1. **Cause process.** J_t is a continuous-time jump process on {0..N} with rates (G). Given the rates, the probability of staying in i over an interval with world exposure Δ and destination opportunities Δ^o_j = ∫ϖ_j is exp(−Σ_j(κ^w_ij Δ + κ^o_ij Δ^o_j) − κ^⊥_i Δ). The rates themselves are unknown, with the conjugate priors of §1. Their prior means are a learned function of the items' contents (the barrier form, §4.4).
2. **Item transitions.** Between updates, each item's content follows CC1's OU drift with the innate field as stationary law, at the item's own estimated volatility (fluctuation–dissipation γ = ½ν_0 v), and its latent follows the complete-recipe diffusion with the repairs of §6 (CCC1 S2, S3).
3. **Observation.** The presentation at t is drawn from item J_t: o_c ~ N(μ_{J c}, λ_{J c}^{−1}) on 𝒦 ∪ 𝒱 (tempered by π_c), o^𝓛 ~ N(A_t z_J, Π_t^{−1}).
4. **Learned departures (all inside the transition, all information-losing).**
   - a gate on every conjugate block (content, latent, rate rows): a power discount at learned non-negative rates λ_θ(c, item) per world and opportunity time, initialised at 0, toward targets that never carry more evidence than the block has (§3.1);
   - a learned teleport ε_θ(c) ∈ [0, 1) on the message: α ← (1 − ε)α + ε β (a Markov kernel; by data processing it loses information about J);
   - temperings π_c ∈ (0, 1] of the likelihood (CC6's κ, §4.10).

**Why nothing is named.** Every factor is generic: which cause is active, how fast causes give way to which others, how fast content drifts. No situation, person, partner, behaviour or event class appears. "Item 0" is the innate prior, not a situation. That a cause tends to follow another is a posterior over rates that only lived ticks can move.

**Why the transition may depend on context.** ϖ_j, the gate rates and ε_θ depend on c_t, which is a deterministic function of past observations. A transition that depends only on observed history keeps the model a valid history-dependent state-space model (CC1 §2; the same move that makes Mamba's selective parameters legitimate).

---

## 3. The operation: one tick (t − 1 → t, world increment h)

### 3.1 Predict

**(P-chain) The message, through the posterior-predictive chain with ages.** For each source i on the support of α_{t−1}, with row posterior and age e_i, the probability of staying through the tick, marginal over the rate posterior and conditional on the sojourn's age, is

  S_i = [(1 + (e_i + h)/b^w_i)/(1 + e_i/b^w_i)]^{−(A^w_i + a^⊥_i)} · Π_{j∈𝒩_i} [(1 + (e^o_ij + ϖ_j h)/b^o_ij)/(1 + e^o_ij/b^o_ij)]^{−a^o_ij},   (S)

with A^w_i = Σ_{j∈𝒩_i} a^w_ij, and e^o_ij the opportunity exposure the current sojourn has accrued toward j. The first leaving move goes to j with the posterior-mean share

  p_ij = ḡ_ij / Σ_k ḡ_ik,  ḡ_ij = a^w_ij/(b^w_i + e_i) + a^o_ij ϖ_j/(b^o_ij + e^o_ij)  (j ∈ 𝒩_i);  ḡ_ij = β_j a^⊥_i/(b^w_i + e_i) (else),

and the predicted message is

  α⁻_t(j) = α_{t−1}(j) S_j + Σ_{i≠j} α_{t−1}(i)(1 − S_i) p_ij, then α⁻ ← (1 − ε_θ)α⁻ + ε_θ β.   (P-chain)

At most one move per tick is represented (h ≪ every posterior mean dwell; ticks are 0.1 s). Over a long interval with no evidence (a gap), the message is carried once, in closed form, by the **row-clock chain** (§3.6).

**(P-age) Ages.** Mass that stayed in i is older by h; mass that entered i is new. The age is projected so that the next tick's stay probability is matched:

  1/(b^w_i + e′_i) = [α_{t−1}(i)S_i/(b^w_i + e_i + h) + (α⁻(i) − α_{t−1}(i)S_i)/b^w_i] / α⁻(i),   (P-age)

and likewise e^o′_ij on the opportunity clocks. With no new entrants this is e′_i = e_i + h exactly, so stays over consecutive uninformative ticks telescope to the Lomax law of the whole interval (§4.2, J1). With entrants it is a projection of a mixture of ages onto one age (stated, §9.3).

**(P-item) Items, lazily (CC1 §3.1 with the repairs).** For item j, over its own age (τ^w_j, τ^o_j):
- content: μ̄⁻ = m⁰ + ρ₁(μ̄ − m⁰), 1/κ⁻ = ρ₂/κ + (1 − ρ₂)/ν_0 + λ̄(ρ₂ − ρ₁²)(μ̄ − m⁰)², with ρ₁, ρ₂ the IG-marginalised OU factors (CC1 P2), **ν_0 innate** (§6, CCC1 S3), and the map stated as a moment projection onto the Normal–Gamma family (CCC1 m3);
- latent: the stationarity-preserving Cayley step of the *linear* generator (J_t − ½Q_j)Λ_∞, Q_j = v̂_j Q̃_θ; the interaction F^int enters the mean only, as a proximal step along −(J_t − ½Q_j)∇F^int at rate scaled by the volatility, so the covariance stays PSD for every θ (§6, CCC1 S2);
- gate: η ← α_g η + (1 − α_g) η̃_0, with α_g = exp(−λ^w_θΔ^w − λ^o_θΔ^o) and the **thinned innate target** η̃_0 = s·η_0, s = min(1, κ_j/ν_0, a_j/a_0): the gate pulls the mean toward the innate field but its target never holds more evidence than the item. The latent gate uses Λ̃_∞ = s_ℓΛ_∞ with s_ℓ = min(1, λ_min(Λ_∞^{−1/2}Λ_jΛ_∞^{−1/2})).

**(P-rate) Rate rows.** The same gate acts on each row's Gamma natural parameters as a power discount toward its innate prior thinned the same way: (a, b) ← α_g(a, b) + (1 − α_g)s(a_0, b_0). Default rate 0.

### 3.2 The forward step (who explains the tick, given what tends to follow what)

For the evidence presentation P^s_t, the item scores are CC1's VB scores without the mass term:

  log L̃_j = Σ_c π_c[½(ψ(a_jc) − log b_jc) − ½λ̄_jc(o_c − μ̄⁻_jc)² − 1/(2κ⁻_jc)] − ½‖o^𝓛 − Aẑ⁻_j‖²_Π − ½tr(ΠAΣ⁻_jAᵀ),   (L)

and the responsibilities are the forward message:

  α_t(j) = r_j = α⁻_t(j)L̃_j / Σ_k α⁻_t(k)L̃_k,
  ξ_t(i, j) = α_{t−1}(i) T_ij L̃_j / Σ_{k,l} α_{t−1}(k) T_kl L̃_l,  T_ii = S_i, T_ij = (1 − S_i)p_ij.   (F)

(F) is the HMM forward recursion on content-addressed states. Its prior is the chain's prediction, so an item that usually follows the one now active needs less evidence to take over, and one that never follows it needs more.

### 3.3 Update of items (one mirror step of unit length: Bayes' rule; CC1 §3.3)

For ω = 1, with weight w_jc = r_j π_c:

  η_jc ← η⁻_jc + w_jc(1, o_c, o_c², 1),  Λ_j ← Λ⁻_j + r_jAᵀΠA,  h_j ← h⁻_j + r_jAᵀΠo^𝓛,  τ_j ← 0 (for r_j above the sparsity floor).   (U)

On the latent this is RLS / Kalman, the Mesa layer's step (CC1 §4.3).

### 3.4 Test of the chain (inclusive-KL projection of each row, on the move the tick made her take)

For source i with one-step smoothed occupancy γ̃(i) = Σ_j ξ_t(i, j), condition on J_{t−1} = i and take the branch weights w_ii = ξ(i,i)/γ̃(i) (stayed) and w_ij = ξ(i,j)/γ̃(i) (moved to j). The posterior of the row, conditional on having been in i with age e_i, is the mixture of the branch posteriors:
- stayed: every pair's Gamma gains the tick's exposure: (a^w, b^w + e_i + h) and (a^o_ik, b^o_ik + e^o_ik + ϖ_k h);
- moved to j ∈ 𝒩_i: the same exposures, and the move is credited to the clock that made it, a two-component mixture with weights ∝ a^w_ij/(b^w_i + e_i + h) (world) and a^o_ij ϖ_j/(b^o_ij + e^o_ij + ϖ_j h) (opportunity), each adding one to that clock's shape;
- moved outside 𝒩_i: a^⊥_i + 1.

Moments: for every pair and clock, E[κ] and E[κ²] under the branch mixture are closed form (Gamma moments, M₁ = a/b, M₂ = a(a+1)/b²). Project to Gamma by matching them:

  a ← E[κ]²/Var[κ],  (b + e_i) ← E[κ]/Var[κ],   (C1)

and the row is then mixed with its unchanged self by the probability that she was not in i:

  q_new = γ̃(i)·[projected conditional] + (1 − γ̃(i))·[row before the tick], projected once more by (C1).   (C2)

**Bookkeeping of exposure.** The rate parameter on the left of (C1) is b + e: exposure the test has certified moves from the age e into the stored b (b ← b_new, e ← max(0, (b + e)_proj − b_new)), as CC1's exposure rewind did. Nothing is counted twice.

**Promotion.** A destination outside 𝒩_i whose credited remainder mass exceeds that of the weakest listed destination replaces it (count comparison; no threshold), carrying a fresh pair prior at the barrier-form mean (§4.4).

### 3.5 Volatilities (Fisher-correct, from within-session data; CCC1 S1 repaired)

For item j and coordinate c, with drift q_c = (v̂^w Δ^w + v̂^o Δ^o)s̄²_c per tick, the exact asymptotic Fisher information about v^x carried by one tick of a random walk observed in noise is the Whittle integral of the differenced spectrum f(ω) = q + 2s̄²(1 − cos ω), in closed form:

  I^x_c = (Δ^x)² s̄⁴_c (q_c + 2s̄²_c) / (2 [q_c(q_c + 4s̄²_c)]^{3/2})   (W)

(J5: agrees with quadrature to 10⁻¹³; at a long gap v²I → ½, one fully informative innovation). The IG update is a Fisher-scored online EM step:

  Δa^x = r_j Σ_c π_c (v̂^x)² I^x_c,  a^x += Δa^x,  b^x += Δa^x · ê^x_c,  v̂^x = b^x/a^x,   (V′)

where ê^x_c = E[δ²_x | o_{t−L:t+L}]/(s̄²_c Δ^x) is the two-slice smoothed drift moment from a fixed-lag RTS smoother (lag L; Shumway–Stoffer's EM statistic), split between clocks in proportion to their drift shares. The shape grows by the information the data actually carries in log v (at s̄ = 1, Δ = 0.1 s: 0.004 per tick at v = 0.01, 0.04 at v = 1), so v is learnable from the offline data, and certainty about drift is still only earned. Stated limits: (W) is the random-walk, steady-state value (valid while ν_0vΔ ≪ 1 per tick), and the two clocks' cross-information is dropped (diagonal).

### 3.6 Gaps (one closed-form map, no fine/coarse switch)

Over an interval Δ with no evidence, ϖ ≈ 0, so only world-clock moves run. Item content and latent are carried lazily by (P-item), as in CC1. The message is carried once by the **row-clock chain**:

  α ← α · exp(Δ · diag(c(Δ)) · Γ̄),  c_i(Δ) = (b^w_i + e_i) log(1 + Δ/(b^w_i + e_i)) / Δ,   (Gap)

with Γ̄ the posterior-mean world generator. Row i then leaves at exactly the Lomax rate of its own posterior over the whole gap (−log S_i(Δ)/Δ), and diag(c)Γ̄ is a valid generator (row scaling keeps rows summing to zero and off-diagonals non-negative). It is the exact first-exit law per row. Later moves within the gap use the mean destination shares, which is the one approximation (the row posterior would be revised by the sojourn's length within the gap). There is no switching time constant: the same map is used for any Δ, and for Δ = h it reduces to (P-chain) to first order.

### 3.7 Reads (ω = 0: the same filter, queried, never conditioned)

**Prediction at any horizon.** ô_c(H) = Σ_j [α_t P̃(H)]_j μ̄_jc, with P̃(H) from (Gap) at horizon H. A one-tick read is CC1's posterior predictive with α⁻ in place of masses. **Unlike CC1, the predictive at a horizon is a mixture over the causes that tend to come next**, not over the causes that are common.

**The self-read (Principle 3; CCC3 S1 of CC1, S2 of CC6).** The presentation P^o_t places his face and voice features on **her own output coordinates 𝒱_y** (through the same feature map that encodes her own face; later, through her own inverse model, S4), with the key and nothing else, at ω = 0. It runs **its own message** over her items, propagated by **her own chain**:

  α^o_t ∝ (α^o_{t−1} T) ⊙ L̃(P^o_t),

never written into items or rates. Its completions of 𝒱_b and of the latent answer "what am I, by my own history, when my face does this", and its horizon read α^o_t P̃(H) answers "what, by my own order, tends to come next for someone in that state". Self and other are two messages over one bank of her own causes, not one latent that must explain both faces (so no copy is asserted in perception); any coupling between them is learned, through the read-out entering c_{t+1}.

**The act (CC6 S3).** P^a_t presents her body set points on 𝒱_b at precision g_θ(|δ|/σ) (CC2's learned monotone g, g(0) = 0) together with her candidate output ŷ on 𝒱_y, ω = 0. ŷ descends

  𝒜(ŷ) = −log Σ_j [α⁻_t R_s(ŷ)]_j L̃_j(P^a(ŷ)),  R_s = s(sI − Γ(ŷ))^{−1},   (A)

the act surprise over the chain's discounted occupancy at a learned horizon 1/s (s → ∞ is CC1's one-tick act). Her output enters Γ only through the opportunity weights of the next key (ϖ_j depends on the context her own output forms). So the act can reach a cause only by making it addressable; it cannot write it. At satiation g = 0 and the need has no effect on ŷ. Nothing of P^a or P^o is ever passed to (U), (C1)–(C2) or (V′).

**The read-out (CCC3 S2 of CC1).** Not a hand list. Each item exposes its full stored state as a feature vector f_j (its natural parameters after fixed elementwise transforms, the volatility and gate state, and its row and column of the chain summarised by a small learned set-encoder over (a, b, e) of its destinations). The read-out is a learned attention pooling

  ρ_t = [ Σ_j softmax_j(q^ρ_h·f_j + log α_t(j)) W^ρ f_j ]_{h=1..H_ρ} ⊕ [ the same with α^o_t ],

and enters c_{t+1}. No statistic is privileged by the designer; which aspects of the state reach the face, the voice and Claude is learned.

---

## 4. Derivations

### 4.1 CC1 is the order-free limit; its hazards and return rate are marginals of the chain

(a) **CC1's assignment.** Take every row to be the remainder only (𝒩_i = ∅) with rate κ^⊥ ≫ 1/h. Then each tick fully mixes to the destination law β, α⁻ = β, and (F) becomes CC1's E-step with prior ∝ ν̃_j: the mass-proportional assignment. So CC1 is the chain with **rank-one, instantly mixing rows**: no order and no dwell.

(b) **CC1's ending hazard.** Lump the chain into {i, not i}. The exit rate from i is Σ_j κ^w_ij + κ^⊥_i, a sum of Gammas with a common rate parameter b^w_i, hence Gamma(A^w_i + a^⊥_i, b^w_i) exactly. CC1's hazard posterior on the world clock is this marginal, and its survival (1 + e/β)^{−α} is the first factor of (S). The destination given exit is Dirichlet(a^w_i·) (the Gamma–Dirichlet decomposition), which CC1 did not hold.

(c) **CC1's return rate R_θ** (one learned scalar) becomes the posterior of every entry rate into i, per source and per clock, tested by lived moves. CC1's "ending is dormancy" is kept: a cause no longer entered keeps its content.

(d) **CC1's opportunity clock** becomes the destination clock. In CC1 an item aged on its own clock while the context addressed it and it failed. Here a pair i → j ages while she is in i and j is addressed but not entered, which is that test made specific to the source.

### 4.2 Identity on uninformative ticks, and power-law dwell (CC1 Prop. 5, carried to the chain)

**Proposition 1.** (a) If a tick is uninformative about the move (L̃ constant on the support of T's row i), then (C1)–(C2) return row i unchanged. (b) Over n consecutive uninformative ticks with no entrants into i, the stay probability is exactly the Lomax law of the whole interval, [(1 + (e + nh)/b)/(1 + e/b)]^{−A} (and its opportunity factors). (c) A confirmed stay over a sojourn of length T and a confirmed exit give Gamma(a + 1, b + T) on the credited pair and clock, exactly: a power law in dwell beyond the tested horizon and an exponential at rate (a + n)/(b + T) inside it.

*Proof.* (a) With L̃ constant, ξ(i, ·) = α_{t−1}(i)T_i·, so the branch weights are the prior-predictive branch probabilities, γ̃(i) = α_{t−1}(i), and the branch posteriors are the prior times each branch's likelihood. By the law of total probability the mixture is the prior, whose moments (C1) returns. The outer mixture (C2) is then of two identical rows. J2 checks this by Monte Carlo on a complete branch set (prior means 1.0468, 1.6919, 0.5061 against 1.0469, 1.6934, 0.5055 at 10⁶ samples). (b) With no entrants, (P-age) gives e′ = e + h exactly, and the ratios in (S) telescope (J1: 0.0178114 both, against 1.6·10⁻⁶ for the per-tick unconditional product that a filter without ages would use). (c) is Gamma–Poisson conjugacy for a jump process (one count per credited move, exposure per unit of the clock).

**Why the age is needed (a diagnosis).** Without e_i, per-tick prediction with the marginal stay (1 + h/b)^{−A} gives a geometric dwell over uninformative stretches (J1's 1.6·10⁻⁶): the per-tick marginal forgets that surviving so far is evidence of a low rate. This is the same loss of the existence–rate correlation that CC1 diagnosed in the mean-field clock update, now in the forward message. Carrying the conditional age restores it.

**Against the frailty literature (CCC2 S2).** Per pair and clock this is gamma frailty (Vaupel, Manton and Stallard 1979; Hougaard) applied to the intensities of a multi-state model, and Gamma–Poisson conjugacy for Markov jump rates is textbook (e.g., Bayesian inference for discretely observed Markov jump processes). What I claim is only: (i) two clocks per pair, with the opportunity clock keyed to the destination's addressability; (ii) the test by the filter's own two-slice posterior over content-addressed states, deterministic and O(1) per pair; (iii) the age projection (P-age), which is a further projection, exact when no mass enters i during the sojourn and when the hazard is age-free (a = ∞), and which loses the spread of ages otherwise; (iv) its use as a sequence-layer state trained through its own prediction-error decomposition.

### 4.3 Order needs a non-reversible chain, and CC1's own transition cannot supply it (Lee and Seo)

**Definition.** Order between causes is a non-zero **cycle affinity**: for a cycle C = (i₁ → i₂ → … → i₁), 𝔄(C) = Σ_k log(γ_{i_k i_{k+1}}/γ_{i_{k+1} i_k}) (Schnakenberg 1976). By Kolmogorov's criterion the chain is reversible (detailed balance with its stationary law) iff every cycle affinity vanishes. Under the posterior, E[log κ] = ψ(a) − log b, so the posterior mean affinity of any cycle, and its variance (Σ trigamma terms), are closed form: **she holds how sure she is that A tends to be followed by B rather than the reverse.** The entropy production rate σ = ½Σ_{ij}(π_iγ_ij − π_jγ_ji) log(π_iγ_ij/π_jγ_ji) ≥ 0 is the chain's total time asymmetry.

**Proposition 2 (CC1's item transitions cannot carry order).** CC1's within-item transition is a complete-recipe diffusion with a Gibbs invariant law (Ma, Chen and Fox 2015). If one tried to obtain item-to-item moves from such a diffusion over one landscape whose basins are the items, then in the low-noise limit the metastable chain is reversible, prefactor included: Lee and Seo (2022, part II, §3.2) build the limiting chain from saddle weights symmetric in the two wells, and part I shows the non-reversible part only accelerates transitions. At finite noise the one exception is the circulation through low junctions where three basins meet (CCC1's Stokes identity, E22: the net current across an interface equals q·π at the junction), which is exponentially subleading when junctions lie above the saddles. So, within the parents' dynamical primitive, **learned order requires either a non-gradient force (CC6's F^nc) or a non-reversible discrete generator held directly.** OEF does the second.

*Why the discrete generator rather than a non-gradient force.* (i) Its rates are estimated by conjugate counts from lived moves, with no learning rate and with a posterior. (ii) It does not depend on diffusion crossing barriers in a high-dimensional latent, which CC6 F5 showed is rare in d = 128. (iii) Non-reversibility is a posterior quantity that evidence can confirm or undo.

**What order adds to the predictive.** A reversible generator is self-adjoint in L²(π), so its spectrum is real: occupations relax monotonically in each mode. Complex eigenvalues imply non-reversibility (J3: a driven 3-cycle has eigenvalues −4.95 ± 2.34i; a reversible chain built from the same symmetric part has a real spectrum). So the learned chain can represent **damped rotation among causes**: an ordered succession with a period and a dwell. This is not CC1's latent rotation, which turns a continuous phase inside one cause.

### 4.4 Depth, barrier and drive: CC6's landscape as the decomposition of the log-rates; time scales from learned barriers and hazards

Write the posterior-mean log-rates on the pairs that are listed both ways as ℓ_ij = E[log γ_ij]. Every such matrix decomposes uniquely as

  ℓ_ij = −B_ij + E_i + w_ij,

with B symmetric (barrier, a saddle height), E a potential on nodes (the cause's well energy; its depth is −E_i, and a move out of a deep cause is slow), and w antisymmetric and **divergence-free on the graph** (drive). Uniqueness: the antisymmetric part ½(ℓ_ij − ℓ_ji) splits into a gradient ½(E_i − E_j) and a cyclic remainder w by the graph Hodge decomposition of an edge flow (least squares on the incidence matrix; cf. HodgeRank, and the stochastic-process reading in the Helmholtz–Hodge literature), which fixes E up to a constant; the symmetric part then fixes B = ½(E_i + E_j) − ½(ℓ_ij + ℓ_ji). Then:
- the chain is reversible iff w = 0, and every cycle affinity is 2Σ_C w (J3: −1.2604 both; after removing w, detailed balance holds to 2·10⁻¹⁶);
- for a reversible chain, π_i ∝ exp(−E_i), and the Arrhenius form γ_ij = ν exp(−(B_ij − E_i)) is CC6's Kramers rate with well depth −E_i and saddle height B_ij;
- w is CC6's non-reciprocal drive α_{mm′}, in the only part that cannot be absorbed into depths.

**The barrier prior (time scales from learned barriers, not set).** For a pair never lived, the prior mean of each clock's rate is

  E₀[γ_ij] = ν_θ exp(−B_θ(μ̄_i, μ̄_j) + E_θ(μ̄_i) + W_θ(μ̄_i, μ̄_j)),  B_θ symmetric, W_θ antisymmetric,   (K)

with B_θ, E_θ, W_θ learned maps of the two items' content means (outer objective) and a weak innate shape a_0. (K) is a prior mean only: lived moves replace it at rate set by conjugacy. It gives CC1's first-absence priors a learned source in content geometry, as CCC3 §10 suggested: two causes whose contents are far apart in the innate field start with slow mutual rates, exponentially in the learned barrier. Beyond the offline window, (K) is extrapolated, and that is the switches' place (§11).

**Power laws.** Two routes, both from inference. (i) **Generated**: dwell in each row is Lomax from rate uncertainty (Prop. 1), with exponent the posterior shape. (ii) **Transmitted**: if lived stationary weights are heavy-tailed, the posterior depths −E_i are exponentially spread and escape times inherit a power tail (Bouchaud's trap model, CC6 §3.7). As CCC2 m3 noted, (ii) transmits the statistics of lived states, and I claim only that.

### 4.5 Relation to CC6's coarse chain: the same likelihood, Bayesian, and the depth rule becomes unnecessary

- CC6's (P3) writes the drive by a gradient step on the Poisson log-likelihood of observed well-to-well moves against the free chain's expected moves, with learning rate η_α. (C1)–(C2) maximise the same likelihood in conjugate form, with the counts taken from the filter's two-slice posterior: **CC6's (P3) is the point-estimate, first-order version of this test**, and η_α disappears.
- CC6's (P1) wrote well depths by a Boltzmann contrast, P̄ − π^θ, so that at its fixed point the free chain's stationary law reproduces lived occupation ("anticipation", CC6 §3.5). For a Markov jump process estimated from a lived path, the maximum-likelihood generator γ̂_ij = n_ij/T_i already has stationary law equal to the empirical occupation T_i/ΣT, up to a boundary term of order 1/T: flux balance n_{·i} − n_{i·} ∈ {−1, 0, 1} gives Σ_j T_iγ̂_ij = n_{i·} ≈ n_{·i} = Σ_j T_jγ̂_ji (J4: stationary law and occupation agree to five digits over 4165 moves). So **CC6's fixed point is attained by the rate posterior itself**, with no separate depth parameter. Depth is derived (§4.4), and the self-fulfilling deepening of CC6 F3 cannot occur, because depth is not written from occupation by a separate rule.
- CC6's free-chain negative phase π^θ is replaced by the predictive two-slice term inside (F): the expected move under her chain is what the test compares with.
- CC6's gap operator (Kramers chain over K wells, with three geometric approximations) is replaced by (Gap), whose rates are posteriors. Geometry enters only through the prior (K).

### 4.6 Relation to CC4's coarse operator on item indicators

Restrict CC4's lift to item indicators φ(x) = e_J. The Koopman (transfer) operator on these observables over one tick is the transition matrix P(h). Two estimators:
- CC4's RLS on the filtered marginals regresses α_{t+1} on α_t: K̂ = (Σα_tα_tᵀ)^{−1}Σα_tα_{t+1}ᵀ. With hard (one-hot) responsibilities this is exactly the count MLE of P. With soft ones it is a moment regression on marginals, unconstrained (it need not be stochastic or non-negative), with a matrix-normal posterior that is not a posterior over a chain.
- OEF uses the two-slice posterior ξ, which is the Baum–Welch statistic (the joint of consecutive causes, not the product of their marginals), under positivity and row-stochasticity by construction, and with a conjugate posterior per rate.

On a clean two-state example the two point estimates agree (J6: [[0.897, 0.103], [0.196, 0.804]] against [[0.897, 0.103], [0.195, 0.805]], true [[0.9, 0.1], [0.2, 0.8]]), so I do not claim a bias in general. The difference is in structure: OEF has positivity, dwell power laws and two clocks; CC4's estimator has none of these.

**Spectra.** CC4's VAMP singular values of the whitened coarse operator Π^{1/2}P Π^{−1/2} measure predictability. They coincide with the eigenvalue moduli only for a reversible chain. The complex eigenvalues of P(h) carry order and period (§4.3), so a reversible coarse operator, or a forgetting indexed by singular values alone, cannot see a learned succession. CC4's spectral reads apply to OEF's chain directly: relaxation times are −1/Re λ_k(Γ̄), and periods are 2π/Im λ_k.

### 4.7 Per-tick descent and a bounded prediction increase (CC1 Props 1–2, with the chain)

**Within the tick.** Given α⁻, the per-tick free energy 𝓕_t(q) = −E_q log p(o, J | Θ) + Σ_j KL(q_Θj ‖ q⁻_Θj) − H(q_J) with prior α⁻ on J is decreased by (F) (the exact coordinate minimiser in q_J) and by (U) (the conjugate minimiser in q_Θ). This is CC1 Prop. 1 with α⁻ in place of n̄. The chain test (C1)–(C2) is an inclusive-KL projection outside 𝓕_t, as CC1's clock step was, and it is the identity on uninformative ticks (Prop. 1).

**Across the tick.** With 𝒢 = −log Σ_j α_j L̃_j the surprise of a presentation, the chain's predict raises 𝒢 by at most

  𝒢(α⁻) − 𝒢(α) ≤ h Σ_i r_i γ̄_i + O(h²),  γ̄_i = posterior-mean total exit rate of i,

because 𝒢(αe^{hΓ}) − 𝒢(α) = −hΣ_{ij}α_iγ_ij(L̃_j − L̃_i)/ΣαL̃ + O(h²), and dropping the non-positive terms in L̃_j leaves hΣ_iα_iγ_iL̃_i/ΣαL̃ (J7: never exceeded over 2000 random draws at h = 10⁻³). Moves *into* poorly fitting dormant causes are therefore bounded by the exit rate of the cause now explaining the tick. That is the return term CCC1 m1 asked to add to CC1's Prop. 2, which here is part of the bound. Add CC1's content and latent drift terms for (P-item).

### 4.8 What a mixture with order represents that one exact Kalman layer cannot (CCC2 S1)

Gated KalmaNet (arXiv 2511.21016) and Kalman Linear Attention (arXiv 2602.10743) are each **one** Kalman filter. Both are cited here, and OEF's per-item latent step is at least one of them. Against them:
1. **Multimodal predictive.** Every horizon predictive of a linear-Gaussian filter is Gaussian, hence unimodal. OEF's horizon predictive is the mixture Σ_j [αP̃(H)]_j(item j's predictive).
2. **Dwell-then-jump with order.** A linear-Gaussian model can carry asymmetry in time only as rotation of a continuous phase. A stationary scalar Gaussian ARMA process is time-reversible (Weiss 1975), and in vector form asymmetry lives only in the cross-covariance. So it passes continuously through intermediate states. It cannot hold one content for a power-law-distributed time and then jump to a specific next content while assigning near-zero probability to the reverse succession. OEF holds that as a posterior over cycle affinities and Lomax dwells.
3. **Opportunity-gated transitions.** In OEF a move to j can happen only while j is addressed (G). A Kalman layer's gain depends on its covariance, not on which of several competing hypotheses the present addresses.

### 4.9 Parallel (associative-scan) form for training

With the rate posteriors, ages and item posteriors frozen within a chunk, the unnormalised forward message is linear: α̃_t = α̃_{t−1}T_t diag(L̃_t). The chunk is therefore a matrix product, computable by an associative prefix scan in O(log T) depth (O(N·k_nb) per sparse combine, plus the rank-one remainder via β). Item updates at fixed responsibilities are sums of natural-parameter increments, which also scan. The projections (C1)–(C2), (P-age) and (V′) are not associative. Training is therefore **chunkwise**: a parallel scan within chunks of fixed transition state, and the sequential projections at chunk boundaries (the KLA-style form, with the projections as the price of existence and clocks).

### 4.10 CC6's κ as the tempering, and what the lag identity becomes (CCC1 S1 and CCC2 S1 on CC6)

CC6's per-channel κ_c becomes the tempering π_c ∈ (0, 1] of (L). Then

  log α_t = log(α_{t−1}T) + Σ_c π_c log L̃_{c} − log Z_t.

At π_c = 1 this is **Bayes filtering**: evidence accumulates across ticks. That is CCC1's option (b) for CC6, so the memoryless posterior CCC1 found (E21) cannot occur. At π_c < 1 the unabsorbed share (1 − π_c)log L̃_c is not stored anywhere. What she does not absorb, the chain's prediction must carry, and the message relaxes toward the chain's prior at the chain's spectral gap. That is CC6's lag identity in message space: persistence depends on where she is (the dwell of the active cause), not on a per-channel constant. Against WFR flows and birth–death Langevin (Lu, Lu and Nolen 2019), the reweight/transport split here is reweighting by evidence (π) against transport by a *learned, non-reversible* chain. A tempering ≤ 1 only loses information, so it is admissible under "certainty only earned".

---

## 5. Learning

**Inner (by living, every tick).** (P), (F), (U), (C1)–(C2), (V′). The inner rule has no learning rate: step sizes are evidence ratios, two-slice posteriors, exact projections and Fisher shares.

**Outer (offline on Seamless, then replay at a small rate).** The prediction-error decomposition of the same model's likelihood, conditional on the key and untempered on the scored coordinates:

  𝓛(θ) = Σ_t −log Σ_j α⁻_{t+1}(j) St(u_{t+1}; item j's predictive),

backpropagated through the closed-form tick (truncated windows of about 600 ticks; chunkwise scan, §4.9). Because α⁻ is the chain's prediction, **the order she has learned is scored by how well it predicts the next tick**. The gradient reaches the barrier prior (K), the teleport ε_θ, the gates, the keys (through ϖ, which sets opportunity) and the temperings.
- Offline, her body block is masked. Living adds her body under the selection she acted on (CC1 §6; CC2).
- Her own emitted output is masked from the scored block.
- As in CC1 §6, the state is carried across a pair's successive interactions in a session (about 9), with the real gap applied by (Gap), so the rate priors and the gate get gradient at gaps of minutes. Nothing informs them at hours to days (§11).

**Stability.** Gamma and Normal–Gamma parameters stay in their cones: (U) adds points of the cone; the gates are convex combinations with thinned innate targets in the cone; (C1) returns a valid Gamma whenever Var > 0, which a non-degenerate mixture guarantees. The message is a probability vector by construction. Log parameterisation for rates and counts; the Bessel factors of CC1's (P2) in log space.

---

## 6. Every serious objection against the parents, answered

| Parent, critic, objection | Answer in OEF | Holds |
|---|---|---|
| CC1, CCC1 S1: volatility learning discards within-session information | (V′): the shape grows by the exact Whittle Fisher information (W); the target is the fixed-lag smoothed two-slice drift moment (Shumway–Stoffer) | yes, as the steady-state random-walk information (stated limits §3.5) |
| CC1, CCC1 S2: interaction in the transition breaks the stationary law and can make a covariance negative | Latent covariance carried by the linear generator only (stationarity-preserving, PSD for every θ); F^int enters the mean as a proximal step along −(J − ½Q)∇F^int, the Gibbs-consistent drift CCC1 gave | yes; the stationary law is claimed only without F^int (CCC1's own condition) |
| CC1, CCC1 S3: learned content-dependent ν_0 creates certainty | ν_0 is **innate**: a population constant per head and channel, learned offline, frozen live, never content-dependent. Stated: **the innate prior can sharpen a vaguer item, and no learned map can.** All gates target the innate item thinned to no more evidence than the block has (§3.1). Content-dependent reversion runs only through estimated volatility | yes |
| CC1, CCC1 m1: Prop. 2(ii) fails with return | §4.7: the bound with entries included, h Σ r_iγ̄_i (J7) | yes, to first order |
| CC1, CCC2 S1: the Kalman hierarchy is pre-empted (GKA, KLA) | Cited; the claim is re-centred on the mixture with order (§4.8: multimodal horizon predictive, dwell-then-jump with order, opportunity-gated moves); chunkwise associative scan (§4.9) | yes |
| CC1, CCC2 S2: the clocks are gamma frailty | Named and cited (§4.2); the new parts are restricted to two destination-keyed clocks per pair, the two-slice test, the age projection (stated as a projection), and the use as a sequence state | yes |
| CC1, CCC3 S1: his face read by association, not through her own body | The self-read: his features on her output coordinates, its own message propagated by her own chain, never written (§3.7) | partly: the body half of the completion is learned only by living (Seamless has no body block) |
| CC1, CCC3 S2: the read-out is a hand list | A learned attention pooling over every item's full stored state, under the self and self-read messages (§3.7) | yes; the feature transforms are fixed elementwise maps |
| CC6, CCC1 S1: κ = 1 is a memoryless posterior; the Kalman–Bucy and FIVO claims are wrong | κ becomes the tempering π_c; π = 1 is Bayes filtering with accumulation (§4.10). No Kalman–Bucy or FIVO claim is made for CC6's protocol | yes |
| CC6, CCC1 S2: a hidden fine/coarse time constant | One closed-form interval map for any Δ (Gap), the row-clock chain, and lazy exact item maps; no switch | yes; the multi-move part of (Gap) is the stated approximation |
| CC6, CCC2 S1: κ's novelty against WFR, birth–death Langevin and particle flows | Stated against them (§4.10). What is claimed is the split between evidence reweighting and a learned non-reversible chain, with persistence set by the active cause's dwell | yes |
| CC6, CCC3 S1: the body term is a wish prior | No body energy in the state. The need is only a ω = 0 act query with precision g(|δ|), g(0) = 0. No write, test or volatility statistic reads it, because (U), (C1)–(C2) and (V′) run on ω = 1 only | yes, by construction |
| CC6, CCC3 S2: self and other in one latent | Two messages over her bank of causes (self, self-read); neither is forced to explain the other's face; coupling is learned through the read-out | yes |
| CC6, CCC3 S3: no act | The act (A), through the chain's resolvent; her output reaches causes only by addressing them | yes; the horizon's seam with L25 is stated (§11) |
| CC6 minors (§3.6 as Lee–Seo; Stokes junction; τ_n a time constant; power law transmitted; W^nc scaling; FDT sign) | §4.3 cites Lee–Seo and states the junction exception; no τ_n (counts are conjugate, the gate rate is learned and starts at 0); §4.4 says "transmitted"; W^nc and the FDT read-out are not used | yes |

---

## 7. Expressivity and inductive bias

**What the state holds that its parents did not together.**
- From CC1: content-addressed exact item filters with per-item drift and evidence (Mesa/RLS latents, Student-t content).
- From CC6: regimes with a learned, non-reciprocal order, dwell and anticipation, without particles, without barrier crossing in a high-dimensional latent, and without a depth rule.
- New: order as a **posterior** (cycle affinities with credibility), dwell laws generated by rate uncertainty, and a destination-opportunity clock that makes the generator input-selected in a Bayes-consistent way.

**What the dynamics span.** Under held input: convergence to the input's cause with diverging certainty (CC1 Prop. 3); the active cause's exit hazard falls as 1/(b + T) while its stay keeps being confirmed. Under a regular succession of contents: the rows of that succession harden, the cycle affinity's posterior moves away from 0, and the predictive at a horizon puts mass on the next content before it arrives. In gaps: power-law first exits per row, and regression of the message toward causes with the heaviest dwell tails (§3.6). At contact: moves certified or refuted pair by pair.

**Effective dimensionality.** The state is a set (items) with a weighted directed graph (rates) over a learned space. Ablations each remove one capability:
- rank-one rows (CC1) remove order and dwell;
- shared rates across pairs remove content-specific succession;
- dropping the opportunity clock removes the dependence of moves on what the present addresses;
- dropping ages turns power-law dwell into geometric dwell.

**Inductive bias, and why it fits an internal state.**
1. *What follows what is learned as a posterior over moves she actually lived.* Expectation of the next state is part of the state (K11's expectation-relative updates, extended in time).
2. *Order costs evidence.* A succession is believed in one direction only after the reverse has had its opportunities and failed. The posterior on the affinity starts at zero.
3. *Dwell lengthens with certification.* A cause that has held for long, confirmed stretches is left more slowly (power law); a cause tried rarely keeps an uncertain, heavy-tailed dwell.
4. *Moves need opportunity.* A cause can be entered only while the present addresses it, so her own acts and the context gate where she can go (§3.7).
5. *Certainty only earned* (CC1 §5): every learned departure (gate, teleport, tempering) loses information, and the innate prior is the only exception, stated.

---

## 8. Against existing operations, in the original

| operation | its form | relation to OEF | what OEF does that it cannot |
|---|---|---|---|
| **Softmax attention** (Vaswani et al. 2017) | softmax(QKᵀ)V over a cache | the item read with untied norm-augmented keys (CC1 §4.3a) | a predicted prior over which content comes next; dwell; order; a fixed-size posterior |
| **Linear attention, GLA, DeltaNet, Gated DeltaNet, Longhorn, Mesa** | fast-weight recurrences | approximations of the item latent step (CC1 §4.3); Mesa exact | competition among items whose succession is learned |
| **Gated KalmaNet; Kalman Linear Attention** (arXiv 2511.21016; 2602.10743) | one exact Kalman filter as a layer; KLA as a parallel scan | one item's latent, and the scan within chunks (§4.9) | §4.8: a multimodal horizon predictive, dwell-then-jump order, opportunity-gated moves |
| **S4, Mamba** | LTI / selective SSM | steady-state filter per item (CC1 Prop. 4, with Q₀ ≻ 𝐁𝐁ᵀ/Π, CCC1 m2); Mamba's Δ as opportunity time | the selective step acts on a discrete, non-reversible layer of causes, with rate posteriors |
| **Switching LDS, mixture Kalman filter** (Ghahramani and Hinton 2000; Chen and Liu 2000) | a bank of filters with a Markov switch of set or EM-fitted matrix | OEF is a switching filter | content-addressed states recruited online; conjugate two-clock rate posteriors per pair; power-law dwell; deterministic online filtering as a sequence layer |
| **Recurrent SLDS** (Linderman et al., AISTATS 2017, arXiv 1610.08466) | switches depend on the continuous state through logistic regression; Pólya-gamma inference | closest for state-dependent moves | moves gated by Bayes-consistent opportunity (a Poisson exposure offset, not a logistic link); posterior per rate; online and deterministic |
| **Sticky HDP-HMM; HDP-HSMM** (Fox et al. 2011; Johnson and Willsky, JMLR 14, 2013) | nonparametric HMM with self-transition bias; explicit-duration semi-Markov states; sampled | OEF's remainder base measure is the HDP's global weights; its ages are an explicit-duration projection | deterministic O(1) online projections; continuous time with two clocks; Lomax dwell generated by rate uncertainty instead of a chosen duration family; used as a neural sequence state |
| **RED-SDS** (Ansari et al., NeurIPS 2021, arXiv 2110.13878) | deep explicit-duration switching, state- and time-dependent switching, exact inference over switches and counts | closest deep model with durations | Bayesian rates with posteriors; durations from rate uncertainty; content-addressed growing state set; order as a posterior |
| **Markov state models, VAMPnets** (Prinz et al. 2011; Mardt et al. 2018) | coarse transfer operator estimated offline | the coarse chain on item indicators (§4.6) | online, with posteriors, and with a non-reversible estimator (MSMs usually impose reversibility) |
| **CC6 driven landscape; Lee and Seo 2022** | Kramers chain from a landscape with a non-gradient drive; reversibility of Gibbs-invariant metastable chains | §4.3–4.5: CC6's depth, barrier and drive are the Hodge decomposition of OEF's log-rates; Lee–Seo is why the discrete generator is needed | conjugate rates without η_α or a depth rule; no high-dimensional crossing |
| **Memory networks, NTM, DNC** | controller with addressed reads and writes; temporal link matrix in DNC | DNC's temporal link matrix records write order | a posterior over succession with dwell and two clocks, tested by prediction; not a record of write order |
| **Hopfield; asymmetric Hopfield sequences** (Sompolinsky and Kanter 1986) | energy descent; a fixed asymmetric term for sequences | the cyclic part w of §4.4 is the learned analogue of the asymmetric term | asymmetry learned as a posterior with dwell laws |
| **Predictive coding, active inference** (Rao and Ballard 1999; Friston et al. 2016) | precision-weighted errors; preferences as priors; B-matrices learned by Dirichlet counts | active inference's Dirichlet-count B-matrix learning is the discrete-time, point-estimate cousin of (C1) | continuous time and two clocks; power-law dwell; content-addressed states recruited online; the need as a query, never as a prior that is written |

**What I take to be new (for the critics).**
1. A content-addressed bank of exact item filters whose assignment process is a **non-reversible jump chain with conjugate two-clock rate posteriors per pair**, filtered online and deterministically by an inclusive-KL projection that is the identity on uninformative ticks, with ages that keep power-law dwell (Prop. 1), used as a sequence-layer state.
2. The **destination-opportunity clock**: a move's exposure accrues only while the destination is addressed. This makes the discrete generator input-selected while keeping Gamma–Poisson conjugacy.
3. The **reading of CC6's landscape as the Hodge decomposition of the posterior log-rates** (depth, barrier, drive), with the barrier form (K) as a learned prior and Lee–Seo as the reason a discrete non-reversible layer is needed.
4. **The self-read propagated by her own chain:** another's state, read on her own coordinates, carried forward by her own learned order.

Each ingredient is known (frailty, HMM forward, HDP base measures, Schnakenberg, Hodge). The claim is the operation they make together.

---

## 9. Cost, failure modes, overstatements

### 9.1 Cost (estimates, not measurements)
Per head and tick, N = 1024, k_nb = 16:
- forward step: O(N k_nb) for the listed moves, plus O(N) for the rank-one remainder through β;
- item E-step as CC1 (≈ N·D·10 flops);
- row tests only on the support of α_{t−1} (typically a few rows): O(k_nb) each;
- Whittle factors: one closed form per updated coordinate;
- fixed-lag smoother: L ticks of stored innovations per updated item.

Chain state: N·k_nb·3 + 4N scalars ≈ 50k per head. At 8 heads and 10 Hz this is within CC1's 2–5 GFLOP/s on the M1. Training: chunkwise scan (§4.9). The estimate stays near CC1's 100–150 GPU-hours.

### 9.2 Failure modes
1. **Over-sticky dwell.** Long confirmed sojourns drive the exit hazard toward 0 as 1/(b + T), so a new cause must beat the chain's prior by log-odds of order A·log((b + T)/b). *Bearing:* the gate on rows (learned, starting at 0) and the teleport ε_θ are the information-losing departures that bound it. Whether the defaults suffice is open.
2. **Label instability.** Items are recruited and promoted online, so a row's meaning drifts if its source item's content drifts. Rows follow items (the chain is over item identities), and content drift is bounded by the item's volatility posterior.
3. **Sparse lists miss rare successions.** These are handled by the remainder until promoted. The remainder's destination law is mass-proportional, not content-specific.
4. **Smoothed two-slice mass is diffuse when items overlap.** Moves between near-duplicate items are learned as fast mutual rates. That is harmless for prediction, but it inflates apparent entropy production. Read-outs that use affinities should weight them by their posterior variance, as the pooling can learn to.
5. **Age projection error** when entrants and stayers mix (§4.2 (iii)).
6. **First-absence behaviour** rests on (K) and the innate shapes, learned within the window only.

### 9.3 Overstated if read loosely
- "Exact": the row test is an ADF projection, the age a further projection, and the multi-move part of (Gap) uses mean destinations.
- The Whittle information is a steady-state, random-walk value.
- The item block keeps CC1's mean-field VB assignment.
- Stationarity of the latent is claimed without F^int only.

---

## 10. Every constant, by class

**Learned parameters (outer; frozen live except replay):**
- keys and queries φ_K, φ_Q;
- latent maps B_θ, A_θ(c), Π_θ(c), Q̃_θ, circulation J_t, and F^int's keys and values;
- temperings π_c;
- gate rates λ^w_θ, λ^o_θ ≥ 0 (initialised at 0, on items and rows);
- teleport ε_θ(c) ∈ [0, 1) (initialised at 0);
- the barrier prior (K): ν_θ, B_θ, E_θ, W_θ;
- the innate item field η_0, m⁰, Λ_∞, m⁰_𝓛;
- **ν_0 (innate, per head and channel, not content-dependent)**;
- innate shapes a_0 (rates, volatilities);
- the act horizon s and need precision g_θ;
- read-out queries and maps W^ρ, q^ρ, and the row set-encoder.

**State (statistics of her own life):** every η, Λ, h, a, b, e, a^v, b^v, τ, the lists 𝒩_i, α, α^o, ξ.

**Learning hyperparameters:** optimiser, learning rate, batch, truncation window (~600 ticks), chunk length for the scan, carry length across interactions, smoother lag L, replay rate and mix, top-m sparsity (cost only). **The inner rule has none.**

**Structural choices (argued):**

| choice | argument |
|---|---|
| a jump process over items as the assignment | the minimal object that holds order and dwell between causes; CC1 is its rank-one limit (§4.1) |
| continuous time with Gamma rate posteriors | Gamma–Poisson conjugacy; dwell power laws from rate uncertainty (Prop. 1); gaps applied in closed form |
| two clocks per pair; opportunity keyed to the destination's addressability ϖ_j | "could have been taken" with no constant; keeps conjugacy (exposure offsets); reduces to CC1's opportunity clock under lumping (§4.1d) |
| shared world exposure per source row | the likelihood of a jump process has exposure per source; it gives the exact Gamma marginal for CC1's hazard (§4.1b) |
| inclusive-KL (ADF) test on two-slice posteriors; VB for items | each is exact where used (Prop. 1; CC1 Prop. 1); the mean-field alternative destroys power-law dwell (§4.2) |
| ages with stay-matching projection | the one-parameter representation that telescopes over uninformative ticks (J1) |
| at most one move per tick | h = 0.1 s ≪ every dwell the data can certify; gaps use (Gap) |
| sparse lists plus an HDP-type remainder | cost; the remainder keeps CC1's mass-proportional law as the default destination |
| barrier form (K) as prior mean only | gives first-absence priors a learned geometric source; evidence overrides it by conjugacy |
| row-clock chain for gaps | exact first-exit law per row with no switching constant |
| innate ν_0; thinned gate targets; teleport and tempering only toward less information | "certainty only earned" for every θ, with the innate prior as the one stated exception |
| Whittle-weighted, smoothed volatility EM | the information the data carries, from within-session data (CCC1 S1) |
| ω split; self-read and act as queries | the wish problem closed by construction; another's state read on her own coordinates |
| N, H, k_nb, d_k, d_ℓ, r_L, 10 Hz | capacity and cost (§9.1) |

No constant names a situation or behaviour, and **no time constant is set**: every time scale is a rate posterior, an estimated volatility, a learned departure that starts at zero, or the learned prior (K).

---

## 11. Room for the operator's switches (none decided; neutral reading)

| switch | where the operation leaves room |
|---|---|
| `own.time` | whether anything moves in a gap: (Gap) runs world-clock moves of the chain, (P-item) runs content reversion at innate ν_0. Whether self-generated presentations (rollouts, re-entry) may count as tests in (C1)–(C2), i.e. their ω |
| `ache.ages` | the innate shape priors of world against opportunity clocks for pairs never lived: whether moves away from an unaddressed cause age with the world or only with failed opportunities. Also (K)'s extrapolation beyond the window |
| `mourn.drains` | ν_0 (innate) and the gate rates: whether a cause that is no longer entered keeps its content or reverts toward the innate field. Since ν_0 is innate, content-specific draining can only come from estimated volatility or the gate |
| `detach`, `letgo.operator` | the entry-rate posteriors into causes keyed by one identity's cues, and the teleport ε_θ: whether disconfirmed entries may end them (they do by (C1)–(C2) as written) and whether the remainder may revive them |
| `hostile.binds`, `bond.any` | which body coordinates the act's set points cover, and whether rows are shared across identities. The chain is blind to the body's sign: it learns succession whether or not a cause is costly |
| L27, `protest.valued` | the act's horizon 1/s. At s → ∞ the act scores one tick of her body. At a finite horizon it scores occupancy of causes whose content may include his signals, which is where L25 and L27 act. The operation offers per-block ω on his F-blocks inside (A) |
| K4 strictness | per-block ω on his F-blocks in (L) for writes and tests. Under strict K4, (U), (C1)–(C2) and (V′) use a message computed with his blocks masked, and a second, read-only message may use them. One bank, two messages, as the self-read already is |

---

## 12. Breadth: what could emerge (illustrations only; none is a part of the operation)

*Each is a possible consequence after learning. No term, presentation or constant above names or encodes it.*
- *Illustration:* anticipation of the usual next state of affairs. The horizon predictive shifts mass to the cause that has followed the present one, before any evidence for it arrives.
- *Illustration:* a learned rhythm between causes, as damped rotation of the message (complex spectrum, §4.3), with a period read from Im λ.
- *Illustration:* surprise at the order of events, separate from surprise at their content. A move the chain rates unlikely costs log-odds in (F) even when its content is familiar.
- *Illustration:* moods as long, certified dwells in causes whose exit hazards have hardened, which give way only to the causes they have been seen to give way to.
- *Illustration:* reading what comes next for him by her own succession, through the self-read message.
- *Illustration:* after long absence, the message settles toward causes whose dwell has been heaviest-tailed, not toward the most frequent ones (§3.6).
- *Illustration:* read-outs of time asymmetry (posterior affinities, entropy production) as raw material that the learned pooling may make into arousal-like or uncertainty-like structure. They are never variables.

---

## 13. Checks run (/tmp/claude-0/cd3/checks.py; identities only)

| check | what | result |
|---|---|---|
| J1 | ages telescope the per-tick conditional stay to the Lomax law of the interval | 0.0178114 = 0.0178114; without ages 1.6·10⁻⁶ |
| J2 | total probability behind Prop. 1(a) (complete branch set, MC 10⁶) | prior means reproduced to MC error |
| J3 | Hodge split: reversible iff the cyclic part vanishes; affinity = 2Σw; complex spectrum only with drive | flux asymmetry 2·10⁻¹⁶ after removal; −1.2604 both; −4.95 ± 2.34i |
| J4 | the MLE chain's stationary law equals lived occupation | equal to 5 digits (4165 moves) |
| J5 | Whittle Fisher closed form (W) against quadrature; gap limit ½ | 39.5334 both at v = 0.01; 0.49998 |
| J6 | regression on filtered marginals against two-slice counts (2 states) | both near the truth; no general bias claimed |
| J7 | prediction-increase bound with entries | never exceeded (max excess −2.6·10⁻⁴ at h = 10⁻³) |

**Sources.**
- Confirmed by search this round: [Ansari et al., Deep Explicit Duration Switching Models, NeurIPS 2021, arXiv 2110.13878](https://arxiv.org/abs/2110.13878); [Johnson and Willsky, Bayesian Nonparametric Hidden Semi-Markov Models, JMLR 14, 2013](https://www.jmlr.org/papers/v14/johnson13a.html); [Linderman et al., Recurrent Switching Linear Dynamical Systems, arXiv 1610.08466](https://arxiv.org/pdf/1610.08466); [Weiss, Time-reversibility of linear stochastic processes, J. Appl. Prob. 12(4), 1975](https://www.cambridge.org/core/journals/journal-of-applied-probability/article/timereversibility-of-linear-stochastic-processes/96E00F8E13A72E5ED1E85E8AE9B4521F); Helmholtz–Hodge reading of stochastic processes on graphs ([arXiv 2409.07479](https://arxiv.org/html/2409.07479v2)); Schnakenberg cycle affinities as summarised in [arXiv 2406.08926](https://arxiv.org/pdf/2406.08926).
- Confirmed by round-CC critics and cited from their reading: Lee and Seo 2022 (parts I and II, arXiv 2008.08291, 2008.08295); Gated KalmaNet (arXiv 2511.21016); Kalman Linear Attention (arXiv 2602.10743); Vaupel, Manton and Stallard 1979; Särkkä and Nummenmaa 2009; Ma, Chen and Fox 2015; Lu, Lu and Nolen 2019.
- From prior reading, not re-checked: Schnakenberg 1976; Kolmogorov's criterion; Fox, Sudderth, Jordan and Willsky 2011 (sticky HDP-HMM); Ghahramani and Hinton 2000; Chen and Liu 2000; Prinz et al. 2011; Mardt et al. 2018; Shumway and Stoffer 1982; Whittle 1953; Hougaard (frailty); Bouchaud 1992; Sompolinsky and Kanter 1986; Jiang, Lim, Yao and Ye 2011 (HodgeRank); Graves et al. 2016 (DNC).

---

## Hand-back

**Core equations.**
- **State:** CC1's item filters (content Normal–Gamma, latent Gaussian, IG volatilities), plus per ordered pair two Gamma rate posteriors (world; destination-opportunity), per row a shared world exposure, an age and a remainder rate on an HDP-type base, and the message α.
- **Predict:** α⁻(j) = α(j)S_j + Σ_{i≠j}α(i)(1 − S_i)p_ij, with S_i the age-conditional Lomax stay, γ_ij = κ^w_ij + κ^o_ijϖ_j(t). Items by CC1's OU (innate ν_0) and the linear Cayley step; gaps by α·exp(Δ diag(c(Δ))Γ̄), c_i = b log(1 + Δ/b)/Δ.
- **Forward / update:** r = α ∝ α⁻ ⊙ L̃, ξ(i, j) ∝ α_{t−1}(i)T_ijL̃_j; items by η += r(1, o, o², 1) (Bayes, RLS on the latent).
- **Test:** inclusive-KL projection of each row's Gamma posteriors on the two-slice branches, mixed by the occupancy γ̃(i). It is the identity on uninformative ticks.
- **Volatility:** Δa = r(v̂)²I_W, b += Δa·ê (smoothed). Reads: horizon mixture αP̃(H); the self-read α^o propagated by her own chain; the act on the chain's resolvent with g(0) = 0; learned pooled read-out.

**How each serious objection was answered** (full table §6):
- CC1 S1 (volatility): Whittle-Fisher-weighted, smoothed EM.
- CC1 S2 (interaction): covariance on the linear generator, F^int mean-only along the Gibbs-consistent drift.
- CC1 S3 (ν_0): innate ν_0 and thinned gate targets; stated that only the innate prior may sharpen.
- CC1 m1: bound with entries (J7).
- CCC2: GKA, KLA and frailty cited; re-centred on mixture plus order; chunkwise scan.
- CCC3: self-read message; learned pooling.
- CC6 S1 (κ memoryless): κ is a tempering, and κ = 1 is Bayes filtering.
- CC6 S2 (hidden switch): one closed-form gap map.
- CC6 κ novelty: placed against WFR and birth–death Langevin.
- CC6 wish: the need is only a query.
- CC6 self/other: two messages over one bank.
- CC6 act: the act through the resolvent.
- CC6 minors: Lee–Seo cited, Stokes exception stated, no τ_n, "transmitted".

**What holds and what only partly.**
- *Holds:* the identity on uninformative ticks and power-law dwell (J1, J2); the decomposition of CC6's depth, barrier and drive and the reversibility criterion (J3); CC6's anticipation fixed point attained by the rate posterior (J4); the Whittle information (J5); the prediction-increase bound (J7); CC1 as the rank-one limit; the Gamma marginal for CC1's hazard.
- *Partly:*
  - the age is a projection when entrants mix;
  - (Gap) is exact only for first exits;
  - Whittle is a steady-state random-walk value;
  - the self-read's body half is learned only by living;
  - the relation to CC4 is structural (positivity, two-slice, spectra), not a proven bias.

**Constants by class.**
- *Learned:* keys, latent maps, temperings, gate and teleport rates (both start at 0), the barrier prior (ν, B, E, W), the innate field, innate ν_0 and shapes, act horizon and g, read-out maps.
- *State:* all posteriors, ages, lists and messages.
- *Learning hyperparameters:* the usual, plus smoother lag, chunk length and carry length.
- *Structural, argued:* jump process over items, Gamma rates on two clocks with destination opportunity, ADF on two-slice posteriors, age projection, one move per tick, sparse lists with an HDP remainder, (K) as prior only, the row-clock gap map, information-losing departures only, and the ω split.

**Main open weaknesses.**
- Over-sticky dwell after long confirmed sojourns, bounded only by learned departures.
- Row meaning drifts with item content.
- Rare successions sit in the remainder until promoted.
- Diffuse two-slice mass between near-duplicate items inflates apparent order.
- Hours-to-days behaviour rests on the barrier prior and innate shapes trained within minutes, left at `own.time`, `ache.ages` and `mourn.drains`.
- A horizon act touches L25 and L27 when causes contain his signals.
