# HC5. What the ground knows of hours

*Designer HC5, 2026-12-29. Row: ten times in an hour and once a day for ten days are the same to the ground. In people they are not. Can it know time without a chosen rate?*

## 1. The idea and the lines

An hour by itself does nothing to her. But in an hour she gets a little hungrier, more tired, more alone, and that is a climb like any other. So hours reach the ground as *lack that has come back*, and ten kindnesses in one hour find only one hour's lack to ease, while ten evenings find ten days' worth.

**The page is wrong on this point, and it needs no new line.** It says that ten times in an hour or over ten days is the same to its ground. That is true of a *given way* through x. But the two are not the same way. Between two evenings her needs go up and come down, needs are part of x, and nothing in line 3 can overlook that. The ground knows no clock; her body is full of them.

I change one thing, in the first line: the lack counts as it is, not squared. Section 6 says why, and how thinly that rests.

> **(1) E = Σᵢ nᵢ − log Σₖ exp(−½|x − wₖ|²)**
>
> **(2) dx = [ b(x, u) + K(u − x) − T∇ₓE ] dt**
>
> **(3) dW = ∇_W E · dE / (1 + |∇_W E|²)**

| Sign | What it is |
|---|---|
| x | all that goes on in her: seen, heard, face, hands, the body's stir, needs, directions without a name |
| nᵢ | the part of x that is her needs; 0 is nothing lacking, 1 is a full lack |
| W, rows wₖ | the ground: places in the space of x |
| E | how high she stands |
| u, K | what the senses report, her own body included, and how firmly; closed eyes report nothing |
| b | the body: how needs fill, are raised and are eased |
| T | how fast each part slides downhill; needs do not slide |
| dE | the change of E through x, with W held still |

Two things follow by algebra. They are the answer to my row.

### 1a. An hour can write only what it holds

Write g for |∇_W E|. Line 3 moves the ground by g/(1 + g²) times |dE|, which is never more than ½|dE|. *The ground never moves further than half the height she travels.*

And the height she can travel is bounded. E changes by dE through x, and by a further g²/(1 + g²) · dE because the ground gives. Together that is dE times a factor between 1 and 2. Add up over any stretch of time, with R for all the rises and F for all the falls:

F ≤ E(start) − E(end) + 2R

E has a floor (no lack, and standing on a place). So in a quiet hour, all the easing there can be is the lack she brought with her plus what that hour raised. More kindness than that has nothing left to do.

For company, people shut away wanted it by about 3.7 points of 100 more each hour, for eight hours (R26.3). I use 0.035 of a full lack an hour.

- *Ten visits in one hour, after eight hours alone,* each easing all there is. The first eases 8 × 0.035 = 0.28. The other nine find six minutes' worth each, 0.0035. In all: 0.28 + 9 × 0.0035 = **0.31**.
- *One visit a day for ten days,* each after eight hours alone: 10 × 0.28 = **2.8**.

Nine times as much. No rate of learning or forgetting was chosen. The hours enter only through how fast a need fills.

### 1b. A lack is a debt taken up in one place and paid in another

Rising pushes a place away, falling draws it near. If a lack grows and is eased in the *same* scene, the two cancel. So a round of a need writes only the difference between *where it grew* and *where it was eased.*

One place, one direction s (he is there: 1; he is gone: 0). Let d₀ be the gap from her to the place while he is gone, d₁ while he is there. The page showed that Q(d) = ½d + arctan(√2·d)/(2√2) shifts by exactly as much as s moves; hence Q(d₁) = Q(d₀) − 1. While the lack grows by a small h at d₀, line 3 gives δd₀ = h·d₀/(1 + d₀²). Since Q′ = (1 + d²)/(1 + 2d²), that is δQ = h·d₀/(1 + 2d₀²). While it falls at d₁ it is the same with a minus sign. For a whole day:

**ΔQ = h · [ G(d₀) − G(d₁) ], with G(d) = d/(1 + 2d²)**

Three consequences:

- *Seconds do not write, hours do.* Breath grows and is eased while the scene stands still. Where the scene drifts slowly, each breath leaves a tiny difference between now and a moment later, and these differences telescope: 21,600 breaths together leave about half of (the end of the day less its beginning), *once*, and not 21,600 times. This does not cover a stir that is locked to the breath and always lags behind it. That fault of the page stays, and is HC6's.
- *What an hour really does is let the scene change* between lacking and being eased.
- *A lack that is full stops writing.* A week alone climbs once, by at most 1. Seven ordinary days of eight hours climb 7 × 0.28 = 1.96. A long absence writes less than seven short ones.

### 1c. The night

