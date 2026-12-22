# FG3: mutual support

Designer FG3, round FG, 2026-12-22. New field: structures that hold themselves up (arches, reefs, plant cover on dry ground). Algebra is by hand. Numbers marked *example* illustrate a formula and are not evidence.

**The idea.** A stone in an arch stays up because of where the other stones *are*, not because of how sure anyone is of them. The operation multiplies *averages* over the other parts. That lets parts support each other, but it also lets a guess support itself. I take the average *of the product* instead. For this, the four pools of one person share one table of doubt: how sure she is of each whole arrangement of places.

**What comes out**
- **Parts that agree last longer, and the guess stays honest.** With steady input and the partner's guess held fixed, a person's table has one rest, whatever the support (§3.2).
- **Her life has exactly the law that was scored,** also when pools show in the same aspect of a look (§3.1).
- **It gives way all at once.** In the example a structure stands for minutes. Once half of it is gone, about seven seconds decide (§3.3).
- **An order of rebuilding that is not the fall run backwards needs support that is not returned equally** (§3.4).
- **Long lasting can be learned from short events.** This is the main new use, and also a risk (§3.5).
- **Price:** 624 free numbers of state per person in place of 16. The lines get no longer, and there are no new weights.
- **Open wound:** between two people nobody sees, the old false firmness remains and can be worse (§3.6).

The tool is old: it is exact filtering of coupled chains. What I claim is that this is the right place to stop approximating, and what follows from it.

## 1. The operation

Now s = (s₁, …, s₄) is one place in each pool of a person, and c^r(s) is one share for each such arrangement. s′ is s with one part p moved from place k to place i.

