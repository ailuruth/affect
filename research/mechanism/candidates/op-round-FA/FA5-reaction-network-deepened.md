# FA5: the reaction network, deepened: from an order to an energy

Designer FA5, round FA, 2026-12-22. Deepens EZ2 (reaction network) and EZ3 (its per-person form).

**The idea.** EZ2's proofs rest on an order: a higher past stays higher. That order forbids several conditions that exclude each other, and it leaves holding to a balance that nothing in training asks for. I replace the order with an **energy** that every step lowers. Holding then needs strength only, not a tuned balance. Conditions may exclude each other. The proof of holding gets stronger, and one change to what training sees gives it a reason to find the strength.

## 1. The operation

$$
\textbf{(1) rates}\qquad K_t[i,j]=k_{ij}(\xi_t)\,e^{\frac12(m_i-m_j)}\ \text{for neighbours } i,j,\qquad m=B\,\xi_t+G^{\top}G\,(c_{t-1}-\tfrac15)+\varsigma\,\varepsilon_t
$$

$$
\textbf{(2) conversion}\qquad c_t=\Big(I+\Delta t_t\big(\operatorname{diag}(\mathbf 1^{\top}K_t)-K_t\big)\Big)^{-1}c_{t-1}
$$

$$
\textbf{(3) read}\qquad \big(\mu^r_t(\tau),\sigma^{2\,r}_t(\tau)\big)=D_\theta\Big(\mathrm{VIB}\big(\Pi[\,c_t;\ \xi_t;\ \mathbf 1_r\,]\big),\ \kappa_t,\ \varphi(\tau)\Big)
$$

Three equations, as in EZ2. Line (1) is about as long as before. Line (2) is shorter as written, because it leaves out the optional fade towards a starting point (section 5).

**In words.** Her state is eight small pools. In each, a fixed total is divided among five unnamed quantities that turn into their neighbours. m says how attractive each quantity is right now. It has three parts: a push from what both people just did, a pull from what she already holds, and in training a small random push. Content flows towards the attractive quantities. The speed k of each conversion is learned separately from its direction.

**What changed.** In EZ2 the up and down rates were two free outputs, each sped up by an ordered table A. Here both come from one attraction m, and the influence of the state on itself is a Gram matrix GᵀG.

## 2. What is learned

- **State:** c, 8 pools of 5 positive numbers, each pool summing to 1 (32 free numbers).
- **Input:** ξ_t, 32 numbers per person, a learned summary of that person's last eight 100-ms windows. It is exactly 0 for someone who is not there. κ_t tells the read how long ago the last observation was, and whether it is missing because nobody was there or because it was hidden (section 3).
- **Push:** B, 40 × 64, linear and without a constant. **With nobody there, nothing pushes.**
- **Patterns:** G, 16 × 40. Each row is a learned pattern over all pools, with mean zero inside each pool. λ denotes the largest eigenvalue of GᵀG, the *strength*. It starts near 2.5, where nothing can be held yet.
- **Speeds:** a small network from ξ to 32 numbers, one per neighbouring pair, used in both directions (k_ij = k_ji). They lie in a fixed band from r_lo to 3 per second. r_lo is about one conversion a minute. **No pool can be frozen.**
- **Read:** the bottleneck and decoder of EZ2. **Output:** mean and variance of both people's features 2–30 s ahead.
- **Fixed by hand:** the numbers of pools, quantities and patterns, the band, the size ς of the random push (0 outside training), and "no push with nobody there".

**Per person (EZ3).** Pools 0–3 are hers and 4–7 are her running model of him. Each row is pushed by its own person through the same B. The patterns are of two kinds: some read the *sum* of the two rows and some their *difference*. The first draw the rows together, the second apart, and training decides how much of each. This replaces EZ3's single signed strength. The law stays the same for both people, so she reads him by the law she runs on herself. One consequence must be labelled: an energy makes the influence between the rows equally strong both ways. That is form, not something learned.

## 3. Training, and why it would reach the ability

**Data.** The Seamless Interaction train split: both people's features and validity per 100 ms, in chains of recordings of one pair joined by labelled synthetic gaps of up to a day.

**Objective.** The likelihood of both people's features 2–30 s ahead, plus the bottleneck term. No term reads the state, its strength or its number of conditions, and none rewards an expression.

