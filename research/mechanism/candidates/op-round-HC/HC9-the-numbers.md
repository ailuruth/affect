# HC9. The numbers: a lack is as heavy as it is unusual

*Designer HC9, 2026-12-29. Row: does going round free her of sizes, and which blanks vanish by themselves?*

## 1. The idea and the lines

Nobody is born knowing how bad an hour of hunger is against an hour of being left alone; both simply feel enormous. Each time a lack is eased, the place where it eased learns how big that lack usually is, and from then on "as big as usual" is what one step of height means to her. So a need weighs as much as it is seldom, and no table has to say so.

**What I change on the page.** A place there has a position. Here it also has a *width* in every direction: how far things usually stray there. The width follows the page's own third line, so there is no new law. And a lack is no longer a separate term with a weight of its own: nothing lacking is the middle of every place.

> **(1) E = − log Σₖ N(x ; wₖ, rₖ)**
>
> **(2) dx = [ b(x, u) + K(u − x) − T∇ₓE ] dt**
>
> **(3) dθ = ∇̃_θE · dE / (1 + |∇̃_θE|²),  θ = (w, ln r)**

| Sign | What it is |
|---|---|
| x | all that goes on in her: seen, heard, face, hands, the body's stir, needs, directions without a name |
| N(x; w, r) | the bell curve round w with width r in each direction, divided by its width: a wide place is forgiving and claims little |
| w | where each place lies; 0 along the needs, inborn: nothing lacking |
| r | how wide each place is, needs included |
| E | how high she stands: how unusual this is |
| b, u, K, T | as on the page: the body; the senses and how firmly they hold; the slide, which leaves needs alone |
| ∇̃ | the slope, with a change of place measured in the place's own widths (Amari's natural gradient) |
| dE | the change of E through x, places held still |

**Written out,** with z = (x − w)/r, and p the share of a place (softmax of its log bell):

- dw = −p (x − w) dE / (1 + …), as on the page;
- d ln r = ½ p (1 − z²) dE / (1 + …).

Coming down (dE < 0) with something further off than one width (z > 1) widens the place there; closer than one width narrows it. Going up does the opposite.

**The thought of the round is untouched.** (3) still has the form dθ = F(x, θ)·dx. A way gone back exactly leaves nothing, in the widths too.

**No unit matters.** Measure a need with another rod: n becomes c·n, r becomes c·r. Then z is the same, E shifts by the constant ln c, dE is the same, and d ln r is the same. Her life runs on unchanged. The size of a full lack is therefore not a number of hers, apart from the width she starts with, and section 1a shows when that is forgotten.

### 1a. The main sum: where the weight of a need settles

Take a place that holds the share p while a lack eases from N to 0, all else still. Let V = (N/r)², so that the lack stands ½V high.

*If the ground gives little per step:* dE = ½dV on the way, and one easing changes ln r by

¼ p (½V² − V).

This is zero at **V = 2, a height of exactly 1.** Above it the place widens and the lack becomes lighter; below it the place narrows and the lack becomes heavier. So it settles. On the way *up* the same sum has the opposite sign.

*With the full third line* and p = 1, the width moves while the lack falls. Then d ln r/dV = −(V − 1)/(2(2V² − 3V + 3)), taken along the fall. The change per easing is H(V) − H(0), where

H(V) = ⅛ ln(2V² − 3V + 3) − 0.0645 arctan((V − 0.75)/0.968).

H(0) = 0.1799 and H(2.38) = 0.1798: it rests at **V ≈ 2.4, a height of about 1.2.** Near there each easing takes away a little under half of the error (factor 0.54).

**From this follow four things.**

1. *One usual lack, whichever need it is, stands about one step high where it is usually eased.* How far the ground gives moves this only between 1 and 1.2.
2. *Too heavy is mended fast, too light slowly.* A start at V = 100 goes to 14.8, 5.8, 3.7, 3.0. A start at V = 0.1 needs some thirty easings, since one adds only about V²/3.
3. *So she must begin with every need far too heavy.* How much too heavy hardly matters: a large V drops to about 1.5·√V in one easing. The first hunger is the end of the world, and its end says how big it was.
4. *The resting point does not depend on the share,* as long as the place holds more of her when the lack eases than when it rises. That is again the round: **where a lack rises and eases in exactly the same way, she never finds out how much it weighs.**

