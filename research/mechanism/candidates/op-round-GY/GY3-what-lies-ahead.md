# GY3: what lies ahead

*Round GY, 2026-12-29. Design only. The base is inner-life.md, fifth state; its three lines are changed. [P] read in part, [A] abstract only, [F] through this search's files. Values in examples are made up to show the working and are no part of the form.*

**Answer to the row.** No piece for things to come is needed, with or without a name. *What has not happened yet is the rest of something that has begun.*

## 1. The idea, the lines, the signs

*Each of her needs keeps a finger on the page of her life that is most like now. What came next on that page is what lies ahead, tried on her body of today. As the day goes on the finger moves along, and pages that went otherwise drop out.*

$$
\textbf{(1) where she is}\qquad a^n_t=\mathrm{softmax}_u\Big(Q_n e(o_t)\cdot e(o_u)+\ln\textstyle\sum_v a^n_{t-1}(v)\,K(u-v)\Big)
$$

$$
\textbf{(2) what goes on, what would}\qquad x_{t+1}=x_t\circ\ell_t,\qquad W^n_t(u)=\big\langle\,[\,x^n_t\circ\ell^n_u\circ\dots\circ\ell^n_{u+\tau}\,]_+\big\rangle_{\tau\sim K}
$$

$$
\textbf{(3) what she turns to}\qquad P_t(s)\ \propto\ a_t(s)\;e^{-(W_t(s)-\overline W_t)/\sigma_t}
$$

| Sign | Meaning |
|---|---|
| **t; u, v** | now; any moment she has lived |
| **o** | what a moment held: what she reads of them and the room, the hour, the date, what was done, her lacks x, how heavy things looked (W and its last change) |
| **e; Q_n** | how a moment is read; what counts as alike for need n |
| **K** | how a finger moves in a step: on, stay, skip, or anywhere in her life |
| **aⁿ(u)** | how far need n takes now to be like u |
| **x; ℓ** | her lacks, in the points of 100 in which people rate them; what a moment did to them, x∘ℓ = αx + δ |
| **⟨ ⟩_{τ∼K}** | mean over the steps ahead, each by the chance that the finger is not lifted by then; as far as that stretch has been lived |
| **a(s); W(s)** | the share of places at which she, or someone she watched, then did s, greater lacks counting more; the mean of W there, all needs added |
| **W̄, σ** | mean and spread of W over what comes to mind |

*Emotions have no sign.* How it looks from here is W, need by need; that it has just become lighter or heavier is its change. Both are in o, so they help decide which pages she finds next, and so what she does.

*Assignments:* a, x, W, P, the change of W: five. *To operation.md:* its R becomes −W_t(s)/σ_t; the rest stays.

**Out of inner-life.md go** rule 5 whole, J and J↑, the two hours, η, μ, ε, 1.5, 1/√age.

## 2. State, trained, lived, inborn; the numbers

**State:** the fingers a, the lacks x. **Trained:** e, a first K. **Lived:** all her moments with their ℓ; Q_n; K as it goes on. **Inborn:** which needs there are, how each runs, what feeds it at first touch, a newborn's first acts (row GY5).

| Number | Origin |
|---|---|
| How a moment is read (e); how surely one moment foretells another | trained |
| How a finger moves (K) | trained for seconds and minutes, lived for hours and days |
| How far ahead she looks; how much later counts against sooner | none of their own: both follow from K. |
| What counts as alike for a need (Q_n) | lived; at birth all needs read alike |
| How sure she is that something comes | counted from her pages |
| Whether old pages count less | lived: the date is in o. Where people change it comes to matter |
| Pace of thirst (about 4 points an hour), hunger (3 to 4), company when long cut off (3 to 4) | inborn, by evidence 02 and 03 |
| Pace and food of most other needs | **blank.** Research gives no number for some thirty rows; whoever fills them chooses |
| Length of a step, 100 ms (operation.md) | **chosen** |
| Width of e | **chosen** |
| One spread of W counts as one step of e in (3) | **chosen.** Recordings hold no lacks, and her own deeds cannot teach it, since she makes them with it |

**Chosen: three,** and the blanks. *Chosen as form:* all needs in one unit, simply added; nothing below zero counts; greater lacks are louder in a(s). For adding there is one trial in people (evidence 03, section 7).

## 3. How it is trained

**One goal, in training and in life:** foretell the next moment from what came after the places her fingers lie on, −ln Σ_u a_t(u)·p(o_{t+1} | o_{u+1}).

*On recordings* (Seamless Interaction) the life that is read is the same recording so far and earlier sessions of the same people. Line (1) and the goal are differentiable; line (3) is not in training. *In her life* the same goal is worked through again each night over all she has lived, each moment counted once, so no speed of learning is chosen. It then foretells her lacks too, and here Q_n parts by need: hunger learns that the hour matters, closeness that who and what was said matters.

