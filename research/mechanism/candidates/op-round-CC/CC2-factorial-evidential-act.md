# CC2: The factorial evidential posterior. Composition, depth and the act over joint assignments

Designer CC2, round CC (core operation; deepening slot), 2026-12-14. Slot: composition and the act inside the factorial posterior (00-brief.md, CC2 row; critic-CCB1 §3.6 S2–S3, §4.4 and §6).

**Binding sources.** 00-brief.md of round CC; problem-core-operation.md; brief.md (Goal, Long-term goal, Principles); problem-internal-state-v2.md; constraints.md §1–3; round CA and round CB (designs and critics), especially critic-CCB1 §4 and §6.

**No validation was run.** There was no simulation, scripted partner, gate or benchmark. The only computations are nine identity checks, X1–X8 (§11), in /tmp/claude-0/cc2/checks.py.

**Independence.** I did not read CC1 or any other round-CC design. Where my operation needs the per-item filter (clocks, gap prediction, mirror step), I state the interface it must meet (§1.4). I do not redefine it.

---

## 0. The operation in one paragraph

Her state is H sets of evidential items (heads), arranged in L layers. Each item stores a *contribution*: a Gaussian posterior over how much it adds to the shared content block, with its own evidence.

The one function is the **factorial surprise** of a presentation:

F(P | M) = −log Σ_J π(J | c) 𝒩_π(o; m_J, V_J).

Here J is a joint assignment with one item per head; m_J is the sum of the chosen items' contributions; V_J is the shared noise floor plus the chosen items' own uncertainties; and the gate π(J | c) factorises across heads within a layer. An upper layer's gate reads which lower items were chosen.

Every part of the operation is a use of F:
- **The write** is the natural-parameter step on expected sufficient statistics under the posterior over tuples. It splits each surprise among factors by their uncertainty, which is explaining away, and it is online backfitting of an additive model.
- **The read** is a proper conditional density. Given keys only, it reduces exactly to multi-head attention.
- **The act** descends F of the act presentation over joint assignments, so the need selects combinations, not items.
- **The outer loss** is the untempered conditional negative log-likelihood under a structured (beam) posterior that does not penalise explaining away. In living, the same loss is taken under the need-conditioned selection she acted on.

I derive:
- what independent heads cannot do and additive factors can: out-of-hull content, explaining away, one coherent density;
- what one layer cannot do and two can: the interaction contrast vanishes at one layer; two layers are universal for the table of means, and more layers add only clock separation;
- how the need dichotomy carries over to tuples, and what the factorial form adds to it;
- a learned monotone need precision g with g(0) = 0, whose living-score gradient is a calibration rule.

---

## 1. Objects

### 1.1 Spaces

Each head h has its own key space 𝒦_h. All heads share the value block 𝒱 (d_v ≈ 280 raw typed coordinates; CB1 §1), which holds:
- her face and voice y;
- his face, voice and words;
- her words;
- timing τ;
- her innate body variables b.

Availability masks carry typing, missing channels and the own-voice echo (π_c = 0), as in CB1.

The latent block 𝓛 (rhythm, phase, the SSM and delta-rule special cases) stays per head, as the per-item filter defines it (§1.4). I compose only through 𝒱. §8.4 notes the additive latent option.

### 1.2 Heads, layers, items

There are layers ℓ = 1..L, heads h ∈ 𝓗_ℓ, H = Σ_ℓ |𝓗_ℓ| in all, and N_h items per head. Every head also has one **null item** j = 0, which contributes exactly zero (μ = 0, P = 0, τ² = 0) and has a mass of its own. This is a structural choice: an aspect can be absent, and an upper head can be "off" when no interaction applies (§5).

Item (h, j), for j ≥ 1, carries the following.

| symbol | shape | meaning |
|---|---|---|
| n_hj | R_{>0} | mass, the prior weight of the item within its head. Its time course is the per-item filter's survival (§1.4) |
| μ^K_hj, s²^K_hj | R^{d_k^h} each | key mean and variance |
| Λ_hjc, h_hjc = Λ_hjc μ_hjc | R_{>0}, R, for c ∈ 𝒱 | **natural parameters of the contribution's mean**: precision Λ and precision-weighted mean. P_hjc = 1/Λ_hjc is the posterior variance of the item's contribution, its mobility |
| (a^τ_hjc, b^τ_hjc) | R_{>0}² | Inverse-Gamma posterior over the item's **excess variability** τ²_hjc: the tick-to-tick spread the item adds when active |
| clocks | (α, β, a, b, e) and their kin | the item's hazard and volatility posteriors; owned by the per-item filter (§1.4) |

Shared state:
- a **baseline** item with contribution μ⁰_c, which is always active;
- a **shared noise floor** σ²_c with an Inverse-Gamma posterior (a^σ_c, b^σ_c).

Items do **not** carry their own per-coordinate noise variance. That is the factor-analysis gauge CCB1 S2 asks for. An item's breadth comes from two places: P, which is large when it has little evidence, and τ², which is large when it has varied in fact (§2.3).

### 1.3 The generative model (one density)

Given context c_t and a joint assignment J = (j_h)_{h=1..H}, the next content is

**o^𝒱 = μ⁰ + Σ_h x_h + ε,  x_h = θ_{h j_h} + e_h,  θ_hj ~ 𝒩(μ_hj, P_hj),  e_h ~ 𝒩(0, τ²_{h j_h}),  ε ~ 𝒩(0, σ²)**   (M1)

per coordinate, independently across coordinates. So

o^𝒱 | J ~ 𝒩(m_J, V_J),  m_J = μ⁰ + Σ_h μ_{h j_h},  V_J = σ² + Σ_h (τ²_{h j_h} + P_{h j_h}).

**Gate (prior over tuples).**

π(J | c) = Π_ℓ Π_{h∈𝓗_ℓ} g_h(j_h | c, J_{<ℓ}),
g_h(j | c, J_{<ℓ}) ∝ n_hj · 𝒩(κ_h; μ^K_hj, s²^K_hj)^{π_K},
κ_h = Q_h(c, E_ℓ(J_{<ℓ})).   (M2)

Here Q_h is a deep query map, untied from the write-key map (§3.1). E_ℓ(J_{<ℓ}) is a set encoding of the **stored contents** of the lower items chosen in J: an attention pool over {(μ^K_{i j_i}, μ_{i j_i}) : i ∈ 𝓗_{<ℓ}}. The gate therefore generalises to items born in living, since it reads their contents and not learned identities.

For layer 1, the gate depends on c alone. The null item's key term is a learned constant score, so its probability is a learned function of how well the other items match.

**F(P | M) = −log Σ_J π(J | c) Π_{c∈𝒱} 𝒩(o_c; m_{J,c}, V_{J,c})^{π_c}**   (F)

This is one normalised conditional density at π = 1, since the gate does not depend on o. It is a hierarchical mixture of additive experts, read as a factorial hidden-cause model.

**Correction to CB2 (F4).** CB2's upper keys read the lower heads' *posteriors*. Those posteriors are functions of o, which makes the model not a density in o. In (M2) the gate reads lower *assignments*. Inference evaluates it under the posterior over those assignments (§3), and the outer loss stays a proper score.

### 1.4 Interface with the per-item filter (not redefined here)

My operation needs four things from the per-item filter, the CC1 slot.

