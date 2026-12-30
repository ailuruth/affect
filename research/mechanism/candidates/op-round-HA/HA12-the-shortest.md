# HA12. The shortest: someone is what came next

*Designer HA12, 2026-12-29. Prose and equations only.*

## 1. The idea

A photograph of him inside her would stand still. What moves by itself is a memory of *what came next*: she has lived a great many moments, each tied to the one that followed it, and whatever goes on now wakes the ones like it and is carried on by one of them. So nobody has to be built inside her: he is there whenever a moment with him is the one that carries on, and his real face, when there is one, pulls that moment straight.

**Why not shorter.** Drop the arrow (moments call up themselves, not their successors), and she has pictures that settle and stay. Drop the correction, and she has a novel. Drop the needs, and nothing matters. Drop "someone" as a thing with its own place, state or equation, and *nothing is lost that I need.* That is what this row taught me.

**The lines**

> **(1)** x₊ = x′ₘ + G (y₊ − x′ₘ),  m drawn from softmaxₘ( Qx · Kxₘ + ln z′ₘ )
>
> **(2)** λ zₘ = exp( −Δ Σᵢ bₘᵢ² / 4τᵢ ) · Σₖ softmaxₖ( Qxₘ · Kxₖ ) z′ₖ
>
> **(3)** β₊ = N(β, y₊)

| Sign | What it is |
|---|---|
| x | what goes on in her now, in one piece: her felt body b, what she does, what the one there does |
| x₊ | the same, a moment later |
| xₘ, x′ₘ | a lived moment and the one right after it; m and k run over every x there has been, up to a moment ago |
| y | the part of x that has an outside: her real body β, what her face in fact does, what the other in fact does. With no outside there is nothing to subtract |
| G | how far the outside pulls the inside straight |
| Q, K | what counts as alike |
| zₘ, z′ₘ | how well life goes on from that moment, and from the next |
| λ | the number that makes (2) come out even |
| bᵢ | how far need i is from its ordinary state, in units of people's ordinary spread |
| τᵢ | need i's own time: seconds for breath, hours for food, a day for sleep |
| Δ | the length of a moment |
| N | how the needs run in people (evidence/04) |

Her face shows the "what she does" part of the moment drawn. Line (3) is given; the design is (1) and (2).

**Where the weight in (2) comes from.** I did not want to choose how heavily a need weighs against a likeness. So I asked: how much likelier is a stretch of life for a body that is being kept than for one that is not? Let a kept body drift back with its own time τ and have spread 1: db = −(b/τ)dt + √(2/τ)dW. Compare it with the same jitter without the drift. Drift over variance is −b/2, so the log of the ratio over a time T is

∫(−b/2)db − ½∫(b²/τ²)(τ/2)dt = −¼(b_T² − b₀²) + T/2τ − ∫ b²/4τ dt.

The first piece only rescales z and drops out of the draw. The second is the same everywhere and goes into λ. The third is the exponent in (2). Need and likeness are now in one coin, logs of probability, and breath outweighs food by the ratio of their times. *Assumed:* that ordinary bodies drift back in this simplest way, each need by itself.

## 2. State, trained, lived, inborn

- **State:** x and the real body β.
- **Lived:** all the moments, in their order. That is all that changes in her. Nothing is written over. There is no rate of learning: having lived a moment *is* the learning.
- **Trained:** Q, K, G, and the small spread with which a moment is matched in training.
- **Inborn:** N, the ordinary spreads, the τᵢ.
- **Borrowed:** at birth nothing has come next yet, so she could not move at all. She starts with the moments of the recorded people, marked "not mine". Trained to foretell a conversation from its own earlier moments *and* from strangers', K learns how much one's own counts for more.

| Number | Origin |
|---|---|
| Q, K, G, matching spread | trained |
| Number of moments, z, λ, speed of change | lived; follow from the lines |
| τᵢ of the about nine needs that fill by themselves | inborn, by the evidence files |
| τᵢ of the others (about twenty) and most ordinary spreads | inborn in principle; **I have no source** |
| Δ | **chosen** |

**Chosen: one,** the length of a moment. **Open: about twenty times and most spreads.** I will not call them inborn before someone has measured them.

## 3. Training

**On what.** Recordings of two people face to face (Seamless Interaction and the like), each conversation taken twice, once from each side.

**Goal.** What really came next, in both people, should have been as likely as possible: raise ln Σₘ(weight of m in line 1)·(closeness of x′ₘ to y₊). The sum runs over all moments, so the draw need not be differentiated; line 2 is solved to its rest point and the gradient passes through it. The recorded people's bodies are not seen. N fills them in from what visibly happens to them: she runs their scene through a body like her own.

