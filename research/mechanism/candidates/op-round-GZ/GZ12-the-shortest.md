# GZ12. The shortest: what stays is the way round

*Designer GZ12, 2026-12-29. Row: start from nothing; which two lines would do?*

## 1. The idea and the lines

When something lifts her out of ease, the ground under her rises with her; when she comes down, it sinks with her. If she comes back exactly the way she went, everything bends back and the day leaves nothing. She is changed only by what was different on the way back: who was there, what she did, where she was when it eased.

This comes from a law about swimming in honey (section 7). A scallop, which can only open and close, gets nowhere there, because closing undoes opening. A body must go *round*.

> **E = ½|n|² − log Σₖ exp(−½|x − wₖ|²)**
>
> **dx = −∇ₓE dt/τ + dz**
>
> **dW = ∇_W E · dE**

| Sign | What it is |
|---|---|
| x | all that goes on in her now: what she senses, the pull in her muscles, her needs, and directions with no name |
| n | the part of x that is her needs; 0 is nothing lacking |
| W, with rows wₖ | the ground: places in the space of x |
| E | how high she stands: how much she lacks, and how far she is from any place of hers |
| z | what the world and her body do to her |
| τ | how slow each direction of x is |
| dE | how much E changes because x moves, with W held still |

Two laws use the same slope: *she* slides down it by the clock, and the *ground* bends along it by height gained or lost. The first line only says what height is. I could not fold it into the others. **So: two laws, three equations.**

Written out, with p = softmaxₖ(−½|x − wₖ|²), the pull on her is Wᵀp − x − n: attention, with what goes on in her as the query. The ground's law is dwₖ = −pₖ(x − wₖ) dE. When she comes down, the places near her come towards her; when she is lifted, they draw away.

**What follows at once, by algebra.** Put dE = ∇ₓE · dx into the third line. Then dW is a function of (x, W) times dx, with no time left in it.

- *Fast or slow makes no difference to the ground.* Only the way counts.
- *A way gone back exactly undoes itself.* dx has the opposite sign at every point, so W runs through the same values backwards.
- *If x had only one direction, no return could ever change her, with any number of places,* because every return would be the same way back. A version of her with a single gauge cannot be changed by living.
- What stays needs two directions that go round out of step. It is a kind of area.

**A mood, in these lines,** is ground that is bent and has not yet bent back. What is left once she is back is a change in her. One stuff carries both.

## 2. State, trained, lived, inborn, and the numbers

- **State:** x. **Lived:** W.
- **Trained:** how faces and voices become directions of x, the W she starts with, and τ for directions that are not needs.
- **Inborn:** which needs there are, how each runs, what moves it at first touch (evidence file 04). About nine fill by the body; most are lifted by something that happens. *This sits in z.* It is a given table, the largest part of her that my three lines do not contain.

| Number | From |
|---|---|
| Starting W, senses into x, fast τ | trained |
| W afterwards | lived |
| Speeds of food, water, sleep, breath, company | inborn, partly measured (company: 3 to 4 points of 100 an hour when cut off, N2) |
| **How many places** | **chosen** |
| **How many directions x has** | **chosen** |
| **How far a full lack lies from none, against a change of scene** | **chosen**; one for each need, or a single one if all are set alike |
| **How far the ground gives per unit of height** (the unwritten 1 in the third line) | **chosen**; an hour's recording can test it for an hour, not for years |
| **Other speeds (τ of the needs) and first-touch sizes** | **chosen, for most of the needs table** |

That is **four chosen numbers, plus the unmeasured part of the needs table.** The aim of none is missed. There is no rate of forgetting, no noise, no limit on W and no learning rate per second.

## 3. How it is trained

**On what.** Seamless Interaction: over 4,000 hours in one-hour sessions, more than 4,000 people, about half of the natural pairs already known to each other (paper opened in part).

**Goal.** One person's senses come in through z, and the model must carry on that person's own face and voice moments ahead. The error is passed back through all three lines over the hour, the bending of the ground included. The goal says nothing about needs, smiles or anybody's answer. The third line must be stepped at the middle of each small move, or a retraced way does not cancel.

**What the recordings teach.** What a face does to a face, the fast τ, how far people shift within an hour.

