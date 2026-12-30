# HB12. The shortest

*Field: the smallest thing that can be said to live (origin of life, replicators, growing networks). How few lines carry sprouting, feeding, starving, competing and acting?*

## 1. The idea

Every moment she lives leaves a seed: what it was like, and what she was in it. When things are like that again, or when she lacks what that moment once eased, the seed wakes and pulls her back toward being there. Whatever is awake while a lack eases gets fed, whatever is awake while a lack grows gets leaner, and what sleeps stays as it is.

A *want* is a patch of such seeds that wake together. There is no list of wants.

### The lines

> **(1)  p = softmax( q Kᵀ + n Sᵀ )**
>
> **(2)  y = p [ V  S ]**
>
> **(3)  dS = − pᵀ dn**

| Sign | What it is |
|---|---|
| m | the present moment: what is around her and with whom (numbers without names), her lacks n, and the y she has just been |
| q, k, v | three trained readings of a moment: what it calls for, what it is like, what she was in it (doing, face, voice) |
| K, V | k and v of every moment she has lived, one row each |
| n | her lacks, one number per need, each in its trained unit; how they rise and fall is inborn (evidence 04) |
| S | what each lived moment has been fed so far: a row per moment, a column per need; 0 at birth |
| p | how awake each lived moment is now; adds up to 1, for she has one body |
| y | first part: where the awake ones pull, the state her body and face go toward. Second part, pS: how it has gone, need by need, with what is awake. That is what she feels |
| dn, dS | change over the present moment |

### How few are needed?

*Without S and (3)* there is ordinary attention over a diary, and it is not alive: a let-down is stored as one more row of the same doing, so being let down makes her do it *more*. Nothing can starve.

*With (3)* all five are there, and most have no term of their own. Sprouting: a row that starts at 0. Feeding: dn below zero. Starving: dn above zero, same line. Competing: the softmax. Acting: (2). I found no way with less.

## 2. State, trained, lived, inborn

- **State:** the present moment (n and y in it) and p.
- **Trained:** the three readings and the units of n. Nothing in line (3).
- **Lived:** K, V, S. All of her character is in them.
- **Inborn:** the needs and their course; what eases or raises them at first touch (sweet, warm, hurt, a face, a voice); and for each of these one first row with its reflex (turn to the voice, draw back from the hurt), fed 0 like all others.

| Number | From where |
|---|---|
| weights of q, k, v | trained |
| unit of each need that moves in recordings (being answered, slighted, hindered, bored) | trained |
| unit of needs that never move there (food, sleep, pain) | **chosen:** equal to the average of the trained ones. No figure, but a choice, and surely wrong for pain and breath |
| birth value 0 | the absence of a past |
| rates of growing, starving, forgetting; caps; time constants | there are none |
| how much a glance eases which lack | inborn by table 04, *which has the shape for most and a size for few.* A hole I inherit |
| length of the vectors, number of rows a machine can hold | **chosen,** two builder's sizes |

Three choices, none written for a situation. The length of a "moment" is not a fourth: cut moments g times finer and each row gets a g-th of the food, while the rows multiply alike everywhere; a unit of n that is g times larger gives the same p, and that unit is trained.

## 3. Training

*On what:* two people face to face, each taken as a very short life. Their rows begin with the first second, S at 0. Their lacks are run by the inborn table from what can be seen and heard: whether they are answered, cut short, looked at, how long it has been the same.

*Goal:* y must foretell what this person does in the next moment (face, voice, gaze, turn). Error goes back through all three lines. No smile, no attention and no time spent enters the goal.

*What it can teach:* which moments are alike, and with whom; what goes on in a face; how strongly the quick social lacks pull. *What it cannot:* hunger, touch, being alone, weeks. Line (3) has nothing to learn but can be *tested:* foretelling with S held at 0 must be worse, above all late in a talk. If it is not, recordings say nothing about wants. I would expect a small effect in an hour.

*Afterwards* the recorded people's rows are thrown away. She starts with the inborn rows only. Everything she wants, she has lived.

## 4. What comes out by itself

### First, a law nobody put in

Add (3) over all rows. p sums to 1, so the sum of dS is −dn, and new rows add 0:

**all her feeding, summed over all she has lived = n(at the start) − n(now).**

A lack only moves between empty and full, so the sum never grows. *Living adds nothing to the total of her wanting; it moves it.* Every strong want has become so out of others that were awake while the lack was growing. Keramati and Gutkin (2014) show the root: if easing a lack is the reward and nothing is discounted, the sum depends only on start and end. For them that is a reason to discount. Here it is the light that is shared out.

### A. The old in need, the new in plenty

Take two rows that fit the present equally well, for one need. Hold the lack at ℓ while an amount dF of it is eased. W is the sum of e^(ℓs) over rows.

