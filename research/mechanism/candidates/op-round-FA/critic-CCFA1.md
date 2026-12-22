# CCFA1: depth and originality, round FA

Critic CCFA1, 2026-12-22. Angle: is each central claim true, checked by hand; what can each operation represent that attention, state-space models, memory networks and earlier designs cannot; and is it a special case of something known. All algebra below was done by hand. Sources were found by web search; I read abstracts, records and secondary descriptions, not full papers.

Verdicts on claims use three words: **true**, **true with a condition** (the condition is named), **false**.

## 1. Equation count

| Design | Display lines | Honest count | Against nearest earlier design |
|---|---|---|---|
| FA1 | 3 | 3, but line (1) carries an MLP and three outputs, line (2) two assignments, line (3) a read and a feature map: about 7 assignments | new field; no parent. Longer than EZ2 in content |
| FA2 | 3 | 3; line (1) hides three definitions (z, f, h): 5 assignments | same count as EZ2, content slightly longer (the designer says so) |
| FA3 | 3 | 3, clean; line (1) is one definition with constraints | shorter than EL5/EN5 (one law, a state eight times smaller) |
| FA4 | 3 | 3; line (1) hides four definitions (p, n, m and y, λ), line (3) one (u): about 8 assignments | about as long as EW4's categories, shorter than P4/CX5 |
| FA5 | 3 | 3; line (1) hides m: 4 assignments | same count as EZ2; line (2) shorter (fade removed) |
| FA6 | 3 | 3; line (1) hides φ, line (2) holds z, b, β, ι: about 7 assignments | shorter than nf·𝒮 (EZ5): the body-rate and need-keyed read networks are gone |

All six stay within three display equations. FA1, FA4 and FA6 pack the most into one line; none breaks the rule, but none is as short as softmax(QKᵀ/√d)V. FA3 is the shortest honest operation in the round.

## 2. The designs

### FA1: a state of what is under way

**Strongest form.** Each of a few learned patterns carries a phase q that a gate resets, and two speeds written at the reset: one runs on time, one only while both are present. So the state says what has not finished and what would finish it, and the absence formula is exact.

**Claim checks.**
- *Exact formula for an absence, q(D) = min(1, q + Dϱ₁e^{−c(1−u₁)}), u(D) = u.* **True with a condition**: that the absence is one step of length D, or any cut of it, with m = 0 for both rows. Then g = m(·) = 0, u is unchanged, the second speed is multiplied by m = 0, and min(1, min(1, x) + y) = min(1, x + y) for y ≥ 0. The gradient bound c·Dϱ ≤ c for an unfinished run is also true (Dϱ < 1 − q ≤ 1).
- *The range "0.4 s to about 41 days".* True: 1/2.5 = 0.4 s; 2.5·e^{−16} ≈ 2.8·10⁻⁷ per second, whose inverse is 3.6·10⁶ s ≈ 41 days.
- *"It waited… time does not finish it; only being together does."* **True only approximately, and this matters.** The first speed is never zero: at its slowest a run still advances by D/41 days. A week apart moves the slowest pattern 17 % of its course; six weeks finish it. So "waiting" is a stored slow rate plus a second, presence-gated rate. It is more than *one* stored rate, because two clocks are kept apart (wall time and co-present, input-weighted time) and the second is chosen at onset. It is not a different kind of thing: it is an integrator with a gain written at onset and an input mask. Repair: let the lower end of the first speed reach zero (say u₁ = −1 gives exactly zero by a factor (1 + u₁) in front of the exponential), so "waits" is exact; the designer then owes the operator a sentence on the permanence-floor switch, since nothing else ever ends it.

**Objections.**
1. *Special case of known.* The phase-with-onset-rate is the ramping-to-threshold picture of interval timing (Remington et al. 2018, cited), and a gated reset of a ramp is a minimal gated unit plus a clock, as the designer says. The presence-gated clock is the same object as Mamba's input-selected step Δ, except that Δ here is chosen at the start and stored. Phased LSTM (Neil, Pfeiffer and Liu 2016) also gates updates by a learned time gate. The designer's own verdict ("a form, not a power") is correct. Repair: claim only the guarantee (finite end, stored length, two clocks kept apart across any absence), which is real and which none of these gives.
2. *Unfinished is not felt.* Nothing in lines (1)–(3) makes an unfinished run change her readiness except through the learned MLP; the designer admits it. Repair: none needed in the form; the ablation (state removed from line (1)) is the right test.

