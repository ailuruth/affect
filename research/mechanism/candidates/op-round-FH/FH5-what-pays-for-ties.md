# FH5: what pays for ties

Designer FH5, round FH, 2026-12-22. Deepens FG3 and answers CCFG2's "step 7". Algebra is by hand. Numbers marked *example* illustrate a formula and are not evidence.

**The question.** Three structures can make a person's parts agree and mend: a **leader** with followers, a **ladder** (one part whose places mean "all, most, half, few, none"), and parts that **support** each other. Would training ever reach the third?

**What comes out**
- **At one instant the three can look the same. What follows a fall tells them apart.** In support, the others stay at risk *for as long as the part is down*, whatever brought it down. Under a leader, a fall is only *news* about the leader, and news is used up (§3.1).
- **This is paid more often than CCFG2 thought.** It needs no double blow. A single fall is enough: 0.03 to 0.10 nat (*example*).
- **The order at birth is the reverse of the worry, if the leader does not show.** Parts that show learn to read each other from the first step. A leader nobody sees comes late (§3.2). So the danger is also reversed: *support that is not there*.
- **A ladder is refuted sooner than a leader,** by the looks themselves, as soon as the parts show in different aspects (§3.3).
- **Hiding the voice or the face does give ties a slope, but nothing that watching both does not already give.** It also cannot tell who holds whom. I do not recommend it as a new question (§3.4).
- **The lines do not change.** §3.5 says what could be taken out after training, and when.

## 1. The operation

Unchanged:

