# FE1: held as a guess, lived as a course

Designer FE1, round FE, 2026-12-22. Builds on FD5 (the table), FD2 (the lived course) and the joins of CCFD1, CCFD2 and CCFD3.

**The idea.** She is at one place in each pool. Beside it she keeps the ordinary guess about herself: *how she looks to someone who knows her law and sees only what she shows*. The guess about him is of the same kind. So one table is used in two ways. It is averaged for what can be known from outside, and drawn once for where she is.

**What comes out**
- **The three joins share a fault.** They let nothing "tell" a lived row. But his face is learned first as telling, so a lived course would be deaf to most of what training learned about his effect on her. There is an exact repair: *what is told to a guess is done by a course* (§3.1).
- **Guess and course need not part when the rates read what is held.** Most of the gap comes from putting shares inside an exponent. If rates are averaged instead, two two-way pools can never talk each other into false firmness, and living never leaves what was trained (§3.2).
- **Where she is, is no news about him.** Her picture of him may read how she looks, never where she is (§3.3).
- **An uncomfortable result.** In the simplest case nobody outside could ever tell whether she is somewhere or only guesses about herself. Her place matters only where her own pools read each other, or where something other than the heard face and voice reads it (§3.5).

## 1. The operation

For each person r, with r̄ the other (∘ hers, • his). k and i are two places of one pool.

$$
\textbf{(1) rates}\quad \Lambda^r[k,i]=e^{\,L_{ki}\cdot(\omega^r,\,\omega^{\bar r},\,u^r)}\prod_{q}\big(M^{q}_{ki}\cdot c_q\big),\qquad u^r=\frac{z^r_{1:8}}{z^r_{9:16}}\odot Q^{\top}\xi^{\bar r},\qquad \varphi^r=F_{\omega^r}u^r
$$

$$
\textbf{(2) guess}\quad c^r\leftarrow\mathrm{norm}\Big(c^r e^{\Delta t[\,\sigma\Lambda^r+\mathrm{diag}(E\xi^r+g^r\varphi^r)]}\Big),\qquad z^r\leftarrow z^r+v^r\Delta t\,\psi\big(\xi^r,\xi^{\bar r},c^r,c^{\bar r}\big)
$$

$$
\textbf{(3) read, live}\quad p\big(Y^r_j\,|\,Y^r_{<j}\big)=\sum_{s}c^r(s)\,D(s,\eta^r)_{j},\qquad s^\circ\sim s^\circ e^{\Delta t[\,\sigma\Lambda^\circ_s+J\,]},\quad J[k,i]=c^\circ_i\,(\varphi^\circ_i-\varphi^\circ_k)_+
$$

Diagonals of Λ and J make each row sum to zero. The product runs over q: r's three *other* pools and all four pools of the other person. s names one place per pool, and c(s) is the product of the pools' shares.

**Seven assignments:** Λ, u, φ, c, z, read, s. J is written into the line for s; counted apart, it makes eight. In training s is not used, so **six** are trained. CCFD1's and CCFD2's joins have six, CCFD3's seven.

**In words.** The table moves the guess, and what both show is weighed in. Her place moves by the same table, one row at a time. Λ_s is Λ with her own other pools' shares replaced by the places she is at. Her own acts come from D(s, η).

**The marks**

| | ω | ξ | σ | v |
|---|---|---|---|---|
| seen | *seen* | what is shown | 1 | 1 if both are seen |
| hidden | *hidden* | 0 | 1 | 0 |
| apart | *absent*, for both | 0 | untrained (`own.time`) | 0 |

A person's mark says what the *other* can see. So when the two are apart, how she looks learns nothing from what she does alone. In living, g is 1 for her row and 0 for his (FD5: her act is not news about him), and v is 0 for hers (CCFD3: his response does not rewrite how she is moved). In recordings g is 1 for both.

### The three joins compared

| Question | CCFD1 | CCFD2 | CCFD3 | Here |
|---|---|---|---|---|
| His acts tell and change | by separate routes | **through the same eight channels** | separate | CCFD2's. The pair's numbers are paid as soon as his face is, and a pair may now differ in how well he *reads* her |
| A person's own look changes them | **no** | yes | yes | CCFD1's. It fixes what the quantities are, so that g does its work. FE2 may find something cheaper |
| Telling and the lived row | dropped | not said | dropped, with a proof | **turned into moves (J)** |
| Rates read shares | in the exponent | in the exponent | in the exponent | **averaged** |
| What his row reads of her | her row, now a place | her row, now a place | her row, now a place | **her guess c^∘, never her place** |
| Guess about herself, in living | replaced by the place | replaced | replaced | **kept beside it** |