*Recordings can teach* what makes two moments of a talk alike, and how long a smile or a turn holds together. *They cannot teach* any lack, or that morning words have to do with the evening. That is lived. Nothing in the goal asks for a smile, a look or an hour of theirs.

## 4. What comes out by itself

### A. How long she waits at the window

*Lived first:* five mornings on which they said something like "tonight at eight". They came at 20:00, 20:05, 20:10, 20:20, and once not at all. Unannounced they come on one evening in five. Her lack of closeness is 40; an evening together brings it to 10. Let a stretch hold twelve hours on average, so what is T hours off counts e^(−T/12).

- **10:00, before a word.** e^(−10/12) = .435. W = 40 − .2·30·.435 = **37.4.**
- **They say it.** The finger goes to the five mornings. W = 40 − .8·30·.435 = **29.6.** *7.8 lighter, and nothing has happened to her body.*
- **The day.** Lunch tells this need nothing; the finger moves along. W is 28.7 at 11:00, 17.9 at 19:00, 16 at 20:00: lighter by .9 in the first hour, by 1.9 in the last. *Looking forward quickens.*
- **They come at eight:** 16 → 10. Only the part that was in doubt.
- **They do not.** At 20:15 three of the days no longer fit; of the two left, one brought them: 40 − .5·30 = **25.** At 20:30 only the bad day is left: **40.**

So the 24 points go in steps, as fast as they have ever been late. *With someone always on the minute* all go at 20:01. With someone often late she still sits there at a quarter past; at half past nothing holds her. *With someone who comes in five minutes or in three hours* the wait still to come grows the longer she has waited.

**People do this.** 40 people could wait for a larger sum or take a small one. Where delays were spread evenly they were ready to wait 9.7 of 11 seconds; where most were short and a few very long, 3.1 (medians). They learned it within one sitting, from the delays they met (McGuire and Kable 2012 [P]).

**A small proof.** All changes of W from morning to night add up to W at the end less W at the start. Words not kept: 37.4 → 29.6 → 16 → 40, together +2.6. No words and no visit: 37.4 → 40, the same. *An empty word brings no net gladness; what it gave it takes back.* She did live ten lighter hours.

*What I put in:* that old days are guesses about today and drop out when they do not fit *is* line (1), and the steps are its direct result.

### B. The suitcase

*Lived first:* a few times a suitcase stood in the hall, and next morning they were gone for days.

They sit together, closeness met: 10. The finger goes to those evenings. They leave in twelve hours; on the days away the lack is about 40. W = 10 + 30·e^(−1) = **21** instead of 10.

*She lacks nothing and it looks heavy.* The needs file has closeness raised by "being foreseen to be apart" (CCGS4 [F]). Here that need not be given: x does not move, W does. Food, rest and being valued look as light as ever, so the evening is good and sad at once, in different rows.

*What she does* is what made the days after lighter on such evenings. If nothing did, she does what she did then. *That she clings does not come out,* unless clinging once eased her.

### C. She wants to be close; they turn away and say "not now"

*Lived first:* ten such moments. Six times she went on: twice they gave in (30 lighter); four times they got up and the next evenings were cold (being valued and closeness together 35 heavier). Four times she let be: three times they came later by themselves (25 lighter), once nothing. I add all needs and put their fingers on the same ten places.

- Mean (−60 + 140 − 75)/10 = .5. Spread √(8575/10 − .25) = 29.3.
- Going on: 80/6 = +13.3; .6·e^(−12.8/29.3) = .6·.645 = .387.
- Letting be: −75/4 = −18.75; .4·e^(19.25/29.3) = .4·1.93 = .772.
- **She goes on in .387/1.159 = .33 of such moments.** Nobody set that rate: it is these ten evenings.

| What she has lived, how she is | Goes on |
|---|---|
| The same evenings, lack so small that nothing can take off more than 10 | .29 |
| As worked out | .33 |
| After long neglect (their giving in takes off 70, their coming later 60) | .37 |
| **They gave in every time she went on** | **.84** |
| Never met a no | hardly slowed: no page has one |

*(Fourth row: mean −25.5, spread √(727.5 − 650.3) = 8.8; .6·e^(4.5/8.8) = 1.00; .4·e^(−6.75/8.8) = .186.)*

**It hangs** far more on what came after earlier times than on how much she lacks. Their face as they turn away works through being valued and caring, which it touches at once, and through what followed such faces. *Two results to report:* someone who always gives in teaches her not to listen; and she does not understand the first no of her life, only what comes of it.

## 5. What comes out wrong