At every height the shares sum to one, on the way up as on the way down. So a round that differs always makes both kinds of place: some where the weight settles, and some where it does not.

## 2. State, trained, lived, inborn; the numbers

**State:** x. **Lived:** w and r. **Trained:** the coding of the senses, K, T, the first places and widths for what recordings show. **Inborn:** which needs there are, what raises and eases each at first touch (a sign, not a size), and nothing lacking as the zero.

### The page's fifty blanks, one kind at a time

I counted the table in evidence/04 by hand: 38 rows.

| Kind of blank | On the page | Here |
|---|---|---|
| How much each need weighs | 38 | **0.** Lived, once it has been eased otherwise than it rose. Until then the start stands |
| How fast the nine clock needs fill | 9 | **0 for weight and for the ground** (below). **8 remain as tempo,** where she and not the world decides when it eases |
| How strongly the one thing that raises a need raises it | in the 38 | **0.** That is the unit |
| The same where several things raise one need (time and an event, an event and a chance) | not counted | **17 ratios remain,** in 15 rows |
| How much one act eases, if it eases only in part | not counted | **remains,** at most one for each need; no source for most |
| How one need shifts another | not counted | **remains** in 22 rows; some may come out of shared places, the bodily ones will not |
| The slow state of a need | not counted | **0.** It is ground |

**Why the speed drops out.** If a lack fills evenly, n = ρt. Changing ρ is changing the unit, so ρ is nowhere. What is left is

V = 2.4 · (time without / usual time without)².

A need has no speed for her, only its own usual interval. Nobody has to say that air is more urgent than bread. Breath is eased every few seconds, so a minute without is some fifteen times the usual and beyond everything. A minute without bread is nothing.

**Honest balance.** The 47 blanks the page counted fall to 8, and those can be measured in a body. But looking closely I found others it had not counted: 17 ratios, the shares of easing, the shifts. *The debt is smaller and better sorted. It is not paid.*

**The four chosen numbers.** *A full lack against a change of scene* is gone: both are measured in widths. *How far the ground gives* is still the unwritten 1 in line (3); it now has a natural unit, since E is a log-probability, and hardly touches the weights, but it sets how fast she is formed. *Number of places* and *number of directions* stay. **Chosen: three.** Chosen in form: the bell curve, the fraction, the start "far too heavy".

## 3. How it is trained

**On what and with what goal.** As on the page: Seamless Interaction; foretell the recorded person's own next face, voice and turns, with (3) running through the hour and the error passed back through it. No word on needs, smiles or the other's answer.

**What the recordings can teach.** The widths of faces, voices and turns: how far a face usually strays, for people in general, as a start. Also whether widths move by the round: the same model with the widths held fixed should foretell the second half of an hour worse, above all for pairs who had risen and come down together.

**What they cannot.** Any width along a need. Here this is no gap to be filled by a guess: those widths are *meant* to be unknown at first. They need someone who eases her, a few times each.

**From elsewhere.** The tempo of the eight needs she paces herself, from measured bodies. The page's "live on it and wipe it" can train the first places so that they take up a new width well.

## 4. What comes out by itself

### 4a. She wants something, and the other does not

Two places. **A**: reaching out to them, where her want has often eased. **B**: keeping still, where it seldom eased, so B is narrower in the want; let the want weigh twice as much there. Her want n is counted in usual ones, so at n = 1 it stands 1.19 high in A and 2.38 in B. Their turned face is one unit from the open one. B does not mind their face.

ln(share A / share B) = −0.35 + 1.19 n² + [ −ln r_f − ½ f²/r_f² ]

Here f is 0 (open) or 1 (turned), and r_f is how far *their face has strayed on the evenings that eased her*. The −0.35 is ln(1/√2), the price of being the wider place. I set all else equal.

| Her want | Their face | Always open when it eased (r_f = ½) | Often turned at first (r_f = 1) |
|---|---|---|---|
| none | turned | 0.16 | 0.30 |
| usual | open | 0.82 | 0.70 |
| usual | turned | 0.39 | 0.58 |
| double | turned | 0.96 | 0.98 |

*Put in:* the two places, the factor two, the two values of r_f. *Not put in:* **what their no weighs is how unusual it is among the evenings that did her good.** If they usually say no and then give way, a turned face lies within what is ordinary on good evenings, the place widens, and their no loses weight. If she never came down before a turned face, it keeps its full weight. Nobody set a rate, and nothing in the lines knows what a no is.