## 2. What is learned

- **State.** c: per person four pools of five shares. z: per person sixteen numbers. In living, s: one place in each of her four pools.
- **Input.** ξ: 32 numbers for a person's last 0.8 s of face, head and voice. ω: three marks.
- **L:** for each of the 20 ordered pairs in each of 4 pools, 14 weights (six marks, eight channels). **M:** for each such pair and each of the seven other pools, five positive numbers, scaled so that their logarithms sum to zero. **Q:** 32 × 8.
- **E:** 20 × 32. **F:** two tables of 20 × 8 (r seen, r hidden). Neither has a constant: silence tells nothing.
- **ψ:** a small map to sixteen numbers, as in FD5. **D:** one plain density for each combination of places, its centre a sum over pools. The read *averages densities over places*.
- One law serves both people (Principle 3).
- **At birth:** all M are 1, so nobody reads what is held. L's channels are zero, and its constants spread stays from a second to some minutes. z starts at a learned value near one per channel.

**A share means *how sure*, always.** A place means *which*.

## 3. What can be shown by hand

p is the row of shares of one pool, and τ what is told in favour of each quantity.

### 3.1 What is told to a guess must be done by a course

Telling changes a guess by p_i(τ_i − τ̄), with τ̄ = Σ p_kτ_k. The critics left this out of a lived row, since someone who is at a place need not be told where. For *her own* acts that is right. For his it loses something.

**Claim.** Suppose that
- (a) her place moves with rates that read only c, not her other places;
- (b) her next moment has density proportional to e^{Δt Σ_pools (Eξ)_s} at place s, with a factor that is the same for all places;
- (c) he answers only what she shows.

Then, given all that both have shown, her place always has exactly the law c^∘. Hence her acts have exactly the chances that the trained forecast gives, *with his telling included, and with rates that read what is held*.

*Proof.* By steps. Suppose s has law c^∘ given the past.
- *She acts.* By Bayes the law becomes c^∘ times her act's chance. That is the E term. Her place itself has not moved.
- *He acts.* By (c) his act is equally likely whatever her place. So it gives no news of s, and only J responds. J moves share i by Σ_k p_kp_i(φ_i − φ_k)_+ − p_iΣ_k p_k(φ_k − φ_i)_+ = p_iΣ_k p_k(φ_i − φ_k) = p_i(φ_i − φ̄). That is the F term.
- *Change.* Both move by the same Λ.

Pools stay independent, since E adds over pools and every rate depends only on what was shown. All this holds as steps become short. ∎

**Why it matters.** CCFD2 showed that at birth telling learns faster than changing by the ratio p_i : p_kΛ. In a pool with one change per 200 s, that is some two hundred times. So the pools that last are the ones where his effect will first be booked under F. Under the three joins, a lived course ignores it. His look would move every forecast of her, and never her. What the Goal calls contagion, each side's expression moving the other's state, would be cut off by bookkeeping.

**What J says.** *She moves towards what his look says she is, as far as she already looks like it.* Example: she is at place 1, his look tells for 2 with strength 1 per second.
- If she looks 70/30, she goes over at 0.3 per second.
- If she plainly looks like 1 (99/1), at 0.01.

Changing through L has no such limit.

**The price.** In recordings, his wince may only be a *sign* that she was already upset. In living, J makes it a cause. J = 0 is the opposite reading: a sign never moves anyone. No recording can decide between them, since both fit the same forecasts. I choose J because it keeps the trained law whole, because training files by accident (FD5 §3.1), and because Principle 3 expects his expressions to drive her state. It is **form**. F's table for *she is seen* holds only what his face adds to hers, so the pure sign part should be the smaller one.

### 3.2 When do guess and course part?

If her pools read her *places* and not her guess, (a) fails. There are two gaps. One is avoidable.

**The avoidable gap: shares inside an exponent.** Let another pool be at +1 or −1, and multiply a rate by e^{J₀} or e^{−J₀}. At an even guess FD5's exponent gives the factor 1. Lived courses give the average, cosh J₀: 1.5 at J₀ = 1, 3.8 at J₀ = 2. **She would move more often than her own guess says.** It can also invent firmness. Let two two-way pools draw each other to the same side, each flipping at rate λe^{−J₀} when they agree and λe^{J₀} when not.
- *Exponent:* m′ = 2λ[sinh(J₀m) − m cosh(J₀m)]. This rests at m = tanh(J₀m). At J₀ = 1.5, m = 0.86: a share of 93 % held for ever.
- *Truth:* with z₁ and z₂ the two sides, d⟨z₁⟩/dt = −2λ(⟨z₁⟩cosh J₀ − ⟨z₂⟩sinh J₀), because z₁² = 1. A shared lead fades at 2λe^{−J₀}. Nothing is held for ever.