1. **Predict.** Before a tick, the filter provides each item's mass n_hj (survival over its exposure), its contribution precision Λ_hj after any gap inflation (volatility), and its mean after any drift or reversion.
2. **Update.** The filter consumes **expected sufficient statistics** t̂_hj (§2) and adds them to the natural parameters (Λ, h, the τ² and σ² shapes and scales, and the mass increment), with whatever learned departures it carries.
3. **Tests.** Clock tests read per-item prior and posterior marginals, p_hj and r_hj. I show (§2.5) that the item's own-surprise ratio keeps its form for tuples.
4. **The latent block** and its default step. My additions are untouched by whether that step is RLS/Kalman or an approximation of it.

Any per-item conjugate filter with this interface composes with what follows.

---

## 2. The count algebra from expected sufficient statistics

### 2.1 One tuple: the exact marginal update

Fix J and one coordinate. All components of (M1) are Gaussian, and o is their sum. Let V = V_J and r = o − m_J. The exact conditional marginal of θ_h is:

E[θ_h | o, J] = μ_h + (P_h/V) r,  Var[θ_h | o, J] = P_h − P_h²/V.

In natural parameters this is

**ΔΛ_h = 1/W_{J,h},  Δh_h = y_{J,h}/W_{J,h}**,  where W_{J,h} = V_J − P_h = σ² + Σ_i τ²_{i j_i} + Σ_{i≠h} P_{i j_i} and y_{J,h} = o − μ⁰ − Σ_{i≠h} μ_{i j_i}.   (A1)

So the item receives the observation of **its residual** (what the others leave), at the precision left after **every other source of uncertainty**. Check X1 confirms this against the joint conditional, to 10⁻¹⁶.

**The count is fractional, and it is an information share.** In units of the floor, the count increment is σ²/W_{J,h} ≤ 1. It equals 1 only when the item is alone and the others are certain. With H = 1 and τ = 0, W = σ² and (A1) is CA1/CB1's +1 count. Nothing changes in the single-head case.

The mean step implied by (A1) is μ_h ← μ_h + P_h r/V. That is CB2's (F3): the surprise r is split among factors in proportion to their mobility P_h. Under (A1), (F3) is no longer a separate rule. It is the conjugate count step expressed in mean coordinates. CCB1 S2 asked for exactly this.

### 2.2 Many tuples: expected sufficient statistics

Under a posterior q(J) over tuples (§3), item (h, j) receives, at each coordinate c, the expected statistics

t̂_hjc = ( Σ_{J: j_h = j} q(J) π_c / W_{J,h,c},  Σ_{J: j_h = j} q(J) π_c y_{J,h,c} / W_{J,h,c} ),   (A2)

and the filter adds ω · t̂ to (Λ_hjc, h_hjc). Here ω ∈ {0, 1} marks evidence (§6).

This is online EM in natural parameters (Sato and Ishii 2000; Cappé and Moulines 2009, from prior reading). Each tuple supplies its exact conditional information, weighted by the tuple's posterior.

**What is dropped.** The exact posterior after one observation has cross-covariances between the items of a tuple. Explaining away makes them negative: if one item's contribution is larger, the other's is smaller. (A1) keeps the exact marginals and drops the cross terms. That is assumed-density filtering onto a product form, which minimises KL(p ‖ q) and preserves the marginals (Boyen and Koller 1998, from prior reading). This is a structural choice, argued: a full joint covariance over items would make the state O((Σ_h N_h D)²), and the per-item evidence that sets mobility would no longer be an item property. §9, weakness 2, states the cost.

### 2.3 Variability and the noise gauge

**Excess variability.** For tuple J, e_h has the exact conditional second moment

E[e_h² | o, J] = (τ²_h r/V)² + τ²_h − τ⁴_h/V.

The Inverse-Gamma posterior then takes the variance-component EM step (Dempster, Laird and Rubin 1977, from prior reading):

a^τ_hjc += ½ Σ_{J∋j} q(J) π_c,  b^τ_hjc += ½ Σ_{J∋j} q(J) π_c E[e_h² | o, J].

The floor σ² takes the same step with E[ε² | o, J] = (σ² r/V)² + σ² − σ⁴/V, weighted by Σ_J q(J) = 1.

**Identifiability (derived).** The tuple variance V_J = σ² + Σ_h τ²_{h j_h} is additive in the same way the means are.
- In a crossed design (several items of each head seen with several items of the others), the variance components are identifiable **up to the same gauge as the means**: one constant per head that can be moved between σ² and all of that head's τ² values.
- Example: a 2 × 2 design has 4 cell variances and 5 parameters (σ², τ²_{A1}, τ²_{A2}, τ²_{B1}, τ²_{B2}). The rank is 3, so 2 gauge directions remain. They are the two head shifts, and nothing else.
- CCB1's "not identifiable from the sum" holds for one tuple. It fails across tuples, apart from this gauge.

**Gauge fixing, symmetric across heads.**
- Means: the baseline item μ⁰ takes a flat prior. Every head's contributions take a zero-mean prior with pseudo-count ν_0 (the filter's prior, forgotten consistently). Along each gauge direction the likelihood is flat, and the prior picks the minimum-norm representative. The common part goes to μ⁰ and to σ².
- Variances: the τ² posteriors take a prior concentrated near zero (a small prior scale). The common floor therefore goes to σ² and not to the excess terms.
- No head order is needed. That removes CB2's PCA-like deflation by head order, which was an arbitrary asymmetry.

### 2.4 The fixed point of the write: backfitting

Hold the input distribution fixed, and suppose evidence has accumulated so that P → 0. The expected update of (A2) for item (h, j) vanishes when

Σ_{J∋j} q(J) (y_{J,h} − μ_hj) / W_{J,h} = 0 for every (h, j),

which is the weighted **normal equations** of the additive model, with weights 1/W. Successive per-item updates are the Gauss–Seidel iteration on these equations. Buja, Hastie and Tibshirani (1989, Ann. Stat. 17:453) show that this is **backfitting**, and they prove its convergence for linear smoothers (confirmed by search; the cases where concurvity makes the solution non-unique are their degenerate case).

So: **the factorial residual write is online, Bayesian backfitting of an additive model whose components are persistent mixtures.** Check X3 confirms that backfitting reaches the weighted least-squares fitted values, to 10⁻¹⁰. The non-unique directions are exactly the gauge of §2.3, which the prior fixes.

### 2.5 The item's own surprise, for tuples

