# HB4. A colony without a boss

*Designer HB4, round HB, 2026-12-29. Read of the project: brief.md, the round's brief, evidence 04 and 02, and the parts of R02, R10, R16, R17, R22 named below. Nothing of the older form.*

## 1. The idea

Every moment she has lived is like a bee that came home: it knows where it was and what it brought. When she lacks something, the moments that would bring it now call out, others nearby join in, and she goes where the calling is loudest. Nobody keeps a list of her wants; a want is only many moments calling for the same place, and it ends when too many have come home with nothing.

**What the bees taught, and what I took.**

- *The crowd decides without a chief.* In a model of swarms choosing a home, two equal sites of low worth leave the swarm undecided; two of high worth make it take either one, by chance (Pais 2013).
- *There are two kinds of "stop".* House-hunting scouts silence dancers for **other** places (Seeley 2012). Attacked foragers silence dancers for the **same** place (Nieh 2010). Both are in line 1: the softmax, since the floor is finite, and the minus sign of a moment that did harm.
- *Those who come home empty set the colony free.* Ants with strong trails get stuck on a poor source. Crowding, which sends ants away unfed, lets them move over, in the model even if the trail never fades (Grüter 2012). So she has no clock for tiring of something.

### The lines

(1)  τ ẏ = softmax(β (x + y) Pᵀ) · diag(G n) · P − y

(2)  ṅ = r − a ∘ n − E x

(3)  P ← [P ; (x + y)/|x + y|],  G ← [G ; −ṅ]

| Sign | What it is |
|---|---|
| x | what is around her now, as one row: things, the person, their face and voice, her own doing as she feels it |
| y | where she is being pulled, in the same space as x. Its doing part is what she does and shows |
| P | the places: one row for every moment lived |
| G | what each of these moments brought: for every need, how fast the lack was falling |
| n | the lacks, one number for each need. Below zero means more than enough |
| r, a | how each lack fills by itself, and how it returns to rest |
| E | what feeds or hurts at first touch |
| β, τ | how closely places must match to call together; how fast the pull moves |

G n is every lived moment's answer, with a sign, to *what would you do for what I lack now?* The query is x + y: moments are woken by what is there *and* by where the calling already goes. That second part is the dance. Rows are laid without pause, so the sum over rows is an integral over lived time.

**What is handed back** is y and nothing else. What she feels is its shape: long or short, gathered on one place or torn between two, turned towards or away.

## 2. State, trained, lived, inborn; the numbers

- **State:** y (seconds) and n (minutes to days). A mood is n: while a lack lasts, it weights *every* moment she has ever lived, so the whole day looks different. It ends when the lack ends.
- **Lived:** P and G. Who she is, is these two.
- **Trained:** the encoder that makes x, β, τ, and the rows P and G begin with (section 3).
- **Inborn:** which needs there are, which fill by themselves, which are raised by something that happens (evidence 04), and first touch: sweet, warm, hurt, a face, a voice. Newborns already suck differently when they hear a happy voice than a sad or flat one (43 newborns; 10.1111/infa.70087, abstract).

| Number | From |
|---|---|
| Encoder, β, τ | trained |
| Length and gifts of the first rows | trained |
| How many first rows, how wide the space | size of the network; two, chosen |
| P, G as she lives | lived |
| r, a and first touch E, *in kind* | inborn, evidence 04 |
| r, a, E, *in size* | **mostly without a source** |

The last line is the debt. Each need has three sizes. For company one is measured (N2); for food, water, sleep and passing water the order of magnitude is known. For about thirty needs that leaves roughly **ninety sizes which neither research nor recordings give.** I set none of them, but someone must. Counting honestly: **two chosen, about ninety unsourced.**

## 3. How it is trained

**On what.** Seamless Interaction: over 4,000 hours, two people in a room, sessions of about an hour, strangers and familiar pairs. Each person in turn is "she".

**With what goal.** One: from everything up to now, the doing part of y should make the person's next doing likely. No second term, so no weight between terms. Rows are laid *during* the recording and gradients pass through them, so she learns to use what was just lived. Nothing in the goal concerns the other's smile, attention or staying. The lacks at the start are unknown; they are fitted for each person and thrown away.

**What the recordings can teach:** which looks and sounds lie near each other, how closely places must match, how fast a pull turns and how it looks on a face.

**What they cannot:** hunger, sleep, hurt; a wish that lasts longer than an hour; what follows weeks after a refusal. They also underdetermine the lacks: the same smile fits many. Part was played by actors. The rest must come from the inborn part and from living.

**A danger.** The trained first rows also carry what strangers wanted. She is born with a faint average of other people's wants, which her own rows thin out only slowly.