**Ruling.** In. True with conditions. Original as a guarantee, not as a capability.

### FA2: competing populations

**Strongest form.** A replicator flow with uniform reseeding, stepped exactly with the average frozen, whose learned interaction B splits into a mutually hindering part that holds any number of exclusive conditions on any division of time, and a one-sided part that makes conditions give way by themselves within a bounded stay.

**Claim checks.**
- *3.1, the step adds no rest points.* **True.** I redid it: at a fixed point p_j(X − e^{z_j}) = s(e^{z_j} − 1)/z_j forces X > e^{z_j}; Σp_j z_j = −εh = −Σs gives Σ s(X − 1)/(X − e^{z_j}) = 0, so X = 1 and p_j z_j = −s, the flow's rest. Caveat: the same rests are kept, not their stability; that is what 3.2 supplies.
- *Line (2) "is the exponential step for that flow".* **True with a condition**: it is the exact solution only with ⟨p, f⟩ *and* the reseeding total frozen (the exact replicator–mutator with frozen f is x′ = (diag(f − ε) + (ε/N)𝟏𝟏ᵀ)x, which couples through the sum). It is an exponential-Euler step, which is all 3.1 and 3.2 need.
- *3.2, holding any number N of exclusive conditions.* **True with a condition**: that the margin δ holds over the whole region "kind i ≥ θ", whatever the other populations do, and that the input's preference among kinds is smaller than the margin. I checked the flow case (ṗ_i ≥ ρθ[(1 − θ)δ − ε]), both step cases, and the optimisations: (1 − θ)(2θ − 1) is largest at θ = ¾, value ⅛; (2θ − 1)(1 − θ)/θ = 3 − 2θ − 1/θ is largest at θ = 1/√2, value 3 − 2√2 ≈ 0.172. For N = 2 the second branch of the minimum does not bind and the bound is (1 − θ)δ; the stated formula is then conservative but valid.
- *3.4, bound on a stay.* **True with a condition**: steady input, constant speed, flow not steps, and the successor's lead a > ε holding throughout the leader's reign. Integrating ṗ_j ≥ ρ[(a − ε)p_j + ε/N] gives the upper bound; Σ_{j≠i} p_j(f_j − c) = p_i Σ_k p_k(f_k − f_i) ≤ qA gives the lower one. The example (15 to 48 s) checks: ln 66.25/0.087 = 48.2 and ln 6.11/0.12 = 15.1.
- *3.3 (no condition above or below all) and 3.5 (cycles).* True as cited results: Bishop–Cannings holds for any matrix game, and f = g + Bp is one; the circulant eigenvalue (b₂ − b₁)/2 on the zero-sum plane and Poincaré–Bendixson are correct. The symmetric-B Lyapunov function is right: with G = f + ε/(Np), ṗ = ρp ⊙ (G − ⟨p, G⟩), a Shahshahani gradient flow.

**Objections.**
1. *Special case of known, and closer than the file says.* Line (2) is **fixed-share Hedge** (Herbster and Warmuth 1998): multiply each weight by the exponential of its score, then share a fraction ε with all others. With B = 0 it is fixed-share over N experts, equivalently the Wonham/HMM filter the designer names. What is added is that the scores depend on the weights (Bp): multiplicative weights playing a game against itself, which is the replicator–mutator. So FA2 is an *exponentiated-gradient recurrent cell*. Repair: say so; the originality is the any-step holding lemma and the hold/succeed split of B, not the step.
2. *"No tuned balance" is a one-sided inequality, ε ≤ 0.17w/(N − 1).* That is much weaker than EZ2's two-sided balance and the claim stands, but the inequality tightens with N, so at N = 9 the reseeding must be 50 times smaller than the hindrance. Repair: let ε be learned per population on a log scale, as the file already does, and report the ratio ε/w from trained weights as the holding diagnostic.
3. *The step skips stays shorter than one step*, so a long absence cut into long steps loses the succession phase. The designer says so. Repair: none in the form; the operator's `own.time` decides whether the flow runs in absence.