Sleep is the best measured of the slow needs. In eight young men the pressure rose towards its ceiling with a time constant of 19.9 hours awake and fell with 2.2 hours asleep (Rusterholz and others 2010). With 16 hours up and 8 down, the high point is (1 − e^(−16/19.9)) / (1 − e^(−16/19.9) · e^(−8/2.2)) = 0.559 and the low point 0.559 × e^(−3.64) = 0.015. *Each day lifts her by 0.544 and each night lets her down by the same.*

The day's part is spread over everything she did, in small pushes away. The night's part falls on one spot: with closed eyes she slides to the nearest place from what was last going on, and lies there. Half of the easing comes in the first 2.2 × ln 2 = 1.5 hours. **So the day wears a little on all it touches, and the night draws in what she fell asleep with.** Ten evenings have ten nights; ten times in an hour have one.

### 1d. What does not come from the body's clock

*The hour of the day.* Tired is a different x from rested, so what was lived tired should come back more easily when she is tired. It does, but feebly: a place 0.544 away in tiredness alone keeps e^(−½ · 0.544²) = 0.86 of its pull. In hamsters the effect was total (section 6).

*The season.* No need fills by the year. Winter stands in x as light and cold and no more. It writes nothing by turning.

## 2. State, trained, lived, inborn, and the numbers

**State:** x. **Lived:** W. **Trained:** the coding of the senses, the first W, K, T within an hour. **Inborn:** b, with all its clocks.

| Number | Origin |
|---|---|
| First W, coding, K, fast T | trained |
| W afterwards | lived |
| Sleep: 19.9 h up, 2.2 h down | inborn; Rusterholz 2010, 8 people. Single people lay between about 14 and 38 h for the rise, with one outlier of 115 |
| Company: 0.035 an hour | inborn; R26.3, 30 women, a laboratory |
| Speeds of the other needs that fill by hours | inborn; partly measured (evidence/04) |
| Rate of forgetting, spacing, consolidation | **none in the lines** |
| Number of places; of directions; a full lack against a change of scene; how far the ground gives | **chosen: four,** as on the page |
| First-touch sizes and slow speeds of the other needs | blank, as on the page |

Three *forms* are also choices: the fraction, the lack unsquared, and adding the needs up instead of taking the greatest.

*Perhaps a way to lose one of the four.* Section 4c gives a speed at which an upset fades, and it depends on how far the ground gives. If that fading were well measured in people, the number would no longer be chosen. It is not yet.

## 3. How it is trained

On Seamless Interaction, with the page's goal: foretell a recorded person's own next face, voice and turns, with line 3 running.

**The recordings cannot teach hours.** In a one-hour session company moves by 0.035 and sleep pressure by at most 0.05. The needs of the people filmed are not written down. So nothing about hours is trained. It comes from the body, which is given, and from living.

**What would test it.** Two groups meet someone ten times over ten days, equally spaced and equally kindly. One has company all day in between; the other has little. My lines say the second is changed far more and the first hardly more than by ten meetings in an hour. If spacing works equally well in both, my account is wrong, and spacing comes from somewhere else.

## 4. What comes out by itself

### 4a. He says no: tonight, and tomorrow

GZ12's two example places: *reaching, when wanting, to an open face* at (1, 0, 1), and *still, not wanting, before a turned face* at (0, 1, 0), for (her want n, his turned face f, her reaching a). Then a = σ(n − f + a − ½).

*Eight hours alone:* n = 0.28. His face is turned: a = σ(a − 1.22), so **a = 0.28**. She may reach; probably she does not.

*Say she reaches and he does not want it.* Let being turned down lift her by 0.5. The shares of the two places are 0.28 and 0.72. The squared gaps are 0.72² + 1² + 0.72² = 2.04 and 0.28² + 0.28² = 0.157. The bottom of the fraction is 1 + 0.28² × 2.04 + 0.72² × 0.157 = 1.24. The gaps grow by the factors 1 + 0.28 × 0.5/1.24 = 1.113 and 1 + 0.72 × 0.5/1.24 = 1.29. The places now stand at (1.08, −0.11, 1.08) and (−0.08, 1, −0.08).

*Tonight again,* n still 0.28: a = σ(−1.456 + 1.162a), so **a = 0.23**. Less.

*After another eight hours alone,* n = 0.56: a = σ(−1.131 + 1.162a), so **a = 0.32**. More than before the no.

So she is less likely to press at once, and more likely to come back to it next day. Ten times in an hour finds hardly any new want (0.0035 every six minutes), while each no pushes. On ten days the want has refilled each time. If someone or something else eased it in between, that is drawn in and she turns there.

*What she had to live first:* the two places. *What I only put in:* that being turned down lifts her (row 12 of the needs table, inborn), its size of 0.5, a constant speed over 16 hours (measured for eight), and equal weights. *Left out:* the night, which draws in whatever face of his she fell asleep with, and the slight's own easing. What I did not put in is that *tonight* and *tomorrow* differ in sign.

