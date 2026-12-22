# FC3: a course that can be renewed

Designer FC3, round FC, 2026-12-22. Builds on FB3 (a held condition runs a course) in FB1's movement. Design only.

**The idea, in two parts.**
1. **FB3's record needs no line of its own.** Once its target is learned, as CCFB3 asked, the record is just another pool of FB1's state, on a slower clock. Renewing, using up and leaving alone are then three things that one learned pull and one clock can do.
2. **One new quantity: a length.** Each pool carries a learned length λ, and its clock runs in units of that length. The length may grow while something stands. A condition that has stood for long is then expected to stand for longer, and a cut leaves the length exactly as it was.

The result I did not expect is in 3.2: a condition broken early can come back by itself, and one that has run its course does not. Nothing marks which of the two happened.

## 1. The operation

For each person r, with r̄ the other:

$$
\textbf{(1) pull}\qquad m^r_t=B\,[\xi^r_t;\omega^r_t]+W\,c^r_{t-1}+A\,c^{\bar r}_{t-1}
$$

$$
\textbf{(2) state}\quad c^r_t=\mathrm{softmax}\big(e^{-\rho^r_t}\log c^r_{t-1}+(1-e^{-\rho^r_t})\,m^r_t\big),\quad \rho^r_t=\Delta t_t\,e^{-\lambda^r_{t-1}}\big[U\chi^r_t\big]_+,\quad \lambda^r_t=e^{-\zeta\rho^r_t}\lambda^r_{t-1}+(1-e^{-\zeta\rho^r_t})\,V\chi^r_t
$$

$$
\textbf{(3) read}\qquad p\big(Y^r_{t,h}\big)=D\big(c^r_t,\ \eta^r,\ h\big)
$$

χ^r_t = χ(ξ^r_t, ω^r_t, c^r_{t−1}, c^{r̄}_{t−1}) is a small learned feature map. ω says of each person *seen*, *hidden* (there but unseen) or *absent*.

**Count.** Three equations and five assignments: pull, state, speed, length, read. Six if the map χ is counted. FB3 has six, or seven with its map. FB1 has four.

**In words.** Her state is a few small pools, as in FB1. Each moves towards softmax of its pull, at its own pace. The pace is a learned reading of the moment, which can be exactly zero, divided by the pool's length e^λ. The length moves in the same way, towards a learned target, and only while the pool's own clock runs.

I call ρ summed over time the **own time** u of a pool. **Course time** τ is the same sum without the division by the length, so dτ = e^λ du.

## 2. What is learned

- **State, per person.** c: six pools of five positive numbers, each pool summing to one. λ: six numbers. The state starts from learned values, the same for every new pair.
- **Input.** ξ^r: a learned summary of that person's last 0.8 s, zero unless seen.
- **W and A,** 30 × 30 each and free: how a person's row acts on itself, and on the other's row. **B:** input to pulls.
- **χ:** about 32 features, including rectified ones and a constant. **U:** six speeds. **V:** six length targets. **ζ:** six numbers, zero or more; how fast a length follows its target.
- **D:** the read, a distribution over how r is later. η^r is what is already known (§4).

Both people run under the same weights (Principle 3). A is shared by all pairs, so nothing here can show that one person is moved more than the other. That needs FC1's numbers for the pair, which can replace A unchanged.

**Which pool is a record?** None is named. A pool acts as a record if it is slow, if its pull depends on what another pool holds, and if W lets it weigh on that pool. Training may build such a pair or not.

## 3. What can be shown by hand

The setting for 3.1 to 3.3: one pool of two quantities holds a condition, and a second such pool is its record. The first is fast compared with the second. Let y be the difference between the two shares in the first pool, J its mutual strength, and θ the total tilt against what is held. At rest

> y = tanh(Jy − θ).

This is FB3's equation, since both movements rest where c = softmax(m). For J > 1 there is a limit θ_c = J y_c − artanh(y_c), with y_c = √(1 − 1/J). At J = 2, θ_c = 0.533.

