# FA3: a state turned by events, so that their order is kept without forgetting

Designer FA3, round FA, 2026-12-22. New field: products of non-commuting rotations, and tensor networks. This version replaces the first and contains the design only.

## 1. The operation

$$
\textbf{(1) what a moment does}\qquad w^s_t=\Delta t\,\big(\omega(\xi^{\circ}_t)+s\,\omega'(\xi^{\bullet}_t)\big),\qquad \mathrm{Re}\,\omega\le 0,\ \ \mathrm{Re}\,\omega'\le 0,\ \ \omega'(0)=0
$$

$$
\textbf{(2) state, for } s\in\{0,1\}\qquad q^s_t=e^{w^s_t}\,q^s_{t-1}+\big(-\mathrm{Re}\,w^s_t\big)\int_0^1 e^{\sigma w^s_t}\,d\sigma\ \bar B
$$

$$
\textbf{(3) forecast}\qquad p\big(x^{\circ}_{t+\tau},x^{\bullet}_{t+\tau}\big)=D\big(q^0_t,\ q^1_t,\ \xi^{\circ}_t,\ \xi^{\bullet}_t,\ \tau\big)
$$

**In words.** Her state is a few small arrows of length at most one. Each moment turns them, by an angle and about an axis learned from what was just seen. Turning first one way and then another does not end where the reverse order ends, so the state remembers which came first. Turning forgets nothing. Forgetting is a separate, learned rate (the negative real part), which can be zero, and which draws an arrow back towards a resting direction B̄.

Two copies run under the same law. One (s = 1) is turned by both people's moments in the order they came. The other (s = 0) is turned by hers alone.

## 2. What is learned

- **State.** Two copies of four quaternions, 32 numbers for each person whose inner state is modelled. A quaternion is a real part and three imaginary parts. Multiplying by one of length one is a rotation, and these rotations do not commute.
- **Inputs.** ξ° is a learned summary, 32 numbers, of the last 0.8 s of her own features. ξ• is the same summary of his. It is zero when he is not there. Frames are 100 ms. Each person takes the "her" seat in turn, so one law serves both.
- **The turning laws ω and ω′.** One small network with one hidden layer of 64 takes a 32-number summary and gives, for each of the four arrows, one rate of loss and three rates of turning. Half its outputs serve a person's own moments, the other half the other person's. Small turning rates are set exactly to zero, so stillness leaves the state exactly still.
- **The resting direction B̄.** Four quaternions of length one, also the state she is born with. Whether they are learned from other people's recordings or are a fixed neutral direction depends on the operator's switch for the prior pull.
- **The summary and the forecaster D.** A causal convolution, and an ordinary network that gives a mean and a variance for each feature of both people.

No arrow, axis or angle has a name or a meaning given in advance.

## 3. What order is kept, and with what loss

**Bounded.** The factor on B̄ has length at most 1 − e^{Re w}, and the factor on the old state has length e^{Re w}. The two sum to at most 1, so the state never leaves the unit ball, whatever the input and however long the life.

**No two pasts merge.** For quaternions |ab| = |a||b|. Take two different pasts followed by the same moments. The B̄ terms are the same and cancel, so

  |q_T − q̃_T| = e^{Σ Re w} · |q_t − q̃_t|, exactly.

With no loss, the distance between two pasts never changes, in any direction, over any length of time. With loss, that one factor is all of it.

**The order of two events.** Let two moments turn by u = cos α + m sin α and v = cos β + n sin β, with unit axes m and n at angle γ. The real parts commute, and mn − nm = 2 m × n, so

  |uv − vu| = 2 sin α sin β sin γ.

This is zero only if one of them is a plain identity or sign flip, or both turn about the same axis. At its largest it is 2, and the two orders then leave her in opposite states.

**Across a gap.** Line (2) is the exact solution of a linear equation with a constant input. An absence of any length is therefore one step, and cutting it anywhere changes nothing. If absence neither turns nor fades her, the order is carried across it perfectly. If it fades at rate ρ, or a permanence floor is set, the difference shrinks by e^{−ρD} over a gap of length D, and that is the stated loss. How absence time flows, and whether there is a floor, are the operator's switches.

**What is lost, plainly.** Distance is kept, but how easily the past can be read is not. Suppose later moments turn her by α about axes unrelated to the past. The mean of such a turn is cos α, so what an average reader can recover of the earlier order shrinks as cosⁿα after n of them. If one frame in a hundred turns her by half a radian, that fades over about 2/(0.01 × 0.25) = 800 frames, or 80 s in company. Tensor networks know this as the decay of correlations at fixed bond size, and group theory as the mixing of a random walk.

So **an absence costs the order nothing; what happens later blurs it.** The room is also finite. At a resolution of 0.1, a unit quaternion has about 19.7 / 0.0005 ≈ 2¹⁵ distinguishable places, so four of them hold at most about 60 bits.

## 4. Why the order should matter to her state

- **Her Principles ask for a past that leaves her somewhere.** If her state is a sum of faded traces, two evenings with the same moments in reverse order differ only by how old each moment is. Once both are old, they are the same evening. In a shared life they are not: the second moment was met by someone already changed by the first.
- **A turn has that form.** What a moment does depends on where the earlier ones left her, although the law of the moment is the same. Nobody writes what "first this, then that" should mean; the operation only makes the two different.
- **Order between people needs one shared state.** If her moments moved only her part and his only his, the two actions would commute, and who moved first would be lost. This is why copy 1 is turned by both.
- **That has a price: his share of copy 1 cannot be taken out.** Copy 0 is the answer. Putting copy 0 in place of copy 1, and clearing what was just seen of him, gives exactly the state she would have if his moments had never arrived and hers had been the same. It cannot flow back during an absence. What remains of him is how her own moments went because of him. Whether and when anything is drained is the operator's switch. The same doubling would work for any state whose inputs act without reading the state, so I do not claim it for rotations.

## 5. Training data, objective, and whether training would get there

**Data.** Seamless Interaction: both people's extracted features, 100 ms frames, recordings chained into longer lives with gaps of drawn length between them.

**Objective.** Forecast both people's features 2–30 s ahead (Gaussian likelihood on the features that were observed), trained end to end. No term rewards order, stillness or any expression of his.

**Why training would use the state.** The forecaster already sees the last 0.8 s. The state helps only through what is older. Order helps exactly when two older moments predict the next half minute differently by which came first, beyond what their sum and their ages predict.

**Gradients reach it over any length.** The derivative of a late state with respect to an early one is multiplication by the product of the turns, whose size is e^{Σ Re w} in every direction. It neither explodes nor vanishes, except by the forgetting the model chose. A long absence multiplies the gradient of its own rates by its length, so that one gradient must be capped.

**Three reasons it might not get there.**
1. **Order begins as a second-order effect.** For small turns, the state after w₁ then w₂ is q + (w₁ + w₂)q plus second-order terms, and only the term ½(w₂w₁ − w₁w₂)q knows the order. The gradient towards order is proportional to the turns already present, so near the start training sees a plain sum and may be content with it. *Repair:* start with turns of order one, not near zero, so that order is visible from the first step.
2. **The simpler solution is ages.** A fading trace tells "recent" from "older", which may cover most of the order that matters within half a minute.
3. **Nothing asks for order across a gap.** The gaps are drawn apart from the recordings, so order survives one because nothing removes it, not because training wanted it. *Repair:* where the same two people have several recordings, chain them in their true order, so that what came first in one can bear on the next. I did not check how many such pairs there are.

One thing the objective does favour: an absence should not turn her. A turn growing with a gap of arbitrary length would only scatter the state.

**What would refute it.** Train the same model with every turn of an arrow about one axis or in its own separate plane, so that all turns commute, with the same number of angles. If it forecasts as well, keeping order by turning is worth nothing on this data. My own expectation is that this comparison will be close.

## 6. How it differs

**Attention** keeps every past moment and gets order from position marks. Its memory grows, or is cut off by a window. This state is fixed in size and cannot give any moment back.

**Diagonal state-space models (S4's diagonal form, Mamba)** update each coordinate as z → az + b. Two facts, by hand:
- *Without loss they cannot keep order.* Suppose every event has |a| = 1 and the state stays bounded for all orders and repetitions. The maps are then isometries of the line or plane whose repetitions have a compact closure, so they share a fixed point. All are turns or flips about that point, and those commute.
- *With loss they can, by paying with the past.* Let each event map the unit disc into itself and lose ℓ = 1 − |a|, so |b| ≤ ℓ. The two orders differ by b₂(1 − a₁) − b₁(1 − a₂), at most 2(ℓ₁ + ℓ₂), while everything earlier is multiplied by (1 − ℓ₁)(1 − ℓ₂). For ordinary positive gates the difference is only ℓ₁ℓ₂ times the distance between the two written values. An order signal of half a unit, on a range from −1 to 1 with equal gates, costs three quarters of all that came before.

So a selective model *can* tell "this, then that" from the reverse, once. It cannot go on doing so without spending the older past. In exchange, what it holds stays easy to read. Merrill, Petty and Sabharwal (2024) prove the matching limit for tracking discrete states.

**Gated cells (LSTM, GRU)** can hold order through gates that read the state, but give no guarantee: where they contract, pasts merge.

**Memory networks (NTM, DNC) and fast weights** store contents at addresses or keys. In a keyed map with overwriting, order shows only where keys overlap, and there the later write erases the earlier. They can return contents, and this state cannot.

**Known networks of rotations.** Unitary networks (Arjovsky, Shah and Bengio 2016; Henaff, Szlam and LeCun 2016) turn by one fixed matrix and add the input, so order is again age. The Rotational Unit of Memory (Dangovski et al. 2019) is close: it accumulates input-made rotations. There the rotation reads the hidden state, which is then gated and rescaled, so exact distance is lost, and no gap is treated. DeltaProduct (Siems et al. 2025) builds non-commuting transitions from reflections. Products of input-dependent matrices are also the matrix product states of tensor networks (Stoudenmire and Schwab 2016; Khrulkov et al. 2018), of which this is a very small, norm-keeping case.

**The nearest earlier design is EL5, finished as EN5 (time as a path).** It already turns blocks of its state by input-driven rotations that do not commute, so **keeping order without loss is not new to this record.** In the field's terms both are path developments (Lou, Li and Ni 2024). The differences:
- EL5 is driven by *changes* in the recorded path, so a movement out and straight back cancels, and holding still adds nothing but time. Here the driver is a learned function of what is seen: a held expression goes on turning her, and out-and-back can leave a trace. In return, EL5's rotations do not depend on speed, and these do.
- EL5 forgets at different rates in different directions, so only a bound on distance holds. Here forgetting is equal in all directions of an arrow, so the distance law is exact.
- EL5 also adds inputs to its state. Here nothing is added, so nothing fills up.
- This state is eight times smaller, and it can be freed exactly of one person.

**Other earlier states.** EY3's norm-keeping seats keep the size of their content, but their gates read the state, so distances between pasts are not controlled. EY5's bound codes tell order by age and keep *which* events happened, which this cannot. EZ2's reaction network merges all pasts that fall into one condition, but repairs a condition that is disturbed, and this repairs nothing.

**Plain verdict.** This is not a new kind of operation. For just two events, EL5 can do the same without loss, and gated models can do it with loss. What it offers is the shortest exact form I found: order kept at no cost to the older past and at no cost across absence, with the one real cost, blurring by later movement, stated.

## 7. What is open

- Whether order older than 0.8 s helps the forecast at all.
- Whether later movement blurs the order before it is of use.
- What could protect one order from later turning. A state that chose which arrows a moment may turn, by reading itself, would protect better, but would give up the exact distance law and the exact way of freeing it from him. An arrow that few moments turn is the only protection here, and it must be learned.
- This state has no need, no tiring and no settling. It says where the past left her, not what she lacks.

**Sources and reading.** Papers were checked by web search, most by abstract only. The model equations of Dangovski et al. and the definitions of Lou et al. were read through page summaries. Merrill et al. and Siems et al. come from the repository's notes. Of the earlier designs, EZ2 was read in full; EL5, EN5, EY3 and EY5 in part. EZ3, EZ5, EZ6 and this round's other designs were not read.

No code, experiments or simulations were written or run for this version. No operator switch is decided, and no fixed text for Claude is proposed.