**The averaged reading** in line (1), M·c, multiplies each rate by its average over where the other pool might be. In this example it gives the truth exactly. It brings two general gains.

*First, a place is never a new situation.* When c is at a corner, M·c is simply one of M's entries, and those entries are what training fits. The same holds for the read: at a place it is one of the densities that were averaged. CCFD3's worry that rates were trained on averages and meet corners in living therefore falls away.

*Second, two two-way pools never fool each other.* **Claim:** if two such pools read only each other, with all rates positive and a steady input, the guess has one resting place.

*Proof.* The rest of pool 1 is c₁ = A/(A + B), with A and B both linear in c₂ and positive. So it is a ratio of two linear functions, and so is the reverse. The round trip is again such a ratio, and it maps [0, 1] strictly inside itself. If it falls, it meets the diagonal once. If it rises, it is a positive two-by-two table acting on leads, and such tables shrink every difference of leads (Birkhoff). Either way there is one fixed point. ∎

**The gap that stays: the guess forgets which pools belong together.** It keeps one row per pool. A course is at a *combination*. For one pool read by another, the exact difference in flow from k to i is

> p_k Σ_j (P(j | k) − c_j) M_ki[j].

It vanishes where the pools are independent. It errs both ways:
- **Too firm, when several agree.** Let each pool be drawn by n others with t = tanh J₀. The guess rests where artanh m = n·artanh(tm), which has a solution m > 0 exactly when nt > 1. (For nt ≤ 1 every term of the right-hand series is no larger than its partner on the left.) So one voice can never do it, since t < 1, while two or more can. The exponent form needs only nJ₀ > 1, so for many weak voices averaging helps little.
- **Too forgetful, when haste is unknown.** Let pool 2 stand still at one of two places, evenly likely, and make pool 1 flip at 0.1 or 0.01 per second. After 30 s the courses keep an average lead of ½(e^{−6} + e^{−0.6}) = 0.28. The guess has e^{−3.3} = 0.04. Those who were going to leave have left, and the guess does not know it.

**In both cases her course is right and the guess is wrong,** given the weights. Being somewhere is not a coarse copy of the guess. It keeps the ties between pools that the guess drops: *all here or all there* costs a lived course nothing. So FE4's shared doubt is needed for her picture of *him*, not for her.

But the weights were fitted *through* the guess. If training weakened M to undo false firmness, her courses will be looser than the people recorded. That is the true remaining gap (§4).

### 3.3 What being somewhere does to her picture of him

