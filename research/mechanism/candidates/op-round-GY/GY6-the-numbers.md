# GY6. The numbers

Designer GY6, round GY, 2026-12-29. Design only. [P] = opened by me, read in part; [A] = abstract only; [F] = through our own readings. *Mine* marks my inference.

## 1. The idea

*Whenever something comes to her mind that did her more good than this is doing, she turns to that; otherwise she goes on. How rarely that happens is how she feels. She has no yardstick but her own life: how good a thing is, she knows only from what else she has lived.*

**Why there were so many numbers.** Nearly every chosen number of the fifth state is a unit somebody carried in: two hours, twenty seconds, a home. Let everything be compared with what she has lived, and most units cancel. One sort cannot: how much one need weighs against another (section 2).

$$
\textbf{(1) living}\qquad x\leftarrow\alpha_0\odot x+\delta_0
$$

$$
\textbf{(2) recalling}\qquad \omega=\text{softmax}_I\big(q(z,x)\cdot k_I\big),\qquad g_I=\Big\langle\,\|x\|^2-\|x-\Delta_I(t)\|^2\,\Big\rangle_{\ln t}
$$

$$
\textbf{(3) doing and feeling}\qquad \text{speed}(s\to s')=\varrho_z\sum_{I\in s'}\omega_I\,\varsigma(g_I-g_0),\qquad G=\sum_I\omega_I\,\varsigma(g_0-g_I)
$$

| Sign | Meaning |
|---|---|
| **x** | her lacks, one per need, each in the size at which it weighs |
| **α₀, δ₀** | what this moment does to them: the clocks, and what feeds or hurts at first touch |
| **I; 0** | a lived piece, from one change of what she does to the next; 0 the one going on |
| **z** | where she is: hour, place, what she is doing, the other's face as operation.md reads it |
| **q, k** | trained maps; k_I reads where piece I was, what it did, its age |
| **Δ_I(t)** | how much less she lacked a time t after I began than when it began |
| **⟨ ⟩_{ln t}** | mean over the doublings of t, from I's own length to its age; for piece 0 only now |
| **ς(a)** | 1/(1 + e^{−a}) |
| **ϱ_z** | how often something comes to mind there |
| **G** | how she feels: the chance that the next thing to come to mind does not draw her away |

The sum of (3) over all s′ is ϱ_z(1 − G), if a thought of the same deed counts as beginning it anew. *Feeling, staying and wanting are one number.*

*To operation.md:* R̂(s′) − R̂(s) is the log of the odds that a piece of s′ did better than one of s, both drawn by ω, among things of the face. *Go* there becomes the lacks of rest, sleep and illness, against what they are in the pieces that come to mind.

- **g** asks: if the same came over me now, how much lighter would I be? Of what is going on: if as much again came? Hunger .9, food only: with .3 eaten, g₀ = .36 − .09 = .27; with .6, .09 − .09 = 0; with .8, .01 − .49 = −.48. *Being full is nowhere written down.*
- **ln t** spreads weight over time without a unit.
- **One thought at a time** needs no temperature: she wavers as far as what she has lived is uneven.

## 2. State, trained, lived, inborn; every number

**State:** x, z, the piece going on. **Lived:** the store of pieces, nothing else. **Trained:** q, k, ϱ_z, the first pieces, those sizes of lacks that people's days show. **Inborn:** α₀, δ₀.

| Number in inner-life.md | What becomes of it |
|---|---|
| Two hours; "until the answer has come" | gone: a piece's own length, and doublings |
| A thought every 20 seconds | **trained**: ϱ_z |
| ½ in the speed of deeds | gone; stays in operation.md for turns of the face |
| σ = 2, √(8K), the ½ in √age | **trained**: q, k |
| 1.5, ε | gone, and joined pieces with them |
| T; a turning, one minute | gone: staying is 1/(ϱ_z(1 − G)) |
| ν = .3, n₀, the table of mornings | gone: lived pieces crowd out the first ones |
| Ten first pieces, their success, their date | **trained**, content and all |
| R₀ | gone: a thing is measured against what else comes to mind |
| μ, home₂, H⁺, H⁻ | gone (theorem below) |
| S, M₁, home₁ | gone: effort raises the lack of rest, by the table |
| The bend, Φ's ½, "never more than 1" | gone: G lies between 0 and 1 |
| χ, the floors | gone: the square, *a form with a 2 in it* |
| γ, the weight of each need | sizes of x: trained in part, *missing in part* |
| ξ | gone, and does not come out: kindness cannot be read yet |
| The tenth; the harm's half-day, weight and share; C; η; half of the last step; least ages | gone with their rules |
| Levels; pairs (α, δ) | **inborn**, next table |