**What the recordings can teach:** what answers what, what counts as alike, how far to trust one's eyes, how strangers go on with each other.

**What they cannot:** hunger, touch, being alone, days. The pull G on the *body* is taught only by how long a face stays changed after its cause is gone, up to the length of a session. That an inner one stays sane when left to run for a day is not taught at all.

Nothing in the goal concerns his smiles, his attention or his time.

## 4. What comes out by itself

*All tallies are invented to show the mechanism. For easy sums, an unmet need stays for half its own time, so its factor is exp(−b²/8): .882 at b = 1, .325 at b = 3. A need met gives 1.*

### a. She wants, and he does not

She wants him near and he turns away. In the lived moments like this one she went on in 2 of 10 and left off in 8. When she went on, he came round half the time. When she left off, he came back later by himself in a share r.

At b = 3, "went on" is worth .5 + .5(.325) = .662. "Left off" with r = ¼ is worth .25 + .75(.325) = .494. The odds of going on are (.2 × .662)/(.8 × .494) = .335.

| Chance that she goes on | b = 1 | b = 3 | without bound |
|---|---|---|---|
| He seldom came back by himself (r = ¼) | .205 | .251 | .333 |
| He mostly came back by himself (r = ¾) | .195 | .166 | .143 |

1. *The same need pushes both ways.* With one who seldom returns, wanting makes her press on. With one who mostly returns, it makes her **more** ready to leave off, because that is how it was met.
2. *Want has a ceiling made of lived things.* However great the lack, the first case never passes one in three. If going on had never once been met, b = 3 gives (.2 × .325)/(.8 × .494), a chance of .141.
3. *The one within is softer than the one outside.* One draw carries both her doing and his answer. When she does go on, he gives in within her with .5/.662 = .76, where the lived share is .5. She is let down more often than her own life would justify.

**Put in:** that needs tilt the draw. **Not put in:** the turn of direction, the ceiling, the too soft inner one. *A warning:* on her first evening the 2 in 10 is a stranger's habit from the recordings, not hers.

### b. The absent one grows kinder

With her he was warm in 60 moments of 100 and cool in 40. He is away, nothing is corrected, and he goes on by himself. At b = 1 he is warm within her with .6/(.6 + .4 × .882) = .63, at b = 3 with .6/(.6 + .4 × .325) = .82. The more she misses him, the kinder he is. When he comes back he is warm in 60 of 100 again. The meeting is a small disappointment, larger after more missing.

In couples living apart, idealising went with seldom meeting; "longer absences between face-to-face visits and extreme idealization during separation predicted instability upon reunion" (Stafford and Merolla 2007, abstract). It fits in direction; that need drives it was not shown.

**Put in?** Half. Tilting the draw is. That the tilt falls on *him* is the known fault of this mathematics: the one who acts comes to believe the world will be kind. Levine (2018) calls it optimistic and mends it. I do not. It is the only reason she has hope.

### c. The stranger who gets his place

She meets somebody new. She has 5,000 moments with him. People in general weigh, after K's discount, like 500 lived ones and are one step nearer to the newcomer in likeness (a factor e). Then he answers for the stranger with 5,000/(5,000 + 500e) = .79: *not because they are alike,* but because there is so much of him. The moment drawn also brings *her own* part along, so she is with the stranger as she was with him. If the stranger's own moments are five steps nearer (e⁵ = 148), about 43 of them (6,359/148) weigh as much as all the rest.

People misremember a new person in the direction of a significant other, and this "occurred even when no such applicability was present" (Andersen and others 1995, abstract). It shows on the face, and people describe *themselves* as they are with that other (two papers of 1996, abstracts).

**Put in:** likeness. **Not put in:** the head start by sheer number, and her own manner coming along.

## 5. What comes out wrong

1. **One terrible evening hardly teaches her anything.** Say one like moment in a hundred ended so badly that z′ = 0. Going there again loses one hundredth of its weight, and it cannot lose more, because the good endings fill the sum. In people one occasion can change how a thing is met (evidence/01, E11).
2. **Dread does not come out.** The ones within her are always kinder than those outside, never harsher. A nagging inner voice, a nightmare, worry at three in the morning: only where nearly everything alike was bad. This blindness and the softness of 4b are one and the same term.
3. **What she imagines counts as lived.** In 4b, after 100 moments alone at .82, his share is (60 + 82)/200 = .71, and he is then warm with .71/(.71 + .29 × .325) = .88. This runs away. One thing works against it: the real body still wants and pulls the felt one back, so imagined warmth gets a poorer z than real warmth. With G = .3 on the body that costs only exp(−.9²/8), a tenth. Too weak. After a long absence she has an angel in her and needs long to see him.
4. **Only one at a time.** x has one place for "the one there". Two inner ones never talk to each other; they compete for who carries on.
5. **He has no inside.** Within her he does things; he does not want them.

