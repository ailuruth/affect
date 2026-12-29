# GZ2. Paths in grass and trails of ants

## 1. The idea, and the lines

*She goes where the ground is trodden and where, from here, the ways have ended in what she now lacks. Every step treads the ground a little, most where grass still stands and hardly at all where the earth is already bare. Nothing else is kept: what she wants, remembers and is, is which ways are open and how old the tracks are.*

What the field gave me:

- **People on grass** compromise between the straight way and the trodden one. A track cannot get barer than bare: a step marks by *1 − G/G_max* (Helbing and others 1997, eqs. 15 and 19).
- **An ant** turns by the *share* of scent on each side, not by its amount (Perna and others 2012). A way is weakened simply because others are walked.
- **Why several ways stay alive.** Where bundling pays, networks with one steady flow become trees, a single way between any two places. If the demands *vary*, loops stay (Corson 2009). So *a being with one need would have one rut. Needs that come and go keep her various.*

**The lines**

> **x⁺ ~ softmax( ln xP + P^∞a + oE )**
>
> **P ∝ G₀ + Σ_s x_s (1 − P_s) x_s⁺ · (t − s)^(−c)**
>
> **a = −Δ ½ (n/n̄)²**

| Sign | What it is |
|---|---|
| x | Where she is: one place in each of many fields, all at once. Her face, her gaze, what she sees, what she thinks of are such places. x⁺ is the next step |
| P | The ground. P_ij: what share of the tread leaving place i goes to place j, within j's field. ln xP adds up over all the places she is in; a P applied several times averages over fields |
| P^∞a | The wish: a, carried back along all ways from where they end. Ways end at need-places |
| Need-places | Two for each need: "eased" and "made worse". There x is not drawn: it is how much an inborn touch has just changed that need, in the units of n/n̄ |
| a | For each need-place, what one step there would now change in the pressing of that need |
| n, n̄ | The needs, running as given (04). n̄ is what she is used to: the mean of her own n, with the same fading c |
| o, E | What comes in, her own face and body included. E reads it into places, and the same E, read backward, shows her places on her face |
| G₀, c | The ground at birth; how fast tracks grow over |

The sum is not a store of episodes. It is one ground in layers that grow over at different speeds (grass, turf, soil), because t^(−c) is a mixture of exponential fadings. No single step can be taken out again.

**It is attention over a life:** the query is where she is, the keys where she was, the values where she went from there. The needs bend the answer.

## 2. State, trained, lived, inborn

**State:** x and n. **Trained:** G₀, E, c. **Lived:** the sum in line two, and n̄. **Inborn:** how the needs run, and what eases or hurts at first touch.

| Number | Origin |
|---|---|
| G₀, E, c | Trained |
| How strongly one need counts against another | **No number.** Each is measured in what she is used to. Forty seconds without breath is far beyond the usual, ten hours without food about twice |
| How fast she learns | **No number.** On fresh ground one step shows, on old ground it hardly does |
| How far ahead she wishes | **No number.** Ways end at needs. A distant end counts less only because side ways branch off before it |
| The square in line three | **Chosen (1).** Reason: a need that fills steadily to height n has pressed, over that time, in proportion to n² |
| One inborn touch moves its need by one usual step | **Chosen (2),** a stopgap: most needs have no measured size |
| Number of fields, places in each, steps in a second | **Chosen (3 to 5)** for the machine. The last is not innocent (section 8) |

**Five chosen, two of them about her.**

## 3. How it is trained

**On what.** Seamless Interaction (over 4,000 hours, over 4,000 people; abstract read), each person in turn being "she", the partner being what comes in.

**Goal:** make likely what this person's face, voice and gaze really do next, read off x⁺ through E. A turning away counts exactly as much as a smile. The ground wears *during* a recording, and training runs back through the wear, so that what was lived with this partner in the first minutes helps in the later ones. That self-changing connections can be trained this way was shown by Miconi and others (2018).

**What recordings can teach:** which steps follow which; how one's own face goes with another's, since one E reads both; how firm the born ground is.

**What they cannot:** the needs of the people filmed. All n start there at the usual level, moved only by the inborn touches during the talk. Hunger, a night, a month apart come from the given needs and from living.

**A bet.** A power law has no time of its own. So c can be learned over minutes and, *if* people fade by one law at all scales, holds for years. R17.2 warns that no single curve fits all forgetting. The findings below, seen through these lines, put c between about 0.3 and 0.8.

## 4. What comes out by itself

### A. She wants to go on, he turns away

Let W be the place "he has turned away". Two ways leave it, equally trodden: going on, and letting be. *What she must have lived:* with him, going on ended in ease of her need for closeness 3 times in 10, and in feeling less valued 5 times in 10. Let n be her lack of closeness in usual units, and let being valued stand at 1.

Line three, for one step: easing changes ½n² by n − ½; making worse costs n + ½, here 1.5. So

