# FE5: small acts that do not add up

Designer FE5, round FE, 2026-12-22. Builds on FD5's table, CCFD2's join, FD6 (§3.4), FD2 (§3.4) and CCFC2 (§1.4).

**The question.** Many small contrary acts leave no trace, and one large one counts. What is shaken returns by itself. A moment can unsettle without pointing anywhere. Can the table learn these, or must we write them in as steep rates?

**The answer**
- **The table can already learn all three. No assignment is added.** One factor in the rates changes its form (§1).
- **Steep rates are not what makes small acts vanish.** A steep rate makes a small act *count little*. Ten of them still count ten times, however far apart they come. What lets them vanish is **a passing place she comes back from**. "Small" then has a learned meaning: *it shakes her more slowly than she settles* (§3.2).
- **"Small things heal, large things last" is impossible in a pool of two places,** for any rates and any telling. It needs two speeds of return (§3.1).
- **Unsettling comes in two kinds.** One loosens what she holds. The other leaves it alone and makes the next act count more. Neither can be done by telling (§3.3).
- **"No trace" is never exact.** Each small act leaves a small chance, and the table cannot make that zero.
- **The recordings pay well for loosening and little for the rest,** about 0.004 nat per act in my example. That is the main doubt.

**A share means *how sure*.** For her own row in living it says *which*.

## 1. The operation

This is CCFD2's join with three changes, listed below. r is a person, r̄ the other. k and i are places in one pool, j runs over the other pools of both people, and c_j is what is held there.

$$
\textbf{(1) rates}\quad \Lambda^r[k,i]=\exp\big(L_{ki}\cdot\chi^r\big)\prod_{j}\big\langle c_j,\,e^{G_{ki,j}}\big\rangle,\qquad \chi^r=\big(\omega^r,\omega^{\bar r},u^r\big),\qquad u^r=\big(z^r_{1:8}/z^r_{9:16}\big)\odot Q^{\top}\xi^{\bar r}
$$

$$
\textbf{(2) state}\quad c^r\leftarrow \mathcal S^r\Big[\mathrm{norm}\Big(c^r e^{\Delta t[\sigma(\Lambda^r-\mathrm{diag}(\Lambda^r\mathbf 1))+\ell^r\mathrm{diag}(E\xi^r+g^rF_{\omega^r}u^r)]}\Big)\Big],\qquad z^r\leftarrow z^r+v^r\Delta t\,\psi(\xi^r,\xi^{\bar r},c^r,c^{\bar r})
$$

$$
\textbf{(3) read}\quad p\big(Y^r_j\mid Y^r_{<j}\big)=D\big(c^r_{t_j},\eta^r\big)
$$

**Seven assignments:** u, χ, Λ, c, the draw 𝒮, z, read. The diagonal is written out.

**The marks**
- **ω** is *seen*, *hidden* or *absent*, one per person. Both people's marks enter χ. ξ is zero unless its owner is seen.
- **σ** is 1 while the two are together, seen or hidden. While they are apart it is untrained (`own.time`).
- **ℓ and 𝒮.** For a row held as a guess, ℓ = 1 and 𝒮 does nothing. For her own row in living, ℓ = 0 and 𝒮 draws one place in each pool.
- **g** is 1, except for his row in living, where it is 0: her own act is not news about him.
- **v** is 1 while both are seen. In living it is 0 for her row, so only the numbers about him are written.

**What differs from CCFD2's join**
1. **A person's own look has left the rates** (CCFD1's repair). It tells about that person and does not move them.
2. **What is held in other pools enters as an average of rates, not as the rate at the average.** Suppose a second pool holds "shaken" at 10 %, and shaken multiplies a rate by 50. The right average factor is 0.9 + 0.1 · 50 = 5.9. The exponential of the average gives 50^0.1 ≈ 1.5, four times too small. *The product in (1) is exactly right as long as the pools are independent in the guess,* because the expected flow out of k is then c_k times the average factor of each pool. For a drawn row it is the same law, since ⟨c_j, e^G⟩ is then simply e^G at the place she is in. So guess and course no longer part at the first step. They part later, because whoever has crossed was more likely to have been shaken. That is doubt shared between pools (FE4). I offer this change to FE1.
3. **A pool does not read itself.** Row k already says what happens *given k*. An own-pool factor could only make a guess feed on its own firmness. This closes FD5's §3.5 and is **form**. FD5 left the column free in order to see whether a share comes to mean *how much*. Here that can never show.