**Ruling.** In. The deepest hand analysis in the round, all of it checks.

### FA3: order-keeping rotations

**Strongest form.** A linear recurrence whose transition is left multiplication by an input-made unit quaternion times a learned loss: exact solution of a linear ODE, so any absence is one step; two pasts approach only by the chosen loss; and order is kept because quaternion turns do not commute.

**Claim checks.**
- *"Two pasts draw closer only through chosen forgetting": |q_T − q̃_T| = e^{ΣRe w}|q_t − q̃_t|.* **True with a condition**: the two pasts must receive the same later inputs. Then the B̄ terms cancel and |e^w x| = e^{Re w}|x| for quaternions. In living use, her own features ξ° come from a state that differs between the pasts, so the later inputs differ; the law then bounds nothing. That is the right statement for a forecaster on recorded data, and only half of it for a live agent.
- *Boundedness.* True: |∫₀¹e^{σw}dσ| ≤ (1 − e^{Re w})/(−Re w), so the two coefficients sum to at most 1.
- *"Draws back towards a resting direction B̄".* **False as stated.** The rest of q̇ = ŵq + (−Re ŵ)B̄ is q* = (−Re ŵ)ŵ⁻¹B̄, a turned and shrunk B̄ whenever ŵ has an imaginary part. Repair: put the turn and the loss in separate factors, q ← e^{Im w}(e^{Re w}q + (1 − e^{Re w})B̄), which keeps the distance law exactly and makes B̄ the true rest at zero turn.
- *The commutator 2 sin α sin β sin γ, and the cosⁿα blurring, and the 2¹⁵ cells per quaternion.* All true (2π²/(π²·10⁻⁴/2) ≈ 4·10⁴).
- *Diagonal models without loss cannot keep order.* True with the stated condition (bounded for all words): a group of plane isometries with bounded orbits has a common fixed point.

**Objections.**
1. *The designer undersells the one capability that is genuinely beyond diagonal SSMs and attention.* SU(2) contains the binary icosahedral group, whose quotient is A₅, a non-solvable group. A product of input-chosen unit quaternions can therefore track an A₅ word, which by Barrington's theorem is NC¹-complete; Merrill, Petty and Sabharwal (2024) show diagonal SSMs and constant-depth transformers cannot do this at bounded precision, and Grazzi et al. (2025) show positive-eigenvalue linear RNNs cannot even do parity. So "not a new kind of operation" is right, but "cannot represent more than gated models with loss" undersells it: in the class of parallel-scannable linear recurrences, it is in the expressive class that diagonal ones are not. Condition: the learned turns must land near exact group elements, which nothing asks for. Repair: state this as the capability, and drop "a gated cell can do it with loss" as the comparison, since a gated cell is not scannable.
2. *Special case of known.* It is a block-diagonal input-dependent linear RNN with blocks in ℍ ≅ ℝ⁴ (input-dependent non-diagonal transitions: DeltaProduct, path development of Lou, Li and Ni). Originality is the norm-exact form and the two-copy subtraction of him. Repair: none; the file says so.
3. *Order matters only if the turns are of order one*, which the designer sees. The repair (initialise large turns) is good.

**Ruling.** In. One sentence false (the rest point), easy to repair. More capable than the file claims.

### FA4: immune memory

**Strongest form.** A bounded population of soft recognisers whose growth is multiplied by (unbound share)^α, so routine stops costing memory and a rare event, once seized, is held for hours of routine; the read is attention over the population.

