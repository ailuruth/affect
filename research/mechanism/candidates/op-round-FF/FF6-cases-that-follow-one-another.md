# FF6: cases that follow one another

Designer FF6, round FF, 2026-12-22. Builds on FE3 (a case that lasts by being lived by), CCFE1 §2 (a law may rest elsewhere than at its own case) and CCFE3 T3 (an act aims the same way whatever other parts hold).

**What comes out**
- **Order needs no new line.** One plain pool of five can already hold every order of cases that FE3's larger table can (§3.1). The larger table adds only *when*, not *what next*.
- **Order can be read from the weights.** In each pool and for each kind of look, the 20 weights split into 10 for haste, 4 for where she is drawn, and 6 for order (§3.2).
- **A pool of five knows what comes next but not when.** A guess that starts sure of its place in a round has lost at least 99 % of that swing after one full turn. Her lived course goes on round (§3.3).
- **CCFE3's T3 is true of one rate and false of the whole operation.** Aims can already turn by way of a quick reaction. But then she lives less than the forecast says: 50 % where it says 67.5 % (§3.5).
- **The smallest term that turns an aim directly is one number per place.** I use eight, one per channel. This adds no assignment. Where the turn is complete, doubt about the case stays exact, and an act met in that doubt *unsettles* instead of cancelling out (§3.6).

## 1. The operation

Only the product in line (1) changes. j runs over the five places of pool q.

$$
\textbf{(1)}\quad u^r=\frac{z^r_{1:8}}{z^r_{9:16}}\odot Q^{\top}\xi^{\bar r},\qquad \Lambda^r[k,i]=e^{\,L_{ki}\cdot(\omega^r,\,\omega^{\bar r},\,u^r)}\prod_{q}\sum_{j}c_q(j)\,M^{q}_{ki}[j]\;e^{\,L^{u}_{ki}\cdot(T^{q}_{j}\odot u^r)}
$$

$$
\textbf{(2)}\quad c^r\leftarrow\mathrm{norm}\Big(c^r e^{\Delta t[\,\sigma\Lambda^r+\mathrm{diag}(E\xi^r+h^rFu^r)]}\Big),\qquad z^r\leftarrow z^r+v^r\Delta t\,\psi\big(\xi^r,\xi^{\bar r},c^r,c^{\bar r}\big)
$$

$$
\textbf{(3)}\quad p\big(Y^r_j\mid Y^r_{<j}\big)=\sum_{s}c^r(s)\,D(s,\eta^r)_j,\qquad s^\circ\sim s^\circ e^{\Delta t\,\sigma\Lambda^\circ_s}
$$

**Six assignments,** as before: u, Λ, c, z, read, s. Five are trained. The diagonal, uncounted as in the brief, makes each row of Λ sum to zero. With T = 0 this is the brief's operation. All symbols and marks keep their meaning. L^u is the part of L that hears the looks.

**T in words.** While place j is held in another part, each channel of the other person's look counts (1 + T_j) times as much. At 0 nothing changes, at −1 she is deaf to that channel, and below −1 the channel works the other way round. If several parts are held at places, their T add.

z already scales the channels by who these two are to each other. T scales them by what is held now. It is the same idea at two speeds.

**A share means** *how sure*, a place *which*. No share stands in an exponent and no pool reads itself.

## 2. What is learned

- **State.** As before: per person, four pools of five shares and sixteen pair numbers; in living, one place of hers in each pool.
- **Input.** ξ, 32 numbers for the last 0.8 s and one "seen" entry; the marks *seen*, *hidden*, *absent* for each person.
- **New: T.** For each listening pool, 35 places elsewhere with eight numbers each: 280, beside 160 weights of L on the looks and 700 of M. The smallest version has one number per place, 35. I do not take it, because it would decree that all of a person's looks turn together.
- **At birth.** T is small, spread and *not* zero (§4). L on the looks is near zero, and its constants are spread, as before. No sign is fixed.
- All weights are shared by both people and all pairs.

## 3. What can be shown by hand

Results hold for steady input, unless a line says otherwise.

### 3.1 What FE3's table adds to order, and what it does not

In FE3's table a place is (case k, present i). Under law k the present moves, and at some moment it takes over: (k,i) → (i,i).

**Claim.** *The order of cases is that of a plain pool of five.* Proof. Just after any taking-over she is at (i,i), whichever case came before. So the chances of the next case depend on i alone. Those are five rows of chances with an empty diagonal, and a plain pool reaches any such rows through Λ[k,i]/Σ_iΛ[k,i]. ∎

So CCFE1's "most interesting unclaimed ability" is real, and the shorter form already has it.