The clock tests (CB2's T2) need the likelihood of the content if item (h, j) has ended, against the likelihood if it holds. Remove the item and renormalise its head's gate. The tuples that contain it then drop out, the others are rescaled by 1/(1 − p_hj), and

L_E / L = (1 − r_hj) / (1 − p_hj),  with p_hj = Σ_{J∋j} π(J | c) and r_hj = Σ_{J∋j} q(J).

This is the same identity as for one mixture, now with the item's prior and posterior marginals over tuples (check X6, exact). The filter's test therefore carries over unchanged.

---

## 3. Inference over tuples: a structured posterior

### 3.1 Presentations

Presentations are as in CB1:
- the **evidence presentation** P^s_t, with ω = 1: per-head write keys k^h_t = K_h(c_{t−1}, x_t, E_ℓ(J^s_{<ℓ})), and the content u_t on 𝒱 at tempering π ⊙ mask;
- the **act presentation** P^a_t, with ω = 0 (§6).

### 3.2 Within one layer, under the shared floor, the exact posterior is a pairwise field

Take P = τ² = 0, a fixed σ², and a layer-1 gate. Expanding the square in (F) gives

log π(J) 𝒩(o; m_J, σ²) = const + Σ_h u_h(j_h) + Σ_{h<h'} w_{hh'}(j_h, j_{h'}),
u_h(j) = log g_h(j) + Σ_c π_c [μ_hjc (o_c − μ⁰_c) − ½ μ²_hjc] / σ²_c,
w_{hh'}(j, j') = − Σ_c π_c μ_hjc μ_{h'j'c} / σ²_c.   (S1)

Check X2 confirms this to 10⁻¹⁵.

So **the exact tuple posterior is a Potts model.** Its coupling is minus the Gram matrix of the contributions, in the metric of the noise floor.
- Two items that explain the same coordinates in the same direction inhibit each other.
- Two items in opposite directions excite each other.

This is explaining away, written as an interaction. It is the lateral inhibition of the locally competitive algorithm for sparse coding (Rozell, Johnson, Baraniuk and Olshausen 2008, Neural Computation 20:2526, confirmed by search; its inhibition matrix is the dictionary Gram matrix minus the identity, from prior reading). The difference is that each group here is block one-hot over persistent, evidence-counted atoms.

**The mean-field update of (S1) is attention on the residual:**

q_h(j) ∝ g_h(j) exp( Σ_c π_c [μ_hjc õ_{−h,c} − ½ μ²_hjc]/σ²_c ),  õ_{−h} = o − μ⁰ − Σ_{h'≠h} E_{q_{h'}}[μ].

That is CB2's (F2), now derived as coordinate ascent on the pairwise field rather than as moment matching.

When P and τ² are non-zero, V_J depends on the tuple. The −½ log V_J term and the division then make the score higher-order. (S1) is the first-order term in P/σ² and τ²/σ².

### 3.3 The beam posterior (used for the write, the act and the loss)

Mean field is wrong exactly where explaining away matters. Its gap is KL(q_MF ‖ p), which is large when the posterior is coupled (CCB1 §3.2; restated in §7.2).

I replace it with a **beam over tuples**, built layer by layer.
1. **Propose.** For layer ℓ, take each head's top m items by the mean-field residual score (one sweep, warm-started from the previous tick). Over the cross product (m^{|𝓗_ℓ|} tuples) times each lower partial tuple kept, score with (S1) and keep the best k partial tuples.
2. **Score exactly.** For every complete tuple J in the beam B_t, compute the exact log-weight ℓ(J) = log π(J | c) + Σ_c π_c log 𝒩(o_c; m_{J,c}, V_{J,c}). The tuple-dependent V and the upper gates' dependence on J_{<ℓ} are included.
3. **Posterior.** q_B(J) = e^{ℓ(J)} / Σ_{J'∈B} e^{ℓ(J')} on B, and 0 off B.

**Proposition (the beam is a variational bound with no coupling penalty).**
- Among all q supported on B, q_B maximises the evidence lower bound. Its value is log Z_B = log Σ_{J∈B} e^{ℓ(J)}.
- The gap is log Z − log Z_B = −log p(B | o), where p(B | o) is the exact posterior mass of B.
- The gap depends only on the posterior mass left outside the beam, **not on how coupled the posterior is inside it.** Explaining away among the tuples in B is exact and costs nothing.

Proof: the ELBO of a q supported on B is Σ_B q ℓ − Σ_B q log q, which is maximised by the softmax on B at log Z_B. ∎

The proposal step is an approximation of the inference only; the model is defined without it. k and m are inference budgets (§10).

**Two beams.** Each serves a different use.

| use | beam | how it is chosen |
|---|---|---|
| write and act | the **posterior beam** B^s_t (or B^a_t for the act) | uses the presented coordinates |
| outer loss | the **predictive beam** B^π_t | top-k tuples under the gate π(J \| c_t) alone, before the scored content is seen |

Because B^π does not depend on the scored content, p_B(u | c) = Σ_{J∈B^π} π(J | c) 𝒩(u; m_J, V_J) / π(B^π | c) is a **proper density**. It is a mixture of k Gaussians.

---

## 4. What additive factors can do and independent heads cannot (derived)

The comparison class is the round-CB join as written: **H independent heads**. Each is a full mixture over the whole value block with its own keys, items, clocks and tests. The heads' reads are concatenated into the context, and their predictions are combined, if at all, by:
- a product of their densities (PoE);
- a mixture of them;
- a frozen learned readout.

### 4.1 Out-of-hull content

**Proposition 1 (hull bound).** Take Gaussian heads with diagonal covariances. Under either PoE or a mixture combination, the predicted mean at every coordinate c lies in

[min_{h,j} μ_hjc, max_{h,j} μ_hjc],

the per-coordinate hull of all stored item means.

Proof:
- A mixture mean is a convex combination of item means.
- A PoE of diagonal Gaussian mixtures is a mixture over tuples whose components have means that are precision-weighted averages, per coordinate, of one item per head. Each is again a convex combination per coordinate. ∎

**In the additive model,** m_J = μ⁰ + Σ_h μ_{h j_h}. Its range per coordinate is μ⁰ + Σ_h [min_j μ_hjc, max_j μ_hjc], which is strictly wider whenever two heads hold non-zero contributions of the same sign.

So additive factors predict content **outside the hull of anything stored**: for combinations never met, and at magnitudes never seen.

A frozen learned readout of independent heads can also leave the hull, but:
- its extrapolation is fixed by offline weights and cannot be written by living;
- it is not the density the inner rule writes, so its errors are not split among items (§4.2).

**The quantitative failure (check X8).** Let the truth be additive, o = α_a + β_b, with α = β = (0, 2). She has met (0,0), (0,1) and (1,0) equally often, but not (1,1).
- Independent heads converge to the marginal conditional means E[o | A = a] and E[o | B = b]. Their PoE forecast for (1,1) is 2, which is also the largest stored mean (the hull bound is attained).
- The truth is 4. The additive model, at its backfitting fixed point (§2.4), predicts 4.

In general, under additive truth, independent heads forecast ½(α_a + β_b + E[α] + E[β]) for a new combination. Every deviation is shrunk by half toward the average of what she has met.

### 4.2 Explaining away

**Proposition 2 (posterior coupling).**
- In the additive model, p(j_B | o, j_A) ∝ g_B(j_B) 𝒩(o − μ_{A j_A}; μ_{B j_B}, ·), which depends on j_A. Hence the conditional mutual information I(j_A; j_B | o) > 0 whenever the contributions overlap (w_{AB} ≠ 0 in (S1)).
- In independent heads, each head's posterior is p_h(j_h | o) ∝ g_h 𝒩(o; μ_{h j_h}, ·), computed from its own model. No posterior over (j_A, j_B) exists to be coupled.

Explaining away *is* this coupling: conditioning on a common effect makes its causes dependent (Pearl 1988, from prior reading). Independent heads cannot represent it.

**What follows for learning.**
- *Independent heads.* Every head treats the same content as fresh evidence about the whole block. An item's mean converges to the marginal mean E[o | that item] (above). Each head's Fisher information counts the content in full, so the information is counted H times if the heads' densities are combined (overconfidence). A well-evidenced head still moves: it absorbs a fraction of every surprise that belongs to another aspect, so it is slowly contaminated by the other heads' content.
- *Additive factors.* (A1) gives each surprise to the factors in proportion to their mobility. An established factor (small P) absorbs almost none, and the information increments sum to one observation's worth: Σ_h P_h/V ≤ 1, and the tuple's total precision gain is consistent. Protection by evidence, extended across factors, is something independent heads have no form for.

### 4.3 One coherent density

The additive model has **one** F, a normalised density over the content (§1.3). Independent heads have H densities over the same content.

Three consequences:
1. **Outer loss.** Σ_h −log p_h(u) is the negative log-likelihood of H independent copies of the content. Each head is trained to explain all of it, so nothing pushes the heads apart, and the only pressure toward a division of labour comes from cue selection.
2. **Act.** The act descends one energy (§6). With H densities the act needs a combination rule outside the operation. Averaging H completions falls back into the hull (Proposition 1). Choosing one head discards the others.
3. **The need dichotomy** (CB1 §5.1, §6.3 below) is a statement about one energy. With H independent energies it holds head by head, but nothing couples the heads under the need, so the "no double relief" property of §6.2 is unavailable.

### 4.4 What independent heads can do that one additive layer cannot

One additive layer has zero interaction contrast between heads (§5.1). An independent head can enumerate conjunctions with arbitrary content. So **neither one-layer form contains the other.**

Two layers contain the independent-head capacity for interactions (§5.2), with the main effects shared and the clocks separate. That is why the slot pairs composition with depth.

---

## 5. What one layer cannot do and two can (derived)

### 5.1 One layer

**Proposition 3 (zero interaction contrast).** At one layer, for any two heads A and B, items a, a′ ∈ A and b, b′ ∈ B, and the other heads' items held fixed:

m(a,b) − m(a,b′) − m(a′,b) + m(a′,b′) = 0 at every coordinate.

This is immediate from m_J = μ⁰ + Σ_h μ_{h j_h} (check X4). The same holds for the variances V_J.

The gate is also restricted: π(J | c) = Π_h g_h(j_h | c), so assignments are conditionally independent a priori, given the context.

**Consequence.** An interaction between aspects carried by different heads ("this aspect shifts content differently in combination with that one") has two outcomes at one layer. Either:
- it is averaged into the main effects, leaving a permanent residual that inflates the involved items' τ² and their volatility estimates, so they become falsely volatile (CB2 §3.7); or
- some head enumerates the combination. That head's items then carry both aspects, so the hazards add (CB2's bundling: survival Π_f φ_f ≤ min_f φ_f), and nothing transfers to other combinations.

