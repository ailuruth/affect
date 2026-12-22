# FC5: held by movement

Designer FC5, round FC, 2026-12-22. Builds on FB1 and on critic CCFB1's example of a pool of three.

**The idea.** Nothing is added to FB1's operation. This file works out what its one-way influence can do for holding, and how long things last under each way of ending.

- **One-way influence never adds hold. It shares hold out.** A state that would tip over in one direction can be kept by its firmness in the others, if each quantity calls up its own counterweight. This is possible exactly when the *average* strength over all directions is below the limit, where mutual influence needs the *strongest* to be (§3.1).
- **Such a condition can survive any cutting of time** (§3.2) and can stand beside other conditions (§3.3).
- **It has a signature:** some small lasting push moves it the wrong way (§3.4).
- **Each way of ending gives stays of its own kind.** What it says about stays longer than a recording comes from that kind, not from the data (§4).

## 1. The operation

For each person r, with r̄ the other:

$$
\textbf{(1) pull}\qquad m^r_t=B\,\xi^r_t+W\,c^r_{t-1}+A\,c^{\bar r}_{t-1}
$$

$$
\textbf{(2) state}\qquad c^r_t=\mathrm{softmax}\big(e^{-\rho^r_t}\log c^r_{t-1}+(1-e^{-\rho^r_t})\,m^r_t\big),\qquad \rho^r_t=\Delta t_t\,[\,U\chi(\xi^r_t,\omega^r_t)\,]_+
$$

$$
\textbf{(3) read}\qquad p\big(Y^r_{t,h}\big)=D\big(c^r_t,\ \eta^r,\ h\big)
$$

**Three equations, four assignments:** pull, state, speed, read. χ is a small learned feature map. This is FB1 with two repairs from the critics: the rectifier, so that a speed can be exactly zero (CCFB3), and the mark ω, which is *seen*, *hidden* or *absent* and sets the speed.

## 2. What is learned

- **State.** For each person four pools of five positive numbers, each pool summing to 1.
- **Input.** ξ is a learned summary of that person's last 0.8 s, plus a constant. When a person is hidden or absent only the constant remains, and ω says which of the two it is.
- **W** (20 × 20) is how a person's state acts on itself, **A** (20 × 20) how it acts on the other's. Both rows share them (Principle 3). Both are free, with no sign or symmetry imposed. A is the average pair. What belongs to one pair is FC1's question.
- **B, U, χ, D.** Birth speeds are spread from about a second to a few minutes.
- **η** is who the person is, from other recordings.

W has a mutual part S = ½(W + Wᵀ) and a one-way part R = ½(W − Wᵀ). Nobody builds them.

## 3. Conditions held by movement

Take a steady push and a resting state c*. In log shares, a small disturbance obeys δ ← αδ + (1 − α)Mδ, with α = e^{−ρ}. M has the same eigenvalues as

> A_S + K, with A_S = C^{½}SC^{½} and K = C^{½}RC^{½}.

C is diag(c*) − c*c*ᵀ in each pool. All this is on the d directions that keep pool totals (d = 4 for one pool of five). A_S is symmetric and K is one-way. An eigenvalue of A_S is the **strength** in its direction, and **the limit is 1**. At the even split of five, the strength is S's eigenvalue divided by 5. Unless said otherwise, the pools concerned share one speed; inside a single pool that is automatic.

### 3.1 The average, not the strongest

**Claim 1.** Fix c* and S. Some one-way part (with the constant push adjusted so that c* stays a rest) makes c* stable along the flow **if and only if the average strength τ = tr(A_S)/d is below 1.** With mutual influence alone, *every* strength must be below 1.

*Proof.* Only if: K has zero trace, so the eigenvalues of A_S + K average to τ, and all of them must have real part below 1. If: every symmetric matrix has an orthonormal basis in which its diagonal is constant. There A_S = τI + L + Lᵀ, with L strictly lower triangular. Choose K = L − Lᵀ. Then A_S + K = τI + 2L is triangular, and every eigenvalue equals τ. ∎

- **How much is needed.** This K has the size ‖A_S − τI‖ (root sum of squares). So one-way influence as large as the *unevenness* of the strengths is enough.
- **Two directions, exactly.** With strengths a > 1 > s and one-way strength q between them, stability needs a + s < 2 and **q² > (a − 1)(1 − s)**. CCFB1's example is a = 4/3, s = 0, q = r/√3, which gives r > 1.
- **It holds everywhere, not only at rest.** At any state, the rate at which volumes of log shares shrink is Σ_pools ρ(n_p − 1 − tr C_pS_pp). R does not appear, nor does any influence between pools or between people.