## 2. What is learned

- **State.** c: per person, four pools of five places. z: per person, sixteen numbers.
- **Input.** ξ: 32 numbers summing up the last 0.8 s of face, head and voice.
- **Weights,** shared by both people and all pairs: L (for each of 80 ordered pairs of places, 6 marks and 8 channels), G (for the same pairs, one number per place of the 7 other pools), Q (32 × 8), E (20 × 32), F (two tables of 20 × 8), ψ and D.
- **At birth.** L's constants are spread so that stays run from about a second to some minutes. L on the channels and G are zero, Q is not, and z starts from learned values. **Every sign is free.**

No place is marked as passing. A place is passing if its learned way back is quick.

## 3. What can be shown by hand

**The measure.** *The trace of an act after a quiet time T* is the difference it still makes to what is held. In a quiet stretch that nothing tells, with rates that stand still, what is held is a row vector and passes through a fixed table M(T). So the trace is (change made by the act) · M(T), and it fades in the few speeds that M has.

### 3.1 What steep rates cannot do

**Claim 1.** *If leaving a place cannot be undone, the chance of still being there after any string of acts is exp(−Σ_n h_n).* Here h_n is the leaving rate added up over act n (the quiet rate adds its own share). Order and spacing do not matter. *Proof.* The place knows nothing about earlier acts, so its rates depend only on the present moment, and rates over time add. ∎

This corrects the usual reading of CCFC2's example. With a leaving rate λ₀e^u, ten acts of size 1 make her leave with a chance of 1 %, and one act of size 10 with 99.9 %. That is a statement about *size*. A thousand acts of size 1 make her leave with about 60 %, however far apart they come. *They do add up.*

**Claim 2.** *In a pool of two places, small and large acts heal at the same speed.* With quiet rates α and β, the difference between two courses of the guess shrinks as e^{−(α+β)T}, whatever made it: a change, a sign, one act or many. *Proof.* p′ = α − (α + β)p is linear, so differences shrink by one factor. ∎ So "the small one is gone and the large one is still there" needs at least two speeds. That means three places, or a second pool.

**So the simplest rival has two parts:** one quick pool that reacts, and one slow pool in which size alone matters. It lacks only one thing: *whether two small acts came together or apart* makes no difference to what lasts.

### 3.2 A passing place

Let 1 be held, 2 the other side, and 1′ a place she comes back from at rate r. An act adds up to a dose a on 1 → 1′ and to a dose b on 1′ → 2.

**Claim 3.** *Take N acts at least a time g apart, with the way back never slower than r. The chance that they carry her across is at most*

> N · ab · ( ½ + 1/(e^{rg} − 1) ),

*if the two rates rise and fall together within an act. (Without that condition, put 1 for ½.)* *Proof.* The share in 1′ at time t is at most what flowed in earlier, each part faded by e^{−r·(time since)}. What crosses is at most this share times the rate of 1′ → 2, added up. Within one act that gives ab/2. From the act j before, at most ab·e^{−rgj}. Sum over j and over acts. ∎

**What follows: spread thinly enough, any total leaves nothing.** Keep the total dose D = Na fixed, with b = a, and spread the acts over a time T = Ng. Since 1/(e^x − 1) ≤ 1/x, the chance is at most

> D² · ( 1/(2N) + 1/(rT) ),

which goes to zero as the acts become many and wide apart. In Claim 1's place the same total leaves 1 − e^{−D}, always. *No steep rate is used.*

**Where "small" ends.** Under a steady push, let both steps go at rate v, with return r. The mean time until she has crossed is (2v + r)/v². *Proof.* T₁ = 1/v + T₁′ and T₁′ = 1/(v + r) + r/(v + r) · T₁. Solve. ∎ For v well below r, she crosses at rate v²/r. For v well above r, at v/2. The bend lies near v = r. So the border between small and large is not a constant that we choose. **It is how fast she settles.**

**Steepness is built up, not chosen.** Each passing place on the way adds its own weight. Under a weak steady push of size u, the crossing rate grows as e^{(ℓ₁+ℓ₂−ℓ_r)u}, where ℓ₁ and ℓ₂ belong to the two steps and ℓ_r to the way back. All three are learned, and any may be zero or negative. Few places give little steepness. This is a known law of such schemes: sensitivity is limited by the number of places that the push makes her leave faster (Owen and Horowitz).