- going on: 0.3(n − ½) − 0.5 · 1.5 = 0.3(n − ½) − 0.75
- letting be: h(n − ½), where h is how often waiting ended in his coming back by himself.

The chance of going on is 1/(1 + e^(−d)), with d = (0.3 − h)(n − ½) − 0.75.

| Her lack n | He often came back by himself (h = 0.4) | He seldom did (h = 0.1) |
|---|---|---|
| 1 | d = −0.80 → 0.31 | d = −0.65 → 0.34 |
| 3 | d = −1.00 → 0.27 | d = −0.25 → 0.44 |
| 6 | d = −1.30 → 0.21 | d = +0.35 → 0.59 |

**I did not expect this: longing has no direction of its own.** With someone whose no was followed by his coming back, longing makes her listen *more*. With someone who only gave way when pressed, it makes her listen less. The turning point, h = 0.3, is their own history.

*What I put in:* that being turned away touches her being valued. If it never did, nor her need to care for him, the brake of 0.75 would be gone. **A no weighs nothing by itself in these lines.** It weighs what came of it. Someone who swallows every trespass silently would teach her to trespass. I add nothing against this.

### B. How the wish sinks into the ground, and what keeps several ways alive

Let ways j leave one place with steady pulls w_j. She takes j in proportion to P_j e^(w_j), and each time leaves 1 − P_j. The ground settles when the marks fall in the proportions already there: P_j e^(w_j)(1 − P_j) ∝ P_j. Hence

> 1 − P_j = C e^(−w_j).

For two ways the shares add to 1, so 1 = C(e^(−w₁) + e^(−w₂)), and P₁ = e^(w₁)/(e^(w₁) + e^(w₂)).

**The settled ground is the softmax of the pulls.** What she had to want has become how she goes by herself. With a difference of pulls of 1, she at first takes the better way with 0.73. After long living the ground alone gives 0.73, ground and wish together e²/(1 + e²) = 0.88. When the need is quiet she still goes 0.73: *a habit that has outlived its reason.*

**When does a third way survive?** It needs e^(w₃) > C, that is e^(−w₃) < e^(−w₁) + e^(−w₂). With pulls 1, 0.5 and 0: 1 against 0.37 + 0.61 = 0.98. The third just grows over, down to what G₀ holds open. But w hangs on a, and a changes with every need that fills and is met: a way that dies under one need is walked under another.

*What I put in:* bare earth takes no mark.

### C. Two evenings a week apart hold better than two in a row

I noticed this only after the lines stood. Take a little-walked place with born ground b. One evening leaves a mark 1. After a gap g its share is g^(−c)/(b + g^(−c)), so the second evening marks b/(b + g^(−c)) ≈ 1 − g^(−c)/b. After a further wait D, with g small against D, the two together weigh about

S = D^(−c)(1 − g^(−c)/b) + D^(−c) − c g D^(−c−1).

Setting dS/dg = 0: c D^(−c) g^(−c−1)/b = c D^(−c−1), so

> **best gap g = (D/b)^(1/(1+c)).**

Too soon, and the earth is still bare. Too late, and the first track has grown over. The best gap grows with the wait, but less than in proportion, for *every* c between 0 and 1. In Cepeda and others (2008, 1,350 people, facts; R17.7) the fitted best gaps for tests after 7, 35, 70 and 350 days were 3, 8, 12 and 27 days. With c = ½ for illustration and b set once, at 35 days (35/8^1.5 = 1.55), the lines give 2.7, 8, 12.7 and 37. The last is too long: the slope of the fitted gaps asks for c ≈ 0.78, that of the gaps actually tested (1, 11, 21, 21) for 0.28. The approximation is rough at the shortest gap, and these are facts, not evenings with someone.

### D. He is away

Nothing of him comes in. Her need rises, and P^∞a lights all places from which ways used to end with him: she looks to the door. *That is a wish for something absent:* a pull along standing paths whose end is empty.

**The pressing rises, then falls.** Let n grow by 1 a day, let the usual be m, let her have lived T days. With c = ½ the mean of n over her life has the parts (4/3)L^1.5 from the days apart and 2m(√T − √L) from before, over 2√T. So

n/n̄ = 2L√T / ( (4/3)L^1.5 + 2m(√T − √L) ).

For T = 1,000 days and m = 0.1: after 1 day 8.5; after 4½ days 15.3; after 30 days 8.5. For endless absence it approaches 1.5. Leaving out the small √L, the peak lies at **L = (3m√T)^(2/3)**. Longing grows, then dulls, without a bound written for it; the longer she has lived, the later it peaks. A smaller c moves it out (c = 0.13: about 11 days). In female mice the drive for company levels off after about five days (R26.1); that agrees in kind only.

**Where a mood is.** In two things. a is a *tilt of the whole ground at once:* a bad night leans on every pull until sleep eases it. And fresh tracks weigh most, so places touched this morning are changed this evening.

## 5. What comes out wrong