If seeing them hurt lifts her (row 19 of the needs table, inborn) while she reaches, then dE > 0 at z = 2: the place narrows, and the next turned face weighs more.

*What she had to live first:* a few evenings of either kind.

### 4b. One great hurt, and all the small ones after it

She is used to small hurts, V = 2.4. Then comes one ten times as large. It rises, and it eases among other people than it rose among. In the place where it eased V falls from 238 to about 23, so the width there grows about 3.2-fold. *The usual small hurt, which stood 1.19 high, now stands 0.11 high.* It takes about ten more small hurts, each eased, until one of them is half as heavy as before.

If the great hurt is *not* eased, only the rise is written. The places that held her while it rose become narrower: the next small hurt stands higher there.

I did not design for this: **the same hurt makes her steadier or rawer, depending on whether she was brought down from it.** Section 6 says what people show.

### 4c. The one she lives with is away longer than usual

She is used to eight hours apart. Now it is twenty-four. The first evening V is nine times 2.4, that is 21, a height of 11. After that evening the same absence counts 6.9, then 4.0, then 3.1. By the fourth or fifth time she is used to it.

When it is eight hours again, V is about 0.3: she hardly misses them. It comes back slowly, over a dozen or so evenings. *She gets used to less of them quickly, and learns to miss them again slowly.* Whether people are lopsided in this way I do not know; I found no study.

The first half fits N18: less than one is used to is worse for a time than always little (animals). The page's twelvefold pull was a matter of position. This one is a matter of the usual.

### 4d. What only rises

Where a need is more often raised than eased, the resting point is a knife's edge. Lacks below V = 2 fade there to nothing; lacks above it grow. That looks like the old finding that weak things are given up quickly and very strong ones may not be given up at all (R04.1), and that a threat can raise readiness instead (R04.5). *I trust the likeness only half:* in those experiments thing and room mostly stay the same, and then my lines write nothing.

## 5. What comes out wrong

1. **A need she can ease whenever she likes has no size.** Say she eats once hunger stands at V = c. If c is below 2.4, the usual hunger shrinks by √(c/2.4) each time, so she eats sooner and sooner, without end. If c is above, more and more rarely. Only c = 2.4 stands still, and nothing brings her there. *What holds the size of a need is that somebody else, or the day, decides when it is met.* For company, where the other decides, that is a finding; for bread and breath it is a hole. That is why eight tempos stay on the list.
2. **What never varied becomes sacred.** If a lamp is exactly the same every time she comes down, z = 0 there, and the place narrows by about a third with each usual easing, with no floor but the tremor of the senses. After ten evenings a slightly different lamp would throw her far out. Mixtures of bell curves are known for this collapse.
3. **The square is too steep.** At a doubled want their no hardly counts (0.96 to 0.98). In people the wish does not rise reliably with ordinary lack at all (R30.13).
4. **A standing lack, eased in crumbs, becomes ordinary.** With small easings at height V, the place widens as long as V > 1, so it settles at half a step. Chronically left-out people were hurt *as much* as others by a new episode (R30.9). That speaks against me.
5. **All usual lacks weigh alike:** her usual itch as much as her usual longing. I put nothing in to prevent it, and I do not quite believe it.
6. **Unmended from the page:** unlearned fear does not return; ten rounds in an hour count like ten in ten days; no single evening comes back.

*The brief's six faults.* The sixth is what this file is about. The second is much weaker: a lack counts by about its square, so one great one outweighs a hundred dull ones. The first and third do not arise, since rise and fall have opposite signs. The fourth and fifth I did not touch.

## 6. How living changes her, and what it rests on

**What changes:** the measure by which she feels a lack, set by the lacks that ended.