**What they cannot teach.** Any bodily need, what a week does, the four chosen numbers. How lonely or valued someone felt is not written down; the model could hide anything under those names. For bodily needs she starts with the inborn first touch and nearly empty ground, and must live the rest.

## 4. What comes out

### 4a. She wants something, and he does not

Follow three directions: n (her want), f (his face turned away, 0 or 1), a (how far she reaches out). Say training left two equally strong places: *reaching, when wanting, to an open face* at (1, 0, 1), and *still, not wanting, before a turned face* at (0, 1, 0). Half the difference of the squared distances is n − f + a − ½. Her reaching settles where a equals the share of the first place:

a = σ(n − f + a − ½)

| Her want | His face | She reaches |
|---|---|---|
| 1 | open | 0.78 |
| 1 | turned away | 0.50 |
| 2 | turned away | 0.78 |
| 0 | turned away | 0.22 |

His no weighs, and it is no bar; a stronger want outweighs it. How often she goes on is how often her want is large against his face, over ground that has been lived.

*Then living moves it.* She reached at (2, 1, 0.78).

- **He gives in,** and her want falls from 2 to 1. Both places come towards her. Next time, at (1, 1), she reaches about 0.6 instead of 0.50 (rough: shares averaged).
- **He is hurt,** and seeing it lifts her by 1. The gaps grow by e^0.78 = 2.19 for the reaching place and e^0.22 = 1.24 for the other, which now stand at (−0.19, −1.19, 1.26) and (−0.48, 1, −0.19). At (1, 1) this gives a = σ(−2.79 + 1.45a) ≈ 0.06 (shares held fixed, the new hurt direction left out).

*What she had to live first.* For the 0.50, nothing beyond training. For the 0.6, one evening on which going on paid. For the 0.06, one on which it hurt someone she sees.

*What I only put in.* That his hurt lifts her is row 19 of the needs table; without it only her own gain and loss would teach her about his no. The two starting places are my example. And 0.06 is far too violent for one evening; it comes from having only two places.

*Not expected.* Bad moves her more than good, because rising widens gaps and falling closes them. And if his hurt passes *while she still goes on reaching in the same way*, the evening teaches her nothing. I leave that standing.

### 4b. A harsh word, and who is there when it eases

One place; his being there is a direction s, with the place at s = 1. A harsh word lifts her hurt from 0 to 1, and it goes back to 0. While s stays constant, the gap (w − s) is multiplied by e^(change of E). While s moves, arctan(w − s) shifts by as much as s does. (Other directions of the place are held still.)

- **He stays, and it eases with him there.** The gap to him is 0 throughout. The place is at 1 before and after. Only the harshness has been pushed away.
- **He goes, and it eases without him.** Leaving: the gap becomes tan(1) = 1.56. Easing alone, E falls by 1: 1.56 × e⁻¹ = 0.57. He comes back: tan(arctan 0.57 − 1) = −0.52, so the place stands at 0.48. *Where she is at ease has moved halfway to being without him.*

The word was the same; only the way back differed. Nothing in the lines knows what a repair is.

*Honestly:* that easing draws places near is put in. That *who is there at the end* counts, and not who caused it, is the consequence. Its dark side: someone who hurts her and then comforts her loses nothing with her.

### 4c. Growing used to him, and his being gone

Each day her lack of company rises by a small height A while he is away (s = 0) and falls by A with him (s = 1). Let p₀ and p₁ be the share his place has in the two situations. The place moves by +p₀ w A in the rise and by −p₁ (w − 1) A in the fall.

At first (w = ½) both push it towards him. It stops where **p₀ w = p₁ (w − 1)**: *where she is drawn to him as strongly when he is away as when he is there.* From then on an ordinary day writes nothing, although every evening still eases her. She has grown used to him with no forecast anywhere in the lines. If most of her is held by other places, p₁/p₀ = e^(w − ½), which gives w ≈ 1.54: she stays drawn to a little more than she gets. With fewer other places w lies further out; with none it never stops.

*He is gone for good.* Say her lack is now eased by others, while his place holds a smaller share. Then each day moves w outward in proportion to p₀ w. For u = ½w² this is du ∝ u e^(−u), so e^u grows roughly like the number of days, and *the share of his place falls roughly as one over the days since:* fast at first, ever slower, never nothing. People show such a shape: twenty years on, the widowed still thought of the dead every week or two (R10.11, abstract only), and effects of life events shrink along a logarithmic curve (R22.1). But the clock here is how often her lack was eased by something else, not the calendar. This comes out by itself, except that others taking share from him is my assumption about her days.