The record holds a share q of "spent", with lead z = log q − log(1 − q). By line (2) its lead obeys

> dz/du = z̄ − z,

where z̄ is the record's pull at that moment. It tilts the condition by θ = −β + ψq, with ψ > 0. The condition ends at q_c = (β + θ_c)/ψ, that is at lead z_c. A push of size at most p moves every threshold on θ by at most p/2.

### 3.1 Renew, use up, leave alone

- **Leave alone:** the clock is at zero.
- **Use up:** z̄ > z_c.
- **Renew:** z̄ < z. The record turns back.
- **Wear to a level:** z < z̄ < z_c. The condition is worn but never ends of itself.

In FB3 only what was held could set the target, so a condition's own record could only fill.

**How much renewing is enough?** Let stretches of using up (target z₊, own time a) alternate with stretches of renewing (target z₋, own time b). Solving the two linear pieces for a repeating pattern gives the highest point the record reaches:

> z_top = [ z₊(1 − e^{−a}) + z₋ e^{−a}(1 − e^{−b}) ] / (1 − e^{−(a+b)}).

The condition lasts as long as the pattern does if and only if z_top < z_c (starting at or below z_top). Three consequences:

1. **Small and often beats rare and long.** With the ratio a : b fixed, z_top rises with the length of the pattern. *Proof.* Put a = κx with x = a + b and κ < 1. The weight on z₊ is (1 − e^{−κx})/(1 − e^{−x}). It increases in x because (e^x − 1)/x > (e^{κx} − 1)/(κx). ∎ For very short stretches z_top tends to the plain average (a z₊ + b z₋)/(a + b).
2. **There is a longest gap.** However much renewing came before, a stretch of using up longer than ln[(z₊ − z₋)/(z₊ − z_c)] ends the condition.
3. **Renewing after the end is not the same as renewing before it.** Afterwards it clears the record, but the condition itself has to be entered again.

*Example.* z₊ = 2.2, z₋ = −2.2, z_c = 1.19. Finely mixed, renewing must fill about 23 % of own time. In stretches of using up of own time 1, it must fill about 42 %. A gap above 1.47 cannot be bridged at all.

### 3.2 Cut off, or run out

From y = tanh(Jy − θ) with no push there are three zones:

| Record | Tilt | If a push breaks the condition and then stops |
|---|---|---|
| fresh | θ < −θ_c | "held" is the only rest: **it comes back by itself** |
| part spent | −θ_c < θ < θ_c | both rests exist: it stays away, but a push above 2(θ_c + θ) brings it back |
| spent | θ > θ_c | "not held" is the only rest: it cannot come back until the record has turned back |

*Proof.* The curve θ = Jy − artanh y has its two folds at ±θ_c, and only one branch exists beyond each. The flow has one dimension, so it goes to whatever rest is left. A push b replaces θ by θ − b/2, and the lower branch is lost at θ − b/2 = −θ_c. ∎

So the state carries the difference without being told. **If no push exceeded p, a condition cannot be lost before q = (β + θ_c − p/2)/ψ. A lower record at the moment of loss therefore means that something stronger broke it.** The record keeps this for as long as its clock stands still, and otherwise until it has drained.

*Example.* J = 2, β = 1, ψ = 2. The condition comes back by itself while q < 0.23, and is over at q > 0.77. With z running from −2.2 towards 2.2, the first zone is about 18 % of the course.