- **Past injury.** Forty veterans, sorted by judges into severely and lightly injured. The severely injured had *much higher* threshold and tolerance for heat pain. The authors read this as a shifted inner anchor (Dar and others 1995, doi 10.1016/0304-3959(94)00108-Q, abstract). It is my 4b, in direction. It is a link, not by lot, and whether their pain "was eased otherwise than it rose" is my addition.
- **Childbirth.** Fifteen women who had given birth had a higher threshold for cold pain than two groups who had not. For tolerance and ratings the abstract reports no such difference (Hapidou and DeCatanzaro 1992, doi 10.1016/0304-3959(92)90056-H, abstract). Very small.
- **Hunger keeps to the usual interval.** People used to lunch 2.5 to 3.5 hours after breakfast and people used to 5.5 to 6.5 hours each had their peak of the hunger hormone just before *their own* lunch, and the hormone went along with felt hunger (Frecka and Mattes 2008, doi 10.1152/ajpgi.00448.2007, abstract). That is the vanished speed. It shows timing, not weight.
- **What one pays to be spared a pain** depends strongly on the pains just before (Vlaev and others 2009, doi 10.1111/j.1467-9280.2009.02304.x, abstract). A brain study of the same effect asks, though, whether the *pain* shifts or only its *price* (Winston and others 2014, doi 10.1523/JNEUROSCI.1706-14.2014, abstract), and found no such shift in the usual pain regions. If only the price shifts, the measure lies in E and not in the body, which is where I have it.
- **Eased or not eased.** Young monkeys parted for an hour, ten times, *each time followed by return*, were steadier for years; severe or lasting strain does the opposite (R05.9). Lasting difficulties, not single events, raise neuroticism for over a decade (R05.12). Heavy childhood adversity goes with stronger reactions later (R05.6).

*Against me:* being left out three times in a week hurt the same each time (R30.9). My lines give that only for people already at their resting point. And none of these studies varied whether the way back differed. **That is the test that could sink this:** equal hurts, equally eased, once with everything round about unchanged and once with it changed. Only the second group should afterwards find small hurts smaller.

## 7. Nearest relatives

- **Keramati and Gutkin 2014** (doi 10.7554/eLife.04811, parts read through Europe PMC's service: the drive, and its link to surprise). They already say that drive equals surprise, −ln p, and that I take from them. Their p is settled by evolution, and all variables are added with the same weight, so the sizes hide in the units. *Mine is set by one life, place by place, and only by what differed on the way back.*
- **Pop-Art** (van Hasselt and others 2016, arXiv 1602.07714; read up to section 2.3). It removes a hand-set clipping of rewards by learning their scale while running. That is the same wish. Its scale is a running average with a chosen rate, and any reward moves it. Here there is no rate and no average, and a round retraced moves nothing.
- **Natural gradient** (Ollivier and others 2017, arXiv 1106.3708; sections on invariance read). They prove that the natural gradient does not care in which units the space is measured. My "no unit matters" is that property put to use, not a discovery.
- **Attention.** Its √d is one fixed width for all keys. Here every place has its own widths, lived; the need she is in thereby decides which places speak. When she lacks nothing, the narrow places lead; in lack, the wide ones, where that lack was eased.
- **State-space models** forget by the clock. **Memory networks** store the thing; here only the measure of the thing stays.

*What I believe is new:* that the weight of a need is found by coming down from it another way than one went up. A short search is no proof.

## 8. To the last, and most in doubt

**I would defend to the last:** needs have no sizes and no speeds of their own, only usual ones, and the usual is learned when a lack ends. A table of weights is not a missing measurement. It is a question put wrongly.

**I doubt most** that all usual lacks weigh the same. If people's needs keep an inborn order that no life evens out, the table comes back. The nearest second is the runaway in 5.1: it says that she needs the world to size her, and a world that always gives at once would leave her without measure.

**Not checked.** All sums are for one place at full share or for two places, by hand; three values of H were checked singly on a calculator. The share was held constant during an easing; in truth it moves. With a thousand directions the fraction is large and everything goes much more slowly; the resting point then lies near V = 2, but how long it takes I did not work out. Nobody has shown that the widths stay bounded with many places. The seventeen ratios would vanish if each raiser were a direction of its own; I did not follow that up, since it only moves the question.

**Sources.** Opened in part: Keramati, van Hasselt, Ollivier. Abstract only: Dar, Hapidou, Frecka, Vlaev, Winston. The full texts of Vlaev (asked twice) and Winston (asked once) gave a server error at Europe PMC's service. From evidence/: 02 and 04, most of R04, parts of R05, R28 and R30. Also read: GZ11 and critic CCGZ6. **Sites that refused:** none. Used: arxiv.org and Europe PMC's open service.

No code, experiments or simulations were written or run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