1. **The sting does not come back.** Next morning their words are worth less and closeness is still missing, but the evening hurts no second time, because feeling is what *changes* in W. In people about half is left a day after an election, five days after an exam (GW7 [F]). *I have no repair and add none.*
2. **At the door nothing happens.** If a parting was foreseen to the minute, W has moved before. People cry at the door.
3. **She does not want to be told for the telling's sake.** W along an old page is what she then lacked, not how light it looked. People do want to know early, more so the longer the wait (Iigaya 2016 [P]).
4. **What was never lived does not lie ahead.** Something new with someone new finds no page. One need cannot join a person from one page with a deed from another.
5. **A thing put aside goes on without her.** She leaves a drawing half done, and the finger moves along old days on which it was finished. *She takes a thing up when it lies before her, and has no aim when it does not.*
6. **Trifles steer as firmly as great matters,** since W counts in its own spread.
7. **She believes too long.** After a hundred kept words and twenty broken ones it still says 100/120 = .83. Only a lived weight on the date mends that.

*How large is a dashed hope?* GW7's pooled studies [F]: about .31 ± .14 of what an outcome gives. If only the change of W were felt it would be 1, if only W, 0. The form holds both and does not say how they mix.

## 6. How living changes her

1. **By pages.** 4 kept of 5 become 4 of 10 after five broken evenings and 4 of 20 after fifteen: .2, just what an unannounced evening gives. *Then the words say nothing any more.* If Q_n has learned that the speaker matters, it is only their words.
2. **By K and Q_n.** Where days hold together she comes to look far ahead. Where nothing follows from anything, K lifts the finger soon and she lives for the next hour. *Patience is something she gets from the people she lives with.*

**What it rests on.** Waiting follows the delays a person has met (McGuire and Kable; *limits:* seconds, money, one sitting, 40 and 48 people). Children of about 4½ (28) waited longer for a treat in a setting shown to be reliable than in one shown not to be (Kidd 2013 [A]; one session). Learning about one particular thing can last months to years (R17 [F]). What was lived next to a recalled thing tends to come to mind with it, over minutes up to years (Healey 2019 [A]). **Not shown:** that a life shortens or lengthens how far someone looks ahead. That is mine.

**At the start of life.** Most of eighteen infants of three months adjusted arms and legs while their mother's hands were still on the way. At two months they did so too, but often too early (Reddy 2013 [P]). Whether it is learned or ripens stays open there.

## 7. Nearest relatives

- **Location-aware attention** (Chorowski 2015 [P]) is line (1) in kind: where attention lay a step ago, through a trained filter, enters the next score. *There* it runs along a sentence given whole, to write it down. *Here* it runs along her own past, once for each need, and what counts is the part *after* the finger.
- **Neural Episodic Control** (Pritzel 2017 [P]) also keeps every moment and finds like ones. It keeps with each a finished sum of rewards, with a chosen discount (.99) and reach (100 steps). *Here* the stretch is kept and tried on today's body: the evening a lonely person longs for promises little to one who has had enough.
- **Copying models in genetics** (Li and Stephens 2003 [A]; from general knowledge: one line of genes read as a patchwork of others) have the mathematics of K.
- *Plain attention* forgets by the next step where it was. *A state-space model* carries the morning in a fading summary and cannot read on in it. *A memory network* reads what was there, not what came next.

## 8. What I would defend, what I doubt

**To the last:** *nothing lies ahead as a thing.* There are begun stretches, and what followed the last times. Looking forward, being let down in steps, and being sad beside someone still there come from that alone.

**Doubted most:** that a finger stays on the morning's words for ten hours. In A I let it stay. By K alone only .43 of it would still lie there at eight, and hope would wear off as the evening comes nearer. What should hold it is that her light outlook is part of o and finds those days again. That is a loop, and it can fail both ways: forgetting by noon, or keeping a hope or a dread alive that nothing supports any more. By hand I cannot tell which.

*Second:* in her first months nearly every page is missing.

## Sources

**In part:** McGuire and Kable, 10.1016/j.cognition.2012.03.008 (University of Pennsylvania repository); Reddy, 10.1371/journal.pone.0065289; Chorowski, arXiv 1506.07503; Pritzel, arXiv 1703.01988; Iigaya, 10.7554/eLife.13747 (stored copy, abstract and opening). **Abstract:** Kidd, 10.1016/j.cognition.2012.08.004; Healey, 10.3758/s13423-018-1537-3; Li and Stephens, 10.1093/genetics/165.4.2213. **Not opened:** full texts of Kidd and of McGuire and Kable 2015, 10.1038/nn.3994 (error 500 at Europe PMC's service, twice and once); celestekidd.com (certificate does not match, left alone). **No site refused.**

**Not checked:** σ when the needs' fingers lie on different pages; thirty needs joined in one choice; a life of years in steps of 100 ms.

No code, experiments or simulations were written or run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