$$
\textbf{(1)}\quad u^r=g^r\odot Q^{\top}\xi^{\bar r},\qquad \Lambda^r[s,s']=e^{\,\ell_{ki}+L_{ki}\cdot u^r}\sum_{\bar s}c^{\bar r}(\bar s)\prod_{q}M^{q}_{ki}\big[(s,\bar s)_q\big]
$$

$$
\textbf{(2)}\quad c^r\leftarrow\mathrm{norm}\Big(c^r e^{\Delta t[\,\sigma\Lambda^r+h^r\mathrm{diag}(Fu^r)]}\odot D^r(y^r\,|\,y^r_-)\Big),\qquad z^r\leftarrow z^r+v^r\Delta t\,\psi\big(\xi^r,\xi^{\bar r},c^r,c^{\bar r}\big)
$$

$$
\textbf{(3)}\quad p\big(y^r\,|\,\text{shown before}\big)=\sum_s c^r(s)\,D^r_s(y^r\,|\,y^r_-),\qquad s^\circ\sim s^\circ e^{\Delta t\,\sigma\Lambda^\circ}
$$

**Six assignments** (u, Λ, c, z, read, s), five of them trained. Nothing is added to the lines. Two things change in the words:

1. **M between a person's own parts starts at exactly one,** not "near one and unequal". §3.2 shows that no push is needed. A trained factor away from one was then learned and not born.
2. **D is a product of a face half and a voice half, and a half that was not measured counts as one.** The brief already has this rule for whole windows. Pitch cannot be measured in silence. That someone *is* silent is measured, and it stays in y.

**Marks.** *Seen:* D weighs the look, and ξ carries its "seen" entry. *Hidden:* D is 1, and h is 1 in recordings only. *Absent:* D is 1, h is 0, and σ is untrained (`own.time`). A share means *how sure*. A place means *which*.

## 2. What is learned

As in the brief. This file is about one block of it: **M between a person's own parts.** It has 12 ordered pairs of parts, 20 pairs of places each and five factors per pair, so 1,200 numbers. A factor common to all five can move into ℓ, which leaves **960 free ones**. The state is 625 shares per person, and z.

All three structures lie inside this block:

| | What M looks like |
|---|---|
| leader with followers | followers read the leader, and the leader reads nobody |
| ladder | one part carries everything, the other parts and their factors are idle |
| support | parts read each other in both directions |

## 3. What can be shown by hand

### 3.1 A fall as news, a fall as a loss

I use FG3's example. There are four equal parts, up or down. With m of the others up, a part falls at 0.27·3^{−m} per second and rises at 0.01·3^{m}. So with all four up, each falls at 0.01. Once A is down, each of the other three falls at **0.03**, and A returns at 0.27. "A alone is down" ends after 1/(0.27 + 3·0.03) = 2.8 s on average.

**The best-looking leader.** Let an unseen leader stand or lie. While it stands, a follower falls at 0.01 and rises at 0.27, and the reverse while it lies. It turns over once in 220 s, which gives FG3's 110 s for the fading of the lead. This imitates the resting picture and the mending.

*After A falls by itself.* While all four stand, the odds that the leader already lies are small: it turns at 0.0045 and is found out at 4·(0.27 − 0.01) = 1.04 per second, so 0.0044. A's fall is 27 times likelier under a lying leader, so the odds become 0.12. The others' risk is then 0.01 + 0.26·0.106 = **0.037**, close to the true 0.03. The leader has imitated the support.

But every second in which no other part falls speaks against a lying leader. The odds fade as e^{−0.52t}, where 0.52 is (0.01 + 0.81) − (0.27 + 0.03), the difference between the two total rates of change:

| seconds A has been down | 0 | 1 | 2 | 3 | 5 |
|---|---|---|---|---|---|
| risk of each other part, leader | 0.037 | 0.027 | 0.020 | 0.016 | 0.012 |
| the same, support | 0.03 | 0.03 | 0.03 | 0.03 | 0.03 |

*After a blow that would have felled A in any case.* Then the fall says nothing about the leader. The odds stay at 0.0044 and the risk at 0.011. In support it is 0.03 as before.

> **Support asks only whether the neighbour is down. A leader asks what the fall says, and for how long that is still news.** ∎ (for this example)

**The pay.** If the true rate is μ and the forecast rate μ₀, a second costs μ ln(μ/μ₀) − μ + μ₀. Taken over the three parts and over the time A is down, by adding up the table above by hand:

| | cost to the leader, per fall |
|---|---|
| A was felled for certain, and the look cannot touch the leader | about **0.10 nat** |
| A fell by itself | about **0.03** |
| A was felled, and the look topples the leader one time in ten | about **0.03** |
| the same look, when it *misses* A | about 0.03 more, since the leader now expects others to fall |

The last two rows are the leader's way out. Letting the look touch the leader saves two thirds, but only if the look seldom misses. CCFG2 found one thing that parts a leader from support, bunched against spaced blows at 0.04 nat each, about once per recording. **Single falls pay about as much each and come far more often.** In the example one comes about every 28 seconds, or eight per recording, which is about 0.25 nat.

*Limits.* I took one plausible leader and did not search for the best one, so all four numbers are upper estimates. The parts are taken as plain. Both would lower the pay.

**Who holds whom.** Support is returned only if a fall of A raises B's risk *and* a fall of B raises A's. A leader that shows is the case where one of the two is missing. So each direction is taught by the falls of a different part. A part that never falls alone teaches nothing about what it holds up.

### 3.2 The order at birth

**Two parts that both show.** Let B change at a rate λ(1 − w·s_A s_B), with s = ±1. If people have w\* and the model has w, both small, the gain per second is λ(2ww\* − w²)/2. Its slope at w = 0 is λw\*. ∎ So M is paid **by the square and from the first step, starting at exactly one.** All that is needed is that A leans, and A shows.

**A leader that does not show.** It moves A by w₁ and B by w₂. What it foretells about B from A goes with w₁·w₂. At w₁ = w₂ = 0 there is no slope in either. ∎ This is the flat pass of CCFE2 §2.0.

**A leader that shows by itself** is an ordinary plain neighbour and is paid like the first case.

So CCFG2's fear, that a slow leader wins before support starts, holds only for a leader that shows. For the others:

> **Training first books agreement between visible parts as direct support.** If the true cause is an unseen leader, that has to be corrected later.

The correction is paid by §3.1, read the other way: after a sure blow to A, false support expects the others to fall, and they do not. The way between the two stays open. As soon as the leader pool leans and A is plain, letting the leader hear A has a slope at one, and so has cutting the direct link. No flat pass lies between.

**Do ties pay for their numbers?** By CCFG2's tool 2 the data should hold about one nat per number. If a standing neighbour divides the risk by x, one fall is worth about 0.084·(x ln x − x + 1) nat against parts that ignore each other. (This keeps the example's durations.) With eight falls in each of 43,000 recordings, 960 numbers are paid once x is above about **1.3**. The recordings are not independent, so the true threshold is higher. Below it, own M should stay at one, and that would be the right result.

