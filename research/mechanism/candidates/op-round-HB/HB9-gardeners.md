# HB9. Gardeners

## 1. The idea

Someone who lives with her cannot make a want grow and cannot cut one off: they can only bring things within reach, feed or not feed, early or late. Her needs push the same sap whatever anyone does, so when a want is blocked, its push moves to whatever else is at hand. What she is turned to while a need is being fed grows on to that need, and what she reaches for in vain dies back, but only while she reaches.

**What the field gave me.** When the growing tip of a pea is cut off, the sugar it had been drawing rises quickly in the buds below, and they break out; feeding sugar to an uncut plant wakes them too (Kebrom 2017; Barbier 2023). The buds were in the shade of a stronger drinker. *Shears do not decide how much grows, only where.*

**The lines**

1. **w = softmax(XG) n**
2. **ṅ = b − n ∘ (φ(X) + Σ P∘XG)**
3. **Ġ = Xᵀ [ P ∘ (1φ(X)ᵀ − XG) ] diag(n)**

| Sign | What it is |
|---|---|
| X | What is at hand, m rows of d numbers: each thing or person with one way of meeting it (look, go, speak, leave it). One row is always she herself, keeping still. From the other part |
| n | Her needs, K numbers from 0 up: how much each lacks |
| G | What has grown in her, d × K, from each need to what feeds it. A *want* is a stretch of G |
| XG | What she has come to expect of each row for each need |
| P | The softmax of line 1, over the rows, for each need by itself |
| w | The pull of each row |
| φ(X) | What the moment feeds each need at first touch; below 0 it stirs or hurts |
| b | How fast each need comes back by itself |
| Σ | Over the rows, for each need |
| ∘, 1, ˙ | Entry by entry; a column of ones; change in time |

What she feels is how lines 2 and 3 are moving: a need met or stirred, a want filling or drying. Her mood is n, which goes with her from scene to scene. Both are handed back with w.

**What follows at once.** Each column of P adds up to one, so Σ w = Σ n: *what is at hand cannot change how much she wants at this instant, only where.* If a row with share p is taken away, every other share grows by 1/(1 − p): the stronger the cut want was, the harder the rest break out. This is only the arithmetic of softmax.

By line 2, what stands for a thing works as the thing does.

## 2. State, trained, lived, inborn