## 5. What comes out wrong

1. **Return is too clean.** A fear unlearned exactly the way it was learned is erased. In people it comes back the next day (d = .57, 124 people, R17.5). And a hurt that begins and ends in the same unchanged room leaves no dread of the room.
2. **A hard jolt can tear a place out.** Pushed straight away from a lone place by s, the gap is tan(s), which has no end at s = π/2. For m places at one spot it is √m · tan(s/√m). Half of this is a gift: a push of 1 moves a lone place by 0.56 and ten together by 0.035 each, so what was lived often is firm. But something hard and new should *make* a place, not throw the nearest one away.
3. **She has no thread of her own.** With dz = 0 she slides downhill and stops. No tune goes round in her head. Only need and world keep her going.
4. **Morning and evening are not joined,** unless what he said at breakfast still goes on in x.
5. **One evening is poorly remembered.** It leaves a bend, not a scene. What he told her when nothing lifted or eased her is gone.
6. **The bent ground never eases by the clock.** She slides down, but the bend stays until she is brought back. In people strain fades within days (R05.11).
7. **Lack can become half a home.** With a place at lack w, easing from n₀ to 0 is worth n₀(n₀ − w) instead of n₀². It still counts as easing, but less and less.

## 6. How living changes her, and on what it rests

**Finding: the end of a pain teaches the opposite of its beginning.** Gerber and others 2014 (doi 10.1101/lm.032995.113; introduction and human sections read). In flies, rats and people, what came *before* a shock is later avoided. What came *as it ended* is approached, or in people damps the startle (Andreatta 2010, 34 and 33 people, as reported there). So what goes on on the way up matters, and separately what goes on on the way down. That is the third line.

*Against me, in the same review:* people still *rated* the relief sign as unpleasant, except when the shock could be foreseen. And these are laboratory sessions, not years. That height is all that counts, and time nothing, is **my claim, and I found nobody who shows it.**

**A test that could sink it.** Two groups are hurt equally and eased equally. For one, what is around them stays the same throughout; for the other it changes between hurt and ease. The first should be left with far less. If both are left with the same, the third line is wrong.

## 7. Nearest relatives

- **The scallop theorem.** Lauga 2010 (arXiv 1011.3051; introduction and theorem read), after Purcell 1977 (not opened). With one hinge, speed is "always an exact derivative, and thus averages in time to zero". Section 1's consequences are this theorem with ground in place of position. One search for a learning rule built on it showed none in a reviewed journal, which proves little.
- **Attention and memory networks.** Ramsauer and others 2020 (arXiv 2008.02217; abstract and energy section read) show that attention is one step down almost the same E. The second half of my first line is theirs in all but form. Theirs has no needs, and the height does not bend the ground. Memory networks write each thing into a slot; here no place belongs to an event.
- **State-space models** forget by the clock; this ground has none.
- **The nearest published model.** Miconi and others 2019 (arXiv 2002.10585; method read): weights change by a signal M(t) times the activity before and after, trained end to end. There M is whatever the network finds useful, and a hard clip stops growth. Here M is forced to be dE, and what is written is the slope of the same E. *Therefore* a retraced way cancels, and that is what is new.
- That the *fall* of a need rewards is from Keramati and Gutkin (2014, named in the project brief; not opened). Here height also includes the places, so the sight of what once hurt lifts her before anything hurts.

## 8. To the last, and most in doubt

**I would defend to the last:** the ground bends by the height she gains and loses, and by nothing else.

**I doubt most** that people are so indifferent to time. If mere hours, sleep or the length of a hurt write by themselves, the third line lacks a side. Next: with thousands of places instead of two, section 4 says something about direction and nothing about size.

**Is a whole side of inner life missing?** Yes: a train of thought of her own. My three lines are used up.

**Not read or checked:** Purcell 1977, Andreatta 2010, Keramati and Gutkin 2014; most of R01 to R31 (parts of R05, R10, R17, R22 used). All sums are by hand, checked by nobody else. **Sites that refused:** none. Used: arxiv.org, and the open services of Europe PMC and OpenAlex.

No code, experiments or simulations were written or run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