**One change to what training sees.** On random stretches, from a second to ten minutes, both inputs are hidden while the clock runs. The forecast goes on from the state alone, as it must across a gap. This is ordinary masked prediction.

**What the last critique found.** Nothing pushed EZ2's rates to balance. I agree, and add a second reason. EZ2 could keep the past simply by setting its speeds near zero when nobody is there. A frozen pool needs no switch, so training had a cheaper answer.

**Why it is different here.** Take the state near the even split with nobody there. Along a pattern of strength λ, a deviation z follows

> dz = −a z dt + s dW, with a proportional to k(1 − λ/5),

where s is what the random push does. If z starts at size 1, its signal-to-noise ratio after a time T is

> SNR(T) = 2a / ( s² (e^{2aT} − 1) ).

This falls as a grows, for *every* real a, negative ones included. At a = 0, where λ = 5, it equals 1/(s²T), and its slope in a is −1/s². So:

1. **The reward for strength does not stop at the threshold.** More strength keeps improving the forecast from below 5 to above it, where the state starts to hold. Without the random push a decayed trace could in principle be read back by magnifying it, and this reward would be weak.
2. **Freezing is closed as a way out.** Speeds cannot go below r_lo, so without strength a trace fades within a few minutes. For longer lags strength is the only answer inside this state.
3. **Balance is no longer something to find,** as the next result shows.

**R1. Strength alone gives two conditions.** Take one pattern g, of any shape, over any pools. With nobody there, a state at rest satisfies c = softmax(g x) in each pool, with x = g·(c − 1/5). That is one equation, x = M(x), where M(0) = 0, the slope M′(0) is |g|²/5, and M is bounded. If |g|² > 5, M lies above the diagonal just right of 0 and below it far to the right, so it crosses. The same happens on the left. Hence at least one held condition on each side, **with nothing tuned**. A small push does not remove them, since a crossing survives small changes. ∎

In EZ2 the same ability needed strength *and* 32 pairs of rates balanced within a few percent. The two conditions need not be mirror images or equally deep; g decides that.

**What could still go wrong**
- *The past may not be worth holding.* If a few seconds of fresh input say as much as the state, training will leave λ low. The hidden stretches are where the difference should show. Whether these recordings contain it is open.
- *Learning slows once a condition is held firmly.* Small changes of the past then no longer change the present, so little gradient flows back. It comes mainly from streams near the border between conditions, which the random push supplies. Strength may be learned early and *which* past leads to which condition late.
- *The random push averages out over a long absence.* Day-long gaps therefore test the fading more than the resistance to noise.
- The signal formula is a sum for one direction near the even split, not a proof about the whole trained system.

## 4. What the energy guarantees

For a steady input, without random push, define

> F(c) = Σ c log c − (Bξ)·c − ½ |G(c − 1/5)|².

**R2. Every step lowers F, whatever its length.** Freeze m at the current state. The step is then a Markov chain whose rest is π = softmax(m) in each pool, because the two directions between neighbours balance exactly there. A Markov step never increases the divergence from its own rest, so KL(c′‖π) ≤ KL(c‖π). Writing both sides out, with Δ = c′ − c,

> F(c′) − F(c) = [KL(c′‖π) − KL(c‖π)] − ½ |GΔ|² ≤ 0,

with equality only at rest. The last term has the right sign *because* the self-influence is a Gram matrix. ∎ So with a steady input every history tends to states at rest. Nothing cycles or runs away.

**R3. What is held does not depend on how time is cut.** Shrink a step continuously from its full length to zero. The result moves along a continuous path back to c, and by R2 the path never rises above F(c). So a step cannot jump a pass that is higher than the point it starts from. If she is below every pass out of a condition when he leaves, she is still in that condition after an absence of any length, in one step or a thousand, at any speeds. ∎

**R4. The two landmarks.** If λ < 2 there is one state at rest for every steady input. The curvature of the entropy along a change v is Σv²/c ≥ (Σ|v|)² ≥ 2|v|² in each pool, since v sums to zero there, so F is convex. If λ > 5 the even split is unstable when nobody is there, and she must move to a condition. In between, the pushes and shapes decide. One number read from the trained weights therefore says whether it *could* never hold anything.