**What the larger table does add is the shape of a stay.** A plain place is left with the same chance at every moment. A case that must pass through stages is not left at once and is seldom left very late.
- With five presents under a case, the variance of its life, divided by the squared mean, can fall to 1/5. In a plain pool it is 1.
- *In a pool of five* there is room for this once: two cases that hand over to each other, each with a stage "arrived" and a stage "on the way". (1,1) → (1,2) → (2,2) → (2,1) → (1,1). Two looks alternate in four places. From outside, such a round shows in two ways: stays are more even, and one act does different things early and late in the same look.

**The orders without chance.** If each law hands over to one successor, a pool of n cases has these shapes, counted up to renaming: 3 for two cases, 7 for three, 19 for four, 47 for five (a known sequence; I checked only the 3). Each is one or more rounds, with paths leading in. A case that governs is a round of one.

**How the next case is read in FE3's table.** Let Λ_k be the table of the present under law k, losses by taking over included, and Γ_k the diagonal table of taking-over rates. Started at home, the chances of the next case are row k of (−Λ_k)⁻¹Γ_k. *A case leads when this row has one clear favourite, and governs when its life is long.* These are two separate questions.

**Several pools make a round of laws.** Let a slow pool hold the case. Its rows of M and T say how a quicker pool moves meanwhile, and the slow pool hears where the quick one is. If the quick pool settles at shares π_k under case k, then k gives way to i at about Λ⁰[k,i]·(M[k,i]·π_k). Each case then brings on the next *by what it leads her to*. This can go round even if Λ⁰ favours no order. It is FE3's succession without its table. What it loses is hindsight, since the tie between case and present is not kept.

### 3.2 Reading order from the weights

Take three places. The **pull of a round** is

> 𝒜₁₂₃ = ln[Λ₁₂Λ₂₃Λ₃₁ / (Λ₂₁Λ₃₂Λ₁₃)].

If it is zero for every round, then at rest every flow is matched by its reverse, and *a film of her places run backwards would be just as likely*. If not, she goes round more one way than the other. This is Kolmogorov's criterion.

**Claim.** *Each pool has six independent pulls. While other parts stay at their places, each is a straight-line function of his look:* 𝒜 = 𝒜⁰ + a·u.

*Proof.* The logarithm of each rate is linear in u once every c_q sits at one place. A pull adds and subtracts such logarithms. For the count: the ten sums ln Λ_ki + ln Λ_ik give the haste of each pair. The ten differences ln Λ_ki − ln Λ_ik have four degrees of freedom of the form g_i − g_k, which go round to zero. Six remain. ∎

So each channel's 20 weights say three things that can be read apart: how it hurries, where it draws, and which order it favours. Three sources add up in 𝒜: her constants, his looks, and what her other parts hold. *A look, or another part, can turn a round round.*

**What survives renaming.** FE2 showed that a trained table may be mixed without changing a forecast. When both people are hidden, nothing tells, and mixing turns Λ into B⁻¹ΛB with one constant table B. That leaves the eigenvalues alone. A balanced table has only real ones. **So a complex eigenvalue in the hidden table proves a round in every version of the model.** The pulls themselves should be given with FE2's range.

**When does a round show as a swing?** For a one-way round of three with rates a, b, c, the eigenvalues solve μ² + (a+b+c)μ + (ab+bc+ca) = 0. The discriminant is −(√a+√b+√c)(−√a+√b+√c)(√a−√b+√c)(√a+√b−√c).

> **It swings exactly if √a, √b and √c can be the sides of a triangle.** ∎

*Example.* Stays of 10, 10 and 40 s swing. Stays of 5, 40 and 40 s do not, since √0.2 > 2√0.025. One very short stay is not a stage but a doorway.

### 3.3 It knows what comes next, not when

**Claim.** *In a pool of n places, every eigenvalue satisfies |Im μ| ≤ cot(π/n)·|Re μ|.*

*Proof.* Let v be the eigenvector, its entries as points in the plane, and P their hull. Then μv_i = Σ_jΛ_ij(v_j − v_i) is a sum of steps from v_i to other points. So at each corner, μv_i points into P. The resting shares give Σπ_iv_i = 0, so the origin lies inside P. Let μv_i deviate by the angle θ from the direction to the origin. At corner i, the angle β_i between that direction and the side to the next corner is then at least θ. Let α_i be the angle at the origin over that side. By the law of sines |v_{i+1}|/|v_i| = sin β_i / sin(α_i+β_i), which grows with β_i. The product round P is 1, so Π sin(α_i+θ) ≥ (sin θ)^m for m corners. The α_i sum to 2π and ln sin is concave, so sin(2π/m + θ) ≥ sin θ. Hence θ ≤ π/2 − π/m, and tan θ = |Im μ|/|Re μ| ≤ cot(π/m) ≤ cot(π/n). ∎ (If P is flat, μ is real.)

