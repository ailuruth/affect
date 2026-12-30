# HC10. Nights and long times alone: the day is itself a round

*Designer HC10, 2026-12-29. Row: nothing answers. What goes round when nobody is there?*

## 1. The idea

With her eyes shut she can only slide. Whatever she pictures lies downhill, and when she opens her eyes the world puts her back by the same way, so a daydream that begins and ends with her eyelids leaves nothing. What lifts her in an empty house is her body, and its largest round is the day itself: *up with the eyes open, down with the eyes shut.* So the night does write, though nobody is there: it draws near what still rings in her when she falls asleep.

**The lines** (the page's, with one change in line 2)

> **(1) E = ½|n|² − log Σₖ exp(−½|x − wₖ|²)**
>
> **(2) dx = [ b(n, u) + K(u)(u − x) − T∇ₓE ] dt**
>
> **(3) dW = ∇_W E · dE / (1 + |∇_W E|²)**

| Sign | What it is |
|---|---|
| x | all that goes on in her: seen, heard, pictured, face, hands, the body's stir, needs, directions without a name |
| n | the part of x that is her needs; 0 is nothing lacking |
| W, rows wₖ | the ground: places in the space of x |
| E | how high she stands: her lack, and her distance from anything familiar |
| u, K(u) | what the senses report, and how firmly that report holds her; shut eyes report nothing and hold nothing |
| b | the body: how needs fill, are raised and are eased by what is sensed |
| T | how fast each part slides downhill; needs do not slide |
| dE | the change of E through x, W held still |

*The change.* The page wrote b(x, u). There a picture of a meal could feed her. Here the body reads only what is sensed. This is a statement about bodies, not about daydreams. Section 5 says where people contradict it.

**Three consequences, by algebra**

*(a) Imagination cannot lift her.* Shut eyes, needs still: dx = −T∇ₓE dt. Then the change of E through x is −∇ₓE·T∇ₓE dt, never positive. The change of E through W is |∇_W E|²·dE/(1 + |∇_W E|²), of the same sign. So she and her ground go down together, and the two never return to where they were. All a picture can write is bounded by the height at which she shut her eyes. To be lifted takes something she does not make: the world, or her body.

*(b) What a small round leaves.* Take one place that holds her whole weight, with gap g = x − w. By line 3, a step dx changes the gap by dx + g(g·dx)/(1 + |g|²). Go out along a, then along b, back along a, back along b. The terms that treat a and b alike cancel, and what is left is

Δw = area · (−g_b in direction a, +g_a in direction b) / (1 + |g|²).

*A round turns the gap by the area it encloses.* Walked the other way it turns it back. No area, no trace.

*(c) What the night takes off her, the day puts back on with open eyes.* Over a full day her needs end where they began. If she sinks by a height h asleep, she must rise by h awake. Rising pushes off whatever she then stands at a gap from. Asleep, what has slid home has no gap, and there the sinking draws nothing near. *The two halves of the day do not cancel.*

## 2. State, trained, lived, inborn; the numbers

- **State:** x. **Lived:** W. **Trained:** first W, coding of the senses, K, T within an hour.
- **Inborn:** b, from evidence file 04. For this row: sleep fills over the day, and company, food, water and bladder over hours. Sleep also shuts the eyes and slackens the body.

| Number | Origin |
|---|---|
| Speed of the lack of sleep | inborn, measured: time constant 18.2 hours awake, 4.2 asleep (values used in Skeldon and others 2014) |
| Number of places; of directions; a full lack against a change of scene; how far the ground gives | **chosen: four,** as on the page |
| Form of the fraction in line 3 | my predecessor's choice, kept |
| Speeds and first sizes of most other needs; the slowest T | **no source: some fifty** |

I add no number. But two of the blanks now carry much: *how high a full lack of sleep stands* and *how long something rings in her* (the slow entries of T).

## 3. Training

**On** Seamless Interaction, with the page's goal: foretell a recorded person's own next face, voice and turns, with line 3 running. That can teach T and K for minutes, for instance how long a stir outlasts what caused it, and how far someone drifts while the other talks.

**Not in recordings:** a night, a day alone, a dream, any bodily lack. I see no honest way to train them. The night needs no training of its own: it is the same three lines with K(u) at nothing and b lowering the lack of sleep. What must come from elsewhere is the size of that lack and the slowest T. Living on it and wiping it can show whether her ground stays whole over many days. It cannot say what is true of people.

## 4. What comes out

### 4a. She wants them near, and they do not

The page's example places: *reaching, when wanting, to an open face* (1, 0, 1) and *still, not wanting, before a turned face* (0, 1, 0), in the directions want n, turned face f, reach a.

1. *Evening.* At n = 1, f = 1 her reach settles at a = σ(n − f + a − ½) = **0.50**. They stay turned away. Nobody eased the want, so it stays at 1.
2. *In bed, eyes shut.* The want does not slide, f and a do. With f = 1 − a the condition is a = σ(2a − ½), which gives a = 0.72 and f = 0.28. In her picture they have turned most of the way towards her. Her height falls, from −0.07 to −0.25, although she lacks as much as before.
3. *She opens her eyes.* f goes back to 1 and a to 0.50. The two may be out of step. The area is at most 0.72 × 0.22 = 0.16, the gap and the share are about a half each, so at most a few hundredths of a step are written.
4. *Next evening:* **0.50** again. A hundred pictured yeses have made her neither bolder nor content.

*What she had to live first:* nothing beyond training. *What I put in:* that a picture does not ease the want (b reads u). *What I did not put in:* that picturing it leaves no habit of asking. That is the scallop. Opening the eyes gives back exactly what shutting them took.

### 4b. When a picture does count

**The stir comes late.** She pictures something that once frightened her. Let the place be (1, 1): the scene and the body's stir. She starts at (0, 0). Her eyes shut, the scene slides in at once and the stir follows. Her eyes open, the scene goes at once and the stir fades after it. That is a round. With one place, by hand:

- While the scene moves, the gap in the stir keeps g_y⁴/(1 + 2|g|²) constant. From gaps (−1, −1) that is 1/5, so with q = g_y², 5q² − 2q − 1 = 0, q = 0.69, g_y = −0.83. The scene has moved by 0.885 (the integral by Simpson's rule).
- The stir slides to gap 0: ½·0.83 + arctan(1.175)/2.828 = 0.72.
- Back by 0.885 in the scene gives a gap of 1.07. Back by 0.72 in the stir gives gaps of 1.19 and 0.77.

**The picture now lies at 1.19 and carries a stir of 0.77 instead of 1.** Next time it stirs her less. If scene and stir came and went as one, nothing would be left.

I did not look for this, and it has a counterpart. Reddan and others 2018 (abstract): after real conditioning, imagined and real unlearning were "equally effective" in lowering the response to the real sign.

**Something real brought it on.** Someone's name is before her, and with it comes a warm picture. The name is taken away while the picture still stands, and then the picture goes. This too is a round: name first, picture second. Before it, the place of warm things has nothing of that person in it, so the gap is +½ in the name on average and −½ in the picture. By (b), Δw = (+½, +½)/1.5: **the warm place moves up to a third of the way towards that person.** The small-round rule overstates large rounds: for the fright it gives 0.33 where the longer sum gives 0.19 and 0.23.

Dabas and others 2025 (read, except for the supplement; 49 people) showed the name of an acquaintance with a scene to imagine for eight seconds, then took both away. People came to like those with whom they had imagined pleasant things (r = .49 against people not imagined). *My reading of the order is after the fact.* It can be tested: **if the picture ends before the name goes, or stands before the name comes, the liking should shrink or turn.** If the order makes no difference, going round is not what taught them.

So the answer to "why does the imagined not count as lived?" is: *it is counted by the same law, but it goes round only as far as the world or her body goes with it.* What it always lacks is the leg on which a need is eased.

### 4c. A week alone

Take the place of the one she lives with, along one direction s: 0 for the empty chair, 1 for them there. On the page this settles at a gap of 1.73 when they are away and 0.29 when they are there. Now they are gone for seven days.

- *Day.* She tires, eyes open, before the empty chair. Let h be the height sleep takes off her, less the other lacks that grow in the dark. While the height changes, ln d + ½d² moves by as much as the height. The place is pushed off by h.
- *Night.* Eyes shut, she slides to them. **They are there, gap 0.** The lack of sleep falls, and nothing is drawn, because nothing is at a distance.
- *Morning.* Eyes open, back to the chair, exactly the way she went. The day's push stays.

With h = ½, a full lack of sleep and nothing against it: ln 1.73 + ½·1.73² = 2.04; after seven days 2.04 + 3.5 = 5.54, so d = **2.98**. A week is seven rounds and not one, though nothing happened. *The ground counts days by its nights.* The page had a month equal to a day.

What does 2.98 mean? The place no longer lies at "them there" (1), but at three times that. She misses them *more than they are.* When they come back, ½d + arctan(√2·d)/(2√2) goes from 1.96 to 0.96, and the gap in their presence is **1.19** instead of 0.29. They sit there, and something is lacking. If the first evening eases a full lack of company (½), the gap is still 0.94.

I had not expected this. The nearest finding is Stafford and Merolla 2007 (abstract, two studies): partners living apart idealised each other more, more so when they rarely met face to face, and "longer absences between face-to-face visits and extreme idealization during separation predicted instability upon reunion". It is a link between couples, and it names no nights.

*And if they never come back?* The pull is the gap times the share their place still has. Let all other ground together weigh like a place at distance 3. The pull is then 1.65 at d = 1.73, 1.96 at 2.2, 2.00 at 2.5, 1.50 at 3 and 0.58 at 3.5. **Longing grows, turns after some four days (at h = ½), and then fades by itself.** Once the share is small, it falls roughly as one over the days (GZ12's sum in 4c, which holds for any height that rises daily before the empty chair). The page said that longing never ends unless something else eases her. Something does: sleep, every night. *What I put in:* the weight of the other ground, and that nothing pushes that ground off meanwhile.

### 4d. What still rings at bedtime

Not everything slides home at once. The slow parts of x are still at a gap when sleep sets in, and there the sinking does draw. Sleep's lack falls with a time constant of 4.2 hours, so its height ½z² falls with 2.1. Something that fades with time constant τ is still there for a share τ/(τ + 2.1) of the sinking: 0.49 for two hours, 0.79 for eight.

- *Something from the last hour before sleep.* While it goes on, she rises by about 0.05. In the night it is drawn by 0.49 × ½ = 0.245. A small gap shrinks by e^(−0.195), to **0.82**.
- *The same thing in the first hour of the morning:* she rises by about 0.01, and by night it has faded. The gap stays at **1.01**.
- *Ten evenings* give 0.82¹⁰ = **0.14.** *Ten times in one evening* gives one night, 0.82.

So spreading over days beats packing, without a rate chosen for it. The page had both alike. And what moved her body late in the day is kept better than what did not, as far as a stir rings longer.

*Beside it:* Payne and others 2012 (read; 207 students, word pairs, evening or morning by lot). A day later those who had learned in the evening and slept stood at +0.7 % and those who had learned in the morning at −6.5 % (p = .02). Zhang and others 2024 (read; 122 women after a night): those who recalled a dream kept negative pictures better than neutral ones (a difference of 0.41 in d′), the others did not. The interaction was not significant without the mood questionnaires as covariates (p = .23), nor once length of sleep was added.

*What is only put in:* that something rings for hours. How long is a blank.

**What a dream is, in these lines.** She rests at a place. Meanwhile sleep's lack falls, and hunger and the lack of company rise. These lacks are part of where she stands, so the weights of the places shift, and at some point she drops from one scene into another: a cut. Early scenes come from ground that was lived tired, late ones from ground lived rested, hungry or missing someone. Malinowski and Horton 2021 (abstract, 68 people) found early dreams closer to waking life and late ones more emotional and more varied in time. That fits loosely. The order by tiredness is my prediction, and I found nobody who tested it.

## 5. What comes out wrong

1. **The better she sleeps, the stranger her home becomes.** This is the worst, and it follows from (c). What is before her every day is pushed off by h and not drawn back, unless it still rings. A small gap grows by e^(1/2) = 1.65 a day; 0.01 becomes 1 in some nine days. This holds for the one she lives with as well: *the page's settled 0.29 was worked out without nights and does not survive them.* It is saved only if she wakes with as much lack (hunger, thirst, missing) as she went to bed with, and what is there at breakfast eases it. People mostly get up lighter than they lay down. **I leave it standing. A rule would hide it.**
2. **In people a picture does still the wish for a while.** Poerio and others 2016 (abstract; 126 people made lonely): those who daydreamed about someone close felt more love and belonging, and "expressed less of a desire to interact with others". Here she feels better while the picture lasts, but wants company as much as before. The first half fits; the second does not.
3. **Daydreams wear out what is pictured.** The sum in 4b holds for a warm stir as well as for a fright, and it is the same place that meets the real person. A thousand warm pictures would leave them paler.
4. **She has no nightmares and cannot talk herself into a state.** By (a) every picture lies downhill. People can lie down calm and work themselves up.
5. **Forgetting over the day.** In Payne's study unrelated word pairs suffered from twelve waking hours although nobody saw them. Here ground she is far from hardly moves.

## 6. How living changes her, and on what it rests

She is changed as on the page, by coming back another way. This row adds that nobody need be there for it. Three findings carry that, none of them made for it: a night soon after learning keeps what a night after a waking day does not (Payne, by lot); imagined meetings change liking (Dabas, within persons); long absence goes with idealising and with trouble at reunion (Stafford and Merolla, a link).

*Against the idea itself:* in Payne's study as much was forgotten over any twelve hours that held a night, whether the night came first or second. The night protects; it need not draw anything near.

**What could sink this row.** Two groups picture the same person equally long and equally warmly. For one the name goes first, for the other the picture. And: does something seen on every waking day become more foreign after good nights than after bad ones? I expect not. If so, the third line needs another idea of what a night is.

## 7. Nearest relatives

- **Hopfield nets that dream.** Fachechi and others 2018 (arXiv 1810.12217, introduction read), after Hopfield, Feinstein and Palmer: awake, patterns are written; asleep, the net falls from chance starts into its valleys and part of what it finds is *un*written, by a separate rule with a "sleep rate" of its own. *Different here:* there is no rule for the night. Sleep is the same line 3, and whether it writes depends on what lack falls and what still rings.
- **Attention** reads once and changes nothing. Here shutting the eyes is attention run to its end with her lacks held fixed. **State-space models** forget by a clock; here the only clock is the body's. **Memory networks** would store a daydream like any event.
- **Learning from imagined errors** (Dabas; Rescorla and Wagner): there a picture teaches when it is better than expected, in whatever order things come. That is the plain difference, and the test in 4b separates the two.
- **Mathematics:** in the bare law, without the fraction, a lone place behaves like a ball rolled on a table: rolled out and back it shows the same face, rolled round it has turned. That is known geometry; I opened no source for it.

## 8. To the last, and most in doubt

**I would defend to the last** that imagination cannot lift her. From it follow, without a rule, that a daydream leaves no habit and no trace, and that it does leave one exactly where a late body or something real makes it go round.

**I doubt most** that a lack of sleep is a height like the others. Counting it that way gives the week alone, longing that turns, and the worth of evenings. It also makes her home strange. I tried the obvious cure: let only what is done *to* her count, not her own sliding. Then opening the eyes pushes off and shutting them gives nothing back, and every daydream wears its object out. That is worse. One door I did not open: *perhaps tiredness is not a lack beside the ground but the ground's own bend, the day's bending not yet settled.* Then sleep would be the ground coming to rest, and no size for it would be needed.

**Not read or checked.** Abstract only: Reddan 10.1016/j.neuron.2018.10.047 (Europe PMC's service gave a server error twice); Stafford and Merolla 10.1177/0265407507072578; Poerio 10.1080/02699931.2015.1049516; Malinowski and Horton 10.1016/j.concog.2020.103071. Read, except for supplements: Payne 10.1371/journal.pone.0033079; Dabas 10.1038/s41467-025-66396-2; Zhang 10.1038/s41598-024-58170-z (the last two from copies fetched earlier). In part: Skeldon, arXiv 1311.1734 (time constants only); Fachechi. Not opened: Hopfield, Feinstein and Palmer 1983. All sums are mine, by hand, for one place holding the whole weight unless said otherwise. With many places they show a direction, not a size. That she stays whole over many days is not shown; section 5 suggests she does not.

**Sites that refused:** none. Europe PMC's full-text service failed twice (500) and timed out once, and was left alone.

No code, experiments or simulations were written or run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