**Is the exponential then our choice of steepness?** Partly. It makes the logarithm of a rate linear in the channels. But ξ is itself a learned, bending summary, so within 0.8 s any curve of size is open to training. *Beyond* 0.8 s, only passing places can tell bunched from spaced.

**The same with two pools.** One pool holds the side. Another is firm or shaken, and shaken multiplies the leaving rate by e^G. Let one act bring a dose a of shaking and a dose h of leaving. With quiet leaving rate λ₀ and return r, the acts add at most

> N · { h · [ 1 + e^G a ( ½ + 1/(e^{rg} − 1) ) ] + a·ε }, ε = λ₀e^G / r.

*Proof.* As above. The last term counts those who fall across by themselves while still shaken. ∎ **ε is the honest remainder.** Someone shaken returns with a chance of about 1 − ε, not with certainty.

*Example,* with λ₀ = 1/30,000 per second, h = 0.002, a = 0.1, e^G = 50 and a return in 5 s:

| ten small acts | at most |
|---|---|
| 30 s apart | 8 % |
| 1 s apart | 31 % |

So spacing makes a factor of about four with ordinary numbers. Size is dealt with separately, through h.

**Which arrangement?** Within one pool, two sides with a passing place each take four of the five places, and the doubt is exact. With two pools, one "shaken" serves every side, but guess and shaking are kept as if they were independent.

**A shared passing place inside a pool does not work.** If 1 and 2 lead to the same place s, her next course no longer depends on where she came from. So the chances of returning to 1 and to 2 add up to at most 1, and *the two sides cannot both be returned to reliably.* ∎

**The sign is open.** If G is negative, a first small act makes the next ones count *less*. People get used to things, and spaced repetitions often teach more than bunched ones. The form allows "small acts prepare", "small acts harden" and "small acts do nothing", and training decides.

### 3.3 Unsettled, but not pointed anywhere

**Claim 4.** *Telling cannot unsettle everyone.* Telling multiplies the odds of 1 against 2 by one factor, whatever is held. If it makes those who lean to 1 less sure, it makes those who lean to 2 surer. ∎ So an act after which *both* are less sure must be a change. This gives FE2 a class of moments that part the two words cleanly.

**The first kind: loosening.** An act adds a dose h to 1 → 2 and to 2 → 1. The distance from the even split shrinks by e^{−2h}. The memory of the side is really lost.

**The second kind: shaking.** An act moves 1 → 1′ and 2 → 2′ alike. **The odds of the sides, c₁ + c₁′ against c₂ + c₂′, do not move at all,** because the act carries nothing between them. What has changed is only what the next act will do. After a quiet time of a few 1/r it is over, up to ε.

| | which side | after a few 1/r | the next act |
|---|---|---|---|
| nothing | kept | – | as before |
| loosening | partly forgotten | still forgotten | as before |
| shaking | kept | as if it had not been | counts more, or less |

FD6 could not unsettle her without also hurrying her clock (CCFD3). CCFD3's repair, jostling whose size the moment sets, gives mostly the first kind. The second needs a place of its own, which the table has. **For her own row** the second kind is a real place: for some seconds she *is* somewhere else, with her side intact.

### 3.4 Small signs are another matter

His small acts may also *tell* how she is while she is hidden. Such signs do add up in the guess, and for a guess that is right (CCFC2). FD2 lets small contrary signs vanish because its state is too small to keep account, a limit that no forecast would choose. Here nothing is limited. Signs add up as long as they are fresh, and *acts* need not. For her own drawn row the question falls away: nothing tells her where she is, so his small acts can only move her or not.

### 3.5 What this gives up against FD6

FD6's strong pool ignores spaced pushes through its room of δ/(1 − e^{−u}). Claim 3 contains the same sum over fading past pushes. The rest compares as follows.

| | FD6's strong pool | Here |
|---|---|---|
| Endless small acts | no trace, up to chance crossings | a small chance each, so they do add up in the end |
| How deeply she is shaken | by degrees | one step per passing place |
| Needs strength | yes | no |
| Speed of return | the pool's clock, bound to its strength | a rate of its own |
| Doubt about him stays exact | many courses | yes, in one pool |

For *truly endless* small pushes, FD6 is better. For the recordings the difference cannot be seen.