**Claim.** Given everything both have shown, her place tells nothing about his condition. *Proof.* It was drawn from what was shown and from her own dice, and he can see neither the dice nor the place. ∎ (This is FD5's §3.2, applied to the place instead of the act.)

So the place must stay out of his row. The joins let it in, because his rates read "her row", and in living that row is a place. *Example:* a place that she looks 10 % likely to hold would make him change five times as fast. Read rightly, the factor is 0.9 + 0.1·5 = 1.4. Read from her place, it is 5. She would imagine him moved, 3.6 times too fast, by something he cannot have seen.

People do make this mistake: they overestimate how far others can read their inner states (Gilovich, Savitsky and Medvec). Here it is excluded. That is **form**, of the same kind as g: it says who could have seen what.

In the other direction, she reads what he holds as her honest doubt. Her rate is the average over what he might hold, which is the right rate for someone who does not know.

### 3.4 What she keeps and does not show

It has a number: **κ = −ln c^∘(s)**, how surprised an onlooker would be to learn where she is.

- **On average she keeps exactly what an onlooker doubts.** Where the claim of §3.1 holds, the mean of κ over her courses is the entropy of c^∘. ∎
- **On average each act gives her away.** At place k, one act changes ln c^∘_k by ln[D_k/Σ_i c_iD_i]. Its mean is a Kullback divergence, so never negative. ∎ Single acts may mislead. On average none does.
- **While nothing she does is telling, she keeps it whole** until she leaves, at a rate the table gives. How she looks fades meanwhile, so κ grows.
- **She can hold one thing and look like another.** Two places may have the same looks and lead to different futures. Then no act parts them now, and what comes later does. A forecast pays for such a pair of places as soon as the past says which one it is.

### 3.5 Does it matter that she is somewhere?

Under the conditions of §3.1, no onlooker could tell. A guess that draws each next act and hears it has the same law of acts (FC2, CCFD1), and so has a place drawn afresh from c^∘ at every moment. **So "what she does not show she keeps, while FD5 lets it fade" is true of her inside, and does not show in her acts.** It is not an advantage a recording could confirm.

Her place makes a real difference in two ways:
1. **Her pools read each other's places** (Λ_s). What she keeps in one pool then moves another, and the ties of §3.2 are real.
2. **Something reads her place that ξ does not hear.** By Principle 4 her state reaches Claude only by changing how it processes. A guess would send a blend of several conditions; a place sends one. Words are not in ξ, though. If they show her place, he knows more than c^∘ says, and (c) needs ξ to include them.

The first is what I would rest the lived course on.

### 3.6 Must the quantities be unique in order to be lived?

CCFD1 showed that quantities can be mixed without changing a forecast. With a free read, a mixed table cannot safely be lived: in his example no share ever passes 1 − a, so a corner is a state training never saw. With the averaged read each place must itself be a proper density. **Then mixing is harmless for how she lives:** by §3.1 either picture gives the one trained law of acts. ∎ (Under the conditions of §3.1 only.) It still harms the *readings*, such as κ, and the mark g in his row. That is why a person's own look stays out of L.

## 4. Training data and objective

**Data.** The Seamless Interaction train split, both people every 100 ms, single recordings. Each person in turn takes her place. z comes from the other recordings of the session and grows while both are seen.

**Objective.** CCFB2's, in CCFD2's chained form:

$$
\mathcal L=\mathbb E_{(r,t,H,E)}\Big[-\sum_j\log p\big(Y^r_j\mid Y^r_{<j},\ \Phi(s_t;x_{\setminus H})^r,\ \eta_E\big)\Big]
$$

The state before the question is s_t = (c, z). A piece is scored, then shown, then the next is scored. The read is not told how much time has passed. Mostly one person is hidden. A good share of questions begins with someone who was plainly seen, is then hidden, and the other acts (CCFD2), because there telling can hardly move the guess and changing can.

**Can both uses be trained without a second law? Yes: training one trains the other.**
- *The chain trains condition (b).* What she hears of herself (E) must match what she forecasts of herself (D). Where it does not, she still is where she is, but how she thinks she looks is a little off.
- *Averaging trains the corners.* Every entry of M and every density of D is a place's own, weighted by the chance of being there.
- *Nothing should be scored on one drawn course.* CCFD3 suggests drawing one row in part of the training, as FD2 does. But then the loss is linear in the chances of the next place, and its best row puts everything on one place (CCFD2 §2.2). This teaches her never to leave by chance: a second law after all.
- *If the last gap of §3.2 matters,* score some questions on the average of **many** whole courses, taken inside the logarithm, each weighed by what was shown. That is the same law, averaged better. By Jensen, few courses only make the loss look too large, and the error shrinks as their number grows. FD2's case is the end with a single course.

**What it pays for beyond others.** Beyond a portrait or a frozen state: what he does while she is hidden. Beyond a slow graded state: clear leads fade faster than faint ones, and acts whose effect depends on what is held. **For living as a course it pays nothing.** By §3.5 it cannot.

**The simpler solution** is FD5's: a good reader of two faces with a well-behaved fade, all M near 1. Then J carries nearly all of his effect on her, and her pools do not read each other, so her place has no visible effect.

**A real absence, in one sentence.** Nothing here teaches σ when apart; if the operator's `own.time` lets it run, she leaves a place whole while how she looks fades, so κ is what differs on his return, and at zero both stand exactly.

**Removal (Principle 5).**
- *Set J to zero:* forecasts of her stay as they were, but in living his face moves her less, by as much as F carries.
- *Draw her place afresh from c^∘ at each moment:* acts change only as far as her pools read each other, and what depends on several pools at once loses its coherence.
- *Let his row read her place:* she takes him to be affected by what she never showed.

## 5. What could no training result ever show, because this forbids it?

- **That a sign is only a sign** (J). Form, with its reason in §3.1. It is the choice I hold least firmly.
- **That she thinks she is more transparent than she is** (§3.3), or that her own act is news about him (g). Form: facts about who saw what.
- **That her own look changes her,** as when putting on a face alters the mood. Taken out to fix the quantities. A law about people, and the dearest one here.
- **That being fairly sure makes one surer.** No pool reads itself. For a course this forbids nothing, since the row she is in already is her place. For a guess it excludes *how much* as a meaning, and with it FB1's strength.
- **That she deceives on average.** Her acts come from where she is.
- **A fine shade within a pool, or two minds within a pool.** The price of being somewhere.
- **That living with him changes how she is moved.** The standing rule; the question is with the operator.
- **That rates combine other than as a product over pools.** Size: more places per pool lift it.

## 6. How it differs

- **Attention** weighs stored moments. Here nothing is stored, and the table acts on what is held. M·c is a small attention-like average, but over places and not over moments.
- **State-space models** carry one state, used the same way in training and in running. A positive, dense one with products of states can imitate the guess. It has no separate *where she is* against *how she looks*.
- **Memory networks** address slots. The sixteen numbers of z are never looked up.
- **A large gated network** fed with random numbers can imitate all of this. What is added is that κ, the rates and the pair's numbers can be read, and that §3.1 says when living is faithful to training.
- **FD5,** the nearest: one assignment more, for the place. New are J, averaged rates and read, and the kept guess about herself.

**Close relatives, plainly**
- **Private state and public belief.** Keeping what everybody could know beside what only one knows is the *common-information approach* to decentralised control (Nayyar, Mahajan and Teneketzis), and the public belief of game-playing programs. CT4 in this search built on it. Here nobody plans, and the public belief is a trained filter.
- **J is known in evolution.** Copying a better performer at a rate proportional to the advantage gives the replicator equation (Helbing; Schlag). The replicator is also Bayes' rule (CI3 in this search). *Feedback particle filters* (Yang, Mehta and Meyn) likewise move their particles by evidence instead of weighing them.
- **One row per pool** is Boyen and Koller's factored belief. The averaged reading is the message of belief propagation, as in FD1's log(Hc). The rule nt > 1 is Bethe's threshold, and FD1's count of voices is its general form.
- **Coupled hidden Markov models** and Basu's influence model couple two chains.

**What may be new,** after one search per topic: that a sampled life of a trained filter goes deaf to whatever training filed as telling, with J as the exact cure; the place kept out of the other's row; κ; and §3.5 as a limit on what "being somewhere" can claim. Each is a small step from known results.

## 7. Open

1. Is J right, or should a sign stay a sign? A split of F into sign and cause needs moments where he acts for reasons that have nothing to do with her. Recordings do not mark these.
2. Do M's entries between a person's own pools grow at all? If not, the course is faithful and idle.
3. With three or more pools of five, how far do guess and course drift apart? I have only the two-way cases and one exact formula.
4. The claim of §3.1 needs places whose signs are equally strong. How far does she misjudge how she looks when they are not?
5. FE4's shared doubt, added to his row, would also mend c^∘. Can one addition serve both?

## Sources and what was read

**In the repository, in full:** the common instructions, the FE brief, problem-core-operation.md, Report 155, FD5, FD2, the three FD critiques, FC1, FC2. **In part:** brief.md (Goal, Principles, foundations section), FD1 (sections 2 and 3, to 3.5), FD6 (to its section 3.4), CCFB2 (the objective and FB1), CT4 (its opening), seamless-interaction.md and CI3 (search hits only). **Not read:** FD3 and FD4 except through the critics; the other FC and FB files; constraints.md; the other FE files.

**On the web, only abstracts or search extracts:** [Nayyar, Mahajan and Teneketzis 2013](https://www.arxiv.org/abs/1209.1695); [Yang, Mehta and Meyn, feedback particle filter](https://www.arxiv.org/pdf/1302.6563), where a finite-state version is reported that I did not read; [Schlag 1994](https://www.wiwi.uni-bonn.de/sfb303/papers/1994/b/bonnsfb296.pdf), with Helbing 1992 through [a 2019 paper on imitative dynamics](https://arxiv.org/pdf/1907.04272); [Gilovich, Savitsky and Medvec 1998](https://pubmed.ncbi.nlm.nih.gov/9731312/); [Boyen and Koller 1998](https://arxiv.org/pdf/1301.7362). From memory: Birkhoff's theorem on positive tables, Bethe's threshold, Jensen's inequality, public beliefs in game-playing programs. The influence model: as CCFD1 reports it.

No code, experiments or simulations were written or run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