- **State:** n and G. There is no list of wants, and nobody can count them.
- **Lived:** everything in G beyond the inborn part.
- **Inborn:** which needs there are (34 of the table's 38 rows; the four marked as made of others, 16c, 22, 25, 3a, get none, and whether they come out is untested); the signs of φ; which needs come back by themselves (b clearly above 0) and which are stirred by an event and die away (b tiny, φ a little above 0 at rest). At birth G holds only a leaning to faces and voices.
- **Trained:** the map that makes the rows X; the sizes in φ and b for needs that show between two people.

| Number | Origin |
|---|---|
| Unit of time | Trained. It also sets how sharply a need chooses, because XG is a rate |
| Pace of growth (squared length of a row, \|x\|²) | Trained within an hour. Over months a weak hint: habits level off after some 220 hand washings, or two to three months at a gym (R16.3). Those are acts, not affection |
| b and φ, needs seen between people | Trained, signs inborn |
| How soon food, water, sleep return | Inborn: hours, a day (needs table) |
| How loud hunger is against company | Research: 9.78 against 3.73 points an hour on one scale, 30 women (R26.3) |
| How loud each of 16 others is (water, sleep, rest, breath, warmth, pain, itch, the two of the toilet, being clean, being ill, nausea, touch, unwanted touch, desire, a home) | **No source found** |

I have chosen none. Built today, **sixteen would have to be chosen** (and d, a matter of size).

## 3. How it is trained

**On what.** Recordings of two people face to face. The lines run along one of them, with the other person and the room as X.

**Goal.** The pulls divided by the summed needs are a probability over the rows. The goal is the likelihood of what this person turned to next: − log( w_c / Σ n ) for the row c they took. It does not mention the other one's face, attention or time. Learning passes through all three lines.

**The training may shape the rootstock, never the wants.** Each recorded person gets their own G, estimated from the first part of the record and then thrown away. Otherwise she would arrive already wanting what strangers want.

**Recordings can teach** what counts as a way of meeting something, how sharply a need chooses, how quickly a slight or an answer moves someone. **Not:** the body, touch, partings, anything slower than an hour, nor that a trained column really is "being valued". Only the inborn signs hold the names in place.

## 4. What comes out by itself

### a. She wants something and the person does not

She wants to go on teasing; the person says no and turns away. In the lines, teasing is no longer fed, and two needs are stirred: being hindered and being slighted (inborn signs, needs 13 and 12).

*At once she pulls harder,* because n has risen and G has not yet changed. Then the want dies back while she goes on in vain. What she does now depends on what has fed her own will before. Let closeness lack 1 and own will 1.2. Expected values (closeness; own will):

| | Go on | Sit by them | Draw alone |
|---|---|---|---|
| Past A: often had her own way elsewhere | .5; .3 | 1.5; 0 | 0; 1.5 |
| Past B: holding out had often worked | .5; 2 | 1.5; 0 | 0; .5 |

Closeness is shared .23, .63, .14 in both; own will .20, .15, .66 (A) and .74, .10, .16 (B).

- **A:** go on .23 + .24 = .47; sit .63 + .18 = .81; draw .14 + .79 = **.93.** She goes off to draw, though sitting by the person pulls nearly as much.
- **B:** go on .23 + .88 = **1.11;** sit .63 + .12 = .75; draw .14 + .20 = .34. She does not listen.
- **B, on a day when own will lacks only .4:** go on .23 + .29 = .52; sit .63 + .04 = **.67.** She lets it be.

In B she goes on when own will lacks more than about .63 of what closeness lacks (.23 + .74u > .63 + .10u). No rate is set; it shifts with every day and every answer.

*Put in:* that being hindered stirs own will. *Not put in:* that whether she listens hangs on whether her will has been fed *anywhere else.* *Missing:* she never hears a no as a no, only what it does to her needs, the need to care among them.

### b. The things of someone who is away

The person is expected to feed closeness at 3, their cup at 1, she herself at 0. While they are there the shares are .84, .11, .04 (of 20.1 + 2.7 + 1 = 23.8). When they are gone the cup has .73, six times as much. *The cup becomes dear only through the absence.*

At first it consoles. If nothing real feeds the need and n has settled, line 2 gives n = b / Σ P∘V, with V for the expected values. In line 3, for things of equal length that do not overlap, the losses then add up to

Σ V̇ = − |x|² n Σ P∘V = **− |x|² b.**

All keepsakes together lose their consolation in a straight line, however many there are; with more of them, each lasts longer. *How long depends on how fast the need comes back:* what stands for bread is empty in hours, what stands for a loved person far later. And what she does not come across loses nothing. A scarf found after years pulls as on the first day.

The shares and the standing-in are mine. The straight line, and that only what is met fades, came out. People do think of a dead partner for decades, less and less often (R10.11, abstract); a straight line I have not seen measured.

### c. The soil

The row "herself, keeping still" is always at hand. By line 3 its value drifts towards what has usually fed her. I had not planned this, and it does two things.

- **It becomes what she is used to.** Everything else is weighed against it. The same friendly evening pulls strongly in one who has had little.
- **It holds her when alone.** In a bare room only this row is left, and n settles at b / V: b/2 after a well-fed life (V = 2), 2b after a poor one (V = .5). Four times the longing from the same absence. Being able to be alone grows in company and is used up alone.

So what the person gives goes slowly into *how she is without them.* I know of no measurement that tests it.

### What one who lives with her can do

Only X, φ(X) and the hour are open to them. Nothing reaches G directly.

| Gardeners | In the lines |
|---|---|
| **Let her reach in vain** | The only way a want dies. It costs: the need rises meanwhile |
| **Offer something else** | An old want at 2 beside a new one at 3 drops from a share of .88 to .26. It all but stops dying, and may grow, since the new thing feeds the need while the old stands by. *Distraction keeps what it hides* |
| **Neglect** | Changes nothing in the want |
| **Graft** | Their music, heard while they feed her closeness, grows on to closeness. If it also feeds beauty, it has a second root and outlives their going |
| **Plant early** | Before the person has grown strong in her, a song in the room has a third of the share, not a ninth. The songs of the first weeks sit deepest |
| **Feed what is not hungry** | Leaves almost no mark, since n multiplies all growth |
| **Mean to** | No sign for it. Purpose and oversight grow the same |

On the second row: a given-up habit can return when its substitute stops paying (Shahan and Craig 2017). But in one brief study with people it did not come back reliably more than a choice that had never paid (Sweeney and Shahan 2016). A learned fear that could be dodged during unlearning was still there afterwards (Lovibond 2009). *Abstracts only.*

## 5. What comes out wrong

1. **Time alone heals nothing.** When the keepsakes are empty, line 2 is ṅ = b: longing rises for ever unless someone else feeds it. In people the bond seems to fade over years, and a new partner made almost no difference (R10.1, speed very uncertain). Mine is the other way round.
2. **The sight of food calms her hunger.** In people it wakes it. The same term lets the sight of someone who hurt her stir fear, which is right. I cannot have both without a rule.
3. **Fear is mildest where the harm was worst.** With one feared and one neutral row the stirring is |V| e^V / (1 + e^V). It peaks near V = −1.28, at about .28, then *falls:* she turns away so fully that it hardly reaches her.
4. **What has died back is gone.** In people an unlearned fear returns after a day (d = .57, R17.5).
5. **Spacing.** Growth is larger when the need has had time to return. But spaced and massed learning were equal at the end and differed three weeks later (87 against 30 % kept, R17.8). Mine differs at the end and keeps both alike.
6. **People are too replaceable.** With the person gone, a friend at hand takes nearly the whole push. Friends did not make up for a dead partner (R26.10, abstract).
7. **Needs do not lower one another.** Pain only outshouts company.

Also: children forbidden a sweet wanted it *more* (Jansen 2007, abstract). Mine gives that only if holding out once fed her own will.

## 6. How she is changed by living

Only G changes for good: what she turned to moves towards what then came.

- **What a person makes one feel moves with what came along with them.** In 144 couples, a partner's photo beside pleasant pictures for six weeks raised the automatic feeling for *that* partner (R17.12, abstract). Reward learned over two weeks was mostly there three weeks later (R17.8).
- **It stays with that one.** Infants of blind mothers behaved differently with the mother, not with a stranger (R19.9). In G it spreads only as far as rows are alike.
- **What is not used can last.** A colour once well paid still drew the eye after 7 to 9 months (R17.4).
- **Against it:** gym visits that had been paid for had largely gone after about a month without (R16.9). My lines have no such fading.

Temperament has no line; the soil comes nearest.

## 7. Nearest relatives

- **Attention.** Line 1 *is* attention, with needs as queries. New is that the queries grow from what fed them.
- **State-space models.** Line 2 is a leaky state whose leak depends on the moment and on her own expectation.
- **Memory networks, fast weights.** Line 3 is an error-correcting write, as in Schlag and others (2021), whose strength of writing is computed from the input. Here it is *lack times share:* only an awake want in a hungry need changes.
- **The nearest: homeostatic reinforcement learning** (Keramati and Gutkin 2014). It too learns what an act brings to the body, weighs it by the lack and corrects by error. Most of a want's life could be told in it. Two differences. There the needs are added into one reward and *then* acts compete; here acts compete within each need first, so a need always spends its whole push, on something useless if need be. And there reward is maximised; here nothing is, and she can be stuck.

**If it is made poorer:** with one summed need, a no could make her want less or more, but never send her off to draw.

## 8. To the last, and in doubt

**I would defend** that each need divides a push nobody outside can lessen at that moment, and that only a want that is awake can die. From these two come the no, the cup, the scarf and what distraction does.

**I doubt most** that n alone may carry mood and also set the pace of growth; point 1 of section 5 is serious. Next, that everything she turned to gets credit for what fed her: two things never seen apart, she can never tell apart. And G is linear in the rows: that she likes the person teasing and not tired must already be told apart in X.

## Sources

**Opened, in part.** Kebrom 2017, 10.3389/fpls.2017.01874. Barbier and others 2023, 10.1093/jxb/erad137. Keramati and Gutkin 2014, 10.7554/elife.04811. Schlag and others 2021, arXiv 2102.11174 (update rule only).
**Abstract only.** Shahan and Craig 2017, 10.1016/j.beproc.2016.10.006. Sweeney and Shahan 2016, 10.1016/j.beproc.2015.12.007. Lovibond and others 2009, 10.1016/j.brat.2009.04.013. Jansen and others 2007, 10.1016/j.appet.2007.03.229.
**Through the project's readings, not opened again:** R10, R16, R17, R19, R26.
**Not read:** anything on grafting itself; that a graft can strike its own roots is from memory. Five full texts, two of them on resurgence, failed with server errors (500). No site refused.

Sums were done by hand and are rounded.

No code, experiments or simulations were written or run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