## 4. Training data and objective

**Data.** The Seamless Interaction train split, both people every 100 ms, single recordings of about three to five minutes, never joined in time.

**Objective.** CCFB2's equation in CCFD2's chained form: score a piece, show it, score the next.

$$
\mathcal L=\mathbb E\Big[-\sum_{j}\log p\big(Y^r_{t_j}\,\big|\,\Phi(s;\,x_{\setminus H},\,Y^r_{<j}),\ \eta_E\big)\Big]
$$

Mostly r is hidden and the other is visible. Here x is what both people show, H what is hidden, Φ the run of lines (1) and (2), and η_E what is known from other recordings. The read is not told the time. No term asks for holding, healing or change.

**The cases that matter,** chosen by place in the recording and not by meaning: r is hidden, the other acts several times, and the pieces asked about lie *between* the acts and *half a minute after* them. All are shown and scored as they come.

**What each ability is paid, in nats**

| Ability | Who pays | How much |
|---|---|---|
| Loosening | the forecast at once: "after this, be less sure" | *Example:* 90 % should have become 70 %. Staying at 90 % costs 0.7 ln(7/9) + 0.3 ln 3 ≈ **0.15** per case, if the side shows plainly |
| Coming back | a later piece of someone just shown shaken: the old side, not either side | up to ln 2 per case |
| Bunched against spaced | later pieces after strings of acts | small, see below |

**The small one.** A rival blind to spacing must give every act the average chance h̄. For rare crossings it loses E[h ln(h/h̄)] per act. With the example's bounds, 0.031 and 0.008 per act in equal parts, that is about **0.004 nat per act**, or 0.04 for a string of ten, *if the side shows plainly.* If it does not, less.

**What is not paid at all.** If acts of some size have no effect even when bunched, training simply ignores them. That is no resistance. **Only the contrast between bunched and spaced shows that small acts were felt and healed.**

**The road from birth**
1. E and D are learned from the ordinary forecast, and F from the first cases that hide one person.
2. **A quick reaction to his acts that shows on her face.** First order, common and well paid. This fills quick places or a quick pool, though nobody asked for a passing place.
3. **What his acts change in a slow pool.** First order at Λ, once she leans.
4. **The interplay:** G between the quick pool and the slow one. Its slope is zero while the quick pool stands still, and first order once it moves with his acts. So the two-pool arrangement has a road without a gap. In one pool, both L columns start at zero, and their joint effect starts with their product, so it must wait for step 3.

*I therefore expect the two-pool form, if any.* That is why change 2 in §1 matters. Without it the guess would undervalue being shaken by the factor of four shown there.

**What simpler solution would training prefer?**
- *A trace of his recent acts.* If the quick pool is driven by his acts alone, "she is shaken" is only another name for "he has lately done things". What parts the two is **a look at her between two acts.** If she is shown settled, the next act should count like a first one. A pure trace of his acts would not care. The chained form contains exactly this case, and E is the weight that learns it.
- *A better summary ξ.* It handles anything within 0.8 s, so bunching inside one window proves nothing.
- *Slow and graded.* One slow number adds every trace: the sum of its small acts counts in full, however spaced (up to its own slow fading). It cannot do step 4 without a second, quick one that multiplies it.

**CCFD2's point, taken over.** It asked that FD6's claim be rested on strings of his acts and not on chance changes. This is done here. The result is sobering: his acts do separate the forms, but the pay is of the same small order as before (0.009 nat per triple there).

**A real absence, in one sentence.** Nothing here teaches it: the clock while apart is `own.time`, and if it stands still, someone shaken when he leaves is still shaken when he returns, because settling needs time that runs.

**Removal (Principle 5).** Set G to zero and give all places of a pool one way back. Then ten acts 30 s apart should move her as much as ten acts 1 s apart.

## 5. What no training result could ever show, because this forbids it

- **Small acts that leave exactly nothing, for ever.** Rates are above zero, so each act leaves some chance. Form.
- **How many small acts there were,** beyond a few. A pool counts at most as far as it has places. Size.
- **A return with a course of its own.** From one passing place she returns at a constant rate, so the first second is as likely as the tenth. Two passing places in a row soften this. Size.
- **Being shaken by degrees,** within one pool. Being somewhere excludes it.
- **That a share comes to mean *how much*.** The own-pool factor is left out. Form (§1).
- **That shaking hits several pools at one blow.** They can all read one shaken pool, but they cross one by one. FE4's subject.
- **That one is unsettled by one's own act.** ξ^r left the rates. A price of CCFD1's repair, and a real one here.
- **That what he holds unseen moves this pair differently from others.** It enters through G without pair numbers, as in CCFD2's join.