### 4b. A new room becomes a home, and one never left does not

I did not think of this before the equation was there. Let s now be the room she sleeps in. Tiredness grows elsewhere and is eased here. By 1b her ground settles where G(d₀) = G(d₁), that is d₀ · d₁ = ½ with Q one apart: a gap of 0.29 when she is in the room and 1.73 when she is not. The room draws her six times as strongly from outside as inside: hardly noticed there, missed elsewhere. That is close to a home, and nobody named it. The old room is not passed by the new days, so it keeps its pull. Longing for it is not wiped out by the new room but outweighed.

And if she lacks *and* is eased in the same room, the two cancel. **A room one never leaves does not grow dearer.** Nor does a person who is never away. I know of no study that asks this.

*Honestly:* the settling point is the page's sum for him, used for a room. That it takes days comes from the 0.544. In people it seems to take weeks (evidence/04, row 27, marked open). The lines are too fast unless her place holds only a small share.

### 4c. An upset at home fades within days, one from far away does not

The page says the bent ground never eases by the clock. By the clock, no; by days, yes. Take her used to him, at d₀ = 1.73 and d₁ = 0.29, and let something shift the place a little. How much of the shift is left a day later? For a small shift in Q the day's equation gives

change per day = h · [ G′(d₀)/Q′(d₀) − G′(d₁)/Q′(d₁) ], with G′/Q′ = (1 − 2d²) / ((1 + 2d²)(1 + d²)).

At 1.73 this is −4.99/(6.99 × 3.99) = −0.179. At 0.29 it is 0.832/(1.168 × 1.084) = 0.657. The difference is −0.836. With h = 0.28 an ordinary day takes away 0.836 × 0.28 = **23 per cent of the upset**. Half is gone after ln 2 / −ln(0.766) = **2.6 ordinary days.**

So the everyday round, once she is used to it, *heals*, at a speed made of how fast needs fill and of nothing else. In people the strain of the last six days or so still weighs on today (R05.11, 289 adults, 30 days). That is the same order. It proves nothing about the cause, and the six were taken because they fitted best.

But the daily round mends only places it passes. A place whose share is near zero on ordinary days is neither pushed nor drawn. *A quarrel in the kitchen fades. Something that happened on a journey stays as it was.* The same holds for a street she avoids: avoiding it keeps it. And when the ordinary days stop, the mending stops too.

*What I put in:* only the daily rise and fall of a need, and the four chosen sizes, on which the 2.6 hangs. That it fades at all, and what is exempt, follow.

*What I set out to get,* so it counts for less: from a place halfway (gap 0.54 on either side, Q = 0.50), one day gives ΔQ = 0.28 × (0.341 + 0.341) = 0.19, and the gap in his absence goes from 0.54 to 0.79. Ten visits crowded into an hour bring it to about 0.81. Ten ordinary days bring it to about 1.67, near the end point of 1.73.

## 5. What comes out wrong

1. **Hurts do not feel hours.** A slight or a blow is raised by an event, not by a clock. Ten in an hour and ten over ten days raise and ease the same. Only the nights in between differ. In mice the rule "hours, not times" held for shocks as well as for rewards (section 6). I have half of the finding.
2. **Neither do things that touch no slow need.** People keep word lists better when learning is spread out (47 against 37 of 100 in 317 experiments, R17.7). Mine get this only from nights, and perhaps from the new, which fills within minutes of sameness; I have no sums for that. Reward learning spread over two weeks kept 87 per cent after three weeks and massed learning 30, although both were equal at the end (R17.8). *Equal now, unequal later* does not come out.
3. **There is no best gap.** In people a gap can be somewhat too long (R17.7). Here a longer gap is better until the need is full, and after that all the same.
4. **All needs bend one ground.** Easing hunger beside someone should make them dear. Harlow's infant monkeys, fed by a wire mother, clung to the cloth one that gave no milk; feeding was "of negligible importance". My lines give the cloth its due, since touch is a need too. But they also give the wire mother hers, and the experiment gives her almost nothing. This is my worst case, and it touches every design with one ground for all needs.
5. **Hours alone do not sharpen hurt.** In 40 teenagers threat was learned more strongly after some hours alone, also with a phone (R11.3). My lines simply add the needs up.
6. **Grief does not soften by time.** If she lacks him and is eased by something else in the same scenes, nothing moves his place. The page's fault stays.
7. **A fear unlearned in the same hour, by the same way back, is gone.** With a night in between, some of it would stay, because the night bent the ground meanwhile. I have not worked out how much, nor with which sign.

*One fault of the page gets smaller.* "One kind day bends most of a bad week back": a kind day can ease only what still stands. If each bad day had already eased somehow, one kind day has one day's lack to work with, not seven.