1. **Betrayal hurts too little.** One blow from someone with whom a thousand ways ended well is a small share; from a stranger it is a large one. People often feel it the other way round.
2. **Daydreaming empties him.** Thinking of him treads "him → nothing eased" and lowers the share of ease on just those ways. For grief that may be half right (what is avoided stays whole); for an ordinary day apart it is wrong.
3. **After a reunion she is too cool.** After a month apart n̄ is high (30/8.5 = 3.5 days instead of 0.1). For weeks she would hardly miss him. Likewise someone always in pain would shun it no more than anyone. *Measuring needs in what one is used to costs this.*
4. **She is not impatient.** Ways are counted in branchings, not in time. An ease tomorrow counts as one in a minute, if nothing branches off.
5. **No odd rituals.** Two equally good ways even out. People settle on one side of the bed.
6. **No long arcs.** Marks join one step to the next. That she is cold tonight *because* of this morning comes out only if some field held on to the morning.

## 6. How she is changed by living

| In the lines | Finding | Fits? |
|---|---|---|
| Walking alone wears, also with no need eased | Being told to choose something more often raised later choice without reward, b = 0.144 (R16.5, one registered study, small effect) | Yes |
| Steep, then level; occasions count | Habits build up so for part of the people, median about two months, spread 4 to 335 days (R16.1 to R16.3) | Shape yes. The spread between people: only through different ground |
| The track belongs to the place | Students changing university kept a habit where the context stayed (R16.6, abstract) | Yes |
| Other ways outweigh, nothing is erased | An unlearned fear returns, unevenly (R17.5) | Partly: in the lines only at places where the new was not walked |
| **After a pause as long as the living, a share 2^(1−c) − 1 is left** (for c = ½: 0.41) | A gym habit built in four weeks was at about half after a similar pause (0.096 of 0.188, very uncertain, R16.9). The bond to a former partner was at half after about 4.2 years, with 4.7 years together (R10.1, very loose) | Both would ask for c near 0.4 |

The last row: after living T and a pause L the marks weigh ((T+L)^(1−c) − L^(1−c))/T^(1−c) of what they did; set L = T. It holds while the born ground outweighs the lived. **It is the boldest forecast here:** a month needs about a month to fade by half, five years about five years. Two findings with wide errors agree; that is a hint, no proof.

## 7. Nearest relatives

- **Nearest of all: Piray and Daw (2021), "linear reinforcement learning"** (main text read in part). There, too, a *default* way of acting is bent by goals through a long-run map of where the default leads, and habits are the pull of the default. My first line stands there almost whole. *What differs:* (a) their goals are rewards that stay, hers are needs that fill, are met and then turn against more (n < ½); (b) they need a constant that weighs reward against the default, and a chosen learning step; here both are gone; (c) their map takes a soft maximum over ends, mine the plain average, so a rare joy does not drown a rare disaster; (d) the bare-earth wear and the fading, from which B, C and section 6 come, I did not find in what I read of it.
- **Attention.** Linear attention is a net whose fast weights are sums of outer products (Schlag and others 2021, abstract). xP is one. Added are 1 − P, the age and the needs. That abstract, too, replaces plain adding by a correcting step, so 1 − P has cousins.
- **State-space models:** there the law of motion stays. Here it is what living changes.
- **Memory networks** keep items and look them up. Here nothing can be looked up.
- **Differentiable plasticity** (Miconi 2018): the same way of training. Its trace has one trained speed and no needs.

## 8. What I would defend, what I doubt

**To the last:** *a step marks only what is not yet bare, and what counts is the share.* From these two come the learning rate without a number, the softmax as settled ground, the ways that stay alive, and the best gap between evenings.

**Most doubtful:** the *step.* The wish pulls at every step, so doubling the steps in a second would make her more wilful, although this is meant to be a number of the machine only. The chances in 4A are therefore per *decision*, and what a decision is, the lines do not say. A continuous form is needed.

**Second doubt:** P^∞a is a forecast by another name. It is compared with nothing and corrected by no error, but whoever says "value function" is right about the arithmetic.

## Sources

*Read in part:* Helbing and others 1997, arXiv cond-mat/9806097 (model sections). Perna 2012, 10.1371/journal.pcbi.1002592 (summary, introduction, Weber's law). Corson 2009, arXiv 0905.4947 (first half). Piray and Daw 2021, 10.1038/s41467-021-25123-3 (introduction, default policy). Miconi 2018, arXiv 1804.02464 (opening).
*Abstract only:* Schlag 2021, arXiv 2102.11174; Seamless Interaction, arXiv 2506.22554; Cepeda 2008 (numbers from R17.7).
*From evidence/:* 02 and 04 whole; R16, R17, R10 in part; of R26 two lines. Their papers were not reopened.
*Not opened:* anything on betrayal, reunion or daydreaming; what section 5 says of people is everyday knowledge.
*Sites that refused:* none. Sums were done one at a time, by calculator or by hand.

No code, experiments or simulations were written or run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