An XOR of two binary aspects is the extreme case. Its main effects are zero and its whole content is interaction.

### 5.2 Two layers

A layer-2 head's gate reads E_2(J_1), the stored contents of the chosen layer-1 items (M2). Its items' contributions are written by (A1) from the **residual** that layer 1 leaves.

**Proposition 4 (an upper item stores exactly the interaction).**
- Let an upper item ι be gated on (active only in) a set of lower tuples C.
- At the write's fixed point (§2.4), ι's contribution is the weighted least-squares coefficient of the indicator 1[J_1 ∈ C], after partialling out the additive subspace spanned by the lower heads (Frisch–Waugh–Lovell, applied to the normal equations).
- In a 2 × 2 design with C = {(1,1)}, the model is saturated (6 parameters, 4 cells, a 2-dimensional gauge that does not involve ι). The coefficient is identified exactly and equals the interaction contrast m₁₁ − m₁₀ − m₀₁ + m₀₀, **for any cell frequencies.** Check X3 confirms this on an unbalanced design, to 10⁻⁷.

So the lower items carry main effects, which generalise to combinations never met. The upper items carry exactly the exceptions, and only where she has met the combination and found the additive forecast wrong. The XOR of §5.1 needs one upper item, gated by AND on the (1,1) cell, plus main effects. Its lower aspects keep their own clocks.

**Proposition 5 (two layers are universal for the table of means; more layers add parsimony, not expressivity).**
- With a deep gate on all of J_1 and enough upper items (one per cell at most), layer 2 can realise any function J_1 ↦ m. An upper head gated on cell J_1 = κ adds the required residual there and the null item elsewhere.
- So two layers already span every table of means and every non-additive conditional dependence of the next content on the joint lower assignment.
- A third layer adds no new mean tables. It adds the ability to give **an interaction of interactions** its own items, its own sharing across cells and its own clock, instead of re-storing it in every cell.
- L = 2 is the argued default. More layers are a capacity choice.

**Relation to transformer depth.** The correspondence is close.
- Elhage et al. (2021, "A mathematical framework for transformer circuits", from prior reading) show that attention heads compose across layers through Q- and K-composition, which needs two layers.
- Sanford, Hsu and Telgarsky (2024, arXiv 2408.14332, confirmed by search) prove that a one-layer transformer needs size Ω(n) to solve induction heads, which two layers solve with small size.
- Here the separation has a closed form: the interaction contrast vanishes identically at one layer (Proposition 3). Its two-layer repair is a gate that reads the *inferred* lower causes rather than the context.

**What the upper gate sees that a one-layer gate cannot.** At one layer, gates read c. At layer 2, they read which lower items were *chosen*, which the posterior infers from content. So a two-layer state can hold "a conjunction of inferred causes": an item addressed by what explained the present, not by the cues that preceded it. This is K-composition in the item algebra.

---

## 6. The act inside the factorial posterior

### 6.1 The act presentation over tuples

P^a_t(ŷ) presents three things:
- the current query keys (the gate π(J | c_t));
- the innate body set point b* on 𝒱_b, at precision π^a_{b,k}(t) = g_{θ,k}(|δ_{t,k}| / σ̃_k), where δ_t = b_t − b*;
- her candidate output ŷ on 𝒱_y, at precision π_y.

Its energy is

F^a(ŷ) = −log Σ_J π(J | c_t) Π_{k∈b} 𝒩(b*_k; m_{J,k}, V_{J,k})^{π^a_{b,k}} Π_{c∈y} 𝒩(ŷ_c; m_{J,c}, V_{J,c})^{π_y}.

The act posterior is r^a(J | ŷ) ∝ (the summand), computed on the act beam B^a_t. That beam is proposed by (S1) with the body set point and ŷ as the presented coordinates. The act law is CB1's:

ŷ̇ = −Γ ∇_ŷ F^a + √(2T_yΓ) ξ,  ∇_ŷ F^a = Σ_J r^a(J | ŷ) π_y (ŷ − m^y_J) / V^y_J,  projected onto the box of the face's and voice's innate limits.

With T_y = 1, the stationary density is exp(−F^a): the need-conditioned predictive density raised to the presented temperings (CCB1 m1). Γ scales as 1/π_y when π_y → 0.

**Fixed points.** ŷ* = [Σ_J r^a_J / V^y_J]^{−1} Σ_J r^a_J m^y_J / V^y_J, per coordinate.
- As π_y → 0, there is a unique fixed point: the precision-weighted completion of her output under the need.
- With π_y > 0, stationary points sit near **tuple means** of tuples with appreciable joint act posterior. The act commits to a joint assignment.

**What is new against one mixture.**
- (a) The act can be **out of the hull of her own past outputs.** m^y_J is a sum of contributions learned with different aspects (Proposition 1). *Illustration, not a part: an expression whose components she learned in different combinations, produced together for the first time.*
- (b) Mode-seeking is over **joint** assignments. It commits to a coherent combination of aspects rather than to each head's own mode.

**Why the act needs the joint posterior (derived).** The mean read is the same under a product of marginals and under the joint, because the mean is linear: E[Σ_h μ_{h j_h}] = Σ_h E_{q_h}[μ_h]. The difference is in mode-seeking.
- Let the need favour (a₁, b₁) and (a₂, b₂) equally, and disfavour the crossed tuples.
- Moment-matched marginals are q_A = q_B = (½, ½). The product puts mass ¼ on each crossed tuple, so the mode-seeking descent has stationary points near m(a₁, b₂) that the joint posterior gives weight near 0.
- A product of marginals cannot represent "this combination, not that one". The beam represents it exactly.