**Which readings survive mixing?** CCFD1's repair fixes places that *show* differently. If shaken and clear show alike, their rows in E are equal and the two can be mixed without changing any forecast. Then no single weight means "return". So **read the ability from the forecast and not from the weights:** give the trained model the same acts bunched and spaced, and compare what it expects half a minute later. That comparison is the same under any mixing.

## 6. How it differs

- **Attention** weighs stored moments. It could tell bunched from spaced acts by their times, but nothing in it is shaken or returns, and a look at her in between would be only one more stored moment.
- **State-space models.** In one linear, diagonal layer every act leaves its trace regardless of the others and of what is held. Two such layers with a product between them can imitate this. The table does it in one step, and what heals depends on what is held.
- **Memory networks** address slots. None here.
- **Gated networks,** if large enough, can represent all of this, without rates that can be read or bounds from the weights.
- **FC2 and FD5** could already do it within one pool, but did not say so. New against them are the averaged factor and the closed own-pool column. The rest is an *account* of what the table can do.

**Close relatives, plainly.** All ingredients are known.
- *Passing places that must be crossed before one falls back* are the principle of kinetic proofreading and of multi-hit models. Rates that rise exponentially with a push are Bell's law for bonds under force.
- *Owen and Horowitz (2023)* bound how sharply any such scheme can respond.
- *Fusi, Drew and Abbott (2005)* give a synapse hidden places that differ in how easily it changes. "Shaken" is such a place, but one entered through another person's acts and left again within seconds.
- *Escola and others (2011)* let a stimulus drive the transitions of a hidden Markov model.
- *Partner-influenced hidden Markov models* of couples in therapy (2018) let a speaker's next state depend on the partner's behaviour. As far as extracts show, they do not treat spacing.
- *Groves and Thompson (1970)* describe repeated stimulation as two processes, one that weakens the response and one that strengthens it. This is the free sign of G.

**What may be new,** in small steps: that healing and lasting together need two speeds, so no steepness replaces a passing place; the bound for spaced acts as a statement about an inner state; loosening against shaking, and that neither can be told; averaged rates between pools as what keeps guess and course together; and the look between two acts as the case that parts "she is shaken" from "he was active".

## 7. Open

1. **Are there enough strings of small acts in ordinary talk, with an effect half a minute later?** The main doubt. If not, G stays near zero, and this file adds only the change in line (1).
2. Does the quick pool become *hers* or only a trace of *his* acts?
3. How large does the error grow when crossing and being shaken are tied together, over a long string?
4. Do people's small acts prepare, harden or do nothing? The form does not say, and I found no source on faces in conversation.

## Sources

**In the repository, in full:** the common instructions, brief.md, problem-core-operation.md, the FE brief, FD2, FD5, FD6, CCFD1, CCFD2, CCFD3. **In part:** Report 155 with its neighbours, CCFC2 (sections 1.1 to 1.5), CCFB2 (section 1.3 and its part on FB1), FC2 (sections 3.4 and 3.5), research/seamless-interaction.md (lines on lengths and sessions). **Not read:** FD1, FD3 and FD4, except through the critics, and the other FE files.

**On the web, only search extracts or abstracts, no paper read:** [Owen and Horowitz 2023](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC9995461/); [Fusi, Drew and Abbott 2005](https://pure.psu.edu/en/publications/cascade-models-of-synaptically-stored-memories/); [Escola and others 2011](https://seanslice.github.io/assets/pdf/escola_2011.pdf); [partner-influenced models of couples, Interspeech 2018](https://www.isca-archive.org/interspeech_2018/nallanchakravarthula18_interspeech.pdf); [Smolen, Zhang and Byrne, on spaced learning](https://arxiv.org/pdf/1606.08370); [Groves and Thompson 1970](https://bvbvf1.bib-bvb.de/vufind/PrimoRecord/cdi_proquest_miscellaneous_84686109). **From memory:** kinetic proofreading, multi-hit models, Bell's law. One search per topic, so "may be new" is weak.

No code, experiments or simulations were written or run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