| What is left | How many | Origin |
|---|---|---|
| The body's table (GU2-what-feeds-what.md [F]: 33 needs, what raises and what meets each) | 66 | 39 shown, 16 likely, 10 blank, 1 a choice, *which I leave blank too* (what meets being able). Mostly one study each, on adults: "inborn" is a reading |
| Sizes of the lacks | one per need | Food, drink, sleep, rest, washing, moving, company: **trained** on days. Being noticed, the new: on talk, I expect. **Being valued, own will, caring, safety: no origin** |
| Length of k; number of first pieces | 2 | the trainer's: whatever best foretells people left out of training |
| **The 2 in the square** | 1 | **chosen.** Any curve that rises ever faster would do |
| "One" thought | 1 | *found:* drawing one past choice beat a running average in all 20 people, and drawing more was not better (Bornstein 2017, 10.1038/ncomms15958 [P]). Slot machines, not evenings |
| Equal weight per doubling | 1 | the only weighting without a unit; see section 6 |
| g₁, 100 ms | 2 | inherited from operation.md |

**One number is chosen, four are missing, eleven entries are blank.** *I do not fill them. Until they have an origin those needs do not act, and that is a real loss.*

**Why the sizes cannot be lived (mine).** Make her thirst twice as heavy. She drinks sooner; but nothing she lives can tell her that the size was wrong, for her lacks are the only judge she has. People have theirs from their forebears. She must be handed hers: from what people leave for what. For the four, studies that ask people in the same hour what they lack and how they feel might serve. I have not looked.

### Home comes by itself

Let the piece going on be a draw from what comes to mind. The mean of G is then ΣΣ ω_Iω_J ς(g_I − g_J). Swap I and J and add: ς(a) + ς(−a) = 1. **The mean is ½, in every life.** ∎

*By time it lies higher.* Hold the lacks still; let deed s have share m(s) of what comes to mind and one worth g(s). Time shares p(s) ∝ m(s)e^{g(s)} balance the traffic between any two deeds, since ς(a)/ς(−a) = e^a. G and e^g both rise with g, so the mean of G under p is at least ½. ∎ *She is mostly a little better off than her own middle, because she stays where it is good.*

*That there is a home I put in with (3); where it lies nobody has to say.*

## 3. Training

**Goal,** the same for both records: foretell what a person turns to next, and when.