**Which leader comes first in practice?** I expect *who is speaking*. It shows, it is loud, and it moves face and voice together. It will use one part. What looks like support between voice and face must first survive that.

### 3.3 The ladder is refuted by looks

For equal parts the ladder moves exactly like the table (FG3 §3.2). But its place "most" has *one* expected look. If each part shows in an aspect of its own, by δ noise widths, the true look with A down is off by δ in A's aspect. "Most" can only say δ/4 in each of the four. The squared error is (¾)²δ² + 3(¼)²δ² = 0.75δ², which costs 0.375δ² nat per independent look.

*Example.* With FG6's 1.1 independent looks per second, a part that is down for 2.8 s costs the ladder about 1.15δ². At δ = 1 that is more than one nat per fall. A wider bell for "most" or a stronger carry-over recovers a part of it. **This is paid by the looks themselves, by the square of δ, and long before anything about rates.**

- If the parts all show in *one common aspect,* the ladder loses nothing. But then no training could know which part fell, and the ladder is the right answer.
- A ladder that keeps four showing parts beside it is a leader with five places. §3.1 applies.

So the two rivals are refuted by different things: **the ladder by how a fall looks, the leader by what comes after it.**

### 3.4 Voice and face

*Could we hide only the voice, or only the face, and ask about it?* CCFG2 suggested this. The questions already allow a hidden part. I looked at what it would teach.

**1. It gives a slope.** The face makes its part lean, the tie carries the lean to the voice's part, and the voice is forecast better. The gain has the form 2ww\* − w² again.

**2. It pays first for something else.** One single part that shows in face *and* voice does the same without any tie. It fails only when face and voice disagree for some seconds.

**3. It cannot say who holds whom.** Let A change at λ_A(1 − w_AB s_A s_B), and B at λ_B(1 − w_BA s_A s_B). Then the resting tie is

> ⟨s_A s_B⟩ = (λ_A w_AB + λ_B w_BA)/(λ_A + λ_B).

*Proof.* Each change of A or B turns the sign of s_A s_B. So its average C changes at −2λ_A(C − w_AB) − 2λ_B(C − w_BA), and this is zero at the stated value. ∎ With equal speeds, "the face holds the voice at 0.8, and nothing comes back" and "each holds the other at 0.4" give the same 0.4. A glimpse after a long hidden stretch sees only this average. For direction, one half must be seen to *change* while the other follows.

**4. It holds no news.** *Claim.* Take a stretch and any two models of one person, with the partner's guess held fixed. The question with one half hidden parts them, on average, by no more than the same stretch with both halves shown and scored.
*Proof.* What is scored with a half hidden is a function of the full course of both halves. The average score difference between the truth and a model is a relative entropy, and it cannot grow when one looks only at a function of the data. The chained scores add up to that of the full course. A model's forecast with a half hidden is its own full law summed over that half, because one table with D set to one for the half loses nothing. ∎

So hiding a half **changes the emphasis and adds no evidence.** Emphasis matters when a model is too small to get everything right. It would then favour the steady tie, which is the half of the answer that cannot tell the three structures apart.