d( e^(−ℓs) ) = −ℓ e^(−ℓs) · (e^(ℓs)/W) · dF = −(ℓ/W) dF.

The right side is the same for both, so **e^(−ℓs_b) − e^(−ℓs_a) = D stays constant.** The bigger one, a, can grow for ever; the smaller, b, never gets past −ln(D)/ℓ. Let a start at 0.5 and b at 0:

- Strong lack, ℓ = 2: D = 1 − e^(−1) = 0.632; b's limit is −ln(0.632)/2 = **0.23.**
- Slight lack, ℓ = 0.2: D = 1 − e^(−0.1) = 0.095; b's limit is −ln(0.095)/0.2 = **11.8:** in effect no bar.

In the field's words: growth in step with one's number lets one kind win; slower growth can let several live side by side (Kovács 2026). Under a steady lack growth here is *faster*, and the first takes all, as in growing networks when the pull of the popular rises faster than their size: "a single site connects to nearly all other sites" (Krapivsky 2000).

What keeps her from ending with one want? Only that lacks are *met.* Near zero lack line (1) hardly sees S, and what fits the moment wins. **Satiety is the clearing in which new wants can sprout.** Someone always hungry for company goes back to the one old way of getting it; someone who has enough finds others. If a new want fits the present better by g, and the old has been fed more by Δ, the new one leads while **n < g/Δ.**

*A check from outside.* Under pressure people chose the familiar even when it was worse, and not when free of pressure (Litt 2011, abstract). Half fits. But there the familiar had become so "through unpleasant prior experience"; my lines take her back under need to what has *fed* her.

*Put in:* that lack multiplies S. *Not put in:* that first wants bar later ones and plenty opens the gate.

### B. She wants to go on, and he does not

She calls him over to tease her. He says no: his voice drops, he turns away.

*The first time* she has no row like this. The rows of calling him, fed by earlier evenings, go on pulling, so she goes on calling: she does not yet know what this is. His turning away raises lacks of hers (hindered, slighted; inborn by the table). What is awake pays: the calling, *in moments like this one.* As the sting ebbs, what is awake then is fed: the window, if she went there.

*Later* there are G rows of having gone on after his no, and L of having let be:

**ln(go on / let be) = ln(G/L) + difference in fit + n·(S_go − S_let).**

With equal counts and fit, and one lack that matters, full at 4:

| What she has lived | Lack 80 % (n = 3.2) | Lack 20 % (n = 0.8) |
|---|---|---|
| going on ended in laughter, S_go − S_let = +0.5 | e^1.6 to 1: 83 % | e^0.4 to 1: 60 % |
| going on ended badly, −0.5 | 17 % | 40 % |

So need does not make her deaf. **It makes her more of what he has taught her.** Where insisting has paid, the needier she is the less she listens; where it has cost, the needier the gentler. Habit, G against L, speaks loudest when she lacks little. There is no rate at which she fails to listen. And y is the mixture, so a 60 % going-on also *looks* half-hearted.

*Put in:* that being hindered and slighted hurts, with the needs. *Does not come out:* that his no matters **for his sake.** That needs his face to raise a lack of hers (need 19, someone in want). If his annoyance raises none, she learns nothing from it.

### C. He is gone

While the lack of him climbs, the rows with him are awake and pay. Say they hold 3.0, the lack goes from 0.2 to 1.0, and they have half of p: 3.0 − 0.5 × 0.8 = 2.6. **Then the lack is full, dn = 0, and nothing starves any more.** Missing him, however long, does not wear the want out.

What moves it is someone else. An evening with a friend eases company by 0.4; afterwards it climbs back, and the rows with him pay 0.5 × 0.4 = 0.20. If he was on her mind that evening with a share of 0.3, he was fed 0.3 × 0.4 = 0.12. Net −0.08. *Thinking of him while being comforted keeps him alive in her.*

He is never removed; his rows sleep, and wake by likeness: a tune, a coat. As other rows are added his share shrinks, so she thinks of him ever less often, without an end. That fits widowed people, who after twenty years still thought of the partner every week or two (R10.11). **Against it:** in 320 parted people a new partner made almost no difference to how the bond had faded (R10.1). My lines say it should.

### And mood?

y is part of the next moment, so what is awake wakes what is like it, and a bad hour can hold itself up until something around her outweighs it. In networks that feed their state back through a softmax over stored patterns the energy provably settles (Ramsauer 2020); that proof needs a fixed store and one common space, and is only a picture here. *How long* lies in the trained likeness, and short recordings may teach moods of minutes. What lasts days comes from the slow lacks of the table: given, not earned.

## 5. What comes out wrong