$$
\mathcal L=-\sum_{\text{turns}}\ln\,\text{speed}(s\to s')+\int\sum_{s'}\text{speed}(s(t)\to s')\,dt
$$

(3) already is the mean over the one thought, so everything is differentiable.

1. **Talk** (Seamless Interaction): turning to, turning away, going on, falling silent. Teaches ϱ_z in company, q and k for faces.
2. **Days:** national time diaries. The British one of 2014–15 holds what was done, where, in what order; in the use I read, 24 hours in ten-minute steps (10.1371/journal.pone.0305096 [P]). x runs from the day's start by (1), and the person's own earlier pieces join the first ones. Teaches the first pieces, ϱ_z at home, and what is left for what. *The diary also asks how much each thing was enjoyed. I do not train on that:* it is a label of feeling.

**What they cannot teach.** The person she lives with; how pieces fade over months; the four sizes; *why* people eat at one o'clock. Hunger and custom come together, and a diary cannot part them.

## 4. What comes out by itself

*Values are mine, for show. A change is taken as lasting over the doublings, so g = Σ(2xΔ − Δ²).*

### a. She wants to go on, and they turn back to their book

Their face turns away. It is in z, so evenings on which it turned away come to mind. Say twelve:

| What she did | How often | Company; being valued |
|---|---|---|
| Went on, and they laughed | 3 | +1.2; 0 |
| Went on, and they left the room | 3 | −.4; −1.0 |
| Let them be, and they came later | 4 | +.6; 0 |
| Let them be, and nothing came | 2 | −.2; 0 |

*Much alone lately* (lacks 1.8; .4). g: 4.32 − 1.44 = 2.88; −1.60 − 1.80 = −3.40; 2.16 − .36 = 1.80; −.72 − .04 = −.76. The present, a moment after the turn (−.1; −.2): −.37 − .20 = −.57. ς: .969, .056, .915, .453. Going on 3(.969 + .056) = 3.07; letting be 4 · .915 + 2 · .453 = 4.56. **She goes on in .40 of the cases.**

*Little lack* (.4; .4). g: −.48, −2.28, .12, −.20; present −.29. ς: .453, .120, .601, .523. Going on 1.72; letting be 3.45. **.33.**

*Another past, much alone.* All six times they laughed: 5.81/(5.81 + 4.56) = **.56.** All six times they left: .33/(.33 + 4.56) = **.07.**

**When does she not listen?** It hangs mostly on what came of it with this person, and little on how much she lacks: a strong lack makes laughing *and* their coming later worth more. It is never nought once she has ever gone on. *Someone who always gives in teaches her not to listen; someone who comes back by themselves teaches her to wait.*

*Only what I put in:* the evenings, and that being valued has a size (one of the four missing). *Not put in:* that lack does so little. *Not there:* their being sad or tired; distress is not read. A spoken no is nothing to her beyond the face that goes with it.

### b. In a bad moment she takes what is usual, in a good one she is choosy

Eight usual things come to mind (g = .2) and two rare, fine ones (g = 2).

| The present, g₀ | Usual | Fine | Share of the fine | Leaving |
|---|---|---|---|---|
| Bad, −4 | 8 · .985 = 7.88 | 2 · .998 = 2.00 | **.20** | .99 ϱ |
| Ordinary, 0 | 8 · .550 = 4.40 | 2 · .881 = 1.76 | **.29** | .62 ϱ |
| Good, +2 | 8 · .142 = 1.14 | 2 · .5 = 1.00 | **.47** | .21 ϱ |

When it is bad, anything is better, so habit wins. **What she feels changes *what* she turns to,** the first weak point of the fifth state, and nothing was added for it. People strained before learning went on working for a food they had just had their fill of (Schwabe and Wolf 2009, 10.1523/jneurosci.0979-09.2009 [A]). *Near, not the same:* the strain came before the learning.

*The other side:* if a bad stretch calls up bad pieces, which k may learn, nothing that comes to mind is better, and she stays. People under strain stay too long at what they have (Lenow 2017, 10.1523/jneurosci.3618-16.2017 [A]). Training decides which.

### c. An old quarrel loses its sting, evenly by doublings

A quarrel of one hour that weighed for two days: log₂48 = 5.59 bad doublings. Their share in g after a week: 5.59/7.39 = **.76**; a month: 5.59/9.49 = **.59**; a year: 5.59/13.10 = **.43.** Nothing says that wounds heal: g asks what the thing did *in all the time since*.

*Here it breaks:* a good evening fades just as fast. In one group of people bad fell from 2.25 to .98, good only from 2.51 to 1.81 (Ritchie 2015, R17.11 [F]).

## 5. What comes out wrong

1. **She looks far too long for someone who is gone.** A vain try is also a piece of doing it. Lacking company, 60 of 100 pieces are of going to them (ς .88), 40 of other things (ς .5); each vain try has ς .23. The share of her turnings that go to them: at once **.73**; after 100 more turnings .65; 300, .56; 700, .45; 1,500, **.35** (rough, by hand). At ten an evening that is five months. *Failing counts as less good, never as a reason against.* The same flaw stands behind 4a: she hopes too long.
2. **A great harm counts like a small one, if it is rare.** Something went well nine times and terribly once: she does it 9/10 as readily as if it had always gone well, however terrible it was.
3. **Content and resigned are the same G.** Nothing better comes to mind: because this is good, or because nothing ever was. ‖x‖ differs, but no line reads the two together.
4. **No mood of its own.** Only slow lacks and what comes to mind carry over.
5. **Nothing ahead.** Only lived pieces come to mind; a promise is a sound.

## 6. How she is changed by living

Only the store grows.

- **One evening can turn a later choice.** Reminded of a single old try, on average 39 back, people's next choice followed how it had ended, about as much as an outcome two or three tries old (Bornstein 2017, second experiment, 21 people [P]).
- **What does better than what else comes to mind becomes her way.** Its share of new pieces is mς/Σmς, more than m when ς is above average; and once m is large, a change in what it brings moves her less. Among 30,110 members of a gym, those with more foreseeable habits answered less to rewards (r = −.48; R16.3 [F]).
- **She gets used to a new life along a logarithm.** If training gives a piece the weight 1/age, then t after a change, in a life of length L with pieces of length a, the new life has the share ln(t/a)/ln(L/a) of what comes to mind. Ten minutes and ten years: after a month 8.37/13.17 = **.64**, after a year 10.87/13.17 = **.83.** The return after great events mostly fitted a logarithm of time better than a straight line (Luhmann 2012, 10.1037/a0025948 [P, a stored copy]). *Against me:* long disability does not wear off so (R22.2 [F]); and the 1/age is a hope about training.

## 7. Nearest relatives

- **Neural Episodic Control** (Pritzel 2017, arXiv 1703.01988 [P]) also keeps pieces and looks them up by likeness. It averages, takes the best, and has a set chance and discount. Here one thought meets the present, and worth is worked out from what she lacks *now*.
- **Bornstein's sampler** is the parent of the one thought: no lacks, no staying, fitted numbers. **Decision by sampling** (Stewart 2006, 10.1016/j.cogpsych.2005.10.003 [A]), worth as a rank among things remembered, is the parent of the idea. **Leaving when now falls below the average of late** (Constantino and Daw 2015, 10.3758/s13415-015-0350-y [A]) is the parent of staying.
- **Attention:** softmax(q·k) is attention; new is that each value passes only as far as it beats the present. **State-space models:** line (1) is one, but inborn. **Memory networks** read in order to answer; here reading *is* the wish to do something else.

## 8. To the last, and in doubt

**I would defend** the comparison of what comes to mind with what is. It replaces most of the numbers at once, and gives feeling a hand in *what* she does.

**I doubt most** that doing a thing in vain is still a vote for it (5.1).

**Not checked.** What lies behind GU2's 66 entries; whether diaries can yield sizes of needs.

**Sites.** Refused: none new. Not opened: jtur.iatur.org (wrong certificate); three full texts at Europe PMC's service (error 500).

No code, experiments or simulations were written or run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