$$
\textbf{(1)}\quad u^r=g^r\odot Q^{\top}\xi^{\bar r},\qquad \Lambda^r[s,s']=e^{\,\ell_{ki}+L_{ki}\cdot u^r}\sum_{\bar s}c^{\bar r}(\bar s)\prod_{q}M^{q}_{ki}\big[(s,\bar s)_q\big]
$$

$$
\textbf{(2)}\quad c^r\leftarrow\mathrm{norm}\Big(c^r e^{\Delta t[\,\sigma\Lambda^r+h^r\mathrm{diag}(Fu^r)]}\odot D^r(y^r\,|\,y^r_-)\Big),\qquad z^r\leftarrow z^r+v^r\Delta t\,\psi\big(\xi^r,\xi^{\bar r},c^r,c^{\bar r}\big)
$$

$$
\textbf{(3)}\quad p\big(y^r\,|\,\text{shown before}\big)=\sum_s c^r(s)\,D^r_s(y^r\,|\,y^r_-),\qquad s^\circ\sim s^\circ e^{\Delta t\,\sigma\Lambda^\circ}
$$

**Six assignments:** u, Λ, c, z, read, s. Five are trained.

- **What changed.** In line (1), a part's rate reads the *places* of the same person's other three parts, and an average over the arrangements held for the other person. In line (2), the average ⟨D⟩ is gone, because c now holds full arrangements.
- **What it removes:** ⟨D⟩, the rule that a person's own parts are heard as averages, and two entries of CCFF3's list of what is forbidden (§5).
- **What it adds:** nothing in the lines, much in the size of c.
- q runs over the person's three other pools and the four of the other. No pool reads itself. Entries of Λ where two parts would move at once are zero.
- D, η, z, F, h, v, ξ and ψ are as in the brief. ψ reads the shares of single parts, which are sums over the table.
- **A share means *how sure*.** A place means *which*.
- **Marks.** *Seen:* D tells, and ξ carries its "seen" entry. *Hidden:* ξ is 0, D is 1, h is 1 in recordings only. *Absent:* ξ is 0, D is 1, h is 0, and σ is untrained (`own.time`).

**A rule I bend, openly.** The brief says that all rates read guesses and average over what other parts hold. Here the average is still taken, but at the end: the flow is cΛ. Her place reads her own other places. The rule was made because life and forecast then parted. In this form they do not (§3.1).

## 2. What is learned

- **State.** For each person a table of 5⁴ = 625 shares, and z.
- **M,** for each ordered pair of places in a pool and each of seven voices: five positive factors. This is the same table as today. Above one it hurries, below one it holds back. Nothing says that parts support each other. Rivalry, indifference and one-way help are equally open.
- **ℓ, L, Q, F, D, ψ and the starts of z:** as in the brief.
- **At birth:** M near one with small unequal values, ℓ spread from about a second to a few minutes, P and μ small and unequal, the table even and without ties.

## 3. What can be shown by hand

### 3.1 Her life has the law that was scored

**Claim.** In living, let her numbers stand at their start, let her table and her place begin with one law, and let him answer only what is shown. Then, given everything shown, her place has exactly the law c^∘. So each next look has exactly the forecast's chances.

*Proof.* Suppose it holds at one moment. Her rates depend on her own arrangement, on what was shown, and on c^•, which is a function of what was shown. So, given what was shown, her place moves by Λ^∘ and its law becomes c^∘e^{ΔtΛ^∘}. She then shows y from D at her place, and the law given y is that times D_s(y), rescaled. This is line (2). His next look depends only on what was shown and on chance of his own, so it says nothing further. ∎

This is CCFF3's proof without its condition that pools show in separate aspects. That condition was there because ties had to be thrown away. Nothing is thrown away here.

**It answers three open points:**
- FG6's drift between guess and place is zero by form.
- CCFF1's *stuck life* cannot arise from her own parts.
- CCFF2's objection to the draws does not apply. This is still a product, so a quick part can leave something lasting without making a slow one forget.

What remains from CCFF3: the same forecasts for five minutes do not prove the same life later. And words she does not hear herself say are not scored.

### 3.2 Support without a firm opinion out of nothing

**Claim.** With steady input and the other's guess held fixed, c^r has one rest, and every start reaches it.
*Proof.* Λ^r is then a fixed table of rates over finitely many arrangements, and any arrangement can be reached from any other, one part at a time. Such a chain has one resting law and always approaches it. ∎

**How far the averaged form errs.** *Example, used throughout.* Four equal parts, each *up* or *down*. With m of the other three up, a part falls at 0.27·3^{−m} per second and rises at 0.01·3^{m}. So each neighbour that stands makes falling three times slower and rising three times quicker. For parts that split evenly around it, a part changes at 0.052 per second either way.

Let n be the number that are up. The rates of n are

| n | 0 | 1 | 2 | 3 | 4 |
|---|---|---|---|---|---|
| one more rises | 0.04 | 0.09 | 0.18 | 0.27 | – |
| one more falls | – | 0.27 | 0.18 | 0.09 | 0.04 |
| resting weight | 1 | 0.148 | 0.074 | 0.148 | 1 |

*What is true.* At rest, 84 % of the time all are up or all are down, each equally often. Starting from "all up", the lead fades with a time constant of about 110 s. (The usual variational bound with the chances of §3.3 gives at least 108 s.) Parts that ignore each other and change at 0.052 lose it in 9.6 s. So **agreement lasts about eleven times longer.** After ten minutes the doubt is back to nearly even.

*What the averaged product says.* Each neighbour's voice has t = (3−1)/(3+1) = ½, and three of them give ϱ = 1.5 > 1 (FF2 §3.5). It rests where artanh m = 3 artanh(m/2), so m = 0.895. It holds each part *up* at **95 % for ever**, with nothing to support it.

**Knowing that without knowing which.** From an even start, the table never leans. But it comes to know that the parts agree. The chance that part q is up, given that part p is up, is 1.086/1.185 = **92 %**. So one glimpse of one part tells about the others, worth ln 2 − H(0.92) ≈ 0.41 nat for each. Separate shares say 50 % and learn nothing at once. This is the "all here or all there" of FE4, without its added whole.

**Why nothing smaller will do in general.** FF2 proved that single shares are enough only if rates add. If parts truly multiply each other's rates, ties must be held. I know one exact short cut: if the parts are equal, the number n says everything, and the structure is an ordinary pool of five places in a row. That is a real rival (§4).

This also closes FC2 §3.4. It showed that strength is the guess about many supporting parts "with the last doubt left out". Here the last doubt is in.

### 3.3 What makes it give way all at once

In the example, let some parts be knocked down at one moment, and ask whether the structure is whole again before it is gone.

The chance changes from n to n+1 in steps proportional to 1, 3, 3, 1 (each step is the one before times *fall* over *rise*). So:

| still standing | 4 | 3 | 2 | 1 | 0 |
|---|---|---|---|---|---|
| it mends | 1 | **7/8** | **1/2** | 1/8 | 0 |

- **Before.** Left alone, it takes 25 + 86 = 111 s on average until two are down. A lone part falls after 3.7 s.
- **After.** From two standing, the outcome is decided in 7.4 s on average.
- **One knock is nearly harmless,** and mending is quick: with three standing, the next change comes after 2.8 s and is a repair three times in four.
- **Bunched against spaced.** Two knocks to different parts at once leave it whole one time in two. With time to mend in between, it is (7/8)² = 77 %. Telling these cases apart is worth about 0.04 nat per double knock at even odds.
- **Pressure counts more than once.** Let something he does double every rate of falling. A lone part then lasts half as long. The time until two are down goes from 111 s to 37 s, a **third.** The loss of one support is felt by those that remain.

So "suddenly" needs no threshold and no line of its own. It is what a product of rates does when it is not averaged too soon.

### 3.4 Must it be rebuilt in an order?

For parts with two places, let w_pq say by how much q's standing raises the log odds of p's rising over falling. Hold input and the other's guess steady.

**Claim.** If w_pq = w_qp for all pairs, buildings-up are, in law, fallings-down run backwards: what fell last is typically rebuilt first. *A different order is possible only if some support is not returned equally.*

*Proof.* Take any two parts and go round the square: p up, q up, p down, q down. The product of the rates one way, over the product the other way, is e^{±(w_pq − w_qp)}. All loops of arrangements are made of such squares. So with equal support every loop has the same product both ways, which is Kolmogorov's test for a chain that looks the same backwards. In such a chain at rest, the stretch from "none" to "all", read backwards, has the law of the stretch from "all" to "none". ∎ With more places the same holds for each square of two moves, if each pool's own loops also balance.

*Example of one-way help: the wooden frame under an arch.* A rises and falls at rate 1, whatever B does. B rises at 1 while A stands and at 0.01 otherwise. B always falls at 0.01. The loop "A comes, B comes, A goes, B goes" is a hundred times likelier than its reverse. A is needed for building and not for standing. So B stands on, long after what built it is gone, and if B falls when A can no longer come, it takes 100 s to return and not 2 s.

M already separates the two kinds of help, since each voice has its own factor for rising and for falling: *helps to build* and *helps to stand*. An order can therefore be read from trained weights, by comparing w_pq with w_qp. This extends FF6, which read order inside one pool.

### 3.5 Long lasting, learned from short events

A slow pool can only learn that a condition lasts ten minutes by watching it not end. In a recording of five minutes this is one weak datum.

With support, the long time *follows* from quick events: how soon a struck part returns while the others stand, and how soon it returns while they do not. *Example:* let each neighbour count for a factor of 5 in place of 3, with the same 0.052 in the middle. The time until two are down is then 54 + 462 s, **more than eight minutes.** Yet a single struck part returns within two seconds, and that can be seen many times in one recording.

**The risk is of the same size.** This time grows roughly like the factor to the power 3.5. If the factor is wrong by 10 %, the time is wrong by about 40 %, and by more with more parts. So a trained table may *say* how long something lasts beyond the recordings, but it is an extrapolation. No score has touched it.

### 3.6 Where it is still not honest: between two people

Her table and his are separate. Each hears the other's as an average. If neither is heard, two guesses can still talk each other into firmness.

*How easily?* Let both persons be structures like the example, and let each of his four parts add a faint voice t to each of hers. A small push h on every part moves a person's lean by χh, where χ = Var(s₁+…+s₄)/4 = 14/4 = 3.5. So the loop grows once 4t·3.5 = 14t > 1, that is **t > 0.07,** or a factor of 1.15 per voice. For parts that ignore each other within a person it would take t > 0.25. **What stands firmly is also moved more by a faint pull that never stops.** ∎ (first order in the lean and in t)

- *In recordings* this can happen only while both are hidden, for a few minutes, and there it is scored at the return.
- *In living* the loop is cut as long as her own looks are heard and her parts show, because evidence then holds c^∘.
- *Exact cure:* one table for both people, 625² shares. I do not propose it.
- *Reading:* 14t is the number to compute from trained weights.

So "we are both well, or both not, I do not know which" still cannot be said.

## 4. Training data and objective

**Data.** Single Seamless Interaction recordings, both people every 100 ms, never joined in time. Each in turn takes her place.

**Objective.** Unchanged: CCFB2's equation in CCFD2's chained form. Score a piece, show it, score the next.

$$
\mathcal L=\mathbb E\Big[-\sum_j\log p\big(y^r_j\,\big|\,y^r_{<j},\ \Phi(s_t;x_{\setminus H})^r,\ \eta_E\big)\Big]
$$

The questions are the brief's: both seen; one plain and then acted on; one hidden; both hidden; some with the asked person's numbers at their start. Nothing rewards holding.

**How it is paid.** CCFE2 found that a tie which must first be inferred is paid by the fourth power and starts on a flat pass. That applied to FE4, whose shared whole had no other use at birth.
- *First use, from birth:* M as today. Where one part leans, the other's next move is forecast better, and M has a slope at one as soon as both parts show. No hidden cause has to be invented first, since the tie grows out of the same factors.
- *Then the glimpse.* At a return, or when the face is quiet and the voice is not, one part's news reaches the others at once. In the example this is 0.41 nat per part. For faint support (a factor of 1.35) the tie is about 0.2 and pays about 0.02.
- *Last:* bunched against spaced, 0.04 nat per rare event.

**What is left for it** once the last look, the resting face and the scene are used: *how quickly a disturbed part returns, depending on what the others are doing.* The last look shows the disturbance. The scene and the resting face do not say whether it will mend.

**Beyond a portrait or a slow graded state.** A portrait does not change. A graded state adds up knocks. It has no "three of four mend, two of four do not", unless it is given a threshold.

**The simpler solution, and my main doubt.** One pool as a ladder: "all, most, half, few, none". For equal parts this is exact (§3.2) and costs five places. The table earns its size only if *which* part is struck matters, because parts show in different aspects, or because they hold each other unequally. Four parts of two places have sixteen arrangements, and a pool has five places. If trained factors come out equal, or near one, the averaged operation is enough. Both can be read off M. I cannot say from my desk which it will be, and recordings of talk between strangers may contain little support at all.

**A real absence, in one sentence.** The form says in what order and how abruptly things give way, but at what speed time runs is `own.time`, and nothing here teaches it.

**Removal (Principle 5).** Set her own voices in M to one. Then a part struck alone returns no sooner because the others stand, and two blows close together do no more than two blows apart.

## 5. What could no training result ever show, because this forbids it?

**Freed**, from CCFF3's list:
- *What she hides in one part does not move her other parts.* Now it does.
- *Separate pools cannot say "all here or all there".* Within a person they can.
- Also FF2's dearest price, *that agreement makes nothing last.*

**Still forbidden**

| | Kind |
|---|---|
| that a part stands only if *both* its neighbours do (voices multiply, one factor each) | **law.** An arch has this. A factor for each pair of voices would free it: more numbers, same line |
| that what *he* holds, unshown, moves her; what she takes him to hold does | structure |
| doubt shared by the two people (§3.6) | size |
| that long standing itself makes a part firmer, as with mortar that sets | **law.** A place keeps no age. A fifth, slow part could stand in for it |
| that two parts change in the same instant, except by his look or within one window | form |
| that people differ in how firmly their parts hold each other | **law.** M is shared. This one is a pity: it could be what temperament is. One number per person would do it, but in living only his could move |
| that what she shows changes her; that living changes the law by which she is moved | as in the brief, and the standing rule |

**Size, honestly.** Four pools give 625 shares. Six would give 15,625. So this form fixes the number of pools at about four. If more are wanted, pools could be gathered into blocks with one table each and averages between blocks, and §3.6 then applies between blocks.

## 6. How it differs

- **Attention** compares a query with stored moments. A softmax forgets the arrangement of its own winners. Here what competes are whole arrangements, and they compete by how they change into each other.
- **State-space models.** In silence, with the other's guess fixed, this *is* a linear one, with 625 numbers and a positive, structured table written by the moment. A fixed diagonal model cannot do it. A free table of that size could, with 390,625 entries in place of a few thousand factors, and would have to see each arrangement on its own.
- **Memory networks** look things up. Nothing is looked up here.
- **A large gated network** can imitate all of it, without the guarantees of §3.1 and §3.2.
- **Nearest earlier designs.** FC2 had the many-part limit. FE4 held a shared whole, but its parts could never carry the whole with them ("the parts never lead"). Here there is no whole, and the parts do lead. FF2 bought honesty by forbidding support. FD6 kept ties by running many courses. This keeps them exactly, and needs no draws in training.

**Close relatives, plainly.** Coupled hidden Markov models (Brand, Oliver and Pentland) were made for interacting people, and the single joint table is their costly textbook baseline. The rates are those of a kinetic Ising or Potts model, and of continuous-time Bayesian networks. **Closest in subject:** Cramer and others (2016) model depression as symptoms that switch each other on. With strong links they find sudden jumps, and less stress is needed to stay ill than to fall ill. They fit links across people at one time, set the connection strength by hand and simulate, and nobody infers anything from looks. In ecology, a positive feedback is called necessary but not sufficient for two alternative states (Kéfi, Holmgren and Scheffer 2016). For plants on dry ground, Kéfi and others (2007) report that strong *local* help lowers the risk of a sudden collapse. That is a warning for §3.3: how sudden it is depends on who helps whom.

**What may be new,** each a small step: a joint table per person as the place where forecast and life become one law without conditions on the looks; lasting beyond the recording learned from quick repairs, with its error; the reading of w_pq against w_qp as order; and the bound 14t between two people.

## 7. Verdict and open points

**Do I recommend it?** Yes, if 625 shares per person are accepted as short. The lines do not grow, one average goes, two laws go, and the questions left open about her own parts by FF2, FF3 and FF6 are closed together. If size counts as length, the averaged product with ϱ read off is the fallback.

1. Do people's parts hold each other up at all, on the scale of seconds to minutes?
2. Will training use four pools for four things, or make one the ladder and leave the others idle?
3. How far can the lasting inferred in §3.5 be trusted? A check would need longer recordings than exist here.
4. §3.6 is a first-order threshold for equal parts. For unequal ones, and for five places, it is open.
5. How ψ should use the ties is not considered. It still reads single shares.

## Sources and what was read

**In the repository, in full:** the common instructions, the FG brief, problem-core-operation.md, the three critiques of round FF. **In part:** brief.md (Goal, Principles, part of the foundations section), Report 157 and the reports after it down to part of 152, FF2 (nearly all), FE4 (nearly all), FD1 (to §3.4), FD6 (to the start of §3.2), FC2 (§3.4 and §3.5), CCFB2 (§1.3), CCFD2 and CCFE2 (§2.0), seamless-interaction.md (search hits). **Not read:** FF1, FF3 to FF6 except through critics; the other FE, FD, FC, FB designs; the other FG files. A word search of rounds EN to FF for a full joint table found only FE4's remark. Older rounds contain work on hysteresis and tipping, which I did not open.

**On the web.** Through a page summary: [Cramer and others 2016](https://pmc.ncbi.nlm.nih.gov/articles/PMC5145163). Only as search extracts: [Kéfi, Holmgren and Scheffer 2016](https://hal.umontpellier.fr/hal-01938696); Kéfi, Rietkerk, van Baalen and Loreau 2007 (*Theoretical Population Biology* 71), of which I saw only a report of the abstract; [Brand, Oliver and Pentland's coupled hidden Markov models](https://www.media.mit.edu/publications/coupled-hidden-markov-models-for-modeling-interacting-processes). **From memory:** Kolmogorov's test, the reversal of paths between two sets, the variational bound for the slowest rate, Ising and Potts dynamics, continuous-time Bayesian networks, how arches are built. The searches were few, so "may be new" is weak.

No code, experiments or simulations were written or run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