In the time of one full turn, a swing shrinks at least by the factor e^{−2π tan(π/n)}:

| places in the round | 3 | 4 | 5 | 25 |
|---|---|---|---|---|
| what is left at best | 0.00002 | 0.002 | 0.010 | 0.45 |

Three things follow.
- **For the guess about him,** a round is worth something for less than one turn. Then it must see him again.
- **For her,** the round goes on. She is somewhere in it, and only the onlooker loses the thread. This is one more thing that only she knows, for as long as nothing shows it.
- **This is the only reason to pay for 25 places:** to know *when*.

A swing also gives a bound from below. If the trained ratio exceeds 0.577, three places cannot have made it.

### 3.4 Whose round is it?

A round need not belong to either person. Take one pool of two places for each, so that neither can have a round. She goes to his side at rate e^{J} and leaves it at e^{−J}. He leaves hers at e^{K} and joins it at e^{−K}. Going round the four combinations once gives

> 𝒜 = 4(J + K).

If he follows her too, K changes sign and 𝒜 = 4(J − K). ∎ *Two who follow each other equally make no round. Following that is not returned in kind does.*

So first read the six pulls of her own pool at a fixed look of his. If they are near zero and the pair still goes round, the round lies between them. In living it stops when he does. Her own round goes on without him.

### 3.5 When must another part turn an act round?

Take two places, 1 and 2. A look multiplies the two rates by e^{a} and e^{b}.

**At rest it cannot turn without T.** At rest the two flows are equal, p₁Λ₁₂ = p₂Λ₂₁ = f. The look changes the net flow by f(e^{a} − e^{b}). Other parts change f, never the sign. ∎ With more places, this holds for the flow between any two of them, as long as the rest is balanced. So T3 is right for one rate. The operation as a whole has three ways round it.

**1. She is not at rest.** Let a = b, a look that only hurries. It takes her sooner to wherever the other parts now draw her. Under one case that is 2, under another 1. *The look need not say where to.* This is common and costs nothing, but it does nothing once she has arrived.

**2. She is in a round.** Then the flow from 1 to 2 exceeds the flow back by some J, even at rest. A look that hurries this pair by e^{a} adds J(e^{a} − 1) in the direction of the round. Another part can reverse the round (§3.2) and with it what the look does.

**3. A quick reaction stands between.** Let a quick pool rest at place 0. The look opens both 0 → a and 0 → b, and the case, through M, says which is taken. The slow pool is drawn to 2 while she is at a, and to 1 while she is at b.

*How far this reaches.* With one pair a, b, the choice depends on x_look + y_case.
- It can turn one look round.
- It cannot let **two looks swap** (look A to a and look B to b in case 1, the reverse in case 2). That would need x_A + y₁ > 0, x_B + y₂ > 0, x_A + y₂ < 0 and x_B + y₁ < 0. The first two sum to more than zero and the last two, which have the same sum, to less. ∎
- With a pair *for each look*, a₁, b₁, a₂, b₂, the look opens a pair and the case chooses inside it. With the resting place that makes five. *A pool of five is just large enough for two looks to swap.*

**The price of the third way: her life falls short of the forecast.** Let the reaction reach a with chance 0.9 and return at rate r. While she is at a, she crosses to 2 at rate g. Put x = g/r.
- *A course* crosses with chance 0.9·x/(1+x).
- *The guess* keeps one row per pool, so it uses the average time at a: 1 − e^{−0.9x}. It is always the higher of the two, because 1 − e^{−y} is concave in y.

*Example.* At x = 3 the guess says 0.93 and the course does 0.675. Training sees only the guess. If people cross at 0.675, training picks x = 1.25, and she then crosses at **0.50**. The two agree only while x is small, that is, when one reaction moves little.

**So when is a new term needed?** When a settled person is turned by the case, *and* no quick reaction shows on the way, or the reaction carries much at once. Otherwise the brief's operation will do.

### 3.6 The smallest term

What must be added is a product of look and held place inside one rate. A product needs at least one number per place that differs from the others. That is the one-number form of T, and nothing smaller remains.

| Way to turn an aim | Looks that can swap | Doubt about the case | Cost |
|---|---|---|---|
| quick reaction | two, using a whole pool | the guess overstates | no new weights |
| case and present in one pool | all | exact, and later looks can correct the case | four of five places |
| **T** | all, channel by channel | exact for a full turn, see below | 280 numbers per pool |