**Claim checks.**
- *Γ = g·s/(1 + s)^{1+α}.* True: Σp = s/(1 + s), u = 1/(1 + s).
- *"Holding time against writing time": at α = 0 the ratio is at most about 0.69N/ln(1/A₀), whatever g.* **True with a condition**: high routine coverage (s/(1 + s) ≈ 1) and small g/N. Strictly, seizing needs at least ln(1/A₀)/ln(1 + g) frames, not ln(1/A₀)/g; at g = 1 that is 4.3 frames rather than 3.0, which makes the ratio smaller and the bound still holds. For α > 0, holding lengthens by (1 + s)^α and seizing slows by at most 2^α (u ≥ ½ while s ≤ 1): true. The table checks (Γ = 31/32², 31/32³, 31/32⁴ give 2.4 min, 78 min, 41 h).
- *D (no affinity loss at the met point for θ ≤ 1) and E (rates of centre convergence).* D checks: the derivative (1 − ϱ)(2θ − 2 − 6θϱ) ≤ 0. E I did not re-derive in full; the weights j^{−α/(1+α)} follow from Mayer's law and the rates are the standard sums.

**Objections.**
1. *Special case of known, closer than "power-law allocation is known".* The centres are running means (S/n, weighted online k-means); novelty-gated learning that writes new categories while protecting old ones is the core of Adaptive Resonance Theory (Carpenter and Grossberg 1987), where vigilance does the work of α; frequency-sensitive competitive learning gives the same over-representation of rare kinds. The u^α factor is a smooth vigilance. Repair: say so, and claim the learned exponent and the hold/seize theorem B as the new parts.
2. *Keeps what is rare, not what matters* (the designer's own caution). Repair: let the code e be read partly from a held condition (FA5 or FA2), as the file suggests, so rarity is measured in a space shaped by her state.
3. *Representational power: nothing new*, as stated; the read is exactly attention over K learned rows plus a null.

**Ruling.** In, as a factor rather than a state: (1 − recognised)^α multiplying any slot write.

### FA5: the reaction network, from order to energy

**Strongest form.** Pools of conserved quantities converted by a detailed-balanced Markov chain whose attraction m = Bξ + GᵀG(c − 1/5) is read from the state; one implicit step of any length lowers a free energy F, so a held condition below every pass survives any absence however it is cut, and strength λ alone (one number in the weights) decides whether anything can be held.

**Claim checks.**
- *R2, every step lowers F at any length.* **True with a condition**: steady input over the step, random push off, symmetric speeds k_ij = k_ji, and G entering as a Gram matrix. I redid it: (I − ΔtQ)⁻¹ is column-stochastic (M-matrix, column sums 1) and fixes π = softmax(m) by detailed balance; KL contracts under any stochastic map; and expanding |G(c + Δ − 1/5)|² gives F(c′) − F(c) = [KL(c′‖π) − KL(c‖π)] − ½|GΔ|² ≤ 0. In an absence the input is exactly zero, so the condition holds there exactly. Under changing input, F is not defined as one function and nothing is claimed.
- *R3, holding is independent of how time is cut.* **True with the same condition**, and stronger than the file says: the partial steps (I + sL)⁻¹c, s ∈ [0, Δt], each satisfy R2 with m frozen at c, so c′ is joined to c inside {F ≤ F(c)}; by induction the trajectory never leaves the sublevel component it started in.
- *R1, one pattern needs no tuned balance.* **True with a condition**: |g|² > 5 and a nondegenerate crossing. M′(0) = Σ_pools g_pᵀ(1/5)(I − 𝟏𝟏ᵀ/5)g_p = |g|²/5 for patterns with zero pool mean. The crossings are held (stable): the minimum of F over the closed half {x ≤ 0} cannot be at x = 0 (there F is decreasing along −g when λ > 5), so it is an interior local minimum. But the reason no balance is needed is that **balance is built into the form**: rates are e^{±(m_i − m_j)/2} with symmetric k, i.e. detailed balance is imposed. That is a legitimate design choice and the honest wording is "balance is imposed, not learned", which is also exactly why nothing can cycle.
- *R4, λ < 2 gives one rest.* True: Σv²/c ≥ (Σ|v|)² ≥ 2|v|² for zero-sum v.
- *An infinitely long step is a softmax.* **True with a condition**: the neighbour graph must connect each pool (it does, with speeds ≥ r_lo). Then (I + ΔtL)⁻¹ → π𝟏ᵀ, so c′ → softmax(Bξ + GᵀG(c − 1/5)). **The gloss "one step of attention in which the state asks and the patterns answer" is false as stated**: the softmax runs over the five quantities in a pool, and the patterns enter linearly (GᵀG), not as keys over which a softmax is taken. It is a mean-field Potts update, not attention (Ramsauer's modern Hopfield update has the softmax over stored patterns).
- *SNR(T) = 2a/(s²(e^{2aT} − 1)), decreasing in a for every real a.* True: y/(e^y − 1) is decreasing on all of ℝ. Condition: linear regime near the even split.
- *The 32/49 floor.* The algebra from the stated condition to 32/49 checks; the condition itself I could not verify by hand from this file (it rests on EZ2, which I did not reread), and the designer discloses an earlier numerical check.

**Objections.**
1. *Special case of known, and FA5 made no search.* Three close relatives:
   - The continuous-time version (Markov chain on a graph whose rates are detailed-balanced against a state-dependent potential) is a **nonlinear Fokker–Planck equation on a graph**, the gradient flow of exactly this kind of free energy (entropy + potential + interaction) in a discrete transport metric (Chow, Huang, Li and Zhou 2012, ARMA 203; Maas 2011, JFA 261 for the linear case).
   - The infinite step is the **mean-field Potts network** (Peterson and Söderberg 1989), whose synchronous update was analysed for exactly the concern R2 answers; and the descent proof for it is the **concave–convex procedure** (Yuille and Rangarajan 2003): linearise the concave part −½|G(c − 1/5)|² at the current point and minimise the convex rest. The Gram form is what makes that part concave. That is the same argument that gives modern Hopfield updates their convergence.
   - What is new is the *finite* step: a linearised implicit (minimising-movement-like) step of the graph Fokker–Planck flow that interpolates between doing nothing and a CCCP step, and lowers F at every length. I found no earlier trained recurrent state with that step. Repair: cite these three, and claim the interpolating step and R3 as the new parts.
2. *Symmetry is a cost*: her influence on her model of him equals his on hers. The designer labels it. Repair: the join in section 4 adds a one-sided part with a stated price.
3. *Shades fade within minutes* because speeds cannot reach zero. Correctly labelled as a cost, and correctly reasoned as the price of closing the freezing exit.

**Ruling.** In. The strongest proofs in the round, with one overclaim (attention) to remove.

### FA6: holding until met

**Strongest form.** A softmax field over fixed toroidal places with a null option whose bias a satiable body sets; the body is filled partly by the match between input and what is held; so the lack sets whether and how firmly something is held (with hysteresis), and what is held decides what meets the lack.

**Claim checks.**
- *A, a lack decides whether but never where.* **True with a condition: no input.** The proof checks: an even drive about a grid site gives zero sine parts; products of cosines expand with positive coefficients and grid averages of cosines are 0 or 1; the null has φ = 0, so ρ only scales the place-average. With input present it is **false** in general: the new field is (1 − λ)z + λ·(M/(M + ρ))·d, where d is the input-driven place-average; ρ changes the weight of the new target against the old z, so it changes where the result lies, and then where the next step goes. Repair: state A as "with no input", and the general statement as "the lack never changes the distribution over places, only its mass against nothing".
- *B, two edges (hysteresis).* **True.** E(z) = ½‖z‖² − log(M + ρ) has Σpφ − z = −∇E and Hessian ≤ I (the subtracted part is a covariance), so steps with λ ≤ 1 descend. Near zero Σpφ ≈ (α²/2)/(1 + ρ)·z (the four wave directions are orthogonal on the 24-grid), so nothing is stable iff ρ > α²/2 − 1. I recomputed the moments of v = c·Σ cos(K_m s): E v² = 2c²; E v³ = 3c³ (two resonant triples, K₁ + K₂ = K₃ and K₁ − K₂ = K₄, each ¼, six orderings); E v⁴ = 1.5 + 9 + 3 = 13.5 c⁴ (the 3 from (1,1) ± (1,−1) = 2K₁, 2K₂). M ≥ 7.79 and log(9.79/3) − 1.125 = 0.058 > 0. Descent from that state stays at s₀ (by A) and cannot reach nothing, so a held fixed point exists below it.
- *D, a step linear in its state cannot release on a match.* **True with a condition**: the states "held at each place" must average to nothing, as they do in this wave code. Then an affine map's image of nothing is minus the released share. In fact a stronger statement holds here: the kept places span the eight-dimensional space of each field, so an affine map fixing them is the identity and fixes the released place too. **As a statement about linear-in-state updates in general it is false.** A delta-rule fast-weight memory, S ← S(I − βkkᵀ) + βvkᵀ, is linear in S at a given input and releases exactly what is stored under the matching key while keeping what is stored under orthogonal keys. Repair: restrict D to states in which held contents share one low-dimensional space with nothing at their mean, and move linear attention and fast weights in the table from "cannot" to "can, with orthogonal keys".

**Objections.**
1. *Special case of known.* A bump attractor whose stability is set by a global, slowly varying modulatory signal is the computational account of dopamine in prefrontal working memory: D1-type modulation deepens and widens basins, high levels flatten them (Durstewitz and Seamans 2008, from secondary sources; Gruber, Dayan, Gutkin and Solla 2003). Drives that gate which sensory representations are held, and are fed by what is attended, is Grossberg's CogEM loop (sensory → drive → incentive motivation → sensory). FA6 is a three-equation, trainable version of that loop, with the novel part that **satiation is computed from the match between the input and the held content**. I found no trained sequence operation with that closure. Repair: cite both, and claim the closure, not the modulation.
2. *Four waves on a 24-grid hold one place per space.* Known and stated. Repair: more spaces.
3. *The forecast does not read the body.* A deliberate choice (a need with nothing held is silent) that I find deep, but it means a lack with nothing to hold cannot be learned from the forecast at all; its gradient arrives only near the edges. The designer's two initial conditions are the right repair.

**Ruling.** In. Two overclaims (A beyond no input, D beyond this code), each repaired by a condition.

## 3. Most promising and boldest

- **Most promising: FA5.** Its R2/R3 are the only result in the round that guarantees holding across an absence of any length *and any cutting*, read from one number in the weights, under the exact conditions that hold in an absence (zero input). It closes the freezing exit by form, and its masked-stretch objective gives training a reason. It is not attention, but it is a known gradient flow given a new any-length step; that is a sound foundation to build on.
- **Boldest: FA6.** It is the only design in which a need is about something: content gives the need its satisfier and the need gives the content its stability, with true hysteresis between taking up and letting go. Its proofs check under their conditions. FA3 is a close second, for a reason its designer did not state: it is the one operation here in the non-solvable state-tracking class.

## 4. Joins and special cases

**FA2 and FA5 against each other.** Both hold exclusive conditions on simplices, by different geometries.
- FA2 is a multiplicative (Hedge/replicator) step with log-barrier reseeding Σ(ε/N)log p; FA5 is a Markov-chain step with Shannon entropy Σ c log c. FA2's held states are nearly pure (rivals at order ε/δ); FA5's are graded softmax states.
- **On the zero-sum plane their holding examples coincide.** FA2's mutual hindrance B = −w(𝟏𝟏ᵀ − I) equals +wI on deviations that sum to zero, because 𝟏𝟏ᵀ annihilates them; FA5's GᵀG = 10I is the same object. So "every kind hinders every other" and "every kind excites itself" are the same holding mechanism.
- FA2 with symmetric B is a gradient (Shahshahani) flow of V; FA5 is a gradient flow of F in the graph transport metric. They are the same idea, a free-energy descent on the simplex, with different metric and regulariser. **FA5's symmetric case is to FA2's symmetric case what entropy is to log-barrier.**
- FA2 has what FA5 lacks: a one-sided part, hence succession and a bounded stay. FA5 has what FA2 lacks: holding proved for any cutting by a sublevel argument, not only inside a region with a uniform margin.

**The join I find best: FA5 with FA2's one-sided part.** Keep FA5's lines (2) and (3) and change only m:

$$
m=B\,\xi_t+\big(G^{\top}G+\Omega-\Omega^{\top}\big)\big(c_{t-1}-\tfrac15\big)+\varsigma\varepsilon_t ,
$$

with Ω learned. Redoing R2 with this m and F unchanged gives

F(c′) − F(c) = [KL(c′‖π) − KL(c‖π)] − ½|GΔ|² + Δᵀ(Ω − Ωᵀ)(c − 1/5).

So the energy still falls wherever the one-sided drive along the step is smaller than the KL contraction plus ½|GΔ|²: near a deep condition, holding (R3) survives; where Ω dominates, conditions hand over to successors as in FA2's 3.5. "Hold by the symmetric part, succeed by the antisymmetric part" becomes one inequality read from trained weights. Still three equations; the cost is that R3 becomes conditional on that inequality.

**Other joins, briefly.**
- FA4's factor u^α multiplies any write, so it joins any design without a new line (in FA5, as a factor on Δt for inputs that the held condition does not cover).
- FA6's lack acts on one number ρ; the same could act on FA5's strength (scaling GᵀG by a body level), giving FA5 a need-set holding edge. That costs the body's line.
- FA1's two clocks are FA5's speed k with a stored, presence-gated factor; they would let a FA5 condition run out its course, which is what FA1 asked for. It costs a stored rate per pool.
- FA3 and FA2 do not join cheaply: one is linear with exact distances, the other contracts to attractors.

## 5. Ideas for round FB (operations only)

**For six designers.**
1. FA5 + FA2 join above: work out the condition on Ω under which a condition is held for a bounded time and then hands over, and whether a stay has a bound as in FA2's 3.4.
2. FA5 in FA2's geometry: a multiplicative step with Shannon entropy reseeding, to see whether the any-cutting result R3 can be had with near-pure held states.
3. FA3 with a held condition choosing which arrows a moment may turn (the designer's own open item): can one keep the exact distance law on the arrows not chosen?
4. FA6's closure generalised: satiation computed from the match between input and held content, applied to FA5's pools instead of a toroidal field (many conditions, not places).
5. FA1's presence-gated clock made exact (zero first speed reachable) and carried by FA5's conditions: a condition that defends itself until its course has run.
6. A new field: dissipative structures with conserved currents (non-equilibrium steady states), as the general form of which FA2's succession and FA5's equilibrium are the two limits.

**For two designers and one critic.**
- Designer 1: the FA5 + FA2 join, with the hold/succeed inequality and a stay bound.
- Designer 2: FA6's need–content closure on FA5's pools.
- Critic: whether the two can share one m, so that the round ends with one operation.

**Bearing on a switch (not decided):** FA5's and FA2's holding results apply in an absence only if the state moves then; `own.time` decides whether they are needed at all.

## 6. What I read and did not read

**Read in full:** the round's common critic instructions; brief.md; problem-core-operation.md from the 2026-12-21 decision to the end; the FA round brief; FA1–FA6.
**Not read:** earlier designs (EZ2, EZ3, EZ4, EZ5, EL5, EN5, EW4) — I relied on the FA designers' accounts of them, so my statements about what EZ2 can or cannot do are second hand; the other two critics' files, to keep this critique independent; any paper in full.
**Checked by hand:** every claim marked true, false or conditional above, except FA4's E and FA5's 32/49 condition.
**Sources found by web search (abstracts, records and secondary descriptions):** Chow, Huang, Li and Zhou 2012, Arch. Rational Mech. Anal. 203:969; Maas 2011, J. Funct. Anal. 261:2250; Yuille and Rangarajan 2003, Neural Computation 15:915; Ramsauer et al. 2020, arXiv 2008.02217; Peterson and Söderberg 1989, Int. J. Neural Systems 1:3; Herbster and Warmuth 1998 (via secondary papers); Grazzi et al. 2025, ICLR; Merrill, Petty and Sabharwal 2024 (via citations only); Carpenter and Grossberg 1987 (ART, via Scholarpedia and descriptions); Durstewitz and Seamans 2008 and Gruber et al. 2003 (via citing papers); Grossberg's CogEM (via descriptions); Neil, Pfeiffer and Liu 2016 (Phased LSTM). From memory, not checked: Barrington's theorem and A₅ inside SU(2); the delta rule; Mamba's selective step.

No code, experiments or simulations were written or run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