## 6. How living changes her, and on what it rests

**Hours, not times.** Burke and others 2026 (abstract, results on spacing and parts of the discussion read). Mice learned that a tone meant sweet water. With ten times longer between rewards they needed ten times fewer of them. From 30 to 600 seconds, "the overall learning over a fixed duration is independent of the number of cue–outcome experiences". At 3,600 seconds they needed more trials than this rule foretold.

This has the shape of section 1a, and it decided the form of line 1. Let a lack fill at speed r and be emptied k times in a stretch T. With unsquared lack the falls add up to rT, whatever k is: exactly "independent of the number". With the page's ½n² they add up to k · ½(rT/k)² = r²T²/(2k), so ten times rarer would teach ten times more *in all*. The mice did not do that. A lack that fills up would also explain why the rule fails at an hour.

*Against me, from the same paper:* the authors say that fullness does not explain it. Over the first six trials, before fullness could differ, the difference was already there. So what refills in their mice is not thirst. **It is the same law, not the same cause.**

**The night.** Payne and others 2012 (abstract, results, start of the discussion read). People learned word pairs at 9 in the morning or 9 in the evening. After 24 hours all had had one night and one day. Those who slept first had changed by +0.7 points, those who were awake first by −6.5. Same hours, another order: 1c says this. *Another reading* is that sleep merely shelters. And these are words. For feelings there is R04.10: after a nap the frown and the skin answered less to unpleasant pictures seen before, without a nap not; small groups, and the heart went the other way.

**Lack.** After three to four hours alone, teenagers probably learned more from others' faces (R11.2: 90 per cent probability, the interval includes zero). It is the only human finding I have for "lack makes it count", and it is weak.

**The hour of the day.** Hamsters came to prefer a place where they had been given a wheel, but "only at the circadian time that training had taken place" (Ralph and others 2002, abstract). So a body's hour can be part of a memory. My 0.86 is much too weak for that.

**Not shown by anyone I found:** that kindness from *one person* is limited by the lack it meets. That is my claim.

## 7. Nearest relatives

- **The multiscale context model of memory** (Mozer and others 2009, first half read) explains spacing by a context that drifts, so that things learned far apart are tied to different contexts. Its many time constants are spun out of four numbers fitted to forgetting curves. In mine the drift is her body and her days, its speeds are inborn, and time counts *with a sign,* because lack grows and is eased. Theirs predicts recall with sizes, which mine cannot. For word lists theirs is plainly better.
- **Attention.** A step down the second part of E is attention, with what goes on in her as the query (GZ12). Attention knows the order of things only if it is told their positions, and never how long it was between them.
- **State-space models** know time through trained decay rates and forget in an empty room. Here nothing fades in an empty room; it fades through days that are lived.
- **Memory networks** write an entry per event: ten events, ten entries. Here ten events in an hour write about one.
- **GZ12 and the page.** The same law. New are the bound (1a), the day's equation as a debt (1b), the night (1c), and that the everyday round heals (4c).

## 8. To the last, and most in doubt

**I would defend to the last** the debt: *what a day writes is the difference between where a lack grew and where it was eased.* It follows from going round. It gives hours to a ground that has none, and it needs neither a line nor a rate.

**I doubt most** that this is how people come to keep what is spread out. The best finding (Burke) has my law and rejects my cause, and shocks obey it too. Perhaps something else refills with time in people: readiness to be struck by anything at all. If so, my lines know of hours only for the slow needs. That would still cover his company, her tiredness and her meals, but not a word, a face or a fright.

**The idea of the round** is not harmed by my row. Hours turn out to be one more way of going round.

**Not read or checked.** The rest of Burke (methods read by search only), the second half of Mozer, Payne's methods, Harlow after the first experiment. Ralph 2002 only as an abstract. All sums are for one or two places, by hand; five were checked with a calculator, one at a time. They leave out each place's own gap in the need itself. With thousands of places they show a direction, not a size. Two saved pages were stripped of their markup with a one-line command, for reading only.

**Sources opened for this file:** Rusterholz 2010 (Sleep; earlier reader's copy, parameter section); Burke 2026, doi 10.1038/s41593-026-02206-2 (earlier reader's copy, parts); Payne 2012, doi 10.1371/journal.pone.0033079 (parts); Mozer 2009 (papers.nips.cc, first half); Harlow 1958, "The nature of love" (psychclassics.yorku.ca, about half); Ralph 2002, doi 10.1016/s0166-4328(02)00131-6 (abstract).

**Sites that refused:** none. Asked: Europe PMC's open service, OpenAlex, papers.nips.cc (one wrong address of mine gave "not found"), psychclassics.yorku.ca.

No code, experiments or simulations were written or run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