**A full turn keeps doubt exact.** Let the case be +1 or −1. Let the look multiply 1 → 2 by e^{xs} and 2 → 1 by e^{−xs}, and let both quiet rates be λ. The two rates then sum to 2λ cosh x in either case. That is CCFE1's exact class (§4b there): the case decides *where* she is drawn, not *how fast*. So the shares follow from shares alone. ∎ If the case merely dampens the look, the class is left.

**What an act does when the case is in doubt.** At even odds the average gives both directions the factor cosh x. The look does not cancel out, and it does not take a middle course. **It loosens her.** *Example,* x = 2: each direction runs 3.8 times as fast. For someone who has just come from one side, that means losing it sooner.

So one kind of not knowing does move her, although CCFE3's T4 says that doubt never does. The effect is not doubt *as such*. It needs a look whose aim depends on what is in doubt. If the doubt is about *him*, the same look moves her one way when she takes him to be in one condition, the other way in the other, and unsettles her when she cannot tell. FF3 may be able to use this.

**What it loses** against the case in one pool: hindsight. A look after an act cannot tell her which case it was, since the tie is not kept. FE3 put that at 0.027 nat in its example.

## 4. Training data and objective

**Data.** Seamless Interaction, both people, single recordings of three to five minutes, never joined. Each person in turn takes her place.

**Objective.** CCFB2's equation in CCFD2's chained form, unchanged:

$$
\mathcal L=\mathbb E_{(r,t,H,E)}\Big[-\sum_j\log p\big(Y^r_j\mid Y^r_{<j},\ \Phi(s_t;\,x_{\setminus H})^r,\ \eta_E\big)\Big]
$$

Here s_t is the state (c, z). The scored pieces should be as short as ξ, as CCFE2 asks, so that a quick reaction can be scored at all. Nothing rewards order, rounds or turning.

**How each part is paid**

| Part | Paid | First use |
|---|---|---|
| Order of places | by the square, from the first step | what follows next. If the onward place is taken with chance ½ + d instead of ½, that is about 2d² nat per change: 0.08 at d = 0.2 |
| L^u | from the first step | how his look moves people on average |
| T | by the square, *where the other part is plain* | a look counts for more or less while something is held. The turn is the far end of the same scale |
| Doubt that loosens | nothing separate | it follows from the average |

**Why T must not start at zero.** Suppose a look turns fully with a case that is equally often one or the other. Its average effect is then zero, so L^u gets no pull. T's pull is proportional to L^u, so it gets none either. Birth would be CCFE2's flat pass. With T spread, one case counts for a little more than the other from the start, and L^u has a slope at the first step. Nor is there a wall at −1, where the look has no effect: T's slope there is L^u·u times what the forecast lacks, and that is not zero.

**What it pays for beyond a portrait and a slow graded state**
- *A portrait* cannot say that she goes on to 3 *because* she came to 2.
- *A slow graded state* whose parts each fade at their own real speed cannot swing (§3.2). It can imitate a path without return, and even a round too uneven to swing. Only a swinging round, or a turned aim, is beyond it.

**Can a round be learned from minutes?** Each step can, in different recordings. Going all the way round is put together from the steps, and that is form. A full turn is seen only if stays last well under a minute.

**The simpler solutions training would prefer**
1. *The course of a recording.* A new prompt opens, unfolds and ends. That is an order, and the same for everybody. It is a path, not a round: the step from last to first stays at its floor. η_E takes up part of it, the part that comes with the prompt.
2. *Taking turns in talk.* This is the best-paid round of all, lasts seconds, and lies between the two people (§3.4). I expect the first rounds to be these, not anything one would call a case.
3. *A quick reaction instead of T.*

I cannot show that these recordings pay for more than these.

**A real absence.** Nothing here teaches it: with σ = 0 a round stops where it is, and at any other speed it turns unattended, at a rate learned in company, until nobody can say where in it she is (`own.time`).

**When she lives by it.** Only states and his pair numbers move. His look may bring her into another case, and with it turn what his next look does. As with FE3, the law stands still and the state does not. That belongs to the question already before the operator.

**Removal (Principle 5).**
- *Set the six order numbers of a pool to zero, keeping haste and pull.* Having come from 1 to 2, she turns back about as readily as the resting balance says, and her next change becomes harder to foretell.
- *Set T to zero.* A settled person is moved the same way by the same look, whatever else she holds, except through a quick reaction that shows. A look met in doubt no longer loosens her more than usual.

## 5. What could no training result ever show, because this forbids it?