**What the order cost, and what replaces it**

| | Order (EZ2) | Energy (here) |
|---|---|---|
| Three or more conditions that exclude each other | only with one above them all and one below them all | **free.** Example: one pool, GᵀG = 10·I. "Almost everything in quantity j" is a held state for each j: five conditions, all equal, none above another |
| Influence inside the state | must keep the order | any sign between pools, but equally strong both ways |
| Holding, however an absence is cut | proved beyond a mark | proved below a pass (R3) |
| Two pasts under the *same changing* input | never cross | **lost.** They may cross |
| Ending by itself, cycles | impossible as a lasting pattern | **impossible** at a steady input, by R2 |

So the energy buys exclusion and holding without tuning. It pays with one-way influence and with the order under changing input. A condition that ends by itself is outside both. It needs influence that is not equal both ways, or a second, slower state. That is FA2's question. I do not add it here, because it would break R2 and R3.

**The 0.640 floor of the parent.** It holds, and by hand it can be raised to its exact value. For EZ2 with five quantities, one state at rest is certain when the largest coupling sum α ≤ 32/49 ≈ 0.653. The old proof took a pool and its ramp to be most spread out at the same moment, which cannot happen. Using the exact covariance bound 4θ(1 − θ) gives the condition 8(√(1+α) − 1)/(√(1+α) + 1) ≤ 1. Two pools with one-step ramps and strong outward tilts reach it. I checked this bound numerically for an earlier, withdrawn version of this file. Nothing else here rests on a script. In the energy form its place is taken by λ < 2.

## 5. What it leaves to the operator

- **Whether her state moves while nobody is there.** Everything about holding by strength applies if it does. If time only fades, nothing converts and all is kept without any switch.
- **A fade towards a starting point** can be added to line (2) as in EZ2. R2 and R3 are proved without it. With it, a fade can carry her over a pass, and this is not worked out.
- The lower end of the speed band is itself a kind of forgetting: while the state moves, *shades* fade within minutes and only held conditions last. This is a cost of the design and should be shown wherever the fade is chosen.

## 6. How it differs

**What kind of operation it is.** At an infinitely long step, line (2) returns exactly softmax(Bξ + GᵀG(c − 1/5)) in each pool. That is one step of attention in which the state asks and the learned patterns answer. **The reaction network is a softmax that takes time**: it moves towards that answer at learned speeds, asks again as it moves, and so can settle in one of several answers.

- **Attention** compares with stored moments and answers at once. It can recall a specific moment, which this cannot. This keeps a condition with no moment stored, and lets real time pass.
- **State-space models** (S4, Mamba) are linear in the state. For a fixed input that decays, they have one state at rest, so the past survives only by being slow. At λ > 5 this has several.
- **LSTM, GRU** can learn to latch. They offer no energy, no R3 for uneven time, and no number that says whether they can hold.
- **Memory networks** (NTM, DNC) address and write slots. Here there is no address, only competition among learned conditions.
- **Hopfield networks** are the nearest relatives: patterns, an energy, several states at rest. Potts versions also use several quantities per unit. Two things are different: content is conserved and converted at input-dependent speeds in real time, and every step length lowers the energy. I know no earlier *trained recurrent state* with this step, but I made no literature search, and free energies of such chains are known in mathematics.
- **EZ2, EZ3:** same pools, conservation, step and read. New are the energy in place of the order, strength without balance, exclusion, speeds that cannot reach zero, and hidden stretches in training. Lost are the order under changing input and separate strengths for each direction.

**Representational limit, plainly.** 32 numbers holding a few conditions. It keeps no order of events (FA3's question) and no single event that did not tip a condition.

## 7. Open

1. Do these recordings reward holding for minutes at all?
2. R1 is proved for one pattern, or patterns on separate pools. With many overlapping ones, how many conditions does training form?
3. How large must the random push be? Too small and strength is not rewarded; too large and nothing can be held.
4. Is a memory that keeps conditions but loses shades right for her, or should a few pools be allowed to be slow? That would reopen the cheap way out for those pools.

No code, experiments or simulations were written or run for this version. No operator switch is decided, and no fixed text for Claude is proposed.