## 4. What comes out by itself

### First, how a pull settles, starts and stops

*Two places that call equally.* Let their rows be at right angles, with equal numbers of rows and equal answers v, and nothing around that favours either. Then y = v(s₁p₁ + s₂p₂) with s₁/s₂ = exp(βv(s₁ − s₂)). With D = s₁ − s₂ and s₁ + s₂ = 1:

D = tanh(βvD/2).

Near zero tanh is a straight line, so the undecided state holds while βv < 2 and tips when βv > 2. With small lacks she stays between the two, without going. With large ones she takes one, and small things settle which. This is the bees' value-sensitive choice, *but it is not a surprise: I chose the form to have it.*

*What becomes of the minority.* At βv = 3, D = 0.86: the loser keeps (1 − 0.86)/2 = 7 in 100 of the floor. It is not persuaded and not erased, only quiet. When the winner's lack is met, its answer v falls, and the loser is the loudest left.

*How she stops.* In two ways, neither written as a rule. The lack is met, and all its moments fall silent together. Or it is not met: M fed moments (gift g) and m empty ones (gift −h, since the lack was rising) stand at the same place, and the pull there is

n (M g − m h)/(M + m).

It falls fast at first, then more slowly, and is gone at m = M g/h: a want often fed outlives many disappointments. *I did not put in giving up; I put in that everything lived counts.*

### A. She wants something and someone does not

Take, only as an example, β = 4 and three directions at right angles: the game she wants with him (e₁), sitting quietly beside him (e₂), and a certain tone and look of his (z). That it is a "no" is written nowhere.

*What she must have lived first.* 30 moments of the game; 5 in which she went on against that look, after which closeness was lost; 5 in which she left it and he was warm. With today's lacks these answer +0.8, −0.6 and +0.42.

**If she has never lived the last two,** the look has no rows. The pull stays at 0.8 and she goes on. She has not disobeyed; the look means nothing to her yet.

**If she has,** and the look comes while the pull stands at 0.8, the weights are 30·e^3.2 = 736 for the game, 5·e^5.09 = 813 for *went on*, 5·e^2.83 = 85 for *left it*. Sum 1634, shares 0.45, 0.50, 0.05. The pull to the game becomes 0.45·0.8 − 0.50·0.6·0.71 = 0.15. Now the look makes up most of x + y, *left it* gets louder, and after a few more turns the pull to the game is about zero and the one to sitting beside him about 0.17. She lets it be and stays near.

**The same history, but she lacks the game twice as much** (answer 1.6). Now 30·e^6.4 = 18,055 against 7,811 and 85. The pull starts at 0.70·1.6 − 0.30·0.6·0.71 = 0.99 and settles a little under 0.6. It would have been 1.6 without the look. She goes on, but held back. In general the *went on* moments (k) weigh against the wanted ones (M) as

(k/M) · exp(β(0.71 − 0.29 v)),

which shrinks as v grows. So whether she listens depends on how much she lacks, how often she had the thing, and how it went the other times. *Partly put in:* that a strong want drowns out what is in front of her follows from adding x and y.

**An uncomfortable result.** If he has sometimes given in after that look, those moments stand near it with a *plus.* Then the look itself makes the pull stronger: his no invites her to push. Nothing in the lines stops this, and I add nothing.

### B. The one who hurt her, and stayed

Say hurt rests at 0.2, a blow lifts it to 1, and it sinks back to 0.2. G stores −ṅ, so the gifts of the blow add up to −0.8 and those of the fading to +0.8. **Over any hurt that heals, the gifts add up to exactly nothing.** Only the places differ.

- *He strikes and leaves.* He is only in the moments with a minus. She is pushed from him.
- *He strikes and stays while it passes.* The raised hand has the minus. His quiet presence has the plus. At the next hurt, n is high and both speak loudly: she shrinks from the hand and is pulled to the same person for comfort.
- *A third person was there while it faded.* That person has the plus, whether they did anything or not.

So she can want to be near someone and away from him, split by what he is doing rather than mixed into lukewarm. I did not design for this; it follows from crediting every fall of a lack to what was around. That such sums cancel is known (Keramati and Gutkin 2014, who see a fault in it). **I opened no study showing that people come to it this way.**

### C. Enough, and wanting to be alone

Say the lack of company has r = 0.2 and a = 1, so it rests at 0.2. He is with her and feeds it at 0.5. Then n moves towards (0.2 − 0.5)/1 = −0.3. On the way it crosses zero and **every answer changes sign.** The moments with him, which pulled, now push. The moments alone, which pushed (the lack was rising then), now pull. She turns away from the face she had waited for. No row has changed, and nobody wrote in a need for time alone. When he has gone, n climbs, and the same rows call for him.