1. **Credit goes to whatever is awake.** If she feels sick at midnight from what she ate at six, the midnight thought pays. The same error makes her fond of whoever stood by while a pain would have passed anyway. It looks like comfort and is superstition.
2. **Being ignored does not teach her to stop.** At full lack nothing starves, while new rows of calling pile up. For a want alone awake, with M rows of mean food s, the logarithm of its pull changes by (e^(−ns)·dM − n·dn)/M: it shrinks only while the lack still *climbs.* She could call at a silent man for longer than anybody bears.
3. **A promise is nothing.** No row lies ahead of her. "Tomorrow" pulls only as far as such words were followed by something before. Nothing binds.
4. **Nothing quite new comes from inside.** She can blend what she was. New doing enters only if the trained v reads another's act as something she could be. To draw at the window she must have seen someone draw.
5. **Old wants wake ever sooner.** The best-fed row goes on growing, so she takes to nibbling at the first sign of lack.
6. **No means to an end.** She is drawn to *being* at the table; her body must know the way. If the lack grows on a long way, the want pays for all of it.

I add nothing to mend these.

## 6. How she is changed by living

Only by (3) and by new rows. What follows:

- **Fast at first, then slower.** Food is split among all like rows, so the tenth evening of a kind moves her more than the thousandth. Habits in people rise fast and level off, median about two months (Lally 2010, R16.1; E7). Mine flattens but has no ceiling, and I can derive no number of days.
- **Doing it is enough, a little.** Repeating a choice without reward made it more likely and not better liked (Nebe 2024, 220 people, R16.5; slight, p = .039). Here repetition adds rows (more pull) and no food. This came out unasked and is the best fit I have.
- **Bound to place and person.** A habit is tied to its setting (R16.6), liking and trust to the one person (E5). Here a row pays only when awake, and it wakes by likeness.
- **What sleeps is kept.** An unlearned fear can return (R17.5).
- **One evening can do much only where few like it were lived.** That agrees with "no lasting shift from one ordinary evening" and leaves room for E11.

## 7. The nearest relatives

| | Shared | Different |
|---|---|---|
| Attention | line (1) without S is exactly it | stored entries are fed or starved by being attended to |
| Fast weights / linear transformers (Schlag 2021) | outer product written while running | they write the present pattern or correct the retrieved one; here a *change of lack* is dealt out to the rows that were read |
| State-space models | a state carried on | no fading by a clock |
| Neural Episodic Control (Pritzel 2017), nearest in build | keeps moments, reads by likeness, updates values in place | there value does not decide what is *recalled,* and there are one reward, a step size, a horizon, a discount and random acts. Here food shapes recall, separately for each need, with none of these |
| Homeostatic reinforcement learning (Keramati 2014), nearest in thought | −dn is what counts | there a learned forecast of discounted reward chooses; here easing is shared out by wakefulness, hence the two laws of section 4 |

What I believe is new is one step: **the same p that recalls also feeds.** I have not searched enough to claim that nobody has written it. Learning rules driven by the change of a signal exist; I did not open them.

## 8. The part I would defend, and the part I doubt

**To the last:** line (3), without a rate. It makes feeding, starving, loss and unmet wanting one thing, and it has consequences I did not know when I wrote it: the constant sum, and satiety as the clearing.

**Most doubted:** that waking a memory while the lack grows weakens *that memory itself.* The evidence leans to old learning not being overwritten (R17.5); rewriting by recall is small and contested (R17.6, g = 0.14). Here new rows take part of the blame, so the old is only partly worn. If nothing old is ever worn, (3) falls, and all that lives here with it. Second doubt: whether a mixture of pulls is an act at all, or a blur.

## Sources

**Opened for this file.** Kovács 2026, 10.1371/journal.pcbi.1014247 (abstract, introduction, parts of the results). Krapivsky, Redner, Leyvraz 2000, arXiv cond-mat/0005139 (most of the letter). Keramati, Gutkin 2014, 10.7554/eLife.04811 (parts). Pritzel 2017, arXiv 1703.01988 (introduction, method). Schlag 2021, arXiv 2102.11174 (small parts). Ramsauer 2020, arXiv 2008.02217 (abstract, the theorem). Litt 2011, 10.1177/0956797611400095 (abstract).

**Through the readings only:** R10, R16, R17 (sections named), 01, 02, 04.

**Not opened:** Szathmáry 2006, 10.1098/rstb.2006.1912 (server error, then a web page instead of the paper); papers on the recordings.

**Sites that refused:** none.

**Sums,** one at a time: e^1.6/(1+e^1.6) = 0.832; e^0.4/(1+e^0.4) = 0.599; −ln(1−e^(−1))/2 = 0.229; −ln(1−e^(−0.1))/0.2 = 11.76. All sizes in section 4 are examples.

No code, experiments or simulations were written or run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