## 6. How living changes her

By one thing only: there is more that came next.

- **Fast at first, then ever slower.** One more moment among n alike ones shifts what comes next by about 1/n. No rate was set. The shape agrees with what change in people allows (evidence/01, section 4); the size is not tested.
- **Unlearned is not erased.** After a long cool time the cool moments win by number, and the warm ones are still there. A room or a tone from the early days is nearer to *them,* and they carry on again. In people extinguished responses return, surely after a day, unevenly later; extinction "does not reflect a destruction of the original learning" but is tied to its place and time (R17.5: Anderson and others 2026 and Chalkia and others 2020 opened there in full, Bouton 2002 as abstract).
- **Someone who never returns stays,** becomes rarer as other moments crowd in, and comes back at a likeness. Widowed people thought of the dead every week or two after twenty years (R10.11, abstract).

**Against me:** in the thesis behind R10.1 a new partner made almost no difference to how the old bond faded. In my lines new company is what crowds the old one out, and mere time does nothing. And what is spread over days lasts longer in people than the same amount at once (E9). Here a moment is a moment.

## 7. Nearest relatives

The parts are known; the design is in what is left out.

- **Attention.** Same form as the draw. Different: the values are what came *after* the keys, what is attended to is a life, needs weigh in through z, and one moment is drawn whole, so that his answer and hers belong together. An average of moments would be nobody.
- **State-space models.** G is the correcting step of such a filter. There the going-on is a fixed matrix; here it is her past, and it grows.
- **Memory networks.** Nearest is the sequence network of Chaudhry and others 2023: each stored pattern calls the next, over uneven links. It recites. It has no outside, no needs, nothing at stake.
- **Linearly solvable control** (Todorov 2006), the nearest of all. Line 2 is his average-cost equation, and the draw his controlled chain. He has a fixed table of states and a cost one chooses; here the states are lived moments and the cost is derived. His controller may bend *every* transition. I let that stand where a person is one of the transitions.

**Against "a few gauges and linear maps".** z is one number per moment, but x′ₘ holds a whole scene, and which one answers depends on content. Replace the moments by an average person with a warmth level, and 4a loses its two directions, 4c her own manner, section 6 the return of old days.

## 8. What I would defend, what I doubt

**To the last:** *someone within is not a picture of them but what came next.* It throws out every separate inner person, every learning rate and every rule about when he speaks in her. And the one draw for both: her wish and her picture of him cannot be kept apart, and hope and disappointment come from that.

**Most in doubt:**

1. **Whether she fears.** If an inner life without dread is none, this design falls, and not by a detail.
2. **G on the body.** It has three jobs: how long a mood lasts, how much an inner one comforts, how soon a daydream is unmasked. A mood here is a low stretch of past carrying on against the real body: with G = .3 a felt 3 over a real 0 goes 2.1, 1.5, 1.0. Trained on sessions of minutes it will probably give moods of minutes. That an imagined thing touches a need at all has some support: people who imagined eating a food many times then ate less of it (Morewedge and others 2010, abstract).
3. **"Alike" from one moment.** x carries earlier moments only through what G leaves standing. That may be too thin for a conversation.
4. **The draw.** The odds come from need and life. The last step is a die.
5. **Line 2 looks through her whole life each moment.** It is a definition, not a way to compute it.

## Sources and access

*Opened in part:* Todorov 2006, NIPS proceedings (abstract, sections 1 to 3); Levine 2018, arXiv 1805.00909 (sections 2.3, 2.4 and passages on risk); Chaudhry 2023, arXiv 2306.04532 (abstract to 2.3). *Abstracts only* (Crossref, Europe PMC service): 10.1177/0265407507072578; 10.1037//0022-3514.69.1.41; 10.1037//0022-3514.71.6.1279 (the service gives this number for both papers of 1996, so one is probably wrong); 10.1126/science.1195701. *From the project:* evidence files 01, 02, 04, parts of R02, R10, R17. *Not opened:* any description of Seamless Interaction. *Not checked:* whether the thing stays calm when it runs. *Refused by a site:* none; the Europe PMC service gave a server error (500) twice for one full text (Gershman and Daw 2017, a possible further relative, not used).

No code, experiments or simulations were written or run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