**5. It brings a fault.** The partner *did* hear the hidden voice and answered it. That answer tells the model about the voice. With h = 0 the lines can book it only as *moving* the person, so L would learn an influence that is not there. With h = 1, F would run for someone who is half seen, against the standing rule.

**Verdict.** Do not add it. Keep the half marks, because they are true: the voice's pitch is unmeasured in silence. Silence also gives the useful case for nothing. If his look strikes her face while she is silent, then what her voice does when she next speaks says whether the face was holding it.

**What to ask more often instead.** Pieces that begin just after a plain look of the partner. They too add no evidence, only emphasis, but on the right thing. *One condition:* choose such moments by what was shown *before* them, never by what followed. Otherwise the choice itself bends the rates that are learned.

### 3.5 What could be taken out

If own M ends near one, the table can still be needed, because ties also come from *hearing* (FG6) and from masks (FG2).

| What training leaves | What can go | What must stay |
|---|---|---|
| own M at one; slow parts show in separate aspects; no holding-back, no widths by place | the table (625 shares become 20), all 960 numbers, and the own voices in line (1). An average over parts returns in line (2) | the other person's voices |
| own M at one; holding-back or shared aspects in use | the 960 numbers and the own voices | **the table** |
| a leader and followers | the voices from follower to leader and between followers. The table can shrink to three tables of 25, one for each pair of leader and follower | see below |
| one ladder, other parts idle | the other three parts | a part of five places |
| support in both directions | nothing | all |

*The third row.* If the leader reads no follower and followers do not read each other, then the pair (leader, follower) changes by a law of its own. So its table of 25 is exact in silence. ∎ While looks are heard it is not quite exact, because two followers share the leader's past and not only its present (FE4 §3.2).

*The second row* is the likeliest saving, I think: **keep the table for what is heard, and drop the ties between rates.** Line (1) would then multiply only over the other person's four parts.

These cuts are made after training and by reading M. No rule in the operation decides them. None should be made now: at a start of one, idle factors cost no length in the lines and close no road.

## 4. Training data and objective

**Data.** Single Seamless Interaction recordings, both people every 100 ms, never joined in time. Each in turn takes her place.

**Objective.** CCFB2's equation in CCFD2's chained form, unchanged:

$$
\mathcal L=\mathbb E\Big[-\sum_j\log p\big(y^r_j\,\big|\,y^r_{<j},\ \Phi(s_t;x_{\setminus H})^r,\ \eta_E\big)\Big]
$$

with the brief's questions. Nothing rewards holding, and there is no new question.

**Why training would lead to ties, in order**

| Step | What is learned | How it is paid |
|---|---|---|
| 1 | parts that show in different aspects. This removes the ladder | by looks, from birth |
| 2 | who speaks, as a leader that shows | square, from birth |
| 3 | neighbours reading each other, true or false | square, once both show |
| 4 | an unseen leader, if there is one, and the cutting of false support | flat at first, then 0.03 to 0.10 nat per fall (*example*) |
| 5 | how risk grows with two parts down, not one | rare events, about 0.04 |

**What is left for ties** once the last look, the resting face and the scene are used: *that one part's being down raises the risk of the others for exactly as long as it is down.* The last look shows that it is down, but not what this means for parts that have not moved yet. A portrait has no such moments. A slow graded state fades with time, and support does not: it ends when the neighbour returns.

**A real absence, in one sentence.** The form says which parts depend on which, but nothing here teaches how fast that runs while they are apart, and it is left to `own.time`.

**Removal (Principle 5).** Set a person's own voices in M to one. A part that is struck alone then no longer puts the others at risk.

## 5. What could no training result show, because this forbids it?