### 6.2 The need couples the factors: no double relief (derived)

On the body coordinates, with V^b fixed, expand −½ π^a (b* − m^b_J)² / V^b as in (S1). The need adds unary terms (each item scored by how its body contribution moves the sum toward b*) and **pairwise terms**

w^need_{hh'}(j, j') = −π^a μ^b_hj μ^b_{h'j'} / V^b.   (S2)

So two items that each move the body the same way **inhibit each other** under the need. The need selects a combination whose *summed* predicted change meets the deficit. It does not select every relieving item at once: their sum would overshoot the set point and is penalised.

The selection is therefore satiable at the level of combinations, not only at δ = 0. This follows from additivity plus a precision presentation. Nothing names it. *Illustration only: of two routes that each would relieve a deficit fully, she favours one, not both.*

Independent heads cannot have (S2). Each head scores its items against b* alone, and every relieving item in every head is selected.

### 6.3 The need dichotomy carried to tuples

**Proposition 6 (factorial dichotomy).** Let E(μ, ŷ; δ) = E_ev(μ) + E_need(μ, ŷ; δ), with E_need = F^a.
- Through m^b_J = μ⁰_b + Σ_h μ^b_{h j_h}, ∂_δ ∇_{μ_hj} E_need ≢ 0 for every item with r^a_hj > 0.
- CB1's argument (§5.1 there; CCB1's gap repaired by stating J_{μŷ} = R_{μŷ} = 0, which holds here because ŷ is not an item coordinate) then applies to any flow ż = (J − R)∇E on (μ, ŷ). Either the need writes into item contributions, or the memory is blind along the need's gradient, and with it to the evidence about whether the selected items lead to relief.

So the split stands: P^a has ω = 0, and only P^s writes.

**What the factorial form adds.** Suppose the act presentation were given ω_a = 1. Under a held deficit, the stationary body contribution of an active free item (h, j), with the others held, is

μ^b_hj* = [ r^s_hj (b_obs − ρ^s_{−h}) / W^s + r^a_hj π^a (b* − ρ^a_{−h}) / W^a ] / [ r^s_hj / W^s + r^a_hj π^a / W^a ],

where ρ_{−h} is the other factors' summed body contribution in the respective tuples. Two things follow.
1. **The wish is written as a residual.** The factor absorbs the gap between the set point and what the *other* factors predict.
2. **By (A1), the wish goes to the most mobile factors.** These are the fresh or volatile items (large P), so a one-energy variant would corrupt the newest learning first. That makes the split more necessary in the factorial form than in one mixture.

**How the need reaches memory with ω = 0.** Only by real evidence:
- (i) what she did and what followed enter P^s_{t+1};
- (ii) the need-shaped read-outs enter c_{t+1}, and through the write keys and upper gates they shape **which factor's items** the next evidence is attributed to.

(ii) is the factorial form of CCB1 m6. The need can influence *which aspect is blamed* for real content, but it cannot write content that did not occur.

### 6.4 The need precision g: learned, monotone, g(0) = 0

π^a_{b,k} = g_{θ,k}(x_k), x_k = |δ_k| / σ̃_k,  g_{θ,k}(x) = ∫_0^x exp(f_{θ,k}(u)) du,   (G)

with f_θ an unconstrained small network (an unconstrained monotonic network; Wehenkel and Louppe 2019, from prior reading). Then:
- g(0) = 0 exactly, so satiation is exact: at δ = 0, the act posterior is her habitual posterior;
- g is strictly increasing, so a larger deficit never weakens selection;
- the argument is dimensionless. With σ², τ² and P all scaling by c² under b_k → c b_k, every term π^a(b* − m^b)²/V^b is invariant, so CB1's scale-invariance proposition holds.

The exponent-1, unit-gain form of CB1 is the special case f ≡ 0. CCB1 §2.5 named it as a hand choice, and here it is only the initialisation.

**σ̃ is not decided.** It is either the innate tolerance (fixed) or the lived spread σ̂ on its own clock. This is where `ache.ages` acts (§10).

**What trains g: a calibration rule (derived).** g gets gradient only in living, through the living score (§7.1). Write r^a_J ∝ r⁰_J e^{−Σ_k g_k d_{J,k}}, where r⁰ is the act posterior without the body term and d_{J,k} = ½(b*_k − m^b_{J,k})² / V^b_{J,k}. Let S = −log Σ_J r^a_J p_J(b_{t+1}). Then

∂S/∂g_k = E_{post}[d_k] − E_{r^a}[d_k],  post_J ∝ r^a_J p_J(b_{t+1})   (check X5, to 10⁻¹⁰).

- g rises when the tuples that turned out to explain the next body are **closer to the set point** than the need-weighted selection expected (outcomes better than she bet on).
- g falls when they are farther.
- At its fixed point, the need-weighted expectation of relief is calibrated against what actually followed.

This is not reward maximisation: g is moved by a proper score of prediction, and no term scores his face (Principle 6, K4b). It is the optimality variable's precision in control as inference, learned by calibration. That differs from setting a reward scale or using MPO/REPS's dual temperature, from prior reading.

*Illustration of a possible consequence, not a part:* if acts chosen under a deficit repeatedly fail to bring the body closer, g's slope for that variable falls, and the deficit's pull on selection weakens. Whether g may fall below its innate shape is a place where a switch acts (§10).

---

## 7. The outer objective

### 7.1 One loss, two regimes

𝓛(θ) = E Σ_t −log Σ_{J∈B_t} w_t(J) 𝒩(u^{scored}_{t+1}; m_J, V_J),  untempered (π = 1 on scored coordinates).   (L)

**Offline (no body).** w_t = π(J | c_t) / π(B^π | c_t) on the predictive beam, and every recorded coordinate is scored. By the chain rule, this equals CB1's two brackets:
- imitation of the recorded self's output, −log p(y_{t+1} | c_t);
- the contingency of the rest on it, −log p(u ∖ y | c_t, y_{t+1}).

The inner temperings π_c are inner temperatures, learned only through their effect on later reads. That removes CCB1 S3(a)'s degeneracy.

**In living.** w_t = r^a_t(J | ŷ_t), the selection she acted on, under her own act and her need. Her own output is masked (it is efference, not evidence), and everything else, including b_{t+1}, is scored. The weights do not depend on the scored variables, so (L) is a proper density (CCB1 S3(b) repaired).

**The two regimes are one rule.** Offline, the need precision is zero (no body), so r^a reduces to the habitual posterior conditioned on the recorded output, which is the second bracket. The "untempered conditional NLL plus the living score" is (L) with the weights that were in force when the act was taken.

**Gradients.**
- Through the beam: log Σ_B is differentiable in the scores for a fixed B. The selection of B is treated as fixed, and the bound is valid for any B (§3.3).
- Through the writes (A2): closed form.
- Windows are truncated at about one minute (600 ticks).

### 7.2 Factor emergence under the structured posterior

Under the beam, the loss no longer penalises posterior coupling (Proposition in §3.3). CB2's pressure 1 is therefore gone. CCB1 showed it pushed the *wrong* way: it pushed against explaining away, toward heads on disjoint coordinates.