*What I put in* is only that a lack may go below zero. The support in people is weak: lively hours are followed by slight tiredness (N7), and whether this is having had enough is not shown.

## 5. What comes out wrong

1. **A terrible minute counts as a minute.** Rows weigh by time. A strong moment has a large gift, but if ten thousand dull ones lie nearly as close, it is hardly heard. In people bad has the larger effect when it happens (R17.9). It gets worse with age.
2. **She never forgets with time, only by living more of the same.** In people most loss comes in hours to weeks, and learning lasts far longer if spread out (R17.1, R17.7).
3. **Long love would take longest to mourn.** Each hour of missing lays an empty row, and the number needed grows with the number of good ones. The shape is right, fast and then slow (R10), but where it was tested the length of the relationship did not matter (R10.14).
4. **Good company that never leaves thins itself out.** Once a lack has settled, nothing falls, so the gift is zero however good he is. She stops being pulled to him and is only pushed from being without him. In people good company does not simply wear out (R22).
5. **She has no scouts.** She is pulled only to what she, or the first rows, already met. The new is never sought for its own sake.
6. **Words can be wanted but do not feed.** What comes to stand for a need changes P and G, not E. A "well done" without the warm face that once came with it is sought for a while, then brings nothing.

## 6. How she is changed by living

One way only: a row more.

- *Easy at first, then steadier.* A new row at a place with N rows moves it by about 1/N. New people shape her quickly, old ones hardly. Repeated acts come to start by themselves on a curve that is steep, then levels (Lally 2010, R16.1), though many people do not follow it (R16.2). (Opened by the readers, not again by me.)
- *Silent is not erased.* Rows are never removed. In people a learned response that has gone silent can return, unevenly (R17.5). Here it returns whole, whenever the place or the lack does. That is stronger than the evidence, and **it is what I put in.**
- *Where it happened stays in it.* Habits held only where the surroundings stayed the same (R16.6, abstracts).

## 7. Its nearest relatives

- **Attention.** Line 1 is attention with two changes: each value is multiplied by what it would do for her *now,* with a sign, and the result goes back into the query.
- **Modern Hopfield networks** (Ramsauer 2020) are nearest in form: a lookup fed back into itself, settling on one pattern or a blend. There settling is proven. The signed answers break that proof; **I have not shown that line 1 always settles.**
- **State-space models** carry a state of fixed size. Here the memory grows with every moment.
- **Neural Episodic Control** (Pritzel 2017) also writes everything down, but stores one worth, a sum of later rewards. Here a row holds a gift for each need, so its worth is worked out afresh from today's lack.
- **Homeostatic reinforcement learning** (Keramati and Gutkin 2014) has the same idea of good, a fall in lack, and learns values from it with a discount.
- **The Plastic Caching Model** (Brea 2023) is the nearest published whole: hunger, learned preferences and associative memory, fitted to 28 experiments with jays. It is built of modules, for hiding food.
- **The swarm model** (Pais 2013) has the crowd and the choice, but its sites are given. Here nobody lists them.

## 8. To the last, and most in doubt

**I would defend** that there is no list of wants, and that a want ends because of those who come home empty. It needs no clock for tiring, no threshold for giving up and no rule for what may follow a refusal.

**I doubt most** the minus sign. "Away from" is written as minus the place, and the place holds her own doing and face. Minus a wince is not a look of fear. Training may bend the space until this makes sense, or not. Next to it stand the ninety sizes.

## Sources opened for this file

- *Large part:* Pais 2013, 10.1371/journal.pone.0073216 (formulas missing in the text copy); Grüter 2012, 10.1371/journal.pone.0044501.
- *First part:* Bidari 2019, 10.1098/rsos.191681; Ramsauer 2020, arXiv 2008.02217; Pritzel 2017, arXiv 1703.01988; Brea 2023, 10.1038/s41467-023-38570-x; Keramati and Gutkin 2014, 10.7554/eLife.04811, and the Seamless Interaction paper (both in earlier readers' copies).
- *Abstract:* Seeley 2012, 10.1126/science.1210361; Nieh 2010, 10.1016/j.cub.2009.12.060; newborns and voices, 10.1111/infa.70087.
- *Not opened:* Seeley 2003 on the "expiration of dissent", 10.1007/s00265-003-0598-z. Nothing rests on it.

Refused: www.apidologie.org (403). Single sums by calculator; the later turns in 4A by hand.

No code, experiments or simulations were written or run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