- **A round that keeps time** beyond §3.3's bound. *Size:* more places lift it.
- **That what comes next depends on more than the last place.** Someone who came to 2 from 1 goes on like someone who came from 3, unless another pool or place marks the difference. *Form.*
- **That single people have an order of their own.** The pair numbers scale his looks, not her constants. *Form,* and a real loss: "after this, she always goes there" can be learned about people, not about him.
- **That turns multiply.** If two parts each turn a look, the factor is 1 − 2 − 2 = −3 and not +1. *Form:* the T of several parts add.
- **That one pair of places turns and another does not,** for the same channel. *Size:* it is the price of eight numbers instead of 160 per place.
- **That a pool turns its own look round through T.** It need not, since each place already has its own weights.
- The brief's own list stays as it is. A need is not served here.

## 6. How it differs

- **Attention** over the whole stored past can compute all of this. It has no place in a round, and no rates from which an order can be read.
- **State-space models.** Diagonal ones with real speeds cannot swing. Complex ones can, and without §3.3's bound, but what swings there is an amount and not a chance of being somewhere. With a fixed input map neither can turn an act's effect.
- **Memory networks** hold contents in slots. Nothing in a slot leads to the next.
- **FE3.** Its succession is found in a plain pool. T gives the turned aim across pools, where FE3 has it only inside its table. FE3 keeps hindsight and even stays.
- **The brief's operation.** One factor inside the product. Everything about order explains it and does not change it.

**Close relatives, plainly**
- *Products of context and input* are common in machine learning: feature-wise scaling, and the survey of Jayakumar and others (2020). T is such a scaling. Its place inside an average over what is held is what gives the unsettling.
- *Occasion setting* in the study of learning: one stimulus sets what another does, and this does not reduce to the two effects added together (Holland; Fraser and Holland's review). It supports the need for such a term in animals. It says nothing about faces.
- *The bound of §3.3* goes back to Dmitriev, Dynkin and Karpelevich. Barato and Seifert give a finer one, a conjecture with strong support as far as I remember, in which the pull 𝒜 enters too. My proof is only a short version.
- *Six pulls:* Schnakenberg's cycle affinities. DE3 in this search split a held act in the same three ways. New here is reading the split per channel of the other's look.
- *Evenness of stays:* Aldous and Shepp.
- *Order in emotion models:* hidden Markov models of affect often have transition tables. In one search I found none that tests them for rounds.

**What may be new,** in small steps: the reduction of FE3's succession to a plain pool; "five places are just enough for two looks to swap"; the gap between forecast and life when an aim turns through a reaction; and that an act met in doubt about its case loosens instead of cancelling out.

## 7. Open

1. Do looks turn round with a held condition *within* minutes, in people who are settled? FE3's first question remains the main one. If not, T should end near zero, and the order results are all that is left.
2. T and the quick reaction can share the work in any proportion while one reaction moves little. No forecast would then choose between them, though the lives she leads would differ slightly.
3. With several uneven pools, can the *guess* go round for ever where no course keeps time? For a ring of pools of two, each hearing one other, it cannot settle into this near its resting point: CCFE1's argument makes one trip round the ring shrink differences, and three pools would need a gain of eight. With several voices I have no proof.
4. The averaged factor is exact only for a full turn between two places with equal quiet rates. How far off is it in general? That is FF2's question.

## Sources

**In the repository, in full:** the common instructions, the FF brief, problem-core-operation.md from the 2026-12-13 decision to its end, Report 156, FE1, FE3, CCFE1, CCFE2, CCFE3, and FD3 except the end of its last sections. **In part:** brief.md (Goal, Principles, foundations section), FE5 (to its section 4), CCFB2 (§1.3), CCFD2 (§2.0 and pieces of §2), DE3 (search hits only). **Not read:** FE2, FE4 and FE6 except through the critics; FD5; the other files of this round.

**On the web, abstracts or search extracts only:** [Barato and Seifert 2017](https://arxiv.org/abs/1701.05848); [a 2025 preprint that states the bound cot(π/N) for generators](https://arxiv.org/html/2504.07903); [Aldous and Shepp's result, through O'Cinneide](https://projecteuclid.org/journals/annals-of-applied-probability/volume-1/issue-2/Phase-Type-Distributions-and-Majorization/10.1214/aoap/1177005935.full); [occasion setting, a review](https://pmc.ncbi.nlm.nih.gov/articles/PMC6447318/); [Jayakumar and others 2020](https://iclr.cc/virtual_2020/poster_rylnK6VtDH.html). From memory: Kolmogorov's criterion, Schnakenberg's affinities, the sequence 3, 7, 19, 47. One search per topic, so "I did not find" is weak evidence.

No code, experiments or simulations were written or run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