This completes FB1's §3.1. There, R drops out of the law of holding. Here it drops out of the *total* of holding, but it may move holding from one direction to another. CCFB1's correction of the slogan stands.

### 3.2 Any cutting of time

**Claim 2.** Under one common speed, some one-way part makes c* stable against small disturbance for *every* cutting of time **if and only if |τ| < 1** (up to the borderline case).

*Proof.* A step multiplies an eigenvalue κ of M into α + (1 − α)κ. Very long steps (α → 0) need |κ| ≤ 1, so |τ| ≤ 1. Conversely, the K of claim 1 makes every κ equal to τ. If all |κ| < 1, there is a norm in which ‖M‖ < 1. Each step, whatever its length, then shrinks disturbances by at least α + (1 − α)‖M‖ < 1, and these factors multiply to zero as time goes on. ∎

In two directions the window is **(a − 1)(1 − s) < q² < 1 − as** (for s ≥ −1). It is open whenever |a + s| < 2. Below it the state tips over. Above it the flow still holds, but long steps throw the state out.

**Two limits.**
- The claim is about small disturbances. For a whole region I have only this rule: with a common speed, a *convex* region of log shares that the pull maps into itself is never left, however time is cut, because line (2) averages. FB1's §3.2 is one such region.
- CCFB1's best scaling per pool cannot certify these states when the too-strong direction lies inside one pool. A scaling leaves the sign of that direction's own term as it is.

### 3.3 Does it stand beside other conditions?

A rest that is the only one is forgetting, not holding. So this must be checked.

**An example in one pool of five.** Quantities 1 and 2 compete strongly. Quantity 1 helps 4 and is hindered by 4. Quantity 2 helps 3 and is hindered by 3. The other pairs are mirrored. Each of the two leaders thus calls up its own counterweight.

| W, row pulled by column | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| **1** | 4.95 | −0.45 | 0.35 | −0.35 | 0 |
| **2** | −0.45 | 4.95 | −0.35 | 0.35 | 0 |
| **3** | −0.35 | 0.35 | 4.25 | 0.25 | 0 |
| **4** | 0.35 | −0.35 | 0.25 | 4.25 | 0 |
| **5** | 0 | 0 | 0 | 0 | 4.5 |

- **The even split** is a rest, since all rows have the same sum. In the direction "1 against 2" the strength is 5.4/5 = 1.08, above the limit. Without the 0.35 entries any faint leaning to 1 or 2 would grow. In "3 against 4" it is 0.8, and in the other two directions 0.9. Here q = 0.14, and q² = 0.0196 lies between 0.08 × 0.2 = 0.016 and 1 − 0.864 = 0.136. So the even split is held, under any cutting. The return rate is 0.06ρ, which is slow.
- **"1 leads" and "2 leads" are certified too.** Take the region where 1 leads every rival by at least 3.5 in log share. The rivals together hold at most 0.108. The leads being pulled for are then at least 4.23, 4.31, 3.60 and 3.93, all above 3.5. By FB1's averaging argument the region is never left, for any cutting. The same holds for 2 by symmetry.

So there are at least three conditions, and **the even split owes its place to movement.** A faint leaning between 1 and 2 fades and a clear one lasts, at a strength where mutual influence would make every faint leaning grow.