- **A cause outside the four parts.** The prompt, a noise in the room, or a word that ξ does not hold can bring two parts down together. The operation can only call this support, a leader or chance. This is **size**, and it is the most serious source of false support. *In living it would matter:* he would touch one part of her, and all of her would give way, though people do not.
- **That a blow and an inner pull add up instead of multiplying.** In the lines his look multiplies the rate whatever the leader does. So the very moment of a fall says equally much about the leader, struck or not. Only the look's *whole duration* makes a sure blow uninformative. This is a **law**, and it is the brief's product.
- **That a part needs two neighbours at once:** a law, which FH2 treats.
- **That people differ in how firmly they hang together:** a law, which FH6 treats.
- Freed: nothing. This file adds no ability.

## 6. How it differs

- **Attention, state-space models, memory networks.** Nothing to add to FG3 §6, since the operation is the same. The leader is the case a state-space model with one slow number already covers. The step to support is what it lacks: a risk that lasts exactly as long as another part's place.
- **FG3** asked what support does. This file asks what would make training choose it. It corrects two points: "no hidden cause has to be invented first" is right, but it cuts both ways, since false support is found first too. And the ladder is a weaker rival than FG3 feared, if parts show apart.
- **FE4** gave parts a shared whole. In these terms that is an unseen leader by construction.

**Close relatives, plainly.** The core of §3.1 is known in psychometrics. Kruis and Maris (2016) argue that a common cause, mutual influence and a common effect are statistically equivalent for associations between yes/no items. Writers on symptom networks say that intervening on one symptom parts the two views: under a common cause it stays there, and in a network it spreads. Shalizi and Thomas (2011) show that influence between people and a shared hidden cause cannot in general be told apart from observation without further assumptions. That is a warning for §3.2. Here the assumption is that the causes are among four parts with this product law. Coupled and product hidden Markov models of voice and lips keep the two streams tied and let them drift apart. That is the voice-and-face half of this question, for speech.

**What may be new,** each a small step: that a lone fall separates support from a leader by its *time course,* also when nothing struck it, and what that is worth; the order at birth; that a hidden half adds emphasis and no evidence; and the table of what may be cut.

## 7. Verdict and open points

**It adds nothing to the operation.** It removes one condition at birth, advises against one training question, and says that support has a road to be learned.

**Main doubt.** All pay figures come from one example with strong, plain, equal parts and one leader I chose. In talk between strangers, parts may fall together mostly because someone starts to speak. Then own M would end near one, and the second row of §3.5 would be the operation to keep.

Open:
1. How well does the *best* leader do, with free speeds and more places? With five places it can keep a fall in mind longer.
2. How often does a look strike one part and not the others?
3. How much of §3.1 survives when parts are faint? A part that hardly shows is itself only news.
4. §3.4's claim holds the partner's guess fixed. It is not shown for hiding a whole person, where F runs and guesses are averaged between people, so I do not apply it there.

## Sources and what was read

**In the repository, in full:** the common instructions, the FH brief, problem-core-operation.md (from its first decision on), Report 158, FG3, the three critiques of round FG, CCFE2, seamless-interaction.md. **In part:** brief.md (Goal, Principles, most of the foundations section), CCFB2 §1.3, CCFD2 §2.0, FG6 (to the end of its §3.5), FE4 (to its §4). **Not read:** FG1, FG2, FG4 and FG5, which I know only through the critics; all other earlier designs; the other FH files.

**On the web, search extracts only; no paper was opened:** [Kruis and Maris 2016](https://arxiv.org/pdf/1606.04010); [Network Psychometrics](https://arxiv.org/pdf/1609.02818) and [a commentary on the network theory of mental disorders](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC5539126/), two of the results behind the sentence on intervening on one symptom, where I cannot say which of them makes the point; [Shalizi and Thomas 2011](https://www.arxiv.org/abs/1004.4704v1); [work on audio-visual speech with coupled and factorial models](https://www.cs.ubc.ca/~murphyk/Papers/avsr_journal.pdf). **From memory:** that relative entropy cannot grow under a function of the data, and the cost of a wrong rate. There were four searches, so "may be new" is weak.

No code, experiments or simulations were written or run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