What sorts factors now:
1. **Generalisation to unmet combinations, inside the window.** The next content often comes from combinations that are new in the window. Factorised solutions predict them (Proposition 1), and enumerating ones cannot. This is the main pressure, and it is pressure for an additive explanation.
2. **Beam coverage.** The predictive beam covers the true tuple only if the gate's top-k contain it. A layer-1 gate is a product across heads, so heads whose assignments are predictable from **separate cues** in c give a low-entropy product. That is cue selection, which CCB1 asked to be said plainly: factors align with the separation of cues in the context. This is expected and allowed, and it is not a slot.
3. **Finite items per head.** A head cannot enumerate a product table. Combined with the zero-mean gauge, the cheapest fit is main effects plus residual conjunctions.
4. **Clocks (§7.3).** Heads that mix fast and slow aspects predict worse across gaps.

Explaining away is now rewarded: overlapping contributions on the same face coordinates cost nothing, and the inference splits them.

### 7.3 Cross-interaction scoring with carried state (the clock pressure offline)

Seamless gives about nine interactions per pair, separated by gaps of minutes. For each successive pair of interactions (i, i+1):
1. Carry the state M at the end of interaction i.
2. Apply the per-item filter's **analytic gap step** for the recorded gap Δ: survival, volatility inflation, reversion where present. This is one closed-form map, not an unrolled recurrence.
3. Score the first minute of interaction i+1 with (L).

**The bridged graph.** Keep the computational graph of the **last window before the gap** alive:

[last W ticks of i] → gap map → [first W ticks of i+1].