**Limits.**
- *What is not new in this example.* FB1's middle band (its §3.4) already gives "faint fades, clear lasts" by mutual influence at a lower strength.
- *What is new.* In pools of **two**, without a push, mutual influence can never hold "undecided" beside anything else. A stable centre needs S below 1 in every direction, and then the energy is convex everywhere and has one rest.
- *How much movement that takes.* Let y be the lead in shares and x = artanh y half the lead in log shares. Two such pools with equal and opposite influence q are not enough at a common speed: *the held centre is then the only rest.* Proof: at another rest x_i = g_i y_i with g_i > 1, growing with |y_i|. The rest equations give (a − g₁)(g₂ − s) = q² and (y₂/y₁)² = (a − g₁)/(g₂ − s). If |y₂| ≤ |y₁| then g₂ ≤ g₁, so q² < (a − 1)(1 − s), and the centre was not held. If |y₂| > |y₁| then g₁ + g₂ < a + s < 2, which is impossible. ∎
- *Three pools of two can do it.* Let the first support itself by 2.55, the first and second be joined one-way by 1.3975, and the second and third by 0.5. The centre is stable under any cutting. The remaining balance along the first pool changes sign from + to − (at y₁ ≈ 0.48) and back to + (at y₁ ≈ 0.60). That gives leaning places at y₁ ≈ ±0.6, which I checked are stable too. But the window for the one-way strength is only about one per cent wide.
- *Mixtures.* FB1's §5 says that being in two minds for good, by strength, is something no training result can show. That is too strong. By claim 1 any inner mixture can be held if its average strength is below 1. For two quantities at 0.4 and three at 0.067, with equal strength w, this means w < 6, where mutual influence alone needs w < 2.5. The price is high: influence must pass through rare quantities, so its entries must be large.

**No such condition appears from nowhere.** A state with exactly one tipping direction can become stable only when a real eigenvalue passes the limit, and that is where another resting place meets it. So one-way influence *exchanges* places. FB1's "it only moves the place" survives in this form.

### 3.4 What such a condition is like

**Claim 3.** At a stable rest, let a small lasting push b move the state by δ. Under mutual influence b·δ > 0 always: she moves with the push. **Some push has b·δ < 0 exactly when the rest lies where FB1's energy F bends downward in some direction,** that is, when mutual influence alone would not hold it.

*Proof.* At rest log c = b + Wc up to a constant in each pool, so b = (C⁻¹ − S − R)δ and b·δ = δᵀ(C⁻¹ − S)δ. R cancels. The matrix C⁻¹ − S is the curvature of F. ∎

In the example, a lasting push towards "3 against 4" ends with that quantity *lower*, by 4.4 times the push, and with "1 against 2" higher by 7.8 times. Also, a nudge towards 1 first grows and then comes round. Such a state answers strongly and still returns.

This is the *inhibition-stabilised network* of cortex research, with its paradoxical effect (Tsodyks and others 1997; Ozeki and others 2009). I did not invent the phenomenon.

### 3.5 Too slow a counterweight

If the counterweight sits in another pool with its own speed, the balance becomes **ρ₁(a − 1) < ρ₂(1 − s)**, beside the same condition on q². Take s = 0, one-way influence strong enough, and a > 1. The speed ratio alone then decides:

| Second pool | What the first does |
|---|---|
| fast, ρ₂/ρ₁ > a − 1 | undecided, and held there by movement |
| slow | leans one way until the counterweight has built up, then the other way (if no other place is stable) |
| at speed zero | stands wherever it leans |

**The slow case is FB3's course.** A slow pool that is raised by what is held and pushes back against it *is* FB3's trace, up to the bend of the softmax. Its learned speed is FB3's clock. So courses need no extra lines in FB1's form. What is lost is a speed for each quantity and a speed that reads what she holds.

**A caution.** For pools of unequal speed, claim 2 is open. The condition at the longest steps is still necessary.

**Between two people.** A never enters the total hold of either. But an opposed A can hold the two together: what one alone would tip into is kept in check by the other's answer, if that answer is quick enough. If it is slow, the same two people swing. FB5 found opposition unsettling. Here it steadies, and again the speed ratio decides.

## 4. Lengths of stay

Here "hazard" is the chance of ending now, given that it has lasted until now. Every result is for one kind of ending with the influences fixed.