The record goes on moving while the condition is away. If its pull then lies in the fresh zone, the condition returns later even after running out, and conditions alternate (FB3's T4). If its pull lies in the middle zone, it does not. Both can be learned.

### 3.3 A length that knows "at least this long"

**In own time the length plays no part.** The equation for z contains no λ. A condition is therefore spent after a fixed own time u*, for given targets. With targets between z̄₋ and z̄₊, both above z_c, and a start at z₀:

> ln[(z̄₊ − z₀)/(z̄₊ − z_c)] ≤ u* ≤ ln[(z̄₋ − z₀)/(z̄₋ − z_c)].

The length turns this into course time. Let v = dλ/du = ζ(Vχ − λ), and take it as constant over one stay, which is right when ζu* is small. Since dτ = e^λ du:

> e^{λ(τ)} = e^{λ₀} + vτ,  stay = e^{λ₀}(e^{vu*} − 1)/v.

*Proof.* d(e^λ)/dτ = e^λ · v · du/dτ = v. Then integrate e^{λ₀ + vu} from 0 to u*. ∎ If v only stays between two bounds, the stay lies between the two values of this formula.

- **v = 0:** a stay of fixed length. This is FB3.
- **v > 0:** the length grows by v for every unit of course time stood. That is "at least this long", held as part of the state. The next stay is longer by the factor e^{vu*}.
- **v < 0:** each stay shortens the next.

**The link to estimating a rate.** Suppose endings come at a constant but unknown rate, and one has already seen n endings in a total time X. The expected rate after a further time τ without an ending is n/(X + τ). The matching length (X + τ)/n grows by 1/n per unit of time. So v says how little was known before: small v, many endings known.

**An ordinary trace fades differently too.** Without any holding, what is left of a lead after time τ is e^{−u} = (1 + vτ/e^{λ₀})^{−1/v}. This is a power law, and an exponential at v = 0.

**Nothing runs away.** χ is bounded, so λ stays between the smallest and largest target it has met. If the same cycle of own time u repeats with nothing new happening, each round maps λ to e^{−ζu}λ plus a constant, so it settles at one value. **A course that only repeats itself cannot make itself ever longer.** The price: what living has added to a length fades over about 1/(ζu*) courses that nobody renews. It does not fade while the clock stands still.

### 3.4 What a cut does

- **The clock at zero.** If Uχ ≤ 0 for all pools of a row, that row's c and λ are unchanged exactly, for any length and any division into steps. The hold, how spent it is and how long it has stood all wait.
- **The clock running.** FB1's result 3.2 allows any speeds, so it holds here with speeds that read c and λ. Let p include the strongest push that the record pools can ever give. A condition with margin d ≥ 1 + ln(4V) (V as in FB1, five quantities per pool) is then never lost, whatever the record does. **This separates, from the trained weights, conditions that can only wear from those that may end.**
- **What is lost.** Once courses run, a long step gives a result that depends on how time was cut. Steps must be short against 1/ρ, as in FB1.
- FB1's law of return, in which one-way influence cancels, assumed speeds that do not depend on the state. I do not claim it here.

## 4. Training data and objective

**Data.** The Seamless Interaction train split, 100 ms windows of two people, one recording at a time.

**Objective.** CCFB2's equation, unchanged:

$$
\mathcal L=\mathbb E_{(r,t,h,H,E)}\big[-\log p\big(Y^{r}_{t,h}\mid \Phi_h(s_t;\,x_{\setminus H})^{r},\ \eta_E\big)\big]
$$

Here s = (c, λ). Mostly one person is hidden. The other then goes on acting, and can reach the hidden row only through A and through χ's reading of the other row. η_E covers r, and where it exists also the partner and the scene. Nothing is carried from one recording to another except through η_E: how spent something was in one recording says nothing about another.

### What a cut recording teaches

CCFB2 objected that a condition lasting hours would be trained to end shortly after the longest recording. This has two halves.

**It is true that nothing beyond the edge is taught.** *Claim.* Let q_T be the most spent any record gets on any trained path. There are two sets of weights with exactly the same loss, one under which the condition stands for ever and one under which it ends at once after q_T. *Proof.* Give χ a spare feature [q − q_T]₊. It is zero on every trained path, so its weight in U is free. Let it stop the clock, or speed it up. ∎ So no objective on these recordings can say what comes after the edge.

**But the pull is not always "just past the edge".** That happens only if the forecast is sharp: standing, then over. Suppose the read turns how spent the record is into a chance that the condition still stands, e^{−u}, with u = τ/ℓ. A recording cut while the condition stands costs τ/ℓ. One in which it ends costs τ/ℓ + ln ℓ. With total time X and n endings,

> cost = X/ℓ + n ln ℓ, smallest at ℓ = X/n.

A cut recording never stops asking for a longer length: its pull is τ/ℓ², small but not zero. A condition whose ending is seen in one recording of thirty gets a length of about thirty recordings, not one. If no ending is ever seen, the pull towards longer never stops (up to the range of Vχ). **So a recording falsely ends a condition only if the forecast is allowed to be sure.** That is why the read sees the record pools here, although FB3 hid its trace.

Three limits.
- X/n is the rate of ending *within the first minutes after a prompt*. Recordings are not cuts at random moments of a life. Carrying that rate on to hours is form.
- The read could learn the soft chance while the record itself stays wrong. Both share the gradient, and I cannot show that it reaches the record.
- For conditions already running when a recording starts, the record begins at the learned starting value, which is a guess. The shape of a course should be read only from conditions that began in view.

### What pays, and from when

- **The clock and the record** pay as FB3's did: first as responses that fade or build under a lasting input.
- **V** gets a first-order gradient from the start wherever lengths can move (ζ > 0). At v = 0 the trace changes with v at the rate e^{−x}x²/2, with x = τ/e^{λ₀}, and a stay at the rate e^{λ₀}u*²/2. ζ and Vχ − λ enter as a product, so they must not both start at zero. Start ζ small and positive, and let the lengths range from about a second to a few minutes.
- **Renewal** pays where the *arrangement* of what one person did, and not its total, tells whether the hidden one is still as before.
- **Cut off or run out** pays where someone returns to how they were after an interruption, but not after having had enough. Here a slow graded trace says the opposite: to it, the longer something was held, the stronger the trace and the likelier the return. This is the clearest question for which a slow graded state gives the wrong sign, unless the read learns to reverse it from how long the holding lasted.
- **The length** pays only where the lengths of earlier stays *in this recording* tell the next one beyond η. Stays must be seconds to about a minute for that.

**Simpler solutions training may prefer.**
1. *λ constant.* Several pools at different speeds already imitate a power law over five minutes, and η can carry how long things usually last with this person. **I think this is the likeliest outcome.** The design is then FB1 with a clock that reads the state, and 3.1 and 3.2 stand without λ.
2. *The read does the ending.* It sees the record and knows h. The state must end things itself only when several changes follow one another inside a hidden stretch.
3. *A frozen pool.* Hiding one person makes this costly, but because χ reads the other row, a hidden row can again choose its moments. CCFB2's argument for strength is weaker here than with a fixed hidden speed.

**What the design leaves to the form for a real absence, in one sentence.** The mark *absent* never occurs in training, so whether any clock runs in an absence is the operator's `own.time`: at zero, everything waits as in 3.4, and otherwise courses run, are spent and may alternate, on lengths learned from minutes.

**In a life.** Living can lengthen a course in two ways: what the two do renews it, or what they do moves the length's target. The forecast never trains her own acts through his response. Her own row is not observed as his is, so her lengths change only by what happens to her, never by a check against the truth.

## 5. What could no training result ever show?

- **A length changing while the clock stands still.** "I waited, and so it matters more" cannot be shown. Form: this is what makes a cut a cut.
- **Different shapes for long and short courses.** Within one pool a long stay is a short one stretched, as far as ζ is small. Across pools the shape is free.
- **What the read cannot see.** It does not see λ, so a length shows only in how things go. The reason: otherwise λ is a free second memory. The cost: she cannot show from outside that she expects something to last.
- **Lengths without bound.** They stay inside the range of Vχ. Because λ is a logarithm, a modest range already covers seconds to days.
- **Sharing within a pool, and one speed per pool.** As in FB1.
- **One law for both people.** Principle 3.

No longer fixed, compared with FB3: a record that can only fill, mutual influence in the fast part, and a trace that must follow what is held.

Principle 6 is not served: a course that is spent is not a need that was met. For Principle 5, two predictions. Without the clock's reading of the state, or without the record's weight on the condition, a condition broken early and one that ran out are followed by the same thing. Without λ, how long earlier stays lasted no longer tells how long the next one lasts.

## 6. How it differs

- **Attention** compares stored moments and answers at once. This stores none.
- **State-space models.** A selective one also has an input-set step size. It is linear in its state, so at a steady fading input all pasts end alike. It has no 3.2, which needs two rests.
- **Memory networks** address slots. There are none here.
- **Gated recurrent networks are the honest parent.** With a learned target, FB3's record *is* an ordinary gated unit. CCFB3's repair gains renewal and gives up "a record of its own holding" as something guaranteed. **A large enough gated network, or FB1 with more pools whose speeds read the state, can imitate everything here over a bounded range,** λ included. What the form adds is that it can be read: the three zones, the longest gap, which conditions can end at all, and a cut that changes exactly nothing.
- **FB3.** Fewer assignments; renewal; a length. Lost: energy descent at every step, and the exact link between the record and what was held.
- **FB1.** One assignment more. If λ earns nothing, delete it.

**Close relatives.**
- *Tallec and Ollivier 2018* derive gates from the wish that a network be unharmed by a stretching of time. Own time is that idea. Here the stretch is itself a lasting state that moves only in own time.
- *Fusi, Drew and Abbott 2005* let synapses pass to states that are harder to change, which gives power-law forgetting. λ is a continuous, content-driven cousin, for conditions instead of synapses.
- *Survival analysis with recurrent networks* (Martinsson's WTTE-RNN; Grob and others 2018) scores cut-off durations by the chance of having lasted so far. The cost X/ℓ + n ln ℓ is that classical idea. They need the events named. Here none is.
- *Proschan 1963:* a mixture of constant rates looks like a falling rate. This is why v > 0 may be found simply because people differ.
- *Adaptive Potts networks* (Treves and colleagues) are FB3's relatives and stay so.

**What I believe is new,** after a short search: cut off against run out as zones of one tilt, with no event marked (3.2); the renewal condition for a trained state (3.1); and a length that moves only in its own time, so that standing lengthens and waiting does not (3.3). Each is a small step from known mathematics.

## 7. Open

1. Do people come back after an interruption but not after having had enough, within minutes, and visibly in face, head and voice? If not, 3.2 is never taught. **This is the main doubt.**
2. All proofs take pools of two and a condition that is fast against its record. With five quantities and similar speeds I have no thresholds.
3. Does the correction for cuts reach the record, or only the read?
4. Can a length be learned from the other person's row and used in one's own? Under one law the rule is shared, but the two lengths are separate.

## Sources and reading

**Read in full:** the round's common instructions and brief; problem-core-operation.md; FB1; FB3; the three critiques of round FB; Reports 153 and 152. **In part:** brief.md (Goal, Principles, foundations section), and research/seamless-interaction.md (the lines on sessions, order and lengths). **Not read:** FB4, FB5 and FB6 except through the critics; FA1 and FA5 except through FB1, FB3 and the critics.

**Papers, seen only as search summaries and extracts, none in full:** [Tallec and Ollivier 2018](https://arxiv.org/abs/1804.11188); [Fusi, Drew and Abbott 2005](https://pure.psu.edu/en/publications/cascade-models-of-synaptically-stored-memories/); [Martinsson 2017, WTTE-RNN](https://publications.lib.chalmers.se/records/fulltext/253611/253611.pdf); [Grob and others 2018](https://arxiv.org/abs/1807.04098); Proschan 1963, through papers that cite it. The Potts work is taken from FB3 and CCFB1. The estimate of a constant rate is textbook knowledge, from memory.

No code, experiments or simulations were written or run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