The gradient of the post-gap score then reaches:
- the pre-gap write keys, upper gates and temperings, so how evidence was *filed* into factors before the gap is credited by how well it predicted after it (CB2's pressure 3, now with a signal);
- the outer parameters of the gap map (the filter's learned departures, ν_0, any reversion).

Earlier state is detached. The cost is two windows per bridge. This is not backpropagation through the gap: the gap is one analytic step.

**A limit.** Gaps in Seamless are minutes. Clocks for hours to days are learned only by living (CB2 §2.6). The bridge teaches the *factor geometry* that makes clocks separable, not the long clocks themselves.

---

## 8. Expressivity, bias, cost

### 8.1 What the operation spans

- **Read.** A hierarchical mixture of additive Gaussian experts over raw content, with Π_h(N_h + 1) joint states from Σ_h N_h items. Layer 2 makes it universal for tables over the joint lower assignment (Proposition 5). Each tuple's density is Gaussian, and the mixture over tuples is multimodal.
- **The key-only predictive mean of layer 1 is exactly multi-head attention** with its output projection absorbed into the values: Σ_J π(J | q) m_J = μ⁰ + Σ_h Σ_j softmax_j(q_h · k_hj) μ_hj, for norm-augmented keys (CB1 C4) and equal masses (check X7, to 10⁻¹⁶). So multi-head attention is this operation's **prior read**. What it lacks is everything that happens once content is presented: the tuple posterior, explaining away, the split write and the density.
- **Writes.** For one head and one item: the conjugate count, which is the delta rule or RLS on the latent block through the filter. For many heads: a joint delta rule over a sum of memories, sharing the error by mobility (A1).

### 8.2 Inductive bias

1. **The world is a sum of persistent, separately caused contributions, plus exceptions.**
2. **Surprise is blamed on what is least certain.**
3. **New combinations are predicted by adding what is known, and corrected only where met.**
4. **Needs select combinations whose summed effect meets the deficit, and write nothing.**

For an internal state:
- Affect read out of such a state is compositional: a durable person-addressed contribution plus a topic-addressed one plus a bodily one, each with its own clock. Interaction residuals hold what is specific to their meeting.
- This is the "structure over people, relationships, episodes, topics and time" the brief asks for, with none of these named: what each factor tracks is learned (§7.2).

### 8.3 Ablations derived from the equations

| ablation | consequence |
|---|---|
| independent heads (the CB join) | hull-bounded forecasts (Proposition 1); no explaining away (Proposition 2); H densities, no joint act, no need coupling (S2) |
| one layer | zero interaction contrast (Proposition 3): interactions become false volatility or bundled clocks |
| mean-field posterior for the loss | a coupling penalty KL(q_MF ‖ p) pushes toward disjoint coordinates (CCB1 S3) |
| product-of-marginals act | stationary points on crossed tuples the need disfavours (§6.1) |
| no null item | heads cannot be absent; upper heads add interactions everywhere |
| g ≡ x (f = 0, frozen) | urgency has a fixed shape; no calibration (§6.4) |
| item-specific noise instead of shared floor + τ² | unidentifiable split beyond the gauge; CB2's S2 defect returns |

### 8.4 Latent block

The latent block stays per head, under the filter's default step. One option, not adopted: a shared latent observation A on the sum of the heads' latent means, which would make the latent block a factorial linear-Gaussian state (the continuous analogue of Ghahramani and Jordan's factorial HMM). The count algebra (A1) applies to it unchanged, with matrices in place of scalars. That is only RLS on stacked states with a block-diagonal ADF projection.

### 8.5 Cost

Per tick, at CB2's sizes (2 layers × 4 heads, N = 1024, D ≈ 330):
- per-head residual scores, O(H N D) ≈ 2.7 MFLOP;
- proposals, m = 4 per head: 256 combinations per layer, scored by (S1) in O(H² m² D) after precomputing the per-head scores;
- exact rescoring of k = 16 tuples, O(k H D);
- expected statistics (A2), O(k H D).

At 10 Hz this is about 0.05 GFLOP/s, inside CA1's budget. The state adds τ² posteriors per item coordinate (2D scalars) and one null item per head. Training stays sequential, as in CA1. The beam adds no sequential depth beyond the layers.

---

## 9. Against existing operations, in the original

| operation | its form | relation | what this does that it cannot |
|---|---|---|---|
| **Multi-head softmax attention** (Vaswani et al. 2017) | Σ_h W_O^h Σ_j softmax(q_h·k_hj) v_hj: already **additive over heads** | exactly the key-only predictive mean of layer 1 (X7) | a posterior over joint assignments given partial content; explaining away; a density; writes that split surprise; persistent items with evidence and clocks |
| **Linear attention, DeltaNet, fast weights** (Schlag et al. 2021) | per head: W ← W + β(v − Wk)kᵀ, an error-correcting write on its own prediction | one head, one item: (A1) is the conjugate (RLS) form of it | the error is **shared** across heads by mobility; heads do not each absorb the full error |
| **S4, Mamba** | channels evolve independently, mixed by a linear layer (an additive readout) | additive readout without a posterior | inference of which contributions are active from content; no out-of-hull limits apply to SSMs, but they have no item identity, no dormancy, and one volatility per channel (CB2 §3.7) |
| **End-to-end memory networks** (Sukhbaatar et al. 2015); NTM/DNC (Graves et al. 2014, 2016) | multi-hop: q_{k+1} = q_k + o_k; several read heads concatenated | hops resemble layers whose addressing reads the previous retrieval | the upper gate reads *inferred* lower causes under a joint posterior; reads are prior reads in those models; no explaining away |
| **Modern Hopfield networks** (Ramsauer et al. 2021) | one-step retrieval = attention | the mean-field step (§3.2) is Hopfield retrieval on the **residual**, iterated across heads | a block one-hot sparse code over several stores, with exact rescoring in the beam |
| **Sparse coding, LCA** (Olshausen and Field 1996; Rozell et al. 2008) | explaining away by lateral inhibition with the Gram matrix | (S1) is the same coupling | discrete one-of-N per group; atoms persistent, evidence-counted, written online by living; gates; clocks |
| **Cooperative vector quantiser and factorial learning** (Zemel and Hinton 1994; Ghahramani 1995, NIPS 7, confirmed: exact E-step intractable, mean field; Ghahramani and Jordan 1997, factorial HMMs with structured variational posteriors) | the additive model of §1.3, without gates, evidence or depth | the generative core is theirs | persistent content-addressed items with per-item evidence and clocks; gates; the backfitting fixed point; depth as residual conjunctions; a beam bound with no coupling penalty; an act inside it |
| **Generalised additive models and backfitting** (Hastie and Tibshirani 1986; Buja, Hastie and Tibshirani 1989, Ann. Stat. 17:453, confirmed) | additive components fitted by Gauss–Seidel on the normal equations | the write's fixed point is backfitting (§2.4) | components are mixtures selected by inferred cause, written online with Bayesian mobility; interactions added by gated items, not by a fixed functional ANOVA order (cf. additive GPs, Duvenaud et al. 2011, from prior reading) |
| **Mixture of experts, HME** (Jacobs et al. 1991; Jordan and Jacobs 1994) | the gate chooses one expert; hierarchical gating | each layer is a product of gates; the experts *add* | additive combination across factors (out of the hull); upper gates on inferred lower assignments |
| **Capsule EM routing** (Hinton, Sabour and Frosst 2018) | EM assigns parts to wholes, with competition among parents | an assignment posterior with explaining away | persistent items over time with clocks; additive content; act |
| **Predictive coding** (Rao and Ballard 1999) | additive generative model; residuals passed up; explaining away by error feedback | residual-driven inference | discrete item choice per factor, a multimodal posterior, per-item evidence |
| **Discrete active inference with factorised states** (Friston et al. 2017; Parr et al. 2019, marginal message passing, from prior reading) | likelihood a full tensor over factor combinations; mean field across factors; preferences on outcomes | factors plus preference-conditioned action | additive likelihood (no combinatorial tensor); a beam posterior for the act that keeps joint modes; a need *precision* rather than a preference distribution; the dichotomy derived; g calibrated by a proper score |
| **Control as inference** (Levine 2018, arXiv 1805.00909) | condition on optimality; structured posterior against optimism | the act presentation is this, with ω = 0 as the structured fix | the optimality precision g is learned by calibration (§6.4), with g(0) = 0 for satiation |
| **TEM** (Whittington et al. 2020) | factorised structure and content, with a conjunctive memory | the closest factor-plus-conjunction architecture | one density, one write; the conjunction stores only the residual (Proposition 4) |
| **Transformer depth** (Elhage et al. 2021; Sanford, Hsu and Telgarsky 2024, confirmed) | composition across layers; a one-layer lower bound for induction | the analogue of Q/K-composition | a closed-form separation: zero interaction contrast at one layer (Proposition 3), universality at two (Proposition 5) |

**What I take to be new (the critics judge).**
1. One normalised density whose prior read is exactly multi-head attention, and whose posterior over joint assignments given partial content gives explaining away. Its write is the count algebra (A1): exact marginal information shares, whose fixed point is backfitting.
2. The noise gauge stated and fixed symmetrically: a shared floor plus per-item excess variability, identifiable up to the same per-head shifts as the means.
3. A beam posterior over tuples as the training bound, with gap −log p(B | o), so explaining away is not penalised.
4. Depth: zero interaction contrast at one layer; upper items store exactly the interaction (Frisch–Waugh–Lovell); two layers are universal; gates read inferred lower causes.
5. The act over joint assignments. Need-induced pairwise inhibition (S2), "no double relief", follows from additivity. The factorial dichotomy shows that a one-energy variant writes wishes into the most mobile factors first.
6. The need precision as a learned monotone g with g(0) = 0. Its living-score gradient is a calibration of expected against realised relief.

---

## 10. Every constant, by class

**Learned by outer training (backpropagation through the writes and the beam; frozen live except in replay):**
- query and write-key maps Q_h, K_h (deep, untied);
- set encoders E_ℓ;
- inner temperings π_K, π_𝒱;
- π_y, Γ, T_y;
- the null items' key scores;
- prior pseudo-counts ν_0 and the contribution prior variance;
- the priors for σ² and τ²;
- the innate item field (contents and initial clocks, valid up to the window);
- f_θ in g (body-dependent: gradient only in living replay; offline it keeps its initialisation f ≡ 0).

**Learned by living (state):**
- every item's (n, Λ, h, τ² posterior, clocks);
- the baseline μ⁰;
- the floor posterior σ².

**Hyperparameters of learning:**
- optimiser, learning rate, window W, bridge window, rehearsal mix, replay rate, clipping;
- beam budgets k (tuples) and m (proposals per head), and the number of mean-field sweeps. These are **inference budgets**: the model (F) is defined without them, and they set only the bound's gap −log p(B | o).

**Structural choices (each argued):**

| choice | argument |
|---|---|
| additive value composition | the lowest-order form that adds deviations, leaves the hull and gives explaining away (§4; CB2 §3.2) |
| keys per head, not additive | a key is where a head is addressed from; summing keys would make addressing ambiguous across heads |
| shared floor σ² plus per-item τ² and mean uncertainty P | the factor-analysis gauge; identifiable up to per-head shifts (§2.3) |
| baseline item plus zero-mean priors on every head; no head order | the gauge fixed symmetrically by the prior (§2.3) |
| null item per head | absence of an aspect; upper heads off where no interaction applies (§5) |
| ADF product projection (no cross-covariances) | keeps evidence an item property at O(item) cost; exact marginals (§2.2) |
| upper gates read lower assignments through stored contents | a proper density (§1.3); generalises to lived items |
| L = 2 by default | universal for the table of means; more layers add parsimony only (Proposition 5) |
| beam posterior for write, act and loss | no coupling penalty (§3.3); joint modes for the act (§6.1) |
| ω = 0 on the act presentation | the factorial dichotomy (§6.3) |
| g = ∫exp f, argument \|δ\|/σ̃ | exact satiation, monotone, scale-invariant, learned shape (§6.4) |
| living weights = the act posterior she acted on | a proper score, one rule across regimes (§7.1) |
| bridged windows across interaction gaps | a clock pressure offline without unrolling gaps (§7.3) |
| H, N, d_k, D, tick | capacity and cost (§8.5) |

No constant names a situation or behaviour. No time constant is introduced; time scales belong to the filter's clocks.

**Where the operator's switches have room (neutral; none decided):**

| switch | where this operation leaves room |
|---|---|
| `ache.ages` | σ̃ in g's argument (innate tolerance or lived spread); whether the calibration rule may lower g below its innate shape (§6.4) |
| `mourn.drains` | whether a dormant factor's contribution relaxes toward the zero-mean gauge prior. In additive form, that is "this aspect stops shifting content while the baseline holds" |
| `own.time` | whether the filter's flow runs in gaps (CC1's); here, whether upper gates and act presentations run during gaps, and whether their read-outs re-enter the context |
| `detach`, `letgo.operator` | the null item's mass in a head whose items come to be keyed by one person's identity cues: whether the null item may take that head over through disconfirmation |
| `hostile.binds`, `bond.any` | which body coordinates enter keys and gates; the need coupling (S2) acts on whatever items carry body contributions |
| `L27`, `protest.valued` | (L) and g's calibration score her body and her world-contingency, never his face as a target |
| K4 strictness | his F-blocks enter the value sum as evidence (ω = 1) or as conditioning only (ω = 0, presented to the gate but not written). The explaining-away split applies only to what is written |

---

## 11. Checks run (identities only; /tmp/claude-0/cc2/checks.py)

| check | what | result |
|---|---|---|
| X1 | (A1) natural-parameter increment equals the exact joint-Gaussian marginal (H = 3, with τ²) | mean 3·10⁻¹⁷, variance 10⁻¹⁶ |
| X2 | tuple log-score = unary + pairwise (S1) under the shared floor | 4·10⁻¹⁵ |
| X3 | the expected residual write (backfitting) reaches the weighted LS fit; the conjunction item equals the interaction contrast on unbalanced 2 × 2 | 3·10⁻¹⁰; 5·10⁻⁸ |
| X4 | interaction contrast at one layer | 2·10⁻¹⁶ |
| X5 | living-score gradient in g = E_post[d] − E_{r^a}[d] | 7·10⁻¹¹ |
| X6 | removal identity L_E/L = (1 − r)/(1 − p) for an item in a factorial mixture | 2·10⁻¹⁶ |
| X7 | layer-1 key-only predictive mean = multi-head attention output | 6·10⁻¹⁶ |
| X8 | independent heads under additive truth forecast 2 for the unmet cell, equal to the hull maximum; the truth (and the additive fixed point) is 4 | 2 against 4 |

---

## 12. Failure modes and open weaknesses

1. **Proposal misses.** The beam is exact inside B, but proposals come from mean-field residual scores. A tuple whose members each look poor alone but explain the content jointly (strong positive coupling) may never be proposed. Bearing: pairwise rescoring of the m-candidate product, and warm starts. It is a known limit of beam inference.
2. **No cross-covariance.** The ADF product projection forgets that two co-active items' contributions were negatively correlated by a shared surprise. Repeated co-activation then over-certifies both, a mild double counting of the split. The fixed point (backfitting) is unaffected; only the transient precision is. A repair, at a cost: low-rank cross-precision between items that co-occur often.
3. **Concurvity.** If two heads' items are always co-active (their cues never separate), the split between them is gauge-like and decided by the prior. That is honest but uninformative, and it is the factor version of CCB1's cue-separation limit (constraints K10: Seamless barely separates partner from listener).
4. **g in early life.** g learns only from lived outcomes. If needs rarely meet relieving outcomes early, the calibration rule lowers g and the need's pull on selection weakens. Whether that is permitted is a switch (§10). The innate shape f ≡ 0 is the only prior.
5. **Tuple-dependent variances.** With P and τ² comparable to σ², the pairwise picture (S1, S2) is only first order. The beam rescoring is exact, but the proposals are not.
6. **The bridge sees minutes, not days.** The clock pressure offline teaches factor geometry, not long clocks (§7.3).
7. **Upper gates at prediction time.** The predictive beam must hypothesise lower assignments before the content is seen. With many layer-1 tuples plausible, upper heads are gated under each, which costs k-fold work, and the predictive density is only as good as the beam's prior mass π(B^π | c).

---

## Sources

Confirmed by search this round:
- Ghahramani, "Factorial learning and the EM algorithm", NIPS 7 (1994/1995): the cooperative vector quantiser, exact E-step intractable, mean field. [NeurIPS PDF](https://papers.neurips.cc/paper_files/paper/1994/file/20aee3a5f4643755a79ee5f6a73050ac-Paper.pdf)
- Buja, Hastie and Tibshirani, "Linear smoothers and additive models", Ann. Stat. 17(2):453–510 (1989): backfitting is Gauss–Seidel on the normal equations; convergence; concurvity. [Project Euclid](https://projecteuclid.org/euclid.aos/1176347115)
- Sanford, Hsu and Telgarsky, "One-layer transformers fail to solve the induction heads task", arXiv 2408.14332 (2024). [arXiv](https://arxiv.org/abs/2408.14332v1)
- Rozell, Johnson, Baraniuk and Olshausen, "Sparse coding via thresholding and local competition in neural circuits", Neural Computation 20(10):2526–2563 (2008). [PDF](https://redwood.berkeley.edu/wp-content/uploads/2018/01/rozell2008sparse.pdf)

From prior reading, or confirmed in round CB (critic-CCB1 §8), as cited:
- Zemel and Hinton 1994; Ghahramani and Jordan 1997; Pearl 1988; Boyen and Koller 1998;
- Dempster, Laird and Rubin 1977; Sato and Ishii 2000; Cappé and Moulines 2009;
- Hastie and Tibshirani 1986; Duvenaud et al. 2011;
- Jacobs et al. 1991; Jordan and Jacobs 1994;
- Vaswani et al. 2017; Elhage et al. 2021; Schlag et al. 2021; Sukhbaatar et al. 2015; Graves et al. 2014, 2016; Ramsauer et al. 2021;
- Olshausen and Field 1996; Rao and Ballard 1999;
- Hinton, Sabour and Frosst 2018;
- Friston et al. 2017; Parr et al. 2019;
- Levine 2018; Wehenkel and Louppe 2019;
- Whittington et al. 2020.

---

## Hand-back

**Core equations.**
- Model: o = μ⁰ + Σ_h θ_{h j_h} + e + ε. o | J ~ 𝒩(m_J, V_J), with V_J = σ² + Σ_h(τ² + P). Gate π(J | c) = Π_ℓ Π_h g_h(j_h | c, contents of J_{<ℓ}). F = −log Σ_J π 𝒩.
- Write: ΔΛ_hj = Σ_{J∋j} q(J)/W_{J,h} and Δ(Λμ)_hj = Σ_{J∋j} q(J) y_{J,h}/W_{J,h}, with W = V_J − P_h and y the residual. Its fixed point is backfitting. With one head it is the +1 count.
- Posterior: under the shared floor, a Potts field with coupling −Gram(μ)/σ². A beam q_B is used, with bound gap −log p(B | o).
- Act: ŷ descends F^a over tuples, with need precision g(|δ|/σ̃), g = ∫exp f, g(0) = 0, and ω = 0.
- Loss: (L), the untempered NLL under the weights in force (gate offline, r^a in living), with bridged windows across interaction gaps. ∂S/∂g = E_post[d] − E_{r^a}[d].

**Required derivations.**
- **Hold:**
  - independent heads against additive factors: the hull bound (Proposition 1), with the half-shrinkage forecast; posterior coupling (Proposition 2); one density, and what it gives the loss, the act and the dichotomy;
  - one layer against two: zero interaction contrast (Proposition 3); an upper item equals the interaction (Proposition 4); two layers universal (Proposition 5);
  - the count algebra from expected sufficient statistics (A1–A2) and the noise gauge;
  - the beam bound;
  - the need coupling (S2) and the act needing the joint posterior;
  - the factorial dichotomy, with the wish going to mobile factors;
  - g's calibration gradient.
- **Hold only partly:**
  - pairwise exactness needs P, τ² ≪ σ²;
  - the ADF projection drops cross-covariances;
  - factor emergence is argued through pressures, not shown;
  - the clock pressure offline is limited to Seamless's minute-scale gaps.

**Constants by class.**
- *Learned:* key, query and set maps; temperings; π_y, Γ, T_y; null scores; ν_0 and the priors; the innate field; f_θ (in living).
- *State:* items' (n, Λ, h, τ², clocks); μ⁰; σ².
- *Hyperparameters:* optimiser, windows, bridge, replay, and the beam budgets k, m (inference only).
- *Structural, argued:* additive values; per-head keys; the shared floor with τ² and P; a symmetric gauge; null items; ADF; gates on lower contents; L = 2; the beam; ω = 0; the form of g; living weights; bridges.

**Main open weaknesses.** Beam proposals can miss jointly-good tuples. Cross-covariances are dropped. Concurvity leaves splits to the prior when cues never separate. g can fall in early life (a switch's place). The offline clock pressure is minute-scale only.