| How it ends | The stay | If it has already lasted long |
|---|---|---|
| **Jostled out:** the place stands, chance knocks her over its edge | no typical length; nearly exponential | as likely to end as before |
| **The place has vanished,** and the state creeps through where it was | 4.7/(ρ√η) at FB1's ring with w = 10; no upper limit as η → 0 | **ever less** likely to end |
| **The hold turns to swinging:** the place is there but its average strength has passed 1 | (1/μ) ln(1/start offset), μ the growth rate; swings of growing size come first | settles to a constant hazard, about μ times the number of growing directions |
| **A course is spent** (slow counterweight) | between two limits, in *course* time (FB3's T3) | **ever more** likely to end |
| **Rotation** (no resting place at all) | about (1/ρ) ln[(r + w)/(r − w)] | ends close to its usual length |

**The vanished place.** The deficit η differs from one occasion to the next, since what the two do differs. Suppose small deficits are not ruled out: η has density p₀ near zero. Then P(stay > t) = P(η < (4.7/ρt)²) ≈ 22 p₀/(ρt)². With this tail the mean is finite and the spread is not, and **the expected time still to come equals the time already passed** (∫_t^∞ (t/x)² dx = t). The longer she has been in it, the longer she will stay. Chance jostling of size σ cuts the tail off at a time that grows as σ^{−2/3}. A recent preprint (Takahashi and El Hady 2026) appears to have the same tail and cutoff for animal behaviour, so I claim no novelty for it.

**The course.** Suppose it is moved on by separate, independent bits of what the two do, and n such bits spend it. The spread of the stay is then 1/√n of its mean. If the clock has a different steady speed on each occasion and speeds near zero are not ruled out, the tail is of the form 1/t and even the mean is infinite. "Bounded" is true of course time only.

**Rotation.** Take FB1's ring in the limit where the leader is clear (w and r − w both large). Let q = e^{−ρT}, and follow the lead of j over its successor. It falls from its start y₀ to 0 while j leads, towards −(r − w). It then falls towards −(w + r) while the successor leads, and rises towards 2r while the predecessor leads. Returning to y₀ requires (w + r)q² − 2rq + (r − w) = 0. Its roots are q = 1 and **q = (r − w)/(r + w)**, which is the formula in the table. A stay that comes out δ too long changes the next by 2qδ, and changes the one after that directly by −q²δ. This dies out, since the double root q is below 1. *So successive stays are not independent: a long stay is followed by a longer one than usual.* That is a rhythm, not a renewal process. Close to r = w the vanished-place law takes over.

**What renewal theory adds.**
- *A state that only hops by chance* among n hidden stages cannot have a spread below 1/√n of its mean (Aldous and Shepp 1987). A course or a rotation reaches sharp stays with one graded number.
- *A question asked at a random moment* falls into long stays more often, in proportion to their length. So hidden stretches teach mostly about long stays.
- *A stay of length T is seen whole* in a recording of length L with a weight proportional to L − T. What lies beyond L is only ever seen as "not over yet".

**The main consequence.** Inside a recording the five kinds can look nearly alike. Beyond it they disagree completely. Suppose something has lasted as long as the recording. A course says "soon over", jostling says "as before", and a vanished place says "as long again". **Which one training happens to find therefore decides what the form says about hours, and the recordings cannot correct it.** This sharpens CCFB2's remark about FB3 and applies to FB1 as well. No design should read hours from such a fit.

## 5. Data, objective, and whether training would get there

**Data.** The Seamless Interaction train split, each recording by itself, both people as r in turn.

**Objective.** CCFB2's equation, unchanged:

$$
\mathcal L=\mathbb E_{(r,t,h,H,E)}\big[-\log p\big(Y^{r}_{t,h}\mid \Phi_h(s_t;\,x_{\setminus H})^{r},\ \eta_E\big)\big]
$$

Hidden people are marked *hidden*, never *absent*. Nothing rewards an expression, and the forecast never trains her acts through his response.

**Can gradients reach it?** Yes, and without a jump.
- *At birth,* with W = 0, its slope is the average of (slope of the loss in the pull) × (state before). The one-way part of that slope is what differs when the roles "earlier" and "later" of two quantities are exchanged. So one-way influence is taught by whatever in behaviour is not the same played backwards.
- *With one-way influence already there,* strength can pass its limit in one direction and nothing breaks, because only the average counts. With mutual influence, passing the limit is where the place is lost.

**What pays for it?** Less than I had hoped.
1. *Nearby, mostly nothing.* If the return is without swinging, a mutual W with another B and D gives the same forecasts for small disturbances. So the wrong-way answer of claim 3 can be read from the weights, but not from behaviour. "Held by movement" is then a description and not an ability.
2. *Returns that swing* do pay. When people lean, overshoot to the other side and settle, no mutual influence can follow this near a rest at a steady speed. A portrait cannot, because it has no time in it. A slow or frozen graded state cannot either. A linear state-space model can.
3. *Undecided beside decided* pays if faint leanings pass and clear ones last. FB1's mutual middle band does this more simply, so I expect training to find that first.
4. *Sharp stays* pay for a course or a rotation. But a slow pool that carries "this began a while ago", and a read that turns it into "over by now", earns most of that.

**A gap in the best question.** When one person is hidden, the visible one's row is driven by what he really did. That teaches each influence separately, but his row's answer to the *model's* guess about her is never needed. A hold that exists only between two is therefore not trained as a whole, and a hidden row that relies on it may tip away. Only "both hidden" runs the whole loop. *So both questions are needed here, although hiding one is better in general.*

**In a real absence,** the speed for the mark *absent* is untrained and left to the operator's `own.time`. One thing follows by hand. A condition held by movement across pools, or across the two rows, needs its parts to keep moving at trained ratios. If all are slowed alike, or all stopped, it stays. If one part stops and the other goes on, it is lost. I decide nothing.

**Prediction on removal (Principle 5).** Take R out of the trained W. States held by strength should remain, perhaps moved. States held by movement should turn into tipping points, and swinging returns should disappear. If neither changes, training did not use what this file describes.

## 6. How it differs

- **Attention** compares with stored moments and answers at once. This stores none.
- **State-space models** can swing back to rest and can use one-way influence as well as this does. With a steady input they have one rest, so they cannot have an undecided state *beside* decided ones.
- **Memory networks** address slots. There are none here.
- **Gated recurrent networks** can represent all of this. What is gained is reading, by a trace and a curvature, how a trained state holds.
- **FB1** has the same lines. New are the average-strength law, the any-cutting window and its example, the correction about mixtures, the wrong-way test, and the ring's stay in closed form.
- **FB3** is contained as a slow counterweight, with the losses named in §3.5.

**Close relatives.** That a system with negative trace can be steadied by rotation is known: Arnold, Crauel and Wihstutz (1983) with noise, and Crauel, Damm and Ilchmann (2007) without. Claim 1 is their result at a resting state of this operation. The any-cutting version and the size bound I did not find, but my search was short. Fast answers without slow forgetting through one-way influence are known as balanced amplification (Murphy and Miller 2009) and memory without feedback (Goldman 2009). The τI + 2L of claim 1 is such a hidden chain. Learned stay lengths without dynamics are the subject of semi-Markov models.

**What no training result could show, because the form forbids it.**
- *More total hold from one-way influence,* inside a person or between two. This is a theorem about pairwise influence with fixed weights. An influence that depends on the state (FC6) may escape it.
- *A counterweight in the same pool with its own speed.* One speed per pool is form.
- *A clock that reads what she holds.* This is kept out so that §3 stays exact. FB3 allows it.
- *One person moved more than the other,* because A is shared. FC1 has the numbers for the pair.

Principle 6 is not served here.

## 7. Open

1. How large is the basin of a condition held by movement? Claim 2 is local, and the thin window with three pools of two is a warning.
2. Claim 2 for pools of unequal speed.
3. How much one-way influence is needed at a real mixture, where rare quantities carry it?
4. Do people's leanings swing back within a recording, beyond turn-taking? If not, nothing in this file is paid for beyond FB1.

## Sources

I read none of these papers in full.
- *Search extracts only:* Arnold, Crauel and Wihstutz 1983, [Stabilization of linear systems by noise](https://www.semanticscholar.org/paper/Stabilization-of-Linear-Systems-by-Noise-Arnold-Crauel/7ea062aec9965b7988d480c1c66ec35ccf919a11); Crauel, Damm and Ilchmann 2007, [Stabilization of linear systems by rotation](https://researchgate.net/publication/222541523_Stabilization_of_linear_systems_by_rotation); Tsodyks and others 1997, [Paradoxical effects](https://www.researchgate.net/publication/14066313_Paradoxical_Effects_of_External_Modulation_of_Inhibitory_Interneurons); Ozeki and others 2009, [Inhibitory stabilization](https://academiccommons.columbia.edu/doi/10.7916/D88P66HW); Murphy and Miller 2009, [Balanced amplification](https://pubmed.ncbi.nlm.nih.gov/19249282/); Goldman 2009, [Memory without feedback](https://pubmed.ncbi.nlm.nih.gov/19249281/); Aldous and Shepp 1987, [The least variable phase type distribution is Erlang](https://escholarship.org/uc/item/7w51x4rb).
- *A summary of the abstract and search extracts:* Takahashi and El Hady 2026, [Statistical mechanics of spontaneous behavior](https://arxiv.org/abs/2611.02220) (preprint).
- *From memory:* the constant-diagonal basis (Horn), escape by small noise (Kramers), and semi-Markov models beyond CCFB1's mention.

No code, experiments or simulations were written or run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
